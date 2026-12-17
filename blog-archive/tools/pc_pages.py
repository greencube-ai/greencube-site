"""One page per measured PC, and the speed table in the "Can my PC run AI?" test, written from blog-archive/data/pcs.json.

build_blog.py calls pages() and table(). Every sentence that holds a number is written here from the data, so a
corrected number changes everywhere at once. A PC with no measured speed gets no page. The words for each language
live in words/<lang>.json (the same keys in every language); this file only decides which sentence fits and fills in
the numbers.
"""
import json, os, html, re

SRC = os.path.join(os.path.dirname(__file__), '..')
DATA = json.load(open(f'{SRC}/data/pcs.json', encoding='utf-8'))
ENG = DATA['engines']
PCS = DATA['pcs']
WORDS_DIR = os.path.join(os.path.dirname(__file__), 'words')
WD = {f[:-5]: json.load(open(os.path.join(WORDS_DIR, f), encoding='utf-8')) for f in sorted(os.listdir(WORDS_DIR)) if f.endswith('.json')}
HUB = {'en': 'can-my-pc-run-ai', 'es': 'ia-en-mi-pc'}  # other languages use the English slug
BIG = '12b'
BIG_FLOOR = 10      # GB of VRAM GreenCube asks for before it suggests the 12B
SLOW = 20           # tokens a second: below this, a card that holds the whole AI is "slow at AI"
ANSWER, DOC = 400, 5000  # tokens in a normal answer, and in a long document (about 7 pages)
READ_URL = 'https://doi.org/10.1016/j.jml.2019.104047'

def esc(s): return html.escape(s, quote=True)
# Plural rules for languages whose words change with the number ("1 токен, 2 токена, 5 токенов").
# A template picks a form with {x|one|few|many|other}: the word only, chosen from the number in {x}.
# Arabic has five: {x|one|two|few|many|other} (1, 2, 3–10, 11–99, 100+ and fractions).
PLURAL = {'ru': 'east-slavic', 'uk': 'east-slavic', 'ar': 'arabic'}

def plural(lang, v):
    """Which form a number takes, as an index into the forms. Uses the last number in v ('5–7', 'около 20')."""
    th, dec = WD[lang]['num_sep']
    arabic = PLURAL[lang] == 'arabic'
    nums = re.findall(r'\d+(?:' + re.escape(dec) + r'\d+)?', str(v).replace(th, ''))
    if not nums or dec in nums[-1]: return 4 if arabic else 3
    n = int(nums[-1])
    if arabic:
        return 0 if n == 1 else 1 if n == 2 else 2 if 3 <= n % 100 <= 10 else 3 if 11 <= n % 100 <= 99 else 4
    if n % 10 == 1 and n % 100 != 11: return 0
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14: return 1
    return 2

def fmt(lang, s, **f):
    """str.format, plus the {x|one|few|many|other} plural forms for languages in PLURAL."""
    if lang in PLURAL:
        s = re.sub(r'\{(\w+)\|([^{}]*)\}', lambda m: m[2].split('|')[plural(lang, f[m[1]])], s)
    out = s.format(**f)
    if s.startswith('{') and s.rstrip()[-1:] in '.?!':  # a sentence that opens with a name ('ноутбук с …') starts with a capital
        out = re.sub(r'^((?:<[^>]*>)*)([^\W\d_])', lambda m: m[1] + m[2].upper(), out, count=1)
    return out

def after(lang, n, s):
    """A word that follows a number ('tokens a second'), with {_|one|few|many|other} picked from that number."""
    return re.sub(r'\{_\|([^{}]*)\}', lambda m: m[1].split('|')[plural(lang, n)], s) if lang in PLURAL else s

def tx(lang, key, **f):
    s = WD[lang][key]
    return fmt(lang, s, **f) if f else s
def mid(r): return (r[0] + r[1]) / 2
def gb(lang): return WD[lang]['gb']  # 'GB', 'Go', 'ГБ'

def blog_path(lang, slug): return f'/blog/{slug}' if lang == 'en' else f'/blog/{lang}/{slug}'
def hub_path(lang): return blog_path(lang, HUB.get(lang, HUB['en']))

def num(x, lang):
    s = f'{int(x):,}' if x == int(x) else f'{x:,.1f}'
    th, dec = WD[lang]['num_sep']
    return ''.join({',': th, '.': dec}.get(c, c) for c in s)

def rng(r, lang, approx=False):
    s = num(r[0], lang) if r[0] == r[1] else f'{num(r[0], lang)}–{num(r[1], lang)}'
    return tx(lang, 'about', x=s) if approx else s

def rw(r, lang, approx=False):
    """The same range in whole numbers, for titles and sentences."""
    return rng([round(r[0]), round(r[1])], lang, approx)

def hl(pc, lang):
    """A PC's headline speed in whole numbers."""
    h = headline(pc)
    return rw(h['writes'], lang, h.get('approx'))

def secs(r, lang):
    """8–9 s, 28 s, 2:02–2:38 min"""
    r = [round(r[0]), round(r[1])]
    s, m = WD[lang].get('units', ['s', 'min'])
    if r[1] < 90:
        return f'{r[0]} {s}' if r[0] == r[1] else f'{r[0]}–{r[1]} {s}'
    mm = lambda t: f'{t // 60}:{t % 60:02d}'
    return f'{mm(r[0])} {m}' if r[0] == r[1] else f'{mm(r[0])}–{mm(r[1])} {m}'

def times(tokens, speeds, lang):
    """How long `tokens` take at a measured speed range: the slow end of the speed gives the long time."""
    return secs([tokens / speeds[1], tokens / speeds[0]], lang)

def date(d, lang):
    """'2026-10-21' -> '21 October 2026'; '2026-10' -> 'October 2026', in the language's own order."""
    L, m = WD[lang], int(d[5:7])
    if len(d) > 7:
        return L['date_day'].format(d=int(d[8:10]), month=L['months'][m - 1], m=m, y=d[:4])
    return L['date_month'].format(month=L['months'][m - 1], m=m, y=d[:4])

def words_for(pc, lang): return WD[lang]['pcs'].get(pc['id'], {})

def name(pc, lang, art=False):
    n = words_for(pc, lang).get('name', pc['gpu'])
    if not art: return n
    a = words_for(pc, lang).get('art', WD[lang]['art'][pc['kind']])
    return f'{a} {n}' if a else n

def label(pc, lang):
    return words_for(pc, lang).get('label') or f'{pc["vendor"]} {pc["gpu"]}, {pc["vram"]} {gb(lang)}'

def an(n): return 'an' if str(n).startswith(('8', '11', '18')) else 'a'
def text_runs(pc): return [r for r in pc['runs'] if 'engine' in r]
def pictures(pc): return [r for r in pc['runs'] if 'picture' in r]
RANK = {'app': 2, 'bench': 2, 'app-test': 1}

def headline(pc):
    """The speed a person gets: real chats or the full benchmark before the short startup test; never the 12B or a second tester."""
    runs = [r for r in text_runs(pc) if r['engine'] != BIG and not r.get('second')]
    return max(runs, key=lambda r: (RANK[r['method']], r['writes'][0])) if runs else None

def card_vs_cpu(pc):
    """(card run, processor run) measured the same way on the same engine, or None."""
    for c in text_runs(pc):
        for p in text_runs(pc):
            if c['on'] == 'card' and p['on'] == 'cpu' and c['engine'] == p['engine'] and c['method'] == p['method']:
                return c, p
    return None

def times_x(cv, lang):
    x = mid(cv[0]['writes']) / mid(cv[1]['writes'])
    return num(round(x) if x >= 10 else round(x, 1), lang)

def method(r, lang): return WD[lang]['methods'][r['method']].replace(' {v}', f' {r["v"]}' if r.get('v') else '')

def where_phrase(pc, lang):
    """'a desktop with an NVIDIA RTX 5060 (8 GB) and 32 GB of RAM'"""
    if pc['kind'] == 'laptop':
        return tx(lang, 'where_laptop', chip=words_for(pc, lang).get('chip', pc['chip']), ram=pc['ram'])
    return tx(lang, 'where_desktop', vendor=pc['vendor'], gpu=pc['gpu'], vram=pc['vram'], ram=pc['ram'])

def answer(pc, lang):
    h = headline(pc)
    tail = tx(lang, 'answer_fast' if h['writes'][0] > WD[lang]['read_fast_above'] else 'answer_ok')
    return tx(lang, 'answer', where=where_phrase(pc, lang), eng=ENG[h['engine']]['name'], sp=hl(pc, lang), tail=tail)

def picture_sentence(pc, lang):
    pics = pictures(pc)
    if pics:
        parts = []
        for r in pics:
            first = f' ({WD[lang]["pc"]["first"].format(f=r["first"])})' if r.get('first') else ''
            parts.append(tx(lang, 'pic_part', t=secs(r['picture'], lang), where=WD[lang]['pic_where'][r['on']], first=first))
        return tx(lang, 'pic_yes', parts=WD[lang]['pic_join'].join(parts))
    if pc['kind'] == 'laptop' and pc['ram'] <= 8:
        return tx(lang, 'pic_no_laptop', an=an(pc['ram']), ram=pc['ram'])
    return tx(lang, 'pic_unknown')

def big_sentence(pc, lang):
    """What we know about the 12B on this PC, or None for laptops."""
    if pc['kind'] != 'desktop': return None
    b = ENG[BIG]
    big = [r for r in text_runs(pc) if r['engine'] == BIG]
    if big and big[0].get('crash'):
        r = big[0]
        return tx(lang, 'big_crash', name=b['name'], gb=num(b['gb'], lang), writes=rng(r['writes'], lang), crash=num(r['crash'], lang), floor=BIG_FLOOR)
    if pc['vram'] >= BIG_FLOOR:
        pub = next((v for m, v in public_models(pc) if m['id'] == INDEX_ID.get(BIG)), None)
        if pub and 'big_fits_pub' in WD[lang]:  # we haven't run it on this card, but other people have
            return tx(lang, 'big_fits_pub', name=b['name'], gb=num(b['gb'], lang), vram=pc['vram'], t=num(round(pub['t']), lang), tests=n_tests(pub['n'], lang))
        return tx(lang, 'big_fits', name=b['name'], gb=num(b['gb'], lang), vram=pc['vram'])
    ref = next((p for p in PCS if any(r['engine'] == BIG and r.get('crash') for r in text_runs(p))), None)
    tail = tx(lang, 'big_ref', ref=f'{ref["vendor"]} {ref["gpu"]}') if ref else ''
    return tx(lang, 'big_no', name=b['name'], floor=BIG_FLOOR, vram=pc['vram'], tail=tail)

def pc_slug(pc, lang): return pc['slug'].get(lang, pc['slug']['en'])
def page_path(pc, lang): return blog_path(lang, pc_slug(pc, lang))
def link(pc, lang): return f'<a href="{page_path(pc, lang)}">{esc(name(pc, lang))}</a>'
def with_page(): return [p for p in PCS if p.get('slug') and headline(p)]
def ranked(): return sorted(with_page(), key=lambda p: -mid(headline(p)['writes']))
def the(pc, lang):
    """'la RX 6600' / 'el portátil con…' / 'the RX 6600'"""
    return WD[lang]['the'][pc['kind']]

def insights(pc, lang):
    """(tint, heading, html) cards, each built from a rule and the numbers."""
    out = []
    h = headline(pc)
    e = ENG[h['engine']]
    hs = hl(pc, lang)
    cv = card_vs_cpu(pc)
    if cv:
        c, p = cv
        out.append(('g', tx(lang, 'ins_card_h'), tx(lang, 'ins_card', eng=ENG[c['engine']]['name'], cpu=rng(p['writes'], lang),
                                                       card=rng(c['writes'], lang), x=times_x(cv, lang))))
    if h['on'] == 'card' and h['writes'][0] >= SLOW:
        out.append(('b', tx(lang, 'ins_fits_h'), tx(lang, 'ins_fits', name=e['name'], gb=num(e['gb'], lang), vram=pc['vram'])))
    elif h['on'] == 'card':
        peers = [p for p in ranked() if p is not pc and p['vram'] == pc['vram'] and p['kind'] == 'desktop']
        cmp = tx(lang, 'ins_slow_cmp', v=pc['vram'], l=WD[lang]['list_sep'].join(f'{hl(p, lang)} ({link(p, lang)})' for p in peers[:3])) if peers else ''
        out.append(('b', tx(lang, 'ins_slow_h'), tx(lang, 'ins_slow', name=e['name'], gb=num(e['gb'], lang), vram=pc['vram'], hs=hs, cmp=cmp)))
    elif h['on'] == 'split':
        rd = h.get('reads')
        swing = tx(lang, 'ins_split_swing', lo=num(rd[0], lang), hi=num(rd[1], lang)) if rd and rd[0] != rd[1] else ''
        out.append(('b', tx(lang, 'ins_split_h'), tx(lang, 'ins_split', name=e['name'], gb=num(e['gb'], lang), vram=pc['vram'], hs=hs, swing=swing)))
    else:
        other = [r for r in text_runs(pc) if r['engine'] != h['engine'] and r['on'] == h['on'] and r['method'] == h['method']]
        cmp = tx(lang, 'ins_cpu_cmp', name=ENG[other[0]['engine']]['name'], writes=rng(other[0]['writes'], lang)) if other else ''
        chip = [r for r in text_runs(pc) if r['on'] == 'chip' and r['engine'] == h['engine']]
        cpu_t = [r for r in text_runs(pc) if r['on'] == 'cpu' and r['engine'] == h['engine'] and chip and r['method'] == chip[0]['method']]
        chip_s = tx(lang, 'ins_cpu_chip', chip=rng(chip[0]['writes'], lang), cpu=rng(cpu_t[0]['writes'], lang)) if chip and cpu_t else ''
        out.append(('b', tx(lang, 'ins_cpu_h'), tx(lang, 'ins_cpu', name=e['name'], hs=hs, cmp=cmp, chip=chip_s)))
    for r in text_runs(pc):
        if r.get('second'):
            short = tx(lang, 'ins_second_short') if r.get('short') else ''
            reads = tx(lang, 'ins_second_reads', reads=rng(r['reads'], lang)) if r.get('reads') else ''
            out.append(('g', tx(lang, 'ins_second_h'), tx(lang, 'ins_second', gpu=pc['gpu'], eng=ENG[r['engine']]['name'], v=r.get('v', ''),
                                                             writes=rng(r['writes'], lang), reads=reads, short=short)))
    bs = big_sentence(pc, lang)
    if bs:
        out.append(('y', tx(lang, 'ins_big_h', name=ENG[BIG]['name']), esc(bs)))
    why = tx(lang, 'ins_pic_why')
    out.append(('p', tx(lang, 'ins_pic_h'), esc(picture_sentence(pc, lang)) + (why if pictures(pc) or pc['kind'] == 'desktop' else '')))
    return out

def feel(pc, lang):
    """Task -> time on this PC, worked out from the measured speeds."""
    h = headline(pc)
    rows = [(tx(lang, 'feel_answer', n=ANSWER), times(ANSWER, h['writes'], lang))]
    if h.get('reads'):
        rows.append((tx(lang, 'feel_doc', n=num(DOC, lang)), times(DOC, h['reads'], lang)))
    for r in pictures(pc):
        rows.append((tx(lang, 'feel_pic', on=WD[lang]['feel_on'][r['on']]),
                     secs(r['picture'], lang) + (tx(lang, 'feel_first', f=r['first']) if r.get('first') else '')))
    L = WD[lang]['pc']
    t = ('<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{x}</th>' for x in L['th_feel']) + '</tr></thead>\n<tbody>\n'
         + '\n'.join(f'<tr><td>{esc(a)}</td><td><b>{esc(b)}</b></td></tr>' for a, b in rows) + '\n</tbody>\n</table></div>\n')
    return t + tx(lang, 'feel_note', url=READ_URL, n=ANSWER)

def measured_table(pc, lang):
    L = WD[lang]['pc']
    methods = []
    for r in pc['runs']:
        if r['method'] not in methods: methods.append(r['method'])
    rows = []
    for r in pc['runs']:
        if 'engine' in r:
            sp = rng(r["writes"], lang, r.get("approx"))
            res = f'<b>{sp}</b> {after(lang, sp, L["tps"])} {L["writes"]}'
            if r.get('reads'):
                res += f' &middot; {rng(r["reads"], lang)} {L["reads"]}'
            what = ENG[r['engine']]['name'] + (tx(lang, 'second_pc') if r.get('second') else '') + ('*' if r.get('short') else '')
        else:
            res = f'<b>{secs(r["picture"], lang)}</b>' + (f' ({L["first"].format(f=r["first"])})' if r.get('first') else '')
            what = L['pic']
        sup = f' <sup>{methods.index(r["method"]) + 1}</sup>' if len(methods) > 1 else ''
        rows.append(f'<tr><td>{what}</td><td>{L["on"][r["on"]]}</td><td>{res}</td><td>{date(r["date"], lang)}{sup}</td></tr>')
    def versions(m):  # every GreenCube version behind one method on this page
        vs = list(dict.fromkeys(r['v'] for r in pc['runs'] if r['method'] == m and r.get('v')))
        return {'method': m, 'v': WD[lang]['and'].join(vs)} if vs else {'method': m}
    how = ''.join(f'<li>{esc(method(versions(m), lang))}</li>' for m in methods)
    return (tx(lang, 'rw_intro') + '<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in L['th']) + '</tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody>\n</table></div>\n'
            f'<p>{L["how"]} <a href="{method_path(lang)}">{tx(lang, "more_how")}</a></p><ol class="src">{how}</ol>\n<p>{L["ranges"]}'
            + (tx(lang, 'short_note') if any(r.get('short') for r in pc['runs']) else '')
            + '</p>\n')

def compare(pc, lang):
    eng = headline(pc)['engine']
    order = [p for p in ranked() if headline(p)['engine'] == eng]
    k = order.index(pc)
    m = mid(headline(pc)['writes'])
    def faster(a, b):
        """'about 45% faster' / 'about 2.5 times as fast' / None when within 5%."""
        x = a / b
        if x >= 2: return tx(lang, 'times_as_fast', x=num(round(x, 1), lang))
        p = round((x - 1) * 20) * 5  # to the nearest 5%
        return tx(lang, 'pct_faster', p=p) if p >= 5 else None
    def tag(p):  # a speed from the short startup test is marked, since it is not the same test as real chats
        return tx(lang, 'startup_tag') if headline(p)['method'] == 'app-test' else ''
    parts = [tx(lang, 'cmp_rank', n=len(order), e=ENG[eng]['name'], k=k + 1)]
    if k > 0:
        up = order[k - 1]; f = faster(mid(headline(up)['writes']), m)
        parts.append(tx(lang, 'cmp_up' if f else 'cmp_up_same', The=the(up, lang).capitalize(), link=link(up, lang), hl=hl(up, lang), tag=tag(up), f=f))
    if k + 1 < len(order):
        dn = order[k + 1]; f = faster(m, mid(headline(dn)['writes']))
        parts.append(tx(lang, 'cmp_dn' if f else 'cmp_dn_same', The=the(dn, lang).capitalize(), link=link(dn, lang), hl=hl(dn, lang), tag=tag(dn), f=f))
    out = '<p>' + ' '.join(parts) + '</p>\n'
    peers = [p for p in order if p['vram'] == pc['vram'] and p['kind'] == 'desktop']
    if pc['kind'] == 'desktop' and len(peers) >= 3:
        items = ''.join(f'<li>{link(p, lang) if p is not pc else "<strong>" + esc(name(p, lang)) + "</strong>"}: {hl(p, lang)} {after(lang, hl(p, lang), WD[lang]["pc"]["tps"])}{tag(p)}</li>\n' for p in peers)
        out += tx(lang, 'cmp_peers', n=len(peers), v=pc['vram'], items=items)
    return out

# ---------- what other tests say about this card: the Local AI Index's outside numbers, for this card only ----------
# Every page gets the numbers only its own card has (its place on llama.cpp's shared board, the cards just above and
# below it, its Steam share, owners' posts), so no two PC pages are the same page with a different name. A language
# shows this section once its words/<lang>.json has the "out" group.
OUTSIDE = json.load(open(f'{SRC}/data/index_outside.json', encoding='utf-8'))
REPORTS = json.load(open(f'{SRC}/data/index_reports.json', encoding='utf-8'))['rows']
INDEX_HW = 'https://greencube.app/local-ai-index/hardware'
OUT_NAMES = {  # where a PC's name on the board or in Steam's list is not its gpu field
    'intel-core-ultra-5-laptop': {'board': 'Intel Core Ultra 100 Series', 'family': True, 'steam': None, 'index': 'Intel Core Ultra laptop'},
    'intel-iris-xe-laptop': {'board': None, 'steam': 'Intel Iris Xe Graphics', 'index': 'Intel laptop, Iris Xe'},
}

def _best():
    b = {}
    for g in OUTSIDE['gpus']:
        if g['name'] not in b or g['tg'] > b[g['name']]['tg']: b[g['name']] = g
    return sorted(b.values(), key=lambda g: -g['tg'])
BEST = _best()

def board_name(pc): return OUT_NAMES.get(pc['id'], {}).get('board', pc['gpu'])

def steam_row(pc):
    want = OUT_NAMES.get(pc['id'], {}).get('steam', pc['gpu'])
    if not want: return None
    norm = lambda s: re.sub(r'^(nvidia geforce|amd radeon|intel)\s+', '', s.lower())
    rows = OUTSIDE['steam_cards']['rows']
    order = sorted(rows, key=lambda r: -r['shares'][-1])
    for k, r in enumerate(order):
        if r['name'] == want or norm(r['name']) == want.lower():
            return r, k + 1, len(order)
    return None

def owner_posts(pc):
    pat = re.compile(r'\b' + re.escape(pc['gpu']) + r'\b(?! Ti| Super| SUPER| XT)')
    return [r for r in REPORTS if r['kind'] == 'owner' and pat.search(r['hw'])]

def outside(pc, lang):
    """The section's HTML, or '' when the language has no words for it yet or nothing outside is known."""
    O = WD[lang].get('out')
    if not O: return ''
    the_name = f'{the(pc, lang)} {name(pc, lang)}'.strip()
    parts = []
    bn = board_name(pc)
    rows = sorted([g for g in OUTSIDE['gpus'] if g['name'] == bn], key=lambda g: -g['tg']) if bn else []
    if rows:
        best = rows[0]
        rank = next(k for k, g in enumerate(BEST) if g['name'] == bn) + 1
        backs = WD[lang]['list_sep'].join(f'{g["backend"]} {num(round(g["tg"]), lang)}' for g in rows)
        key = 'board_family' if OUT_NAMES.get(pc['id'], {}).get('family') else 'board'
        parts.append(fmt(lang, O[key], name=the_name, fam=bn, tg=num(round(best['tg']), lang), backs=backs, rank=rank, n=len(BEST), url=INDEX_HW))
        same = [g for g in BEST if g['kind'] == best['kind']]
        i = next(k for k, g in enumerate(same) if g['name'] == bn)
        up, dn = (same[i - 1] if i > 0 else None), (same[i + 1] if i + 1 < len(same) else None)
        nb = []
        if up: nb.append(fmt(lang, O['nb_up'], card=up['name'], tg=num(round(up['tg']), lang)))
        if dn: nb.append(fmt(lang, O['nb_dn'], card=dn['name'], tg=num(round(dn['tg']), lang)))
        if nb: parts.append(' '.join(nb))
    elif bn:
        parts.append(fmt(lang, O['board_none'], name=the_name))
    st = steam_row(pc)
    if st:
        r, k, n = st
        months = OUTSIDE['steam_cards']['months']
        mi = lambda m: ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'].index(m)
        y = OUTSIDE['fetched'][:4]
        m1 = WD[lang]['months'][mi(months[-1])]; m0 = WD[lang]['months'][mi(months[0])]
        sname = the_name if pc['kind'] == 'desktop' else r['name']  # a laptop's graphics chip by its own name in Steam's list
        parts.append(fmt(lang, O['steam'], name=sname, month=m1, y=y, share=num(r['shares'][-1], lang), k=k, n=n,
                         m0=m0, share0=num(r['shares'][0], lang)))
    posts = owner_posts(pc)
    lst = ''
    if posts:
        lst = (f'<p>{O["posts_lead"]}</p>\n<ul>\n' + ''.join(
            f'<li>{fmt(lang, O["post"], hw=esc(r["hw"]), model=esc(r["model"]), how=esc(", ".join(x for x in (r.get("quant"), r.get("engine")) if x)), tg=esc(r["tg"]), url=r["url"], d=date(r["date"], lang))}</li>\n'
            for r in posts) + '</ul>\n')
    if not parts and not lst: return ''
    return (f'<h2>{O["h"]}</h2>\n<p>{fmt(lang, O["lead"], url="https://greencube.app/local-ai-index")}</p>\n'
            + ''.join(f'<p>{x}</p>\n' for x in parts) + lst)

# ---------- Everything public about the card in one place (Hector, 16 Dec 2026) ----------
# Other people's speeds come from the Local AI Index's own published data, so this page and the Index never disagree
# and every filter the Index applies holds here too. Cards get these sections one at a time, each checked with Hector.
INDEX = json.load(open(f'{SRC}/index-home/page.json', encoding='utf-8'))
POWER = json.load(open(f'{SRC}/data/power.json', encoding='utf-8'))
PUBLIC_CARDS = {
    'rtx-3060', 'rtx-2080-ti', 'rx-5700-xt', 'rx-580', 'gtx-1660-super',
    'rtx-5060', 'rx-6600', 'gtx-1650', 'intel-core-ultra-5-laptop', 'intel-iris-xe-laptop',
}  # Hector 17 Dec: all 10 hardware pages enabled (shows public table whenever Index has >=2 public models)
INDEX_HOME = 'https://greencube.app/local-ai-index'
INDEX_MODELS = 'https://greencube.app/local-ai-index/models'
COMFY = 30  # tokens a second: far faster than anyone reads; the "smart and fast" pick must write at least this
INDEX_ID = {'e2b': 'google/gemma-4-E2B-it', 'e4b': 'google/gemma-4-E4B-it', '12b': 'google/gemma-4-12B-it'}  # our engines' models in the Index

def index_name(pc): return OUT_NAMES.get(pc['id'], {}).get('index', pc['gpu'])
BLIND = {r[0]: r for r in INDEX['blind']}  # our own blind test, as the Index shows it: [model, English /30, Spanish /18, Catalan /12]
BLIND_TIE = 9  # out of 60: a smaller gap in that test is a tie

def suggested(pc): return BIG if pc['vram'] >= BIG_FLOOR else headline(pc)['engine']

def blind_line(pc, lang, rows):
    """When public tests rank a model that fits fully on this card above the one GreenCube suggests, but our own blind
    test clearly says the opposite, say both. Otherwise nothing: the table already shows the public scores."""
    P = WD[lang]['pub']
    mod = {m['id']: m for m in INDEX['mod']}
    ours = mod.get(INDEX_ID.get(suggested(pc)))
    if not ours or ours['n'] not in BLIND or score(ours) is None: return ''
    rivals = [m for m, v in rows if m is not ours and m['n'] in BLIND and score(m) is not None
              and score(m) > score(ours) and (m.get('g') or 99) <= pc['vram']]
    if not rivals: return ''
    r = max(rivals, key=score)
    bo, br = BLIND[ours['n']], BLIND[r['n']]
    if sum(bo[1:4]) - sum(br[1:4]) < BLIND_TIE: return ''
    return fmt(lang, P['blind'], cube=esc(ENG[suggested(pc)]['name']), rival=esc(r['n']), ours=esc(ours['n']), rs=score(r), os=score(ours),
               rb=sum(br[1:4]), ob=sum(bo[1:4]), res=br[2], oes=bo[2], url=INDEX_HOME)

def public_models(pc):
    """[(model, speeds)] the Index has for this card, smartest first; [] until the card is rolled out."""
    if pc['id'] not in PUBLIC_CARDS: return []
    dev = index_name(pc)
    rows = [(m, m['v'][dev]) for m in INDEX['mod'] if dev in (m.get('v') or {})
            and any(r[0] != 'GreenCube' for r in m['v'][dev]['r'])]  # other people's tests only: ours are in "What we measured"
    return sorted(rows, key=lambda r: -(score(r[0]) if score(r[0]) is not None else -1))

def score(m):
    s = (m.get('s') or {}).get('all')
    return None if s is None else round(s)

def n_tests(n, lang):
    one, many = WD[lang]['pub']['test']
    return f'{num(n, lang)} {one if n == 1 else many}'

def dec(x, lang, d=2):
    th, dc = WD[lang]['num_sep']
    return ''.join({',': th, '.': dc}.get(c, c) for c in f'{x:,.{d}f}')

def money(x, cur, lang, d=2): return WD[lang]['money'][cur].format(x=dec(x, lang, d))
def cap(s): return s[:1].upper() + s[1:]

def public_section(pc, lang):
    """Every model other people ran on this card, with three findings worked out from the numbers; '' if none."""
    P = WD[lang].get('pub')
    rows = public_models(pc)
    if not P or len(rows) < 2: return ''  # one model is not a picture of the card
    the_name = f'{the(pc, lang)} {name(pc, lang)}'.strip()
    tps = lambda v: num(int(v['t'] + 0.5), lang)  # 22.5 -> 23, as people round
    facts = []
    scored = [r for r in rows if score(r[0]) is not None]
    if scored:
        top, tv = scored[0]
        facts.append(fmt(lang, P['smart'], model=esc(top['n']), sc=score(top), t=tps(tv)))
        mix = next(((m, v) for m, v in scored if v['t'] >= COMFY), None)
        if mix and mix[0] is not top:
            m, v = mix
            line = fmt(lang, P['mix'], model=esc(m['n']), sc=score(m), t=tps(v))
            if pc['vram'] > 0 and m.get('moe') and (m.get('g') or 0) > pc['vram']:
                line += fmt(lang, P['mix_moe'], mem=num(round(m['g']), lang), vram=pc['vram'])
            facts.append(line)
        fm, fv = max(scored, key=lambda r: r[1]['t'])
        if fm is not top and (not mix or fm is not mix[0]) and score(fm) <= score(top) - 20:
            facts.append(fmt(lang, P['fast'], model=esc(fm['n']), sc=score(fm), t=tps(fv)))

    def mem(m):
        if not m.get('g'): return '&ndash;'
        s = f'{num(round(m["g"], 1), lang)} {gb(lang)}'
        return s + (f' <small>({P["ram"]})</small>' if pc['vram'] > 0 and m['g'] > pc['vram'] else '')

    def speed(v):
        s = f'<b>{tps(v)}</b>'
        lo, hi = round(v['lo']), round(v['hi'])
        return s + (f' <small>({rng([lo, hi], lang)})</small>' if lo != hi else '')

    def who(v):
        srcs = {}
        for r in v['r']: srcs.setdefault(r[0], r[7] if len(r) > 7 else '')
        out = [P['ours'] if s == 'GreenCube' else f'<a href="{esc(u)}" rel="nofollow">{esc(s)}</a>' if u else esc(s)
               for s, u in list(srcs.items())[:2]]
        return WD[lang]['list_sep'].join(out) + (f' +{len(srcs) - 2}' if len(srcs) > 2 else '')

    body = ''.join(f'<tr><td>{esc(m["n"])}</td><td>{score(m) if score(m) is not None else "&ndash;"}</td><td>{mem(m)}</td>'
                   f'<td>{speed(v)}</td><td>{num(v["n"], lang)}</td><td>{who(v)}</td></tr>\n' for m, v in rows)
    return (f'<h2>{fmt(lang, P["h"], name=the_name)}</h2>\n'
            f'<p>{fmt(lang, P["lead"], n=len(rows), name=the_name, tests=n_tests(sum(v["n"] for _, v in rows), lang), url=INDEX_HOME)}</p>\n'
            + (f'<ul>\n' + ''.join(f'<li>{x}</li>\n' for x in facts) + '</ul>\n' if facts else '')
            + '<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in P['th']) + '</tr></thead>\n<tbody>\n'
            + body + '</tbody>\n</table></div>\n'
            f'<p>{fmt(lang, P["score_note"], url=INDEX_MODELS)}</p>\n'
            f'<p>{(blind_line(pc, lang, rows) + " ").lstrip()}{P["byo"]}</p>\n')

def power_numbers(pc):
    """(watts, seconds per answer, kWh per hour, kWh per answer, {place: (price, currency)}) or None.
    Only measured power: the whole PC at the wall, or (scope 'card') the card's own sensor, shown as the minimum.
    We never guess what the rest of a PC draws."""
    C, h = POWER['cards'].get(pc['id']), headline(pc)
    if pc['id'] not in PUBLIC_CARDS or not C or not C.get('measured') or not h: return None
    w = C['measured']['hi']                      # the highest peak measured: an upper limit
    sec = ANSWER / mid(h['writes'])              # a normal answer at the speed we measured on this card
    prices = {k: (v, p['cur']) for p in POWER['prices'].values() for k, v in p['per_kwh'].items()}
    return w, sec, w / 1000, w * sec / 3.6e6, prices

def power_section(pc, lang):
    P, x = WD[lang].get('power'), power_numbers(pc)
    if not P or not x: return ''
    w, sec, kwh_h, kwh_a, prices = x
    C = POWER['cards'][pc['id']]; M = C['measured']; card = M.get('scope') == 'card'
    the_name = f'{the(pc, lang)} {name(pc, lang)}'.strip()
    rows = ''.join(f'<tr><td>{esc(cap(POWER["places"][k][lang]))}</td><td>{money(prices[k][0], prices[k][1], lang)}</td>'
                   f'<td><b>{money(prices[k][0] * kwh_h, prices[k][1], lang)}</b></td><td>{money(prices[k][0] * kwh_a * 1000, prices[k][1], lang)}</td></tr>\n'
                   for k in POWER['order'][lang])
    f0 = POWER['focus'][lang][0]; v0, cur0 = prices[f0]; plus = POWER['plus'][cur0]
    n = plus / (v0 * kwh_a); n = round(n, -4) if n >= 100000 else round(n, -3)
    return (f'<h2>{fmt(lang, P["h"], name=the_name)}</h2>\n'
            + (f'<p>{fmt(lang, P["lead_card"], w=w, m_url=M["url"], m_who=esc(M["who"]), m_lo=M["lo"], m_hi=M["hi"], m_when=date(M["date"], lang), sec=num(round(sec, 1), lang), tokens=num(ANSWER, lang))}</p>\n' if card else
               f'<p>{fmt(lang, P["lead"], name=the_name, w=w, m_url=M["url"], m_who=esc(M["who"]), m_lo=M["lo"], m_hi=M["hi"], m_when=date(M["date"], lang), s_url=C["spec_url"], s_w=C["spec_w"], sec=num(round(sec, 1), lang), tokens=num(ANSWER, lang))}</p>\n')
            + '<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in P['th']) + '</tr></thead>\n<tbody>\n'
            + rows + '</tbody>\n</table></div>\n'
            + ('' if card else f'<p><strong>{fmt(lang, P["fun"], place=POWER["places"][f0][lang], price=money(plus, cur0, lang, 0), n=num(n, lang), plus_url=POWER["plus"]["url"])}</strong></p>\n')
            + f'<p>{fmt(lang, P["note_card" if card else "note"], eu_url=POWER["prices"]["eu"]["url"], us_url=POWER["prices"]["us"]["url"])}</p>\n')

def power_faq(pc, lang):
    P, x = WD[lang].get('power'), power_numbers(pc)
    if not P or not x: return None
    w, sec, kwh_h, kwh_a, prices = x
    (k1, k2) = POWER['focus'][lang][:2]
    f = {}
    for i, k in ((1, k1), (2, k2)):
        v, cur = prices[k]
        f.update({f'h{i}': money(v * kwh_h, cur, lang), f'k{i}': money(v * kwh_a * 1000, cur, lang), f'place{i}': POWER['places'][k][lang]})
    card = POWER['cards'][pc['id']]['measured'].get('scope') == 'card'
    return {'q': fmt(lang, P['q'], a=name(pc, lang, art=True)), 'a': fmt(lang, P['a_card' if card else 'a'], w=w, **f)}

def pages(lang):
    """[(slug, meta, body)] for every measured PC in this language."""
    L = WD[lang]['pc']
    out = []
    hub = hub_path(lang)
    for pc in with_page():
        h = headline(pc)
        sp = hl(pc, lang)
        a = name(pc, lang, art=True)
        eng = ENG[h['engine']]['name']
        title = words_for(pc, lang).get('title', '').format(a=a, sp=sp) or tx(lang, 'pc_title', a=a, sp=sp)  # a card's own title when its searches ask something else ("has the rx 5700 xt an ai chip")
        ans = answer(pc, lang)
        pic = picture_sentence(pc, lang)
        desc = tx(lang, 'pc_desc', eng=eng, sp=sp, where=where_phrase(pc, lang))
        faq = [{'q': L['q_run'].format(a=a), 'a': ans}, {'q': L['q_pic'].format(a=a), 'a': pic}]
        cv = card_vs_cpu(pc)
        if cv:
            faq.append({'q': L['q_cpu'].format(n=name(pc, lang)),
                        'a': tx(lang, 'faq_cpu', card=rng(cv[0]['writes'], lang), cpu=rng(cv[1]['writes'], lang), x=times_x(cv, lang))})
        faq += words_for(pc, lang).get('faq', [])  # a card's own questions, from its real searches
        if big_sentence(pc, lang):
            faq.append({'q': L['q_big'].format(a=a), 'a': big_sentence(pc, lang)})
        if power_faq(pc, lang): faq.append(power_faq(pc, lang))
        latest = max(r['date'] for r in pc['runs'])
        latest = latest if len(latest) > 7 else latest + '-01'
        meta = {'title': title[0].upper() + title[1:], 'description': desc, 'date': latest, 'lang': lang, 'kind': 'pc',
                'alt': pc['slug']['en'], 'faq': faq}
        first, rest = ans.split(' ', 1) if ' ' in ans else (ans, '')
        # Key points first (Hector 7 Dec, every post): the answer, pictures, the 12B, then how GreenCube ties in.
        kp = [f'<strong>{esc(first)}</strong> {esc(rest)}', esc(L['q_pic'].format(a=a) + ' ' + pic)]
        if big_sentence(pc, lang): kp.append(esc(L['q_big'].format(a=a) + ' ' + big_sentence(pc, lang)))
        kp.append(esc(tx(lang, 'kp_bridge')))
        body = '<div class="answer"><ul>\n' + ''.join(f'<li>{x}</li>\n' for x in kp) + '</ul></div>\n'
        st = [('g', sp, tx(lang, 'stat_tps', eng=eng))]
        if cv: st.append(('b', times_x(cv, lang) + '×', tx(lang, 'stat_x')))
        if pictures(pc): st.append(('p', secs(pictures(pc)[0]['picture'], lang), tx(lang, 'stat_pic')))
        for r in text_runs(pc):
            if len(st) < 3 and r['engine'] != h['engine'] and r['method'] == h['method'] and not r.get('second'):
                st.append(('y', rng(r['writes'], lang), tx(lang, 'stat_with', eng=ENG[r['engine']]['name']) + (tx(lang, 'stat_short') if r.get('crash') else '')))
        body += '<div class="stats">\n' + '\n'.join(f'<div class="stat {t}"><b>{esc(b)}</b><span>{esc(s)}</span></div>' for t, b, s in st[:3]) + '\n</div>\n'
        body += f'<h2>{L["h_feel"]}</h2>\n' + feel(pc, lang)
        body += f'<h2>{L["h_meas"]}</h2>\n' + measured_table(pc, lang)
        body += f'<h2>{L["h_mean"]}</h2>\n' + ''.join(f'<div class="card {t}">\n<h3>{esc(hd)}</h3>\n<p>{x}</p>\n</div>\n' for t, hd, x in insights(pc, lang))
        body += f'<h2>{L["h_cmp"]}</h2>\n' + compare(pc, lang)
        extra = public_section(pc, lang) + power_section(pc, lang)
        body += outside(pc, lang) + extra
        if extra:  # the page now shows other people's data too: it was updated when the newest of it was read
            meta['modified'] = max([meta['date'], INDEX['read']] + [p['read'] for p in POWER['prices'].values()])
        spec = (tx(lang, 'spec_laptop') if pc['kind'] == 'laptop' else f'{pc["vendor"]} {pc["gpu"]}',
                L['none'] if not pc['vram'] else f'{pc["vram"]} {gb(lang)}', f'{pc["ram"]} {gb(lang)}', re.sub(r'(\d+) threads', lambda m: f"{m[1]} {after(lang, m[1], tx(lang, 'threads'))}", pc['cpu']))
        body += (f'<h2>{L["h_pc"]}</h2>\n<p>' + tx(lang, 'pc_lead')
                 + f'</p>\n<ul>\n<li>{L["kind"][pc["kind"]]}</li>\n' + ''.join(f'<li><strong>{k}:</strong> {esc(v)}</li>\n' for k, v in zip(L['spec'], spec)) + '</ul>\n')
        body += f'<h2>{L["h_check"]}</h2>\n' + tx(lang, 'check_lead') + WD[lang]['check_steps'] + tx(lang, 'check_tail', hub=hub)
        others = ''.join(f'<li>{link(o, lang)}: {hl(o, lang)} {after(lang, hl(o, lang), L["tps"])} ({ENG[headline(o)["engine"]]["name"]})</li>\n' for o in ranked() if o is not pc)
        body += (f'<h2>{L["h_more"]}</h2>\n<ul>\n{others}</ul>\n'
                 f'<p><a href="{hub}">{L["hub_t"]}</a> {fmt(lang, L["all"], n=count())}{WD[lang].get("stop", ".").strip()}</p>\n')
        out.append((pc_slug(pc, lang), meta, body))
    return out + [method_page(lang)]

def count(): return len([p for p in PCS if headline(p)])

def table(lang):
    """The speed table in the "Can my PC run AI?" test: one row per measured PC, fastest first, linked to its page."""
    L = WD[lang]['pc']
    pcs = sorted([p for p in PCS if headline(p)], key=lambda p: -mid(headline(p)['writes']))
    top = max(headline(p)['writes'][1] for p in pcs)
    rows = []
    for p in pcs:
        h = headline(p)
        g = esc(label(p, lang))
        if p.get('slug'): g = f'<a href="{page_path(p, lang)}">{g}</a>'
        lo = '' if h['on'] in ('card', 'split') else ' lo'
        rows.append(f'<tr><td>{L["kind"][p["kind"]]}</td><td>{g}</td><td>{p["ram"]} {gb(lang)}</td><td>{ENG[h["engine"]]["name"]}</td>'
                    f'<td class="spd"><span class="bar{lo}" style="--w:{round(100 * h["writes"][1] / top)}%"></span><b>{hl(p, lang)}</b></td></tr>')
    return ('<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in WD[lang]['table_head']) + '</tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody>\n</table></div>')

# ---------- the checker inside "Can my PC run AI?": picker + verdicts, all numbers from pcs.json ----------
GPUS = json.load(open(f'{SRC}/data/gpus.json', encoding='utf-8'))
JS = open(os.path.join(os.path.dirname(__file__), 'checker.js'), encoding='utf-8').read()

def checker(lang):
    """The checker's HTML and script for one language."""
    def whole(r): return [round(r[0]), round(r[1])]
    pcs = []
    for p in with_page():
        h = headline(p)
        pic = next((r for r in pictures(p) if r['on'] == 'card'), None)
        pcs.append({'vendor': p['vendor'], 'model': p['gpu'], 'vram': p['vram'], 'kind': p['kind'], 'ram': p['ram'],
                    'name': name(p, lang), 'url': page_path(p, lang), 'writes': whole(h['writes']), 'approx': bool(h.get('approx')),
                    'test': h['method'] == 'app-test', 'engine': ENG[h['engine']]['name'],
                    'pic': whole(pic['picture']) if pic else None, 'first': pic.get('first') if pic else None})
    ref = next((p for p in with_page() for r in text_runs(p) if r['engine'] == BIG and r.get('crash')), None)
    big = ({'pc': {'name': name(ref, lang), 'url': page_path(ref, lang)},
            'writes': whole(next(r for r in text_runs(ref) if r['engine'] == BIG)['writes'])} if ref else None)
    p8 = [(p, r) for p in with_page() if p['kind'] == 'desktop' and p['vram'] >= 8 for r in pictures(p) if r['on'] == 'card']
    p6 = [(p, r) for p in with_page() if p['kind'] == 'desktop' and 6 <= p['vram'] < 8 for r in pictures(p) if r['on'] == 'card']
    lap = next((p for p in with_page() if p['kind'] == 'laptop' and any(r['on'] == 'chip' for r in pictures(p))), None)
    data = {'lang': lang, 'groups': GPUS['groups'], 'method': method_path(lang), 'pcs': pcs, 'engines': ENG, 'bigFloor': BIG_FLOOR, 'big': big,
            'pics8': {'n': len(p8), 'lo': min(r['picture'][0] for _, r in p8), 'hi': max(r['picture'][1] for _, r in p8)} if p8 else None,
            'pics6': {'pc': {'name': name(p6[0][0], lang), 'url': page_path(p6[0][0], lang)}, 't': p6[0][1]['picture']} if p6 else None,
            'picLaptop': {'chip': next(r['picture'] for r in pictures(lap) if r['on'] == 'chip'),
                          'cpu': next(r['picture'] for r in pictures(lap) if r['on'] == 'cpu')} if lap else None,
            'builtin': WD[lang]['builtin'], 'T': WD[lang]['checker_js']}
    if 'units' in WD[lang]: data['U'] = WD[lang]['units']
    if WD[lang]['list_sep'] != ', ': data['C'] = WD[lang]['list_sep']  # the language's own comma ('، ', '，')
    if 'semi' in WD[lang]: data['SC'] = WD[lang]['semi']
    if 'stop' in WD[lang]: data['ST'] = WD[lang]['stop']  # what ends a sentence the checker builds ('。')
    if lang in PLURAL: data['P'] = PLURAL[lang]
    T = WD[lang]['checker']
    return (f'<section class="chk" id="chk">\n<h2 id="checker">{T["h"]}</h2>\n<p class="chk-lead">{T["lead"]}</p>\n'
            f'<p class="chk-detect" id="chk-detect">{T["nojs"]}</p>\n'
            f'<div class="chk-q chk-q-card"><label for="chk-in">{T["card"]}</label>'
            f'<div class="chk-finder"><input type="text" id="chk-in" autocomplete="off" spellcheck="false" placeholder="{T["ph"]}" role="combobox" '
            f'aria-autocomplete="list" aria-expanded="false" aria-controls="chk-hits" /><div class="chk-hits" id="chk-hits" role="listbox"></div></div>'
            f'<button type="button" class="chk-quiet" id="chk-none">{T["none"]}</button></div>\n'
            f'<div class="chk-q" id="chk-vram" hidden><span>{T["vram"]}</span><div class="chk-opts"></div></div>\n'
            f'<div class="chk-q" id="chk-ram"><span>{T["ram"]}</span><div class="chk-opts"><button type="button" data-ram="8">8 {gb(lang)}</button>'
            f'<button type="button" data-ram="16">16 {gb(lang)}</button><button type="button" data-ram="32">{T["more"]}</button></div></div>\n'
            f'<p class="chk-help">{T["help"]}</p>\n<div id="chk-out" aria-live="polite"></div>\n<p class="chk-priv">{T["priv"]}</p>\n</section>\n'
            '<script>' + JS.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False).replace('</', r'<\/')) + '</script>\n')


# ---------- how we measure: the methods, every PC, the estimate test, and the data as a CSV ----------
METHOD_SLUG = {'en': 'how-we-measure-ai-speed', 'es': 'como-medimos-la-velocidad-de-la-ia'}  # other languages use the English slug
CSV_NAME = 'greencube-ai-speeds.csv'
SPECS_URL = 'https://www.techpowerup.com/gpu-specs/'
GOOD = 15  # %: estimates are good enough to show only if no hidden card is off by more than this

def method_path(lang): return blog_path(lang, METHOD_SLUG.get(lang, METHOD_SLUG['en']))

def holdout(skip=None):
    """Hide each card, predict its E4B writing speed from the others' speed per GB/s of memory bandwidth, compare."""
    pts = [(p, mid(headline(p)['writes'])) for p in with_page()
           if p.get('bw') and headline(p)['engine'] == 'e4b' and headline(p)['on'] == 'card' and p is not skip]
    rows = []
    for p, m in pts:
        eff = sum(o / q['bw'] for q, o in pts if q is not p) / (len(pts) - 1)
        rows.append((p, m, eff * p['bw'], (eff * p['bw'] - m) / m))
    rows.sort(key=lambda r: -r[1])
    def med(v):
        v = sorted(v)
        return v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2
    errs = [abs(r[3]) for r in rows]
    worst = max(rows, key=lambda r: abs(r[3]))
    if skip: return dict(worst_pct=round(100 * max(errs)))
    rest = holdout(skip=worst[0])  # the same test run again without the worst card
    return dict(rows=rows, median=round(100 * med(errs)), worst=worst, worst_pct=round(100 * abs(worst[3])),
                rest_worst=rest['worst_pct'], good=100 * max(errs) <= GOOD)

def csv_text():
    """Every measured run, one row each."""
    import csv, io
    f = io.StringIO()
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['pc', 'kind', 'graphics', 'vram_gb', 'ram_gb', 'processor', 'ai_model', 'ran_on', 'writes_tok_s_low', 'writes_tok_s_high',
                'reads_tok_s_low', 'reads_tok_s_high', 'picture_s_low', 'picture_s_high', 'method', 'greencube_version', 'date', 'second_pc'])
    for p in PCS:
        for r in p['runs']:
            w.writerow([p['id'], p['kind'], p.get('chip') or f'{p["vendor"]} {p["gpu"]}', p['vram'], p['ram'], p['cpu'],
                        ENG[r['engine']]['name'] if 'engine' in r else 'Z-Image Turbo (pictures)', r['on'],
                        *(r.get('writes') or ['', '']), *(r.get('reads') or ['', '']), *(r.get('picture') or ['', '']),
                        r['method'], r.get('v', ''), r['date'], 'yes' if r.get('second') else ''])
    return f.getvalue()

def method_page(lang):
    M, L = WD[lang]['method'], WD[lang]['pc']
    pcs = ranked()
    dates = sorted(r['date'] for p in pcs for r in p['runs'])
    H = holdout()
    hub = hub_path(lang)
    nopic = [p for p in pcs if p['kind'] == 'desktop' and not pictures(p)]
    f = dict(n=count(), d0=date(dates[0], lang), d1=date(dates[-1], lang), med=H['median'], worst=H['worst_pct'], rest=H['rest_worst'],
             e2b=ENG['e2b']['name'], e2bgb=num(ENG['e2b']['gb'], lang), e4b=ENG['e4b']['name'], e4bgb=num(ENG['e4b']['gb'], lang),
             b12=ENG[BIG]['name'], b12gb=num(ENG[BIG]['gb'], lang), specs=SPECS_URL, csv=CSV_NAME, year=dates[-1][:4], hub=hub,
             worst_link=link(H['worst'][0], lang), pred=num(round(H['worst'][2]), lang), meas=num(round(H['worst'][1]), lang),
             nopic=WD[lang]['nopic_join'].join(link(p, lang) for p in nopic))
    b = f'<div class="answer"><p>{esc(fmt(lang, M["ans"], **f))}</p></div>\n'
    b += ('<div class="stats">\n' + f'<div class="stat g"><b>{count()}</b><span>{M["s1"]}</span></div>\n'
          + f'<div class="stat b"><b>{sum(len(p["runs"]) for p in PCS)}</b><span>{M["s2"]}</span></div>\n'
          + f'<div class="stat y"><b>{H["worst_pct"]}%</b><span>{M["s3"]}</span></div>\n</div>\n')
    b += f'<h2>{M["h_what"]}</h2>\n' + fmt(lang, M['what'], **f)
    b += f'<h2>{M["h_how"]}</h2>\n<p>{M["how_lead"]}</p>\n'
    for m, tint in (('app', 'g'), ('app-test', 'b'), ('bench', 'y'), ('picture', 'p')):
        on = WD[lang]['list_sep'].join(link(p, lang) for p in pcs if any(r['method'] == m for r in p['runs']))
        b += (f'<div class="card {tint}">\n<h3>{M["names"][m]}</h3>\n<p>{esc(WD[lang]["methods"][m].replace(" {v}", ""))}</p>\n'
              + (f'<p>{M["used"]}: {on}.</p>\n' if on else '') + '</div>\n')
    b += M['how_tail']
    rows = ''.join(f'<tr><td>{link(p, lang)}</td><td>{L["kind"][p["kind"]]}</td><td>{str(p["vram"]) + " " + gb(lang) if p["vram"] else "–"}</td><td>{p["ram"]} {gb(lang)}</td>'
                   f'<td>{esc(M["names"][headline(p)["method"]])}</td><td>{headline(p).get("v", "–")}</td><td>{date(headline(p)["date"], lang)}</td><td><b>{hl(p, lang)}</b></td></tr>\n'
                   for p in pcs)
    b += (f'<h2>{M["h_pcs"]}</h2>\n<p>{M["pcs_lead"]}</p>\n<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in M['th_pcs'])
          + '</tr></thead>\n<tbody>\n' + rows + '</tbody>\n</table></div>\n')
    b += M['ranges']
    t_rows = ''.join(f'<tr><td>{link(p, lang)}</td><td>{p["bw"]} {gb(lang)}/{WD[lang].get("units", ["s"])[0]}</td><td>{num(round(m), lang)}</td><td>{num(round(pr), lang)}</td>'
                     f'<td><b>{"+" if er > 0 else "−"}{round(abs(er) * 100)}%</b></td></tr>\n' for p, m, pr, er in H['rows'])
    b += (f'<h2>{M["h_est"]}</h2>\n' + fmt(lang, M['est'], **f) + '<div class="tbl-wrap"><table>\n<thead><tr>' + ''.join(f'<th>{t}</th>' for t in M['th_est'])
          + '</tr></thead>\n<tbody>\n' + t_rows + '</tbody>\n</table></div>\n' + fmt(lang, M['est_res'], **f)
          + f'<p>{fmt(lang, M["good"] if H["good"] else M["bad"], **f)}</p>\n')
    b += fmt(lang, M['gaps'], **f) + fmt(lang, M['data'], **f)
    meta = {'title': M['title'], 'description': fmt(lang, M['desc'], **f), 'date': dates[-1], 'lang': lang, 'kind': 'pc',
            'alt': METHOD_SLUG['en'], 'faq': [{'q': q, 'a': fmt(lang, a, **f)} for q, a in M['faq']]}
    return METHOD_SLUG.get(lang, METHOD_SLUG['en']), meta, b
