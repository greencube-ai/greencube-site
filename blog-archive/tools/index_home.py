"""Build the main Local AI Index page (local-ai-index/index.html), its script, its CSV and its markdown copy.

Sources: blog-archive/index-home/ (body.html, style.css, app.js, page.json). The four pages below it
(hardware, models, long-chats, methods) still come from index_page.py, which leaves this page alone.

    python -I blog-archive/tools/index_home.py                 the site page
    python -I blog-archive/tools/index_home.py --one FILE      one self-contained file, to show a draft

The lists are drawn by app.js. So that search engines and slow phones get them too, the page is opened once in a
headless Edge and what it drew for the starting computer (RTX 3060, 32 GB) is written into the HTML.
"""
import base64, csv, hashlib, html, io, json, os, re, subprocess, sys, tempfile

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); SRC = os.path.join(ROOT, 'blog-archive', 'index-home'); OUT = os.path.join(ROOT, 'local-ai-index')
EDITION, EDITION_DATE, CSV_NAME, URL = 'December 2026', '2026-12-14', 'local-ai-index-2026-12-all.csv', 'https://greencube.app/local-ai-index'
EDGE = os.environ.get('EDGE', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
# The side-by-side of GreenCube and other apps. Off until it is redone with the real app and several runs per job
APP_TEST = '--with-app-test' in sys.argv
ONE = sys.argv[sys.argv.index('--one') + 1] if '--one' in sys.argv else None
esc = html.escape
def R(*p): return open(os.path.join(*p), encoding='utf-8').read()
def W(s, *p): os.makedirs(os.path.dirname(os.path.join(*p)), exist_ok=True); open(os.path.join(*p), 'w', encoding='utf-8', newline='\n').write(s)
P = json.loads(R(SRC, 'page.json')); M = P['meta']; H2H = P.pop('h2h'); P.pop('read')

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
    m['lic'] = LIC.get(m['lic'], m['lic']); m.pop('dl', None); m.pop('est', None); m.pop('no', None)
    for v in m['v'].values():
        v['r'] = v['r'][:5]
        for r in v['r']: r[1] = f'llama.cpp ({BACK[r[1]]})' if r[1] in BACK else r[1]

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
P['duel'] = f"Put side by side on tests run by outsiders, {K['n']} does better than {second['n']} in {w2} of {n2}, and better than {glm['n']} in all {ng}."
P['wait'] = [['GLM 5.4', 'GLM 5.4 is not here yet: Z.ai has not released its files, so nobody can run it at home.'], ['MiniMax M4', 'MiniMax M4 is not here yet: MiniMax launched it on 3 December but has not put its files online.'],
             ['DeepSeek V4.1 Flash (1214)', 'DeepSeek V4.1 Flash (1214) came out on 14 December. It has no rank yet, because only DeepSeek has tested it.']]
best = (f"{K['n']} comes first. It gets {pc(K)} of questions right over six public tests. {second['n']} follows with {pc(second)}, too close for the score alone to separate them. {P['duel']} Epoch AI’s own index of models puts it first too. "
        f"But it needs about {K['g'] / 1000:.1f} TB of memory, so no home PC runs it. {P['wait'][0][1]}")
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
home = R(ROOT, 'index.html'); i = home.find('class="hero-landscape"'); s = home[home.rfind('<svg', 0, i):home.find('</svg>', i) + 6]
pencil = re.search(r'<filter id="gcPencil".*?</filter>', s, re.S)[0]; pine = re.search(r'<symbol id="gcPine".*?</symbol>', s, re.S)[0]
hg = s[s.find('<g filter="url(#gcPencil)">'):]; depth = 0
for t in re.finditer(r'<g\b|</g>', hg):
    depth += 1 if t[0] != '</g>' else -1
    if depth == 0: hg = hg[:t.end()]; break
hg = re.sub(r'<!--.*?-->', '', re.sub(r'<(?:rect|ellipse)[^>]*gcSoft[^>]*/>', '', hg), flags=re.S)
hills = f'<svg class="hills" viewBox="0 560 1440 330" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{pencil}{pine}</defs>{hg}</svg>'
turtle = lambda c: re.sub(r'<svg [^>]*>', f'<svg class="{c}" viewBox="0 0 120 104" aria-hidden="true">', R(ROOT, 'img', 'turtle.svg'), count=1)
chev = '<svg viewBox="0 0 14 14"><path d="M2.5 5l4.5 4.5L11.5 5" fill="none" stroke="#1A1A1A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------- header and footer: the same ones, with the same styles, as the pages below this one ----------
sub = R(OUT, 'methods', 'index.html'); foot = sub[sub.index('<footer>'):sub.index('</footer>') + 9]; head = sub[sub.index('<header id'):sub.index('</header>') + 9]; scss = sub[sub.index('<style>') + 7:sub.index('</style>')]
def part_css(css, want):
    """the rules whose selector starts with one of these, also inside @media"""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); out = []; i = 0
    while (m := re.compile(r'\s*([^{}]+)\{').match(css, i)):
        sel = m[1].strip(); j = m.end(); d = 1
        while d: d += {'{': 1, '}': -1}.get(css[j], 0); j += 1
        body = css[m.end():j - 1]; i = j
        if sel.startswith('@media'): x = part_css(body, want); out += [f'{sel}{{{x}}}'] if x else []
        elif re.match(want, sel): out.append(f'{sel}{{{" ".join(body.split())}}}')
    return '\n'.join(out)
FCSS = 'footer *{margin:0;padding:0}\nfooter ul{list-style:none}\nfooter a{text-decoration:none}\n' + part_css(scss, r'footer|\.f-|@keyframes cur-blink'); assert 'footer .f-top' in FCSS and '@media' in FCSS
HCSS = 'header a{color:inherit;text-decoration:none}\n' + part_css(scss, r'header|\.header-nav|\.brand|\.head-right|\.nav-cta|@keyframes brand-spin') + '\n'; assert '.nav-cta' in HCSS and '@media' in HCSS

# ---------- put it together ----------
if not APP_TEST: P['ours'] = []
body = R(SRC, 'body.html'); body = body if APP_TEST else re.sub(r'<!--ours-->.*?<!--/ours-->', '', body, flags=re.S)
fill = {'HILLS': hills, 'CH': chev, 'TURTLE': turtle('turtle'), 'TURTLE2': turtle('turtle2'), 'HILLS2': hills.replace('gcPencil', 'gcPencil2').replace('gcPine', 'gcPine2'), 'FOOT': foot, 'CSV': CSV_NAME, 'HEAD': head,
        'BASKET': ', '.join(f'{b} ({a.lower()})' for a, b, _ in M['basket'][:-1]) + f" and {M['basket'][-1][1]} ({M['basket'][-1][0].lower()})", 'NTEST': str(len({t.rstrip('*') for m in P['mod'] for t in m.get('tn', [])})), 'NHID': str(M['nhid']), 'H50': f"{M['hid50']:.0f}", 'H80': f"{M['hid80']:.0f}",
        'ODD': str(M['odd']), 'BAD': str(M['bad']), 'LONG': long, 'ASIDE': str(M['aside']), 'SWAP': str(M['swap']), 'SERR': str(M['serr']), 'AGREE': str(M['agree']), 'NAG': str(M['nagree']), 'E50': str(M['e50']), 'E80': str(M['e80']), 'S50': str(M['s50']),
        'APPN': (lambda a: ', '.join(map(str, a[:-1])) + ' and ' + str(a[-1]))([a['n'] for a in P['apps'] if a['n'] >= 10]), 'NT': f"{M['tests']:,}", 'SRC': src, 'QA': qa}
body = re.sub(r'@@(\w+)@@', lambda m: fill[m[1]], body); assert '@@' not in body
most = max(sum(m['tr']) for m in P['mod'] if m.get('tr')); assert most < len(M['basket']), 'the page says no model has taken all six'
app = R(SRC, 'app.js'); data = 'window.INDEX=' + json.dumps(P, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n'; css = HCSS + R(SRC, 'style.css') + FCSS
nmac = sum(d['k'] == 'Mac' for d in P['dev'])
TITLE = 'Local AI Index: can I run AI locally on my PC?'
DESC = f'Pick your graphics card, Mac or laptop and see which AI models it can run, how fast they write and how smart they are. {len(P["mod"])} models, {M["tests"]:,} speed tests.'
plain = lambda a: html.unescape(re.sub('<[^>]+>', '', a))
LD = [{'@context': 'https://schema.org', '@type': 'Dataset', 'name': f'GreenCube Local AI Index, {EDITION} edition', 'description': f'How fast {M["tested"]} open-source AI models write on {len(P["dev"])} graphics cards, Macs, laptops and mini PCs, from {M["tests"]:,} published speed tests, and what share of public test questions {M["solid"]} ranked models get right. Each row says whether the speed was tested or worked out.',
       'url': URL, 'creator': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}, 'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}, 'datePublished': '2026-12-08', 'dateModified': EDITION_DATE, 'isAccessibleForFree': True,
       'keywords': ['local AI', 'open-source AI models', 'LLM speed', 'tokens per second', 'GPU', 'Mac', 'VRAM'], 'variableMeasured': ['writing speed (tokens per second)', 'share of test questions answered right (%)', 'memory needed at 4-bit (GB)'], 'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'{URL}/data/{CSV_NAME}'}]},
      {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in QA]}]

def page(body, scripts):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(TITLE)} | GreenCube</title>
<meta name="description" content="{esc(DESC)}">
<meta name="theme-color" content="#CFE4EF">
<meta property="og:title" content="{esc(TITLE)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://greencube.app/og.jpg?v=2">
<meta property="og:site_name" content="GreenCube">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}"><link rel="alternate" type="text/markdown" href="/local-ai-index.md">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/general-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/geist-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in LD)}
<style>
{css}
</style>
<link rel="stylesheet" href="/mobile.css">
</head>
<body>
{body}{scripts}
</body>
</html>
'''
h8_ = lambda s: hashlib.sha256(s.encode()).hexdigest()[:8]
SCRIPTS = f'''<script src="/local-ai-index/index-data.js?v={h8_(data)}" defer></script>
<script src="/local-ai-index/index-app.js?v={h8_(app)}" defer></script>
<script src="/src.js" defer></script>
<!-- Cloudflare Web Analytics (no cookies) --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a952881922b046ed9632baede7821ad9"}}'></script><!-- End Cloudflare Web Analytics -->'''

# ---------- open it once and keep what it drew ----------
SKIP = {'live', 'ghost', 'bubFt', 'tip', 'seen', 'bub', 'plot', 'fA', 'fRam', 'fUse', 'fW', 'fMsg', 'fRamL'}
def drawn():
    """{id: what app.js put inside it}. Selects stay empty, app.js fills them"""
    from html.parser import HTMLParser
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        W(page(body, f'<script>{data}</script><script>{app}</script>').replace('href="/fonts/fonts.css"', 'href=""'), d, 'p.html')
        r = subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--disable-extensions', f'--user-data-dir={d}/prof', '--window-size=1280,900', '--virtual-time-budget=4000', '--dump-dom', 'file:///' + os.path.join(d, 'p.html').replace(os.sep, '/')], capture_output=True, timeout=120)
    t = r.stdout.decode('utf-8'); assert '</html>' in t, r.stderr.decode(errors='replace')[-800:]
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
    need = [x for x in ('rows', 'rankL', 'pairs', 'gBars', 'bars', 'ans', 'bTitle', 'topAns', 'jump', 'appBars', 'early') if x not in d]; assert not need, need
    assert 'undefined' not in body and 'NaN' not in body; print('drawn parts kept in the page:', n); return body

# ---------- the table for spreadsheets: the same numbers app.js shows ----------
def table():
    B = io.StringIO(); w = csv.writer(B, lineterminator='\n'); n = 0
    w.writerow(['model', 'maker', 'released', 'memory_gb_4bit', 'score_percent_right', 'score_give_or_take', 'ranked', 'computer', 'tokens_per_second', 'slowest', 'fastest', 'tests', 'main_source'])
    for m in sorted(P['mod'], key=lambda m: (m['q'].get('all', 999), -(m['s'].get('all') or 0), m['n'])):
        head = [m['n'], m['m'], m['d'], m['g'], m['s'].get('all', ''), m.get('se', ''), 'yes' if m['q'].get('all') else 'no']
        for x, z in sorted(m['v'].items(), key=lambda t: -t[1]['t']) or [('', None)]: w.writerow(head + ([x, z['t'], z['lo'], z['hi'], z['n'], z['r'][0][0]] if z else ['', '', '', '', 0, ''])); n += 1
    return B.getvalue(), n

def markdown(d):
    """plain copy for readers and AI tools that don't run scripts"""
    L = [f'# GreenCube Local AI Index ({EDITION} edition)', '', f'> Can I run AI locally? {DESC}', '', f'Published by GreenCube. Updated {EDITION_DATE}. Web page: {URL}. Data: {URL}/data/{CSV_NAME}. Free to quote with a link to the web page.', '', '## Quick answers', '']
    for q, a in QA: L += [f'### {plain(q)}', '', plain(a), '']
    L += ['## The best open models', '', 'Score: share of questions right, averaged over six public tests: ' + fill['BASKET'] + '. A model is ranked when at least two tests were run by somebody other than its maker.', '', '| # | Model | Maker | Score | Give or take | Memory at 4-bit |', '|---|---|---|---|---|---|']
    L += [f"| {m['q']['all']} | {m['n']} | {m['m']} | {pc(m)} | {max(1, round(m['se']))} | {m['g'] + 1:,.0f} GB |" for m in top[:60]]
    L += ['', '## Every computer, and the model to run on it', '', '| Computer | Model | Score | Tokens a second |', '|---|---|---|---|'] + PAIRS(d['pairs'])
    L += ['', '## Big models on big machines (tokens a second, one person)', '', '| Model | Memory at 4-bit | Fastest machines people have timed |', '|---|---|---|']
    L += [f"| {next(m['n'] for m in P['mod'] if m['k'] == b['k'])} | {next(m['g'] for m in P['mod'] if m['k'] == b['k']) + 1:,.0f} GB | " + '; '.join(f"{r[0]}: {r[3]:g}" for r in b['r'][:4]) + ' |' for b in P['big'][:25]]
    L += ['', '## Who ran the speed tests', ''] + [f'- {h}: {n:,} tests, {u}' if u else f'- {h}: {n:,} tests' for h, n, u in hosts[:12]]
    L += ['', '## About GreenCube', '', 'GreenCube is a private local AI assistant for Windows 10 and 11. It runs on your own PC, sets itself up for your hardware, and writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.', '',
          '- Why GreenCube: https://blog.greencube.app/blog/why-greencube', '- Price: https://greencube.app/buy', f'- Methodology: {URL}/methods', '']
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
    low = (pg + data + md + C_).lower(); bad = [w for w in ('llmcheck', 'siliconscore', 'silicon score', 'llm-bench.io', 'artificialanalysis', 'artificial analysis', '—') if w in low]; assert not bad, bad      # sources we may not republish
    W(pg, OUT, 'index.html'); W(data, OUT, 'index-data.js'); W(app, OUT, 'index-app.js'); W(C_, OUT, 'data', CSV_NAME); W(md, ROOT, 'local-ai-index.md')
    print(f'index.html {len(pg.encode()) // 1024} KB, data {len(data.encode()) // 1024} KB, script {len(app) // 1024} KB, CSV {rows} rows, markdown {len(md) // 1024} KB | {M["solid"]} ranked of {len(P["mod"])} models, {len(P["dev"])} computers | GreenCube side-by-side shown: {APP_TEST}')
