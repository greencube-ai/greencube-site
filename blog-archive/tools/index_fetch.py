"""Fetch and clean the outside data for the Local AI Index into blog-archive/data/index_outside.json.

Sources (all public): llama.cpp's community speed scoreboards on GitHub (needs the gh CLI),
the Ollama library's pull counts, Hugging Face's GGUF download counts (last 30 days),
RigBase home-rig results (CC BY 4.0), the Kingy Local AI Scoreboard (CC BY 4.0), LocalScore's
leaderboard, the open models on Artificial Analysis's open-weights page, and Steam's survey
month by month (Wayback Machine copies; months already read are kept).
Run from the site root, once per edition:  python -I blog-archive/tools/index_fetch.py
"""
import csv, datetime, gzip, html, io, json, os, re, subprocess, time, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'blog-archive', 'data', 'index_outside.json')
BOARDS = {15013: 'CUDA', 10879: 'Vulkan', 15021: 'ROCm', 4167: 'Metal', 23313: 'SYCL'}
NUM = re.compile(r'^\s*([\d.]+)\s*±\s*([\d.]+)\s*$')
UA = {'User-Agent': 'Mozilla/5.0 (data refresh)'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode('utf-8')


def board(n):
    d = json.loads(subprocess.run(['gh', 'api', f'repos/ggml-org/llama.cpp/discussions/{n}'], capture_output=True, text=True, encoding='utf-8', check=True).stdout)
    return d['body'], d['updated_at'][:10]


def norm(chip):
    c = re.sub(r'\s+', ' ', chip).strip()
    c = re.sub(r'^(NVIDIA|Nvidia)\s+(GeForce\s+)?', '', c)
    c = re.sub(r'^AMD\s+(Radeon\s+)?', '', c)
    c = re.sub(r'^Radeon\s+(?=RX)', '', c)
    c = re.sub(r'^Intel\s+', 'Intel ', c)
    c = re.sub(r'\bArc(\d)', r'Arc A\1', c)
    c = re.sub(r'x1$', '', c).strip()
    c = re.sub(r'\bSUPER\b', 'Super', c)
    c = re.sub(r'\bAl Max', 'AI Max', c)
    c = re.sub(r'[🟠-🟿]', '', c)               # coloured-square emoji on the Apple board
    c = re.sub(r'\s+[0-9a-f]{7,9}$', '', c).strip()              # trailing commit hash
    c = re.sub(r'\s+', ' ', c).strip()
    return {'VII': 'Radeon VII', 'Pro VII': 'Radeon Pro VII'}.get(c, c)


def kind(c):
    if c.startswith('Apple'): return 'apple'
    if re.search(r'H100|A100|H200|B200|GH200|\bL4\b|L40|\bA10\b|A30|A40|V100|\bT4\b|T10|Tesla|Instinct|\bMI\d|P40|P100|DGX|Quadro|RTX PRO|\d000 Ada|RTX A\d|A[2456]000|Pro W\d|Radeon Pro|\bPro VII|AI Pro|Arc Pro|Titan|Jetson|Thor|Spark|CMP|Max 1100|Flex', c, re.I): return 'pro'
    if re.search(r'Mobile|Laptop|Max-Q|\d{4}M\b|\d{4}M XT|A\d{3}M\b', c): return 'laptop'
    if re.search(r'\b\d{3}M\b|Iris|UHD|HD Graphics|Arc Graphics|iGPU|1[34]0[VT]\b|Radeon Graphics|80[56]0S|Strix|Ryzen|Core Ultra|Lunar|Meteor|Steam Deck', c, re.I): return 'igpu'
    return 'desktop'


def parse_boards():
    rows, dates = [], {}
    for n, be in BOARDS.items():
        body, upd = board(n)
        dates[be] = upd
        section = ''
        for line in body.splitlines():
            h = re.match(r'^\s*(#{2,4}\s*(.+)|<summary>(.+?)</summary>)', line)
            if h:
                section = (h.group(2) or h.group(3)).strip(); continue
            if be == 'Metal':
                if line.count('|') < 8 or 'BW' in line or line.startswith('--'): continue
                c = [x.strip() for x in line.split('|')]
                try: pp, tg = float(c[7]), float(c[8])
                except ValueError: continue
                name = re.sub(r'\[\^\d+\]|✅|❌', '', c[0]).strip()
                rows.append(dict(backend=be, chip=f'Apple {name}', detail=f'{c[2]}-core GPU, {c[1]} GB/s', pp=pp, tg=tg, commit=c[9] if len(c) > 9 else '', fa=False))
                continue
            if be == 'SYCL':
                c = [x.strip() for x in line.strip().strip('|').split('|')]
                if len(c) < 9 or not re.search(r'llama[- ]?2[- ]?7b', c[0], re.I) or 'q4_0' not in c[0].lower() or c[5] != '0': continue
                try: pp, tg = float(c[6]), float(c[7])
                except ValueError: continue
                rows.append(dict(backend=be, chip='Intel ' + c[1].replace('<br>', ' '), detail=c[2].replace('<br>', ' '), pp=pp, tg=tg, commit=c[8], fa=False))
                continue
            if line.count('|') < 3: continue
            cells = [x.strip() for x in line.strip().strip('|').split('|')]
            nums = [(i, NUM.match(x)) for i, x in enumerate(cells)]
            nums = [(i, m) for i, m in nums if m]
            if len(nums) < 2: continue
            fa = bool(re.search(r'with FA|FA enabled', section))
            rest = cells[nums[1][0] + 1:]
            rows.append(dict(backend=be, chip=cells[0], detail=cells[1] if nums[0][0] > 1 else '', pp=float(nums[0][1].group(1)), tg=float(nums[1][1].group(1)), commit=rest[0] if rest else '', fa=fa))
    # clean: no flash attention, one row per chip and backend (fastest answer speed), names normalised
    best = {}
    for r in rows:
        if r['fa'] or '+ FA' in r['chip'] or re.search(r'x[2-9]\b', r['chip']): continue
        r['name'] = norm(r['chip'])
        r['kind'] = kind(r['name'])
        k = (r['backend'], r['name'])
        if k not in best or r['tg'] > best[k]['tg']:
            best[k] = r
    clean = sorted(best.values(), key=lambda r: -r['tg'])
    for r in clean:
        r.pop('fa', None); r.pop('chip', None)
    return clean, dates, len(rows)


def ollama():
    s = get('https://ollama.com/library?sort=popular')
    out = []
    for it in re.findall(r'<li\s+class="flex items-baseline.*?</li>', s, re.S):
        name = re.search(r'href="/library/([^"]+)"', it).group(1)
        p = re.search(r'<span >([\d.]+)([KMB]?)</span>\s*<span class="hidden sm:flex">&nbsp;Pulls', it)
        if not p: continue
        caps = re.findall(r'text-indigo-600[^>]*>([^<]+)<', it)
        sizes = re.findall(r'text-blue-600[^>]*>([^<]+)<', it)
        out.append(dict(model=name, pulls=float(p.group(1)) * {'K': 1e3, 'M': 1e6, 'B': 1e9, '': 1}[p.group(2)], sizes=sizes, caps=caps))
    return out


def hf():
    d = json.loads(get('https://huggingface.co/api/models?filter=gguf&sort=downloads&direction=-1&limit=100'))
    return [dict(id=m['id'], downloads=m.get('downloads', 0), likes=m.get('likes', 0), created=m.get('createdAt', '')[:10]) for m in d]


def get_bytes(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        b = r.read()
    try:
        return gzip.decompress(b)
    except OSError:
        return b


def rigbase():
    """RigBase home-rig results (CC BY 4.0, getrigbase.com): single card, no speculative decoding, llama.cpp."""
    rows = list(csv.DictReader(io.StringIO(get('https://getrigbase.com/data/builds.csv'))))
    out = []
    for x in rows:
        if x.get('status') or not x.get('tps') or x['spec_decode'] not in ('none', ''): continue
        if re.match(r'\s*\d+\s*x', x['gpus']) or 'llama.cpp' not in x['engine'].lower(): continue
        try: tps = float(x['tps'])
        except ValueError: continue
        out.append(dict(model=x['model'], gpu=x['gpus'], vram=x['vram_gb'], quant=x['quant'], engine=x['engine'], tps=tps, page=x['page_url'], checked=x['source_checked_by_rigbase']))
    return out, len(rows)


def kingy():
    """Kingy Local AI Scoreboard (CC BY 4.0): nine practical jobs, hidden checks, three runs each."""
    base = 'https://huggingface.co/datasets/kingy-ai/kingy-local-ai-scoreboard/resolve/main/'
    rows = list(csv.DictReader(io.StringIO(get(base + 'scores.csv'))))
    keep = ('model', 'maker', 'machine', 'chip', 'memory', 'rented', 'compression', 'file_size_gb', 'score', 'lucy_group', 'tokens_per_second', 'tested', 'job_set')
    return [{k: x.get(k, '') for k in keep} for x in rows]


def localscore():
    """LocalScore (a Mozilla Builders project) leaderboard: top results for its 1B, 8B and 14B tests."""
    s = get('https://www.localscore.ai/').replace('<!-- -->', '')
    rows = []
    for m in re.finditer(r'href="/accelerator/(\d+)">([^<]+)</a></div><div class="flex gap-1 items-center sm:text-sm text-xs">(\w+) / (\d+)GB</div>(.*?)(?=href="/accelerator/|$)', s, re.S):
        v = re.findall(r'<div class="sm:text-lg[^"]*">([\d.,]+)</div>', m.group(5))
        if len(v) >= 4:
            rows.append(dict(id=int(m.group(1)), name=html.unescape(m.group(2)).strip(), type=m.group(3), gb=int(m.group(4)),
                             pp=float(v[0].replace(',', '')), tg=float(v[1].replace(',', '')), ttft_ms=float(v[2].replace(',', '')), score=float(v[3].replace(',', ''))))
    # the page lists the boards in order Tiny (1B), Small (8B), Medium (14B); a new board starts when the score stops falling
    board, last = 0, None
    for r in rows:
        if last is not None and r['score'] > last: board += 1
        r['board'] = ['Llama 3.2 1B', 'Llama 3.1 8B', 'Qwen2.5 14B'][min(board, 2)]
        last = r['score']
    return rows


def aa_open():
    """Artificial Analysis open-weights page: the open models it scores on its Intelligence Index (public page data)."""
    s = get('https://artificialanalysis.ai/models/open-source')
    t = ''.join(json.loads('"' + c + '"') for c in re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)', s, re.S))
    out = {}
    for m in re.finditer(r'\{"slug":"([^"]+)","name":"([^"]+)","shortName":"[^"]*","releaseDate":"([^"]*)","intelligenceIndex":([\d.]+),"progressIndex":([\d.]+|null),"release":\{[^}]*\},"openSourceCategorization":"([^"]+)"\}', t):
        if m.group(6) != 'proprietary':
            out[m.group(1)] = dict(slug=m.group(1), name=m.group(2), date=m.group(3), ii=round(float(m.group(4)), 1), licence=m.group(6))
    i = t.find('"initialModels":')   # the chart's models: all open weights, with sizes
    if i >= 0:
        arr, _ = json.JSONDecoder().raw_decode(t, i + len('"initialModels":'))
        for m in arr:
            if m.get('intelligenceIndex') is None: continue
            o = out.setdefault(m['slug'], dict(slug=m['slug'], name=m['name'], date=m.get('releaseDate', ''), ii=round(m['intelligenceIndex'], 1), licence='open weights'))
            o.update(params=m.get('parameters'), active=m.get('inferenceParametersActiveBillions'))
    return sorted(out.values(), key=lambda x: -x['ii'])


STEAM_PAGE = 'store.steampowered.com/hwsurvey/Steam-Hardware-Software-Survey-Welcome-to-Steam'


def steam_month(s):
    m = re.search(r'Survey: (\w+ \d{4})', s)
    cats = {}
    for blk in re.split(r'<div class="stats_row row_\d" id="cat\d+_stats_row"', s)[1:]:
        name = re.search(r'stats_col_left">([^<]+)<', blk).group(1).strip()
        if name in ('System RAM', 'VRAM'):
            cats[name] = {k.strip(): float(v) for k, v in re.findall(r'stats_col_mid data_row"><nobr>(?:<strong>)?([^<]+?)(?:</strong>)?</nobr></div>\s*<div class="stats_col_right data_row">(?:<strong>)?([\d.]+)%', blk)}
    return (m.group(1) if m else None), cats


def steam_history(old, months=14):
    """Steam survey (all platforms) month by month, from Wayback Machine copies of the summary page. Keeps months already read."""
    hist = dict(old or {})
    today = datetime.date.today()
    for back in range(months, -1, -1):
        y, mo = divmod(today.year * 12 + today.month - 1 - back, 12)
        py, pm = divmod(y * 12 + mo - 1, 12)   # a copy from later in the month shows the month before
        if datetime.date(py, pm + 1, 1).strftime('%B %Y') in hist: continue
        for day in ('20', '28', '08'):
            try:
                a = json.loads(get(f'http://archive.org/wayback/available?url={STEAM_PAGE}&timestamp={y}{mo + 1:02d}{day}'))
                snap = a['archived_snapshots'].get('closest')
                if not snap: continue
                url = snap['url'].replace('/https', 'id_/https', 1)
                month, cats = steam_month(get_bytes(url).decode('utf-8', 'replace'))
                time.sleep(6)
                if month and len(cats) == 2:
                    hist.setdefault(month, cats)
                    break
            except Exception as e:  # rate limit or a bad copy: try the next day, keep what we have
                print('steam', y, mo + 1, day, e)
                time.sleep(20)
    return hist


def steam_cards():
    """Steam survey video card page: every card's share for the last five months (all platforms)."""
    s = get_bytes('https://store.steampowered.com/hwsurvey/videocard/').decode('utf-8', 'replace')
    seg = s[s.find('ALL VIDEO CARDS'):]
    months = re.findall(r'>([A-Z]{3})<', seg[:600])[:5]
    parts = [p.strip() for p in re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '|', seg))).split('|')]
    parts = [p for p in parts if p]
    rows, k = [], 1 + len(months)
    while k + 5 < len(parts):
        vals = parts[k + 1:k + 6]
        if not all(re.fullmatch(r'[\d.]+%', v) for v in vals): break
        rows.append(dict(name=parts[k], shares=[float(v[:-1]) for v in vals]))
        k += 6 + (1 if k + 6 < len(parts) and re.fullmatch(r'[+-]?[\d.]+%', parts[k + 6]) else 0)
    return dict(months=months, rows=rows)


if __name__ == '__main__':
    old = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    gpus, dates, raw = parse_boards()
    rig, rig_raw = rigbase()
    data = dict(fetched=str(datetime.date.today()), gpus=gpus, board_updated=dates, board_raw_rows=raw, ollama=ollama(), hf=hf(),
                rigbase=rig, rigbase_rows=rig_raw, kingy=kingy(), localscore=localscore(), aa_open=aa_open(), steam=steam_history(old.get('steam')), steam_cards=steam_cards())
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    from collections import Counter
    print(f'{len(gpus)} GPU rows (from {raw} raw), by backend {dict(Counter(g["backend"] for g in gpus))}, by kind {dict(Counter(g["kind"] for g in gpus))}; ollama {len(data["ollama"])}; hf {len(data["hf"])}')
    print(f'rigbase {len(rig)} of {rig_raw}; kingy {len(data["kingy"])}; localscore {len(data["localscore"])} {dict(Counter(r["board"] for r in data["localscore"]))}; aa_open {len(data["aa_open"])}; steam months {len(data["steam"])}; steam cards {len(data["steam_cards"]["rows"])}')
