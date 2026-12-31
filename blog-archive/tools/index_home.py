"""Build the main Local AI Index page (local-ai-index/index.html), its script, its CSV and its markdown copy.

Sources: blog-archive/index-home/ (body.html, style.css, app.js, page.json) and index_parts.py for what it shares with the
four pages below it (hardware, models, long-chats, methods), which come from index_page.py.

    python -I blog-archive/tools/index_home.py                 the site page
    python -I blog-archive/tools/index_home.py --one FILE      one self-contained file, to show a draft

The lists are drawn by app.js. So that search engines and slow phones get them too, the page is opened once in a
headless Edge and what it drew for the starting computer (RTX 3060, 32 GB) is written into the HTML.
"""
import base64, csv, hashlib, html, io, json, os, re, sys, tempfile

sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edge_dom, index_parts as parts
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); SRC = os.path.join(ROOT, 'blog-archive', 'index-home'); OUT = os.path.join(ROOT, 'local-ai-index')
EDITION, EDITION_DATE, CSV_NAME, URL = 'December 2026', '2026-12-31', 'local-ai-index-2026-12-all.csv', 'https://greencube.app/local-ai-index'
EDGE = os.environ.get('EDGE', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
ONE = sys.argv[sys.argv.index('--one') + 1] if '--one' in sys.argv else None
esc = html.escape
def R(*p): return open(os.path.join(*p), encoding='utf-8').read()
def W(s, *p): os.makedirs(os.path.dirname(os.path.join(*p)), exist_ok=True); open(os.path.join(*p), 'w', encoding='utf-8', newline='\n').write(s)
P = json.loads(R(SRC, 'page.json')); M = P['meta']; H2H = P.pop('h2h'); P.pop('read')
P.setdefault('more', []); NALL = len(P['mod']) + len(P['more'])   # 'more': models without a 4-bit file for home apps. Only names and facts, never a memory, speed or score
assert not [m['k'] for m in P['more'] if {'g', 'dl', 'm0', 'v', 's', 'q'} & set(m) or not m.get('run')]; assert len({m['k'] for m in P['mod'] + P['more']}) == len({m['id'].lower() for m in P['mod'] + P['more']}) == NALL

# ---------- computers: short name, article, memory choices ----------
MAC = {'M1': [8, 16], 'M1 Pro': [16, 32], 'M1 Max': [32, 64], 'M1 Ultra': [64, 128], 'M2': [8, 16, 24], 'M2 Pro': [16, 32], 'M2 Max': [32, 64, 96], 'M2 Ultra': [64, 128, 192], 'M3': [8, 16, 24], 'M3 Pro': [18, 36], 'M3 Max': [36, 48, 64, 96, 128], 'M3 Ultra': [96, 256, 512], 'M4': [16, 24, 32], 'M4 Pro': [24, 48, 64], 'M4 Max': [36, 48, 64, 128], 'M5': [16, 24, 32], 'M5 Pro': [24, 48, 64], 'M5 Max': [36, 48, 64, 128], 'M5 Ultra': [96, 256, 512], 'M6': [16, 24, 32]}
NAME = {'AMD Ryzen AI Max+ (Radeon 8060S)': 'Ryzen AI Max+', 'AMD Ryzen AI Max+ 495 (Radeon 8065S)': 'Ryzen AI Max+ 495', 'NVIDIA DGX Spark': 'DGX Spark', 'NVIDIA RTX Spark N1X': 'RTX Spark N1X', 'NVIDIA L4': 'NVIDIA L4', 'Old PC, Core i5-6500T': 'old PC (Core i5-6500T)', 'Ryzen 9 9950X, no card': 'Ryzen 9 9950X with no card', 'Mini PC, Intel N150': 'mini PC (Intel N150)', 'Intel laptop, Iris Xe': 'Intel laptop (Iris Xe)'}
def short(n): return NAME.get(n) or re.sub(r'^(NVIDIA|AMD|Intel) (?=RTX|Arc)', '', n.replace(' (built in)', '').replace(' Laptop', ' laptop')) if not n.startswith('Apple ') else n[6:] + ' Mac'
BIGM = {'M1 Ultra': 128, 'M2 Ultra': 192, 'M3 Ultra': 512, 'M5 Ultra': 512}
for d in P['dev']:
    n = d['n']; c, b = (int(n.split('x ')[0]), n.split('x ', 1)[1]) if re.match(r'\d+x ', n) else (1, n)
    if d['k'] == 'phone': d['s'] = n; d['r'] = [12]; d['r0'] = 12
    elif d['k'] == 'Mac': m_ = n[6:]; d['s'] = m_ + ' Mac'; d['r'] = MAC[m_]; d['r0'] = BIGM.get(m_) or MAC[m_][1 if len(MAC[m_]) > 2 else -1]
    elif d['k'] == 'linked computers':
        o = MAC[b[6:]] if b.startswith('Apple') else [128]; d['s'] = f'{c} {short(b)}s, linked'; d['r'] = [c * x for x in o]; d['r0'] = d['r'][-1]; d['c0'] = c
    else:
        d['s'] = (f'{c} × ' if c > 1 else '') + short(b); d['r'] = [8, 16, 32, 64, 128]; d['r0'] = 32 if d['k'] in ('PC card', 'built-in graphics') else 64 if d['k'] in ('workstation card', 'several cards') else 16
        if d['k'] in ('workstation card', 'several cards'): d['r'] = [32, 64, 128, 256]
        if d['k'] == 'mini PC': d['r'] = [128] if 'DGX' in n else [32, 64, 96, 128] if 'Ryzen' in n else [32, 64, 128]; d['r0'] = 128
        if d['s'].startswith(('mini PC', 'old PC')): d['r'] = [8, 16, 32]
    d['a'] = '' if c > 1 else 'an' if re.match(r'(RTX|RX|M\d|Arc|8|AMD|Intel|iP|old|NVIDIA|Instinct|LG)', d['s']) else 'a'
KO = ['PC card', 'laptop', 'built-in graphics', 'no graphics card', 'Mac', 'mini PC', 'workstation card', 'several cards', 'linked computers', 'phone']
def order(d):
    n = d['n']; c = int(re.match(r'(\d+)x ', n)[1]) if re.match(r'\d+x ', n) else 1; b = re.sub(r'^\d+x ', '', n); k = KO.index(d['k']); m = re.match(r'Apple M(\d)(.*)', b)
    if m: return (k, -int(m[1]), ['', ' Pro', ' Max', ' Ultra'].index(m[2]), c, '')
    x = re.search(r'(\d{3,4})', b); g = int(x[1]) if x else 0
    if d['k'] in ('PC card', 'laptop', 'several cards'): return (k, {'RTX': 0, 'GTX': 1, 'RX': 2, 'Arc': 3}.get(b.split()[0], 4), -(g // 1000), -(g % 1000) if 'Ti' not in b else -(g % 1000) - .5, b + str(c))
    return (k, {'RTX': 0}.get(b.split()[0], 1), 0, -g, n)
P['dev'].sort(key=order)
for d in P['dev']: d.pop('c', None)
P['harn'] = dict(office=[['OpenCode', 59.3, 65.1], ['Codex', 58.9, 62.4], ['Hermes', 59.6, 61.8], ['Claude Code', 59.0, 61.7], ['OpenClaw', 58.8, 58.3], ['Nanobot', 52.2, 34.3], ['Goose', 52.7, 25.9]],
                 small=[['Mingbird', 97], ['Pi', 89], ['Goose', 72], ['OpenCode', 63], ['mini-SWE-agent', 15]], code=[['mini-SWE-agent', 79.3], ['Claude Code', 78.2], ['OpenCode', 70.1]], time=[['Pi', 7.1], ['Claude Code', 11.6], ['OpenCode', 13.6]])
LIC = {'apache-2.0': 'Apache 2.0', 'mit': 'MIT', 'gemma': 'Gemma', 'other': 'the maker’s own', 'llama3.1': 'Llama 3.1', 'llama3.2': 'Llama 3.2', 'llama3.3': 'Llama 3.3', 'llama2': 'Llama 2', 'llama3': 'Llama 3'}
BACK = {'Cuda': 'CUDA', 'Vulkan': 'Vulkan', 'Metal': 'Metal', 'Rocm': 'ROCm', 'Sycl': 'SYCL'}
for m in P['mod']:
    m['lic'] = LIC.get(m['lic'], m['lic']); m.pop('dl', None); m.pop('no', None); m.get('est') or m.pop('est', None)
    for v in m['v'].values():
        v['r'] = v['r'][:5]
        for r in v['r']: r[1] = f'llama.cpp ({BACK[r[1]]})' if r[1] in BACK else r[1]

for m in P['more']: m['lic'] = LIC.get(m['lic'], m['lic'])
# big machines: plain names and families
SRV = ('H100', 'H200', 'H20', 'B200', 'B300', 'MI355X', 'MI300X')
for b in P['big']:
    for r_ in b['r']:
        x, c = r_[0], r_[1]; base = re.sub(r'^\d+x ', '', x); sv = base in SRV; linked = c > 1 and (base.startswith('Apple') or 'Spark' in base or 'Ryzen' in base)
        r_[0] = (f'{c} ' if sv or linked else f'{c} × ') * (c > 1) + (base + ' server card' + ('s' if c > 1 else '') if sv else short(base) + ('s, linked' if linked else '')); r_[2] = 3 if sv else 0 if base.startswith('Apple') else 1 if r_[2] == 'mini PC' else 2
# ---------- who ran the tests ----------
hosts = M['hosts']; assert sum(h[1] for h in hosts) == M['tests']
us = next(h for h in hosts if h[0] == 'GreenCube')[1]; topH = [h for h in hosts if h[0] != 'GreenCube'][:8]
src = ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(h.replace("GitHub: ", ""))}</a><span class="num">{n:,}</span></li>' for h, n, u in topH)
src += f'<li><span>GreenCube, our own PCs</span><span class="num">{us}</span></li><li><span>{len(hosts) - len(topH) - 1} more people and sites</span><span class="num">{M["tests"] - us - sum(h[1] for h in topH):,}</span></li>'

# ---------- quick answers. Every number that can change comes from the data ----------
by = {m['n']: m for m in P['mod']}; top = sorted([m for m in P['mod'] if 'all' in m['q']], key=lambda m: m['q']['all']); pc = lambda m: f"{int(m['s']['all'] + .5)}%"
g = by['Gemma 4 26B A4B']; h24 = [m for m in top if m['g'] + 1 <= 24]; h8 = [m for m in top if m['g'] + 1 <= 8]
def duel(a, b): w, l, d = H2H[a + '|' + b]; return w, w + l + d
K = top[0]; second = next(m for m in top[1:] if K['n'] + '|' + m['n'] in H2H); glm = by['GLM 5.3']; w2, n2 = duel(K['n'], second['n']); wg, ng = duel(K['n'], glm['n']); assert wg == ng
l2 = H2H[K['n'] + '|' + second['n']][1]
P['duel'] = (f"Put side by side on tests run by outsiders, each of them does better in {w2} of {n2}, and {K['n']} does better than {glm['n']} in all {ng}." if w2 == l2 else
             f"Put side by side on tests run by outsiders, {K['n']} does better than {second['n']} in {w2} of {n2}, and better than {glm['n']} in all {ng}.")
P['wait'] = [['MiniMax M4', 'MiniMax M4 is not here yet: MiniMax launched it on 3 December but has not put its files online.']]
best = (f"{K['n']} comes first. It gets {pc(K)} of questions right over six public tests. {second['n']} {'gets the same' if pc(second) == pc(K) else 'follows with ' + pc(second)}, too close for the score alone to separate them. {P['duel']} Epoch AI’s own index of models puts it first too. "
        f"But it needs about {K['g'] / 1000:.1f} TB of memory, so no home PC runs it.")
follow = f"{h24[1]['n']} and {h24[2]['n']} follow with {pc(h24[1])}" if pc(h24[1]) == pc(h24[2]) else f"{h24[1]['n']} follows with {pc(h24[1])} and {h24[2]['n']} with {pc(h24[2])}"
smart = (f"Of the models that fit on a 24 GB card, {h24[0]['n']} gets the most right, {pc(h24[0])} on average over six public tests. {follow}. Of those that fit on an 8 GB card, {h8[0]['n']} is first with {pc(h8[0])}. "
         f"{g['n']} gets {pc(g)} and still writes {g['v']['RTX 4060']['t']:.0f} tokens a second on an RTX 4060, because it only uses a small part of itself for each word.")
q9, e2 = h8[0], by['Gemma 4 E2B']
can = (f"Yes, if it has 8 GB of RAM or more. How good the AI is depends on your memory. With 8 GB of RAM and no graphics card you can run {e2['n']}, which gets {pc(e2)} of test questions right and writes about as fast as you read. "
       f"An 8 GB graphics card runs {q9['n']}, which gets {pc(q9)}. A 24 GB card runs {h24[0]['n']}, which gets {pc(h24[0])}. Choose your computer at the top of this page to see every model it can run.")
QA = [('Can I run AI locally on my PC?', can), ('What is the best local LLM for a home PC?', smart), ('What is the best open-source model?', best)] + json.loads(R(SRC, 'answers.json'))
qa = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in QA)
v = g['v']['Apple M4 Pro']; long = f"The more a chat holds, the more the model has to look back at. On an M4 Pro Mac, Gemma 4 26B A4B goes from {v['t']:.0f} tokens a second in short chats to {v['l']:.0f} in chats of 32,000 tokens or more."

# ---------- drawings from the homepage: hills and turtle ----------
chev = '<svg viewBox="0 0 14 14"><path d="M2.5 5l4.5 4.5L11.5 5" fill="none" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------- put it together ----------
# the apps side by side: read from the homepage's own chart, so the two pages can never disagree
vs = json.loads(re.sub(r"([{,]\s*)'?(\w+)'?:", r'\1"\2":', re.search(r'const DATA = (\{ e4b:.*?\} \});', R(ROOT, 'index.html'))[1]))
P['ours'] = [{'m': n, 'r': [[a, vs[k]['write'][i], vs[k]['code'][i], vs[k]['doc'][i]] for i, a in enumerate(('GreenCube', 'Ollama', 'LM Studio', 'llama.cpp'))]} for k, n in (('e4b', 'Gemma 4 E4B'), ('12b', 'Gemma 4 12B'), ('qwen', 'Qwen3.5 4B'))]
# other languages: EuroEval (blog-archive/data/euroeval.json, made by greencube-bench/index-data/2026-12-24/euro/mk.py)
EU = json.loads(R(ROOT, 'blog-archive', 'data', 'euroeval.json')); M['nlang'] = EU['languages']; M['nq']['eu'] = len(EU['models'])
for m in P['mod']:
    m['q'].pop('eu', None); m['s'].pop('eu', None)
    if m['k'] in EU['models']: m['lg'] = EU['models'][m['k']]; m['s']['eu'] = m['lg']['eu']
for i, m in enumerate(sorted((m for m in P['mod'] if m.get('lg')), key=lambda m: m['s']['eu'])): m['q']['eu'] = i + 1
body = R(SRC, 'body.html')
fill = {'DAY': (lambda y, m, d: f"{int(d)} {['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][int(m) - 1]} {y}")(*EDITION_DATE.split('-')), 'NMOD': str(NALL), 'RULE': parts.RULE, 'NDEV': str(len(P['dev'])), 'HILLS': parts.hills(), 'CH': chev, 'TURTLE': parts.turtle('turtle'), 'FOOT': parts.FOOT, 'REPO': parts.REPO, 'CSV': CSV_NAME, 'HEAD': parts.head('/local-ai-index'),
        'BASKET': ', '.join(f'{b} ({a.lower()})' for a, b, _ in M['basket'][:-1]) + f" and {M['basket'][-1][1]} ({M['basket'][-1][0].lower()})", 'NTEST': str(len({t.rstrip('*') for m in P['mod'] for t in m.get('tn', [])})), 'NHID': str(M['nhid']), 'H50': f"{M['hid50']:.0f}", 'H80': f"{M['hid80']:.0f}",
        'ODD': str(M['odd']), 'BAD': str(M['bad']), 'LONG': long, 'ASIDE': str(M['aside']), 'SWAP': str(M['swap']), 'SERR': str(M['serr']), 'AGREE': str(M['agree']), 'NAG': str(M['nagree']), 'E50': str(M['e50']), 'E80': str(M['e80']), 'S50': str(M['s50']),
        'APPN': (lambda a: ', '.join(map(str, a[:-1])) + ' and ' + str(a[-1]))([a['n'] for a in P['apps'] if a['n'] >= 10]), 'NT': f"{M['tests']:,}", 'SRC': src, 'QA': qa}
body = re.sub(r'@@(\w+)@@', lambda m: fill[m[1]], body); assert '@@' not in body
most = max(sum(m['tr']) for m in P['mod'] if m.get('tr')); assert most < len(M['basket']), 'the page says no model has taken all six'
app = R(SRC, 'app.js'); data = 'window.INDEX=' + json.dumps(P, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'; css = parts.css()
nmac = sum(d['k'] == 'Mac' for d in P['dev'])
TITLE = 'Local AI Index: the best local AI model for your PC'
DESC = f'Pick your graphics card, Mac or laptop and see which local LLM to run. Benchmark scores and {M["tests"]:,} speed tests for {NALL} open models. Free data.'
plain = lambda a: html.unescape(re.sub('<[^>]+>', '', a))
LD = [{'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Local AI Index', 'description': f'How fast {M["tested"]} open-source AI models write on {len(P["dev"])} graphics cards, Macs, laptops and mini PCs, from {M["tests"]:,} published speed tests, and what share of public test questions {M["solid"]} ranked models get right. Each row says whether the speed was tested or worked out.',
       'url': URL, 'creator': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}, 'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}, 'datePublished': '2026-12-08', 'dateModified': EDITION_DATE, 'isAccessibleForFree': True,
       'keywords': ['local AI', 'open-source AI models', 'LLM speed', 'tokens per second', 'GPU', 'Mac', 'VRAM'], 'variableMeasured': ['writing speed (tokens per second)', 'share of test questions answered right (%)', 'memory needed at 4-bit (GB)'], 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'{URL}/data/{CSV_NAME}'}]},
      {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in QA]}]

def page(body, scripts): return parts.page(URL, TITLE, DESC, body, scripts, LD, alternate='<link rel="alternate" type="text/markdown" href="/local-ai-index.md">')
h8_ = lambda s: hashlib.sha256(s.encode()).hexdigest()[:8]
SCRIPTS = f'''<script src="/local-ai-index/index-data.js?v={h8_(data)}" defer></script>
<script src="/local-ai-index/index-app.js?v={h8_(app)}" defer></script>
{parts.ANALYTICS}'''

# ---------- open it once and keep what it drew ----------
SKIP = {'live', 'ghost', 'bubFt', 'tip', 'seen', 'bub', 'plot', 'fA', 'fRam', 'fUse', 'fW', 'fMsg', 'fRamL'}
def drawn():
    """{id: what app.js put inside it}. Selects stay empty, app.js fills them"""
    from html.parser import HTMLParser
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        W(page(body, f'<script>{data}</script><script>{app}</script>').replace('href="/fonts/fonts.css"', 'href=""'), d, 'p.html')
        t = edge_dom.dom(EDGE, 'file:///' + os.path.join(d, 'p.html').replace(os.sep, '/'), os.path.join(d, 'prof'))
    assert '</html>' in t, t[-800:]
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}; starts = [0] + [m.end() for m in re.finditer('\n', t)]; out = {}
    class X(HTMLParser):
        st = []
        def at(s): l, c = s.getpos(); return starts[l - 1] + c
        def handle_starttag(s, tag, a):
            if tag not in VOID: s.st.append((tag, dict(a).get('id'), s.at() + len(s.get_starttag_text())))
        def handle_endtag(s, tag):
            while any(x[0] == tag for x in s.st):
                n, i, b = s.st.pop()
                if n == tag:
                    if i and n != 'select': out[i] = t[b:s.at()]
                    return
    X(convert_charrefs=False).feed(t); return out
def bake(body):
    d = drawn(); n = 0
    for m in reversed(list(re.finditer(r'<(\w+)\b[^>]*\bid="([\w-]+)"[^>]*></\1>', body))):
        i = m[2]
        if m[1] == 'select' or i in SKIP or not d.get(i, '').strip(): continue
        k = m.end() - len(m[1]) - 3; body = body[:k] + d[i] + body[k:]; n += 1
    need = [x for x in ('rows', 'rankL', 'pairs', 'gBars', 'bars', 'ans', 'bTitle', 'topAns', 'jump', 'appBars') if x not in d]; assert not need, need
    assert 'undefined' not in body and 'NaN' not in body; print('drawn parts kept in the page:', n); return body

# ---------- the table for spreadsheets: the same numbers app.js shows ----------
def table():
    B = io.StringIO(); w = csv.writer(B, lineterminator='\n'); n = 0
    w.writerow(['model', 'maker', 'released', 'memory_gb_4bit', 'score_percent_right', 'score_give_or_take', 'ranked', 'computer', 'tokens_per_second', 'slowest', 'fastest', 'tests', 'main_source'])
    for m in sorted(P['mod'], key=lambda m: (m['q'].get('all', 999), -(m['s'].get('all') or 0), m['n'])):
        head = [m['n'], m['m'], m['d'], m['g'], m['s'].get('all', ''), m.get('se', ''), 'yes' if m['q'].get('all') else 'no']
        for x, z in sorted(m['v'].items(), key=lambda t: -t[1]['t']) or [('', None)]: w.writerow(head + ([x, z['t'], z['lo'], z['hi'], z['n'], z['r'][0][0]] if z else ['', '', '', '', 0, ''])); n += 1
    for m in sorted(P['more'], key=lambda m: m['n']): w.writerow([m['n'], m['m'], m['d'], '', '', '', 'no', '', '', '', '', 0, '']); n += 1
    return B.getvalue(), n

def markdown(d):
    """plain copy for readers and AI tools that don't run scripts"""
    L = ['# Local AI Index', '', f'> Can I run AI locally? {DESC}', '', f'Published by GreenCube. Updated {EDITION_DATE}. Web page: {URL}. Data: {URL}/data/{CSV_NAME} and {parts.REPO}. Free to quote with a link to the web page.', '', '## Quick answers', '']
    for q, a in QA: L += [f'### {plain(q)}', '', plain(a), '']
    L += ['## The best open models', '', 'Score: share of questions right, averaged over six public tests: ' + fill['BASKET'] + '. A model is ranked once two testers other than its maker have tested it, or one has and that tester’s results alone pin the score to within 5 points.', '', '| # | Model | Maker | Score | Give or take | Memory at 4-bit |', '|---|---|---|---|---|---|']
    L += [f"| {m['q']['all']} | {m['n']} | {m['m']} | {pc(m)} | {max(1, round(m['se']))} | {m['g'] + 1:,.0f} GB |" for m in top[:60]]
    L += ['', '## Every computer, and the model to run on it', '', '| Computer | Model | Score | Tokens a second |', '|---|---|---|---|'] + PAIRS(d['pairs'])
    L += ['', '## Big models on big machines (tokens a second, one person)', '', '| Model | Memory at 4-bit | Fastest machines people have timed |', '|---|---|---|']
    L += [f"| {next(m['n'] for m in P['mod'] if m['k'] == b['k'])} | {next(m['g'] for m in P['mod'] if m['k'] == b['k']) + 1:,.0f} GB | " + '; '.join(f"{r[0]}: {r[3]:g}" for r in b['r'][:4]) + ' |' for b in P['big'][:25]]
    L += ['', '## Models that need special software', '', 'No 4-bit file for home apps, so no memory, speed or score.', ''] + [f"- {m['n']} ({m['m']}): {m['run']}" for m in sorted(P['more'], key=lambda m: m['n'])]
    L += ['', '## Who ran the speed tests', ''] + [f'- {h}: {n:,} tests, {u}' if u else f'- {h}: {n:,} tests' for h, n, u in hosts[:12]]
    L += ['', '## About GreenCube', '', 'GreenCube runs AI models on your Windows or Linux PC. It reads your PC and adapts every model to it, so each one runs the best way it can: the models it suggests, or a model file you bring. 100% private, works offline.', '',
          '- Why GreenCube: https://blog.greencube.app/blog/why-greencube', '- Download: https://greencube.app/download', f'- Methodology: {URL}/methods', '']
    return '\n'.join(L)
def PAIRS(h):
    X = re.findall(r'data-d="[^"]*"><span class="p1">(.*?)<small>(.*?)</small></span><span class="p2">(.*?)</span>.*?<b class="num">(.*?)</b></span><span class="p4 num">(.*?)</span></button>', h, re.S); assert len(X) > 10
    return [f'| {plain(a)} ({plain(b)}) | {plain(c)} | {d} | {plain(e)} |' for a, b, c, d, e in X]

if ONE:
    b64 = lambda f: base64.b64encode(open(os.path.join(ROOT, 'fonts', f), 'rb').read()).decode()
    ff = ''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};font-display:swap;src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}\n" for n, w, s, f in (('General Sans', 600, 'normal', 'general-sans-600.woff2'), ('Geist', '100 900', 'normal', 'geist-normal-latin.woff2'), ('Instrument Serif', 400, 'italic', 'instrument-serif-italic-latin-400.woff2')))
    b = re.sub(r'href="(/[^"]*)"', r'href="https://greencube.app\1" target="_blank" rel="noopener"', body).replace('/data/' + CSV_NAME, '')
    W(f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Local AI Index draft</title>\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<style>\n{ff}{css}{R(ROOT, 'mobile.css')}</style>\n</head>\n<body>\n{b}<script>{data}</script>\n<script>\n{app}</script>\n</body>\n</html>\n', ONE)
    print('wrote', ONE, os.path.getsize(ONE) // 1024, 'KB')
else:
    D_ = drawn(); baked = bake(body); pg = page(baked, SCRIPTS); C_, rows = table(); md = markdown(D_)
    # A model may carry one quoted outside number with its link (m['ext']: text, url, link text), shown under its note
    # and never used in the score or the downloads. Only those exact quotes are exempt from the check below.
    quoted = data
    for q in (x for m in P['mod'] if m.get('ext') for x in m['ext']): quoted = quoted.replace(json.dumps(q, ensure_ascii=False)[1:-1], '')
    low = (pg + quoted + md + C_).lower(); bad = [w for w in ('llmcheck', 'siliconscore', 'silicon score', 'llm-bench.io', 'artificialanalysis', 'artificial analysis', '—') if w in low]; assert not bad, bad      # sources we may not republish
    W(pg, OUT, 'index.html'); W(data, OUT, 'index-data.js'); W(app, OUT, 'index-app.js'); W(C_, OUT, 'data', CSV_NAME); W(md, ROOT, 'local-ai-index.md')
    print(f'index.html {len(pg.encode()) // 1024} KB, data {len(data.encode()) // 1024} KB, script {len(app) // 1024} KB, CSV {rows} rows, markdown {len(md) // 1024} KB | {M["solid"]} ranked of {NALL} models ({len(P["more"])} need special software), {len(P["dev"])} computers')
