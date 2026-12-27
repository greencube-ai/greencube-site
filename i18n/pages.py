"""Every main page in every language, straight from the finished English page (no Spanish page in between).

  python i18n/pages.py todo  [lang]          -> i18n/todo.json: every text that has no translation in that language yet
  python i18n/pages.py build [lang ...]      -> <lang>/<page>.html for the pages below (the homepage: i18n.py home)

A text is a whole sentence with its inline tags as <1>..</1>, so a translation can move them where its grammar needs them.
Words: i18n/pages/<lang>.txt (number|text, the numbers of en.txt), then the older i18n/<lang>.json.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n as I

PAGES = ['download', 'mission', 'your-data', 'connections', 'what-you-get', 'ai-environmental-impact', 'how-much-water-does-ai-use']
INLINE = {'em', 'b', 'strong', 'i', 'br', 'mark', 'small', 'a', 'span', 'code', 'q', 'sup', 'wbr'}
VOID = {'br', 'wbr'}
ATTRS = ('content', 'aria-label', 'placeholder', 'alt', 'title', 'data-ok', 'data-bad', 'data-fail', 'data-copied',
         'data-on', 'data-off', 'data-year', 'data-b', 'data-u1', 'data-u2', 'data-l')   # texts a script puts on the page later
META = re.compile(r'(name|property)="(og:|twitter:)?(title|description|image:alt)"')
SAME = I.SAME | {'GreenCube', 'Windows', 'Linux', 'Mac', 'Gmail', 'iCloud', 'Yahoo', 'WhatsApp', 'Spotify', 'Google', 'Pi', 'you@email.com',
                 'greencube.app/download', '© 2026 GreenCube. Edunexis SL.', 'EDUNEXIS, S.L.', 'ChatGPT', 'greencube', 'http://127.0.0.1:8484/v1', 'Hector Gras',
                 'Soft Linen', 'Sage Green', 'Graphite', 'Jasmine', 'Wisteria Blue', 'Tangerine Dream', 'F5F1E8', '8EA674', '333333', 'FAE289', '8EABE1', 'FA9F75',
                 'C:\\&gt; you are infinite <1></1>'}


def name(t):
    m = re.match(r'</?([a-zA-Z0-9]+)', t)
    return m.group(1).lower() if m else ''


def letters(s):
    return re.search(r'[A-Za-z]{2}', re.sub(r'<[^>]*>|&\w+;', '', s))


def runs(toks):
    """(start, end) of every piece of text between two block tags, without the tags that only wrap all of it."""
    found, st, quiet = [], None, 0
    for k, t in enumerate(toks + ['<end>']):
        tag = t.startswith('<')
        if tag and name(t) == 'svg':
            quiet += -1 if t.startswith('</') else 1
        stop = tag and (t.startswith(('<!--', '<script', '<style')) or name(t) not in INLINE)
        # links side by side in a menu or a footer are separate texts
        if stop or quiet:
            if st is not None:
                found.append((st, k))
            st = None
        elif st is None:
            st = k
    out = []
    for a, b in found:
        out += split(toks, a, b)
    return out


def trim(toks, a, b):
    while a < b and not toks[a].strip():
        a += 1
    while a < b and not toks[b - 1].strip():
        b -= 1
    return a, b


def pieces(toks, a, b):
    """Top level of a run: [(start, end, is_element)]."""
    out, d, st = [], 0, a
    for k in range(a, b):
        t = toks[k]
        if t.startswith('</'):
            d -= 1
            if d == 0:
                out.append((st, k + 1, True))
            if d < 0:
                return None
        elif t.startswith('<') and name(t) not in VOID:
            if d == 0:
                st = k
            d += 1
        elif d == 0:
            out.append((k, k + 1, False))
    return out if d == 0 else None


def split(toks, a, b):
    a, b = trim(toks, a, b)
    if a >= b or not letters(''.join(toks[a:b])):
        return []
    p = pieces(toks, a, b)
    if p is None:   # the run began inside a link (after its icon): its closing tag ends one text and what follows is another
        d = 0
        for k in range(a, b):
            d += -1 if toks[k].startswith('</') else toks[k].startswith('<') and name(toks[k]) not in VOID
            if d < 0 and any(letters(t) for t in toks[k + 1:b]):
                return split(toks, a, k) + split(toks, k + 1, b)
        # half a wrapper: take the stray tag off
        return split(toks, a + 1, b) if toks[a].startswith('<') else split(toks, a, b - 1)
    if not any(not e and toks[x].strip() and not toks[x].startswith('<') for x, y, e in p) and not any(toks[x].startswith('<br') for x, y, e in p):
        # only elements: each one is its own text
        return [r for x, y, e in p if e for r in split(toks, x + 1, y - 1)]
    return [(a, b)]


def key(toks, a, b):
    o, n, stack = '', 0, []
    for t in toks[a:b]:
        if not t.startswith('<'):
            o += re.sub(r'\s+', ' ', t)
        elif name(t) in VOID:
            o += '<br>'
        elif t.startswith('</'):
            o += f'</{stack.pop()}>'
        else:
            n += 1
            stack.append(n)
            o += f'<{n}>'
    return o.strip()


def rows(lang):
    f = os.path.join(I.ROOT, 'i18n', 'pages', lang + '.txt')
    if not os.path.exists(f):
        return {}
    fix = (lambda x: re.sub(r'(\d)\.(\d)(&times;)', r'\1,\2\3', x)) if lang in I.COMMA else (lambda x: x)
    return {int(n): fix(x) for n, x in (l.rstrip('\n').split('|', 1) for l in open(f, encoding='utf-8') if '|' in l)}


def sentences(page, lang):
    """For the homepage: whole sentences from pages/<lang>.txt go in first. Returns (page, their words, {English: translation})."""
    en, tr, toks = rows('en'), rows(lang), I.TOK.findall(page)
    d, said = {en[n]: x for n, x in tr.items() if n in en}, set()
    for a, b in reversed(runs(toks)):
        v = d.get(key(toks, a, b))
        if v is not None:
            lead, tail = re.match(r'\s*', toks[a]).group(0), re.search(r'\s*$', toks[b - 1]).group(0)
            new = put(toks, a, b, v)
            said |= {x.strip() for x in I.TOK.findall(new) if not x.startswith('<')}
            toks[a:b] = [lead + new + tail]
    return ''.join(toks), said, d


BRANDS = {'Google', 'WhatsApp', 'Spotify'}   # labels in the connections drawing that are names


def words(lang):
    """The older dictionary, with i18n/pages/<lang>.txt on top (same numbers as en.txt)."""
    d, en, tr = dict(I.dictionary(lang)), rows('en'), rows(lang)
    d.update({en[n]: x for n, x in tr.items() if n in en})
    return d


def put(toks, a, b, new):
    """The translation with the English tags back in their places."""
    tags = [t for t in toks[a:b] if t.startswith('<') and not t.startswith('</') and name(t) not in VOID]
    used = sorted(int(x) for x in re.findall(r'<(\d+)>', new))
    assert used == list(range(1, len(tags) + 1)), (key(toks, a, b), new)
    brs = [t for t in toks[a:b] if name(t) in VOID]
    new = re.sub(r'<(\d+)>', lambda m: '\0' + m.group(1) + '\0', new)
    new = re.sub(r'</(\d+)>', lambda m: f'</{name(tags[int(m.group(1)) - 1])}>', new)
    new = new.replace('<br>', brs[0] if brs else '<br/>')
    return re.sub('\0(\\d+)\0', lambda m: tags[int(m.group(1)) - 1], new)


def plain(s):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<br>', ' ', re.sub(r'</?\d+>', '', s)))).strip()


def fill(page, lang, missing):
    """English page text -> (page with every known text translated, plain English -> plain translation)."""
    d, toks = words(lang), I.TOK.findall(page)
    said = {plain(k): plain(v) for k, v in d.items() if isinstance(v, str)}

    def look(k):
        if k in d:
            return d[k]
        if k in SAME or k in I.NAMES.values() or not letters(k):
            return k
        m = re.fullmatch(r'(.*?)(\s*(?:<\d+>)?&[lr]arr;(?:</\d+>)?|\s*(?:<\d+>)?&darr;(?:</\d+>)?)', k)
        if m and (m.group(1) in d or m.group(1) in SAME):   # "Download →"
            return d.get(m.group(1), m.group(1)) + m.group(2)
        missing.append(k)
        return None

    for a, b in reversed(runs(toks)):
        k = key(toks, a, b)
        v = look(k)
        if v is not None and v != k:
            lead, tail = re.match(r'\s*', toks[a]).group(0), re.search(r'\s*$', toks[b - 1]).group(0)
            toks[a:b] = [lead + put(toks, a, b, v) + tail]
        elif re.search(r'\d\.\d', k) and lang in I.COMMA and v == k and k not in SAME:
            toks[a:b] = [re.sub(r'(\d)\.(\d)', r'\1,\2', ''.join(toks[a:b]))]
    s = ''.join(toks)

    def attrs(m):
        t = m.group(0)
        for a in ATTRS:
            x = re.search(r'\s' + a + r'="([^"]*)"', t)
            if not x or not letters(x.group(1)) or (a == 'content' and not META.search(t)):
                continue
            v = look(x.group(1))
            if v is None and x.group(1).replace('&#39;', "'") in said:
                v = said[x.group(1).replace('&#39;', "'")]
            if v and v != x.group(1):
                t = I.put_attr(t, a, v)
            elif v is None and x.group(1) not in SAME and x.group(1) not in I.SAME and x.group(1) not in BRANDS:
                missing.append(x.group(1))
        return t
    s = re.sub(r'<(?!script|style|!--)[a-z][^>]*>', attrs, s)

    def ld(m):
        def walk(v, k=''):
            if isinstance(v, dict):
                return {a: walk(b, a) for a, b in v.items()}
            if isinstance(v, list):
                return [walk(b, k) for b in v]
            if k == 'inLanguage':
                return I.LANGS[lang][1]
            if k in ('name', 'headline', 'description', 'text') and isinstance(v, str) and letters(v):
                p = plain(v)
                if p in said:
                    return said[p]
                if v not in SAME and p not in SAME:
                    missing.append('LD ' + v)
            return v
        return m.group(1) + json.dumps(walk(json.loads(m.group(2))), ensure_ascii=False, indent=2) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
    return s


DECIMAL = {**dict.fromkeys(('es', 'fr', 'de'), r'<b>\1,\2&nbsp;%</b>'), 'tr': r'<b>%\1,\2</b>',
           **dict.fromkeys(('pt', 'it', 'nl', 'pl', 'ru', 'uk', 'id', 'vi'), r'<b>\1,\2%</b>')}


def build(lang, page):
    s, missing = I.read(page + '.html'), []
    s = fill(s, lang, missing)
    w = words(lang)

    def label(m):   # the words inside a drawing
        k = m.group(2).strip()
        if k in w or k in I.SAME or k in BRANDS or not letters(k):
            return m.group(1) + w.get(k, k) + m.group(3)
        missing.append(k)
        return m.group(0)
    s = re.sub(r'(<text\b[^>]*>)([^<]+)(</text>)', label, s)
    # a big number on its own is written the way the language writes it: 1.5% -> 1,5 %
    if lang in DECIMAL:
        s = re.sub(r'<b>(\d+)\.(\d+)%</b>', DECIMAL[lang], s)

    def link(m):
        path = m.group(2)
        if lang == 'es' and path in I.ES_LINKS:
            return m.group(1) + I.ES_LINKS[path] + '"'
        x = re.match(r'/([a-z-]*)(#.*)?$', path)
        if x and (not x.group(1) or x.group(1) in PAGES):
            return f'{m.group(1)}/{lang}/{x.group(1)}{x.group(2) or ""}"'
        if path.startswith('https://blog.greencube.app/blog/') and os.path.exists(os.path.join(I.ROOT, 'blog', lang, path.split('/blog/')[1] + '.html')):
            return m.group(1) + path.replace('/blog/', f'/blog/{lang}/') + '"'
        return m.group(0)
    s = re.sub(r'<a (?![^>]*hreflang=)[^>]*>', lambda m: re.sub(r'(href=")([^"]*)"', link, m.group(0)), s)
    s = re.sub(r'<html lang="[^"]*"', f'<html lang="{I.LANGS[lang][1]}"' + (' dir="rtl"' if lang == 'ar' else ''), s, count=1)
    here = I.url(lang, page + '.html')
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', r'\g<1>' + here, s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', r'\g<1>' + here, s)
    s = re.sub(r'(<meta property="og:locale" content=")[^"]*', r'\g<1>' + I.LANGS[lang][2], s)
    return s, missing


if __name__ == '__main__':
    cmd, langs = sys.argv[1], sys.argv[2:]
    if cmd == 'todo':
        seen = {}
        for p in PAGES + ['index']:
            miss = []
            if p == 'index':
                fill(I.read('index.html'), langs[0] if langs else 'de', miss)
            else:
                miss = build(langs[0] if langs else 'de', p)[1]
            seen[p] = [k for k in dict.fromkeys(miss) if k not in sum(seen.values(), [])]
        json.dump(seen, open(os.path.join(I.ROOT, 'i18n', 'todo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print({p: len(v) for p, v in seen.items()})
    else:
        for lang in langs or [l for l in I.LANGS if l != 'en']:
            left = 0
            for p in PAGES:
                s, miss = build(lang, p)
                left += len(miss)
                open(os.path.join(I.ROOT, lang, p + '.html'), 'w', encoding='utf-8', newline='\n').write(s)
            print(lang, 'ok' if not left else f'{left} still in English')
