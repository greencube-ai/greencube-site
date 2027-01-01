"""Main-site translations. Every new language is built from the English page, using the Spanish page to find what
has to change: anything that differs between English and Spanish (text, attribute values, strings inside scripts)
is a "unit". Units that differ only by a language code or an /es/ path are rewritten by code; the rest are looked
up by their English text in i18n/<lang>.json, one shared dictionary per language for all pages.

  python i18n/i18n.py todo pt index.html buy.html   -> i18n/todo-pt.json: English (+ Spanish) still untranslated
  python i18n/i18n.py build pt index.html buy.html  -> pt/index.html, pt/buy.html
  python i18n/i18n.py switcher                      -> language menus + hreflang on every main page, all languages
  python i18n/i18n.py redirects                     -> vercel.json: send each browser language to its pages
  python i18n/i18n.py home                          -> <lang>/index.html for every language, straight from the English
                                                       homepage and i18n/home/<lang>.txt (no Spanish page needed)
"""
import difflib, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK = re.compile(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>|<!--.*?-->|<[^>]*>|[^<]+', re.S)
ATTR = re.compile(r'([\w:.-]+)(\s*=\s*)("[^"]*"|\'[^\']*\')')
STR = re.compile(r'"(?:[^"\\\n]|\\.)*"' r"|'(?:[^'\\\n]|\\.)*'" r'|`(?:[^`\\]|\\.)*`')
HOST = 'https://greencube.app'

# code: (menu label, html lang, og:locale, Stripe checkout locale, Intl locale)
LANGS = {
    'en': ('EN', 'en', 'en_US', 'auto', 'en-IE'),
    'es': ('ES', 'es', 'es_ES', 'es', 'es-ES'),
    'pt': ('PT', 'pt-BR', 'pt_BR', 'pt-BR', 'pt-BR'),
    'fr': ('FR', 'fr', 'fr_FR', 'fr', 'fr-FR'),
    'de': ('DE', 'de', 'de_DE', 'de', 'de-DE'),
    'it': ('IT', 'it', 'it_IT', 'it', 'it-IT'),
    'nl': ('NL', 'nl', 'nl_NL', 'nl', 'nl-NL'),
    'pl': ('PL', 'pl', 'pl_PL', 'pl', 'pl-PL'),
    'tr': ('TR', 'tr', 'tr_TR', 'tr', 'tr-TR'),
    'ru': ('RU', 'ru', 'ru_RU', 'ru', 'ru-RU'),
    'uk': ('UK', 'uk', 'uk_UA', 'auto', 'uk-UA'),
    'ar': ('AR', 'ar', 'ar_AR', 'auto', 'ar'),
    'hi': ('HI', 'hi', 'hi_IN', 'auto', 'hi-IN'),
    'id': ('ID', 'id', 'id_ID', 'id', 'id-ID'),
    'vi': ('VI', 'vi', 'vi_VN', 'vi', 'vi-VN'),
    'th': ('TH', 'th', 'th_TH', 'th', 'th-TH'),
    'ja': ('JA', 'ja', 'ja_JP', 'ja', 'ja-JP'),
    'ko': ('KO', 'ko', 'ko_KR', 'ko', 'ko-KR'),
    'zh': ('中文', 'zh-CN', 'zh_CN', 'zh', 'zh-CN'),
    'zh-tw': ('繁體', 'zh-TW', 'zh_TW', 'zh-TW', 'zh-TW'),
}
NAMES = {'en': 'English', 'es': 'Español', 'pt': 'Português', 'fr': 'Français', 'de': 'Deutsch', 'it': 'Italiano',
         'nl': 'Nederlands', 'pl': 'Polski', 'tr': 'Türkçe', 'ru': 'Русский', 'uk': 'Українська', 'ar': 'العربية',
         'hi': 'हिन्दी', 'id': 'Indonesia', 'vi': 'Tiếng Việt', 'th': 'ไทย', 'ja': '日本語', 'ko': '한국어',
         'zh': '简体中文', 'zh-tw': '繁體中文'}


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def unq(v):
    return v[1:-1] if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'`' else v


def units(page):
    """Every spot where Spanish differs from English: list of dicts {tok, kind, en, es, attr|n, mech}."""
    a, b = TOK.findall(read(page)), TOK.findall(read('es/' + page))
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        ys = b[j1:j2] if i2 - i1 == j2 - j1 else [None] * (i2 - i1)
        for i, x, y in zip(range(i1, i2), a[i1:i2], ys):
            if x.startswith('<style') or x.startswith('<!--'):
                continue
            if x.startswith('<script'):
                sx, sy = STR.findall(x), (STR.findall(y) if y else [])
                for n, s in enumerate(sx):
                    t = sy[n] if len(sx) == len(sy) else None
                    if t != s:
                        out.append({'tok': i, 'kind': 'js', 'n': n, 'en': s, 'es': t})
            elif x.startswith('<'):
                ax = {m[0]: m[2] for m in ATTR.findall(x)}
                ay = {m[0]: m[2] for m in ATTR.findall(y)} if y else {}
                for k, v in ax.items():
                    if ay.get(k) != v:
                        out.append({'tok': i, 'kind': 'attr', 'attr': k, 'en': v, 'es': ay.get(k)})
            elif x.strip():
                out.append({'tok': i, 'kind': 'text', 'en': x, 'es': y})
    for u in out:
        u['mech'] = u['es'] is not None and (swap(u['en'], 'es') == u['es'] or swap(u['en'], 'es', True) == u['es'])
        u['key'] = unq(u['en']).strip() if u['kind'] != 'text' else u['en'].strip()
    return out


def swap(s, lang, loose=False):
    """Point an English value at `lang`: site paths gain /<lang>/, language codes change."""
    o = re.sub(r'(^|["\'(])/(?!/|' + lang + r'/)(?=[a-z#?]|["\']|$)', lambda m: m.group(1) + '/' + lang + '/', s)
    o = re.sub(r'https://greencube\.app/(?!' + lang + r'/)', HOST + '/' + lang + '/', o)
    o = re.sub(r'https://greencube\.app(?=["\']|$)', HOST + '/' + lang + '/', o)
    o = o.replace('/' + lang + '//', '/' + lang + '/')
    if loose:
        o = re.sub(r'(["\'])en\1', r'\1' + lang + r'\1', o)
        o = re.sub(r'\ben[-_]US\b', LANGS[lang][2], o)
    return o


def dictionary(lang):
    """i18n/_common.json (links and codes every language keeps) + i18n/<lang>.json (the words)."""
    d = {}
    for name in ('_common', lang):
        p = os.path.join(ROOT, 'i18n', name + '.json')
        if os.path.exists(p):
            d.update(json.load(open(p, encoding='utf-8')))
    return d


def cmd_todo(lang, pages):
    d, todo = dictionary(lang), {}
    for page in pages:
        for u in units(page):
            if not u['mech'] and u['key'] not in d and u['key'] not in todo:
                es = u['es']
                todo[u['key']] = (unq(es).strip() if es and u['kind'] != 'text' else (es or '').strip())
    json.dump(todo, open(os.path.join(ROOT, 'i18n', f'todo-{lang}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{lang}: {len(todo)} strings to translate, {sum(len(k) for k in todo)} characters')


def put_attr(tok, name, value):
    value = value.replace('"', '&quot;')
    return re.sub(r'(\s' + re.escape(name) + r'\s*=\s*)("[^"]*"|\'[^\']*\')', lambda m: m.group(1) + '"' + value + '"', tok, count=1)


def put_js(tok, n, orig, value, raw=False):
    if not raw:
        q = orig[0]
        # Convert literal \uXXXX escapes from dictionaries into real Unicode chars
        # so arrows like \u2192 are never double-escaped into \\u2192 in built HTML.
        value = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), value)
        value = q + value.replace('\\', '\\\\').replace(q, '\\' + q) + q
    for k, m in enumerate(STR.finditer(tok)):
        if k == n:
            return tok[:m.start()] + value + tok[m.end():]
    return tok


def cmd_build(lang, pages):
    d = dictionary(lang)
    for page in pages:
        toks = TOK.findall(read(page))
        missing = []
        # within a token, apply from the last string to the first so earlier positions stay valid
        for u in sorted(units(page), key=lambda u: (u['tok'], -u.get('n', 0))):
            i = u['tok']
            if u['mech']:
                new = swap(u['en'], lang) if swap(u['en'], 'es') == u['es'] else swap(u['en'], lang, True)
                if u['kind'] == 'text':
                    toks[i] = new
                elif u['kind'] == 'attr':
                    toks[i] = put_attr(toks[i], u['attr'], unq(new))
                else:
                    toks[i] = put_js(toks[i], u['n'], u['en'], new, raw=True)
                continue
            if u['key'] not in d:
                missing.append(u['key'])
                continue
            new = d[u['key']]
            if u['kind'] == 'text':
                lead, trail = re.match(r'\s*', u['en']).group(), re.search(r'\s*$', u['en']).group()
                toks[i] = lead + new + trail
            elif u['kind'] == 'attr':
                toks[i] = put_attr(toks[i], u['attr'], new)
            else:
                toks[i] = put_js(toks[i], u['n'], u['en'], new)
        out = ''.join(toks)
        label, htmllang, oglocale, stripe, intl = LANGS[lang]
        out = re.sub(r'<html lang="[^"]*"', f'<html lang="{htmllang}"', out, count=1)
        out = re.sub(r'(og:locale" content=")[^"]*"', r'\g<1>' + oglocale + '"', out)
        out = re.sub(r'"inLanguage":\s*"[^"]*"', f'"inLanguage": "{htmllang}"', out)
        # pages not translated yet into this language: link to the English one instead of a 404
        def local(m):
            slug = m.group(2)
            ok = os.path.exists(os.path.join(ROOT, lang, (slug or 'index') + '.html')) or (slug + '.html') in pages
            return m.group(0) if ok or not slug else m.group(1) + '/' + slug + m.group(3)
        out = re.sub(r'(href="|"url": "|' + re.escape(HOST) + r')/' + lang + r'/([a-z-]*)(["#?])', local, out)
        dest = os.path.join(ROOT, lang, page)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8', newline='\n').write(out)
        print(f'{lang}/{page}: {len(missing)} missing' + (f': {missing[:6]}' if missing else ''))


def built(lang, page):
    return os.path.exists(os.path.join(ROOT, page if lang == 'en' else f'{lang}/{page}'))


def url(lang, page):
    slug = '' if page == 'index.html' else page[:-5]
    return HOST + ('/' if lang == 'en' else f'/{lang}/') + slug


def path(lang, page):
    slug = '' if page == 'index.html' else page[:-5]
    return ('/' if lang == 'en' else f'/{lang}/') + slug


SWITCH_CSS = """<style id="lang-pick-css">
    .lang-pick { position: relative; }
    .lang-pick > summary { list-style: none; cursor: pointer; }
    .lang-pick > summary::-webkit-details-marker { display: none; }
    .lang-pick .lang-list { position: absolute; right: 0; top: calc(100% + 8px); z-index: 60; display: grid;
      grid-template-columns: repeat(2, minmax(110px, 1fr)); gap: 2px; padding: 8px; border-radius: 14px;
      background: var(--paper, #F5F1E8); border: 1px solid var(--line, rgba(0,0,0,.12)); box-shadow: 0 12px 32px rgba(0,0,0,.12); }
    .lang-pick .lang-list a { padding: 7px 10px; border-radius: 9px; font-size: 13.5px; color: var(--ink, #222); text-decoration: none; white-space: nowrap; }
    .lang-pick .lang-list a:hover, .lang-pick .lang-list a[aria-current="true"] { background: rgba(0,0,0,.06); }
    footer .f-lang { flex-wrap: wrap; }
  </style>"""


def cmd_switcher():
    """Header menu, footer list and hreflang links on every main page in every language (English and Spanish too)."""
    pages = [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, '*.html'))]
    for page in pages:
        langs = [l for l in LANGS if built(l, page)]
        if len(langs) < 2:
            continue
        for lang in langs:
            f = os.path.join(ROOT, page if lang == 'en' else f'{lang}/{page}')
            s = open(f, encoding='utf-8').read()
            alts = ''.join(f'  <link rel="alternate" hreflang="{LANGS[l][1]}" href="{url(l, page)}" />\n' for l in langs)
            alts += f'  <link rel="alternate" hreflang="x-default" href="{url("en", page)}" />\n'
            s = re.sub(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]*" href="[^"]*"\s*/?>\n)+', alts, s, count=1)
            items = ''.join(f'<a href="{path(l, page)}" hreflang="{l}" lang="{LANGS[l][1]}"'
                            + (' aria-current="true"' if l == lang else '') + f'>{NAMES[l]}</a>' for l in langs)
            head = (f'<details class="lang-pick"><summary class="lang" aria-label="Language">{LANGS[lang][0]}</summary>'
                    f'<div class="lang-list">{items}</div></details>')
            s = re.sub(r'<details class="lang-pick">.*?</details>|<a href="[^"]*" class="lang" hreflang="[^"]*">[^<]*</a>',
                       lambda m: head, s, count=1, flags=re.S)
            foot = ''.join(f'<a href="{path(l, page)}" hreflang="{l}"' + (' aria-current="true"' if l == lang else '')
                           + f'>{LANGS[l][0]}</a>' for l in langs)
            s = re.sub(r'(<div class="f-lang">).*?(</div>)', lambda m: m.group(1) + foot + m.group(2), s, count=1, flags=re.S)
            if 'id="lang-pick-css"' not in s:
                s = s.replace('</head>', SWITCH_CSS + '\n</head>', 1)
            open(f, 'w', encoding='utf-8', newline='\n').write(s)
        print(page, ' '.join(langs))


def cmd_redirects():
    """Browsers set to a language we have go to that language's page, like the Spanish rules (first visit only)."""
    v = json.load(open(os.path.join(ROOT, 'vercel.json'), encoding='utf-8'))
    ours = tuple(f'/{l}/' for l in LANGS if l not in ('en', 'es'))
    keep = [r for r in v['redirects'] if not (r.get('destination', '').startswith(ours)
            and any(h.get('key') == 'accept-language' for h in r.get('has', [])))]
    es_rules = [r for r in keep if any(h.get('key') == 'accept-language' for h in r.get('has', []))]
    at = keep.index(es_rules[-1]) + 1 if es_rules else len(keep)
    missing = es_rules[0]['missing'] if es_rules else []
    new = []
    for lang in LANGS:
        if lang in ('en', 'es'):
            continue
        pages = [p[:-5] for p in map(os.path.basename, glob.glob(os.path.join(ROOT, lang, '*.html'))) if p != 'index.html']
        if not os.path.exists(os.path.join(ROOT, lang, 'index.html')):
            continue
        # the browser's first language decides; Chinese splits by script/region
        value = {'zh': r'zh(-(CN|cn|SG|sg|Hans[^;,]*))?([;,].*)?',
                 'zh-tw': r'zh-(TW|tw|HK|hk|MO|mo|Hant[^;,]*)([;,].*)?'}.get(lang, lang + r'(-[A-Za-z]+)?([;,].*)?')
        has = [{'type': 'header', 'key': 'accept-language', 'value': value}]
        new.append({'source': '/', 'has': has, 'missing': missing, 'destination': f'/{lang}/', 'permanent': False})
        if pages:
            new.append({'source': '/:page(' + '|'.join(sorted(pages)) + ')', 'has': has, 'missing': missing,
                        'destination': f'/{lang}/:page', 'permanent': False})
    v['redirects'] = keep[:at] + new + keep[at:]
    open(os.path.join(ROOT, 'vercel.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(v, ensure_ascii=False, indent=2) + '\n')
    print(len(new), 'language redirects')


HOME = os.path.join(ROOT, 'i18n', 'home')   # en.txt: number|English; <lang>.txt: the same numbers in that language
COMMA = ('es', 'pt', 'fr', 'de', 'it', 'nl', 'pl', 'tr', 'ru', 'uk', 'id', 'vi')   # 1,2 instead of 1.2
PRICE = {'nl': '€ 19,99', 'pt': '€19,99', 'id': '€19,99', 'ar': '19.99 €'}
STOP = {'ja': '。', 'zh': '。', 'zh-tw': '。', 'hi': '।', 'th': ''}
# what stays as it is in every language: names, languages, what a terminal prints
SAME = {'GreenCube', 'Claude Code', 'Codex', 'Crush', 'Goose', 'Qwen Code', 'Kilo Code', 'Local AI Index', 'English', 'Español', 'Português', 'Français', 'Deutsch', 'Italiano', 'Nederlands', 'Polski',
        'Türkçe', 'Indonesia', 'Tiếng Việt', 'Ollama', 'LM Studio', 'Gemma 4 E4B', 'Gemma 4 12B', 'Gemma 4 26B', 'Qwen3.5 4B', 'llama.cpp', 'Cube 2B',
        '&uarr;', '&rarr;', '&times;', 'Terminal', 'my-shop', 'C:\\code\\my-shop&gt;', 'opencode', 'OpenCode', 'Cube 4B &middot; GreenCube',
        'Read  invoice.js', 'Edit  invoice.js', '-   for (let i = 1; i &lt; items.length; i++)', '+   for (let i = 0; i &lt; items.length; i++)',
        'Run   node --test', 'pass 2', 'fail 0', '8 GB', '16 GB', 'Sprout', 'support@greencube.app', 'GitHub', 'Blog', '© 2026 GreenCube. Edunexis SL. Made in Spain.',
        'Claude Code', 'Codex', 'OpenCode', 'Pi', 'Goose', 'Crush', 'Qwen Code', 'Kilo Code'}
CHART = ('faster', 'slower', 'same', 'lead', 'tie', 'setup', 'write', 'code', 'doc')   # numbers 300-308
CHECK = {320: 'seen', 321: 'kicker', 322: 'h', 323: 'pcNone', 324: 'ram', 325: 'guessRam', 326: 'faster', 327: 'same', 328: 'slower', 329: 'none',
         330: 'live', 331: 'again', 332: 'demo', 333: 'ours', 334: 'oursLap', 335: 'pub', 338: 'est', 340: 'index'}   # the words of pc-report.js


def home_words(lang):
    rows = (l.rstrip('\n').split('|', 1) for l in open(os.path.join(HOME, lang + '.txt'), encoding='utf-8') if '|' in l)
    return {int(n): t for n, t in rows}


def cmd_home(langs):
    import pages as P
    source, en = read('index.html'), home_words('en')
    fit = json.load(open(os.path.join(HOME, 'fit.json'), encoding='utf-8'))
    for lang in langs or [l for l in LANGS if l != 'en']:
        w, d = home_words(lang), dictionary(lang)
        page, said, whole = P.sentences(source, lang)
        plain = {P.plain(k): P.plain(v) for k, v in whole.items()}
        price = PRICE.get(lang, '19,99 €' if lang in COMMA else '€19.99')
        by_text = {en[n]: t for n, t in w.items() if n in en}
        # the app window shows the demo's own words, so nothing changes when the demo starts
        demo = json.load(open(os.path.join(ROOT, 'demo', 'i18n', lang + '.json'), encoding='utf-8'))
        ui = demo['ui']
        by_text.update({'+ New chat': ui['new_chat'], 'Search chats': ui['search'], 'Artifacts': ui['artifacts'], 'Recents': ui['recents'],
                        'Settings': ui['settings'], 'Good evening.': ui['greet'][3] + ('' if lang == 'th' else '.'), 'What do you want to make?': ui['hello_sub'],
                        'Quiz': ui['chips']['quiz'], 'Flashcards': ui['chips']['cards'], 'Message GreenCube&hellip;': ui['placeholder'],
                        'On your computer &middot; Cube 2B': ui['foot'], 'Causes of World War I': demo['jobs']['slides']['recent'], 'Style': ui['style'],
                        'Save as PowerPoint': ui['save'], en[62]: ui['label'], 'Send': ui['send'], 'Answer': ui['fc_answer']})
        by_text.update(zip((en[n] for n in range(44, 48)), ui['recent_seed']))
        words = lambda k: whole.get(k) or by_text.get(k) or d.get(k)
        buy = words('Buy now')
        chart = {k: w[300 + i] for i, k in enumerate(CHART)}
        by_text.update({en[84]: chart['faster'].replace('{a}', 'Ollama'), en[85]: chart['write'].replace('{m}', 'Gemma 4 E4B'),
                        en[88]: chart['setup'].replace('{m}', 'Gemma 4 E4B'), en[231]: w[231].replace('{p}', price),
                        en[206]: buy + {'ja': '、', 'zh': '，', 'zh-tw': '，', 'ar': '، '}.get(lang, ', ') + price,
                        'GreenCube: Run AI models on your PC': w[265], en[237]: w[75] + ('' if lang in ('ja', 'zh', 'zh-tw') and w[75][-1] > '\x7f' and w[76][0] > '\x7f' else ' ') + w[76]})
        by_text[en[231].replace('{p}', '&euro;19.99')] = by_text[en[231]]
        missing = []

        def tr(text):
            k = text.strip()
            if k in said:
                return text
            if k in ('€19.99', '&euro;19.99'):
                return text.replace(k, price)
            if not re.search(r'[A-Za-z]', re.sub(r'&\w+;', '', k)):
                k2 = re.sub(r'(\d)\.(\d)', r'\1,\2', k) if lang in COMMA else k
                return text.replace(k, STOP.get(lang, '.') if k == '.' else k2)
            new = LANGS[lang][0] if k == 'EN' else words(k)
            if new is None:
                if k not in SAME and k not in P.SAME and k not in NAMES.values():
                    missing.append(k)
                return text
            return text.replace(k, new)

        def link(m):
            path_ = m.group(2)
            if lang == 'es' and path_ in ES_LINKS:
                return m.group(1) + ES_LINKS[path_] + '"'
            slug, hash_ = re.match(r'/([a-z-]*)(#.*)?$', path_).groups() if re.match(r'/([a-z-]*)(#.*)?$', path_) else (None, None)
            if slug is None or (slug and not os.path.exists(os.path.join(ROOT, lang, slug + '.html'))):
                translated = path_.replace('/blog/', f'/blog/{lang}/')
                known = path_.startswith('https://blog.greencube.app/blog/') and os.path.exists(os.path.join(ROOT, 'blog', lang, path_.split('/blog/')[1] + '.html'))
                return m.group(1) + (translated if known else path_) + '"'
            return m.group(1) + f'/{lang}/{slug}{hash_ or ""}' + '"'

        toks, out, lang_link = TOK.findall(page), [], False
        for t in toks:
            if t.startswith(('<!--', '<style')):
                pass
            elif t.startswith('<script'):
                if 'application/ld+json' in t:
                    t = t.replace(json.dumps(en[263], ensure_ascii=False), json.dumps(w[263], ensure_ascii=False))
                    for n in range(400, 408):
                        t = t.replace(json.dumps(en[n], ensure_ascii=False), json.dumps(w[n], ensure_ascii=False))
                    for k_, v_ in plain.items():
                        t = t.replace(json.dumps(k_, ensure_ascii=False), json.dumps(v_, ensure_ascii=False))
                    t = re.sub(r'"inLanguage":\s*"[^"]*"', f'"inLanguage": "{LANGS[lang][1]}"', t)
                    if '"WebSite"' in t:
                        t = t.replace('"url": "https://greencube.app/"', f'"url": "{url(lang, "index.html")}"')
                elif 'const SAY = {' in t:
                    say = dict(chart, dot=',' if lang in COMMA else '.', stop={'ja': '。', 'zh': '。', 'zh-tw': '。', 'hi': '। ', 'th': ' '}.get(lang, '. '))
                    t = re.sub(r'const SAY = \{.*?\};', lambda m: 'const SAY = ' + json.dumps(say, ensure_ascii=False) + ';', t, count=1, flags=re.S)
                elif 'src="/pc-report.js' in t:
                    if lang != 'es':   # Spanish and English live in pc-report.js itself
                        check = {k: w[n] for n, k in CHECK.items()}
                        check.update(nofit='', nofitRam='', unknown='', buy=words('Download GreenCube'), buyUrl=f'/{lang}/download', restart=words('Start again'))
                        t = '<script>window.PCW = ' + json.dumps(check, ensure_ascii=False).replace('</', '<\\/') + ';</script>\n' + t
                else:
                    t = re.sub(r"'Address copied'", lambda m: json.dumps(words('Address copied'), ensure_ascii=False), t)
            elif t.startswith('<'):
                if t.startswith('<a ') and 'hreflang=' not in t:
                    t = re.sub(r'(href=")([^"]*)"', link, t)
                for a in ('content', 'aria-label', 'placeholder', 'alt', 'title', 'data-copied'):
                    m = re.search(r'\s' + a + r'="([^"]*)"', t)
                    if m and re.search(r'[A-Za-z]{3}', m.group(1)) and not (a == 'content' and not re.search(r'(name|property)="(og:|twitter:)?(title|description|image:alt)"', t)):
                        t = put_attr(t, a, tr(m.group(1)))
            elif t.strip():
                t = tr(t)
            out.append(t)
        s = ''.join(out)
        s = re.sub(r'<html lang="[^"]*"', f'<html lang="{LANGS[lang][1]}"' + (' dir="rtl"' if lang == 'ar' else ''), s, count=1)
        s = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + url(lang, 'index.html'), s)
        s = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + url(lang, 'index.html'), s)
        # long words: how much smaller the first screen's one-line titles have to be (measured in a browser, home/fit.json)
        css = ':root { ' + ' '.join(f'--fit-{k}: {v};' for k, v in fit.get(lang, {}).items()) + ' }'
        if lang == 'ar':   # the PC drawing runs left to right, its title does not; 1.2x never turns round
            css += ' .hm-why { direction: rtl; text-align: left; } [data-vs] [data-k] b { direction: ltr; unicode-bidi: isolate; } .cmp-x { direction: ltr; justify-content: flex-end; text-align: right; }'
        s = s.replace('</head>', f'<style id="lang-fit">{css}</style>\n</head>', 1)
        open(os.path.join(ROOT, lang, 'index.html'), 'w', encoding='utf-8', newline='\n').write(s)
        print(lang, 'ok' if not missing else f'{len(missing)} still in English: {sorted(set(missing))}')


ES_LINKS = {'https://legal.greencube.app/privacy': 'https://legal.greencube.app/es/privacy', 'https://legal.greencube.app/terms': 'https://legal.greencube.app/es/terms',
            'https://blog.greencube.app/blog': 'https://blog.greencube.app/blog/es',
            'https://blog.greencube.app/blog/private-ai-assistant': 'https://blog.greencube.app/blog/es/ia-privada',
            'https://blog.greencube.app/blog/best-ai-for-students': 'https://blog.greencube.app/blog/es/mejor-ia-para-estudiantes'}


PICK = "const L = (document.documentElement.lang || 'en').toLowerCase(); const S = TT[L] || TT[L.slice(0, 2)] || TT.en;"


def table(part):
    data = json.load(open(os.path.join(ROOT, 'i18n', 'scripts.json'), encoding='utf-8'))
    key = lambda l: LANGS[l][1].lower() if l in LANGS else l   # tables are keyed by <html lang>, lower case
    return json.dumps({key(l): v[part] for l, v in data.items() if part in v}, ensure_ascii=False, separators=(',', ':'))


def between(s, begin, end, body):
    """Replace the generated block between two marker lines (kept), indenting `body` like the begin marker."""
    i, j = s.index(begin), s.index(end)
    ind = s[s.rindex('\n', 0, i) + 1:i]
    return s[:i + len(begin)] + '\n' + ''.join(ind + l + '\n' for l in body.split('\n')) + ind + s[j:]


def cmd_scripts():
    """Words inside the shared scripts come from i18n/scripts.json, one entry per language."""
    B, E = '// i18n:begin (generated: python i18n/i18n.py scripts, words in i18n/scripts.json)', '// i18n:end'
    quiz = ('const TT = ' + table('quiz') + ';\n' + PICK + '\n'
            "const f = (t, o) => t.replace(/\\{(\\w+)\\}/g, (_, k) => o[k]);\n"
            'const T = { about: (v) => f(S.about, { v }), builtIn: S.builtIn, miss: S.miss, noIdea: S.noIdea,\n'
            '  guessedRam: S.guessedRam, ram: (n) => f(S.ram, { n }),\n'
            '  withMem: (card, extra, mem) => f(S.withMem, { card, extra, mem }), sized: (v) => f(S.sized, { v }),\n'
            '  none: (mem) => f(S.none, { mem }), guessed: (mem) => f(S.guessed, { mem }),\n'
            '  builtInSpec: (mem) => f(S.builtInSpec, { mem }), mac: S.mac, feels: S.feels };')
    jobs = {'tier-quiz.js': quiz, 'send-to-pc.js': 'const TT = ' + table('stp') + ';\n' + PICK + '\nconst T = S;'}
    for f, body in jobs.items():
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8', newline='\n').write(between(s, B, E, body))
    print('scripts:', ', '.join(jobs))


def cmd_sitemap():
    """List every translated main page in sitemap.xml (English and Spanish entries are kept as they are)."""
    import datetime
    p = os.path.join(ROOT, 'sitemap.xml')
    s = open(p, encoding='utf-8').read()
    ours = '|'.join(l for l in LANGS if l not in ('en', 'es'))
    s = re.sub(r'  <url><loc>' + re.escape(HOST) + r'/(?:' + ours + r')/[^<]*</loc>.*?</url>\n', '', s)
    today = datetime.date.today().isoformat()
    rows = ''
    for lang in LANGS:
        if lang in ('en', 'es'):
            continue
        for f in sorted(glob.glob(os.path.join(ROOT, lang, '*.html')), key=lambda f: f.endswith('index.html') is False):
            page = os.path.basename(f)
            rows += (f'  <url><loc>{url(lang, page)}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq>'
                     f'<priority>{"1.0" if page == "index.html" else "0.8"}</priority></url>\n')
    s = s.replace('</urlset>', rows + '</urlset>')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print(rows.count('<url>'), 'translated pages in sitemap.xml')


if __name__ == '__main__':
    c, args = sys.argv[1], sys.argv[2:]
    if c == 'sitemap':
        cmd_sitemap()
    elif c == 'scripts':
        cmd_scripts()
    elif c == 'home':
        cmd_home(args)
    if c == 'todo':
        cmd_todo(args[0], args[1:])
    elif c == 'build':
        cmd_build(args[0], args[1:])
    elif c == 'switcher':
        cmd_switcher()
    elif c == 'redirects':
        cmd_redirects()
