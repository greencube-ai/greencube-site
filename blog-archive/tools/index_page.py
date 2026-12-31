"""Build the four pages under the GreenCube Local AI Index (hardware, models, long-chats, methods) and the CSV of our own
measurements. The main page comes from index_home.py. Both use the same frame, drawings and styles (index_parts.py,
blog-archive/index-home/style.css); pages.css and pages.js there hold what only these four pages need.

    python -I blog-archive/tools/index_page.py

Our numbers come from blog-archive/data/pcs.json (the file the blog's PC pages use), so a number changes here and on the
blog at once. Scores and long-chat speeds come from index-home/page.json, the main page's own data. Outside numbers are in
blog-archive/data/index_outside.json (index_fetch.py) or typed in below, each with its source link.
"""
import csv, html, io, json, os, re, statistics, sys

sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import index_parts as parts

ROOT = parts.ROOT; OUT = os.path.join(ROOT, 'local-ai-index')
EDITION, EDITION_DATE = 'December 2026', '2026-12-08'
UPDATED, UPDATED_HUMAN = '2026-12-31', '31 December 2026'   # the day these pages last changed: set it when publishing
CSV_NAME = 'local-ai-index-2026-12.csv'          # our own measurements
CSV_ALL = 'local-ai-index-2026-12-all.csv'       # every model and computer, written by index_home.py
URL = 'https://greencube.app/local-ai-index'
CITE = f'Local AI Index. GreenCube, 2026. {URL}'
esc = html.escape


def load(*p): return json.load(open(os.path.join(ROOT, 'blog-archive', *p), encoding='utf-8'))
def link(url, text, more=''): return f'<a href="{url}" rel="noopener{more}">{text}</a>'
def rng(a, b, unit=''):
    f = lambda x: (f'{x:.1f}'.rstrip('0').rstrip('.') if isinstance(x, float) else str(x))
    return (f(a) if a == b else f'{f(a)}–{f(b)}') + unit


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def day(d, short=False):
    """2026-12-08 -> 8 December 2026, or 8 Dec for a table"""
    y, m, d = d.split('-'); m = MONTHS[int(m) - 1]
    return f'{int(d)}&nbsp;{m[:3]}' if short else f'{int(d)} {m} {y}'


# ================= our own measurements =================
D = load('data', 'pcs.json'); ENG, PCS = D['engines'], D['pcs']; N_PCS = len(PCS)
METHOD = {'app': 'real chats (app log)', 'app-test': "the app's speed test", 'bench': 'fixed benchmark prompt', 'picture': 'timed picture'}
ON = {'card': 'graphics card', 'cpu': 'processor only', 'split': 'card + processor', 'chip': 'built-in graphics'}


def pc_name(p):
    if p['kind'] == 'laptop': return f"{p['ram']} GB laptop", f"{p.get('chip', p['gpu'])}, no graphics card"
    return p['gpu'], f"{p['vram']} GB graphics card, {p['ram']} GB RAM"


def pick(p, engine, on, order=('app', 'bench', 'app-test')):
    runs = [r for r in p['runs'] if r.get('engine') == engine and r.get('on') == on and not r.get('second')]
    return next((r for m in order for r in runs if r['method'] == m), None)


speed, pairs, pics, reads, pic_cpu = [], [], [], [], None
for p in PCS:
    name, sub = pc_name(p); laptop = p['kind'] == 'laptop'
    r = pick(p, 'e2b', 'cpu') if laptop else pick(p, 'e4b', 'card') or pick(p, 'e4b', 'split')
    if r: speed.append(dict(name=name, sub=sub, lo=r['writes'][0], hi=r['writes'][1], eng=ENG[r['engine']]['name'], on=ON[r['on']], method=METHOD[r['method']], date=r['date'], approx=r.get('approx')))
    for m in () if laptop else ('app-test', 'bench'):       # the same AI on the card and on the processor of one PC
        c, u = (next((r for r in p['runs'] if r.get('engine') == 'e4b' and r.get('on') == on and r['method'] == m), None) for on in ('card', 'cpu'))
        if c and u: pairs.append(dict(name=p['gpu'], cpu=u['writes'][1], card=c['writes'][1], method=METHOD[m], date=c['date'])); break
    r = next((r for r in p['runs'] if r.get('reads') and not r.get('second') and r.get('on') in ('card', 'split', 'cpu') and r['method'] in ('app', 'bench') and (laptop or r.get('engine') == 'e4b' and r['on'] != 'cpu')), None)
    if r: reads.append(dict(name=name, eng=ENG[r['engine']]['name'], lo=r['reads'][0], hi=r['reads'][1], cpu=r['on'] == 'cpu'))
    for r in p['runs']:
        if r.get('method') != 'picture': continue
        x = dict(name=name, sub=sub if r['on'] == 'card' else 'built-in graphics', lo=r['picture'][0], hi=r['picture'][1], first=r.get('first'), date=r['date'], chip=r['on'] != 'card')
        if r['on'] == 'cpu': pic_cpu = x
        else: pics.append(x)
speed.sort(key=lambda x: -x['hi']); pairs.sort(key=lambda x: -x['card'] / x['cpu']); pics.sort(key=lambda x: x['hi']); reads.sort(key=lambda x: -x['hi'])
ours = {s['name']: s for s in speed}; r3060 = ours['RTX 3060']
lap16, lap8 = (next(s for s in speed if s['name'].startswith(n)) for n in ('16 GB', '8 GB'))


def write_csv():
    cols = ['pc', 'kind', 'graphics', 'vram_gb', 'ram_gb', 'processor', 'memory_bandwidth_gbs', 'ai_model', 'model_file_gb', 'ran_on',
            'writes_tok_s_low', 'writes_tok_s_high', 'reads_tok_s_low', 'reads_tok_s_high', 'picture_s_low', 'picture_s_high', 'first_picture_s',
            'measured_with', 'app_version', 'date', 'notes']
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n'); w.writerow(cols); n = 0
    for p in PCS:
        for r in p['runs']:
            e = ENG.get(r.get('engine'), {})
            notes = '; '.join(x for x in ['approximate' if r.get('approx') else '', 'shorter answers' if r.get('short') else '', 'second sample' if r.get('second') else '',
                                          f"crashed at a {r['crash']}-token window" if r.get('crash') else ''] if x)
            w.writerow([p['id'], p['kind'], p.get('chip') or p['gpu'], p['vram'], p['ram'], p.get('cpu', ''), p.get('bw') or '',
                        e.get('name', 'Z-Image Turbo (512x512, 8 steps)' if r['method'] == 'picture' else ''), e.get('gb', ''), ON.get(r['on'], r['on']),
                        *(r.get('writes') or ['', '']), *(r.get('reads') or ['', '']), *(r.get('picture') or ['', '']), r.get('first', ''), METHOD[r['method']], r.get('v', ''), r['date'], notes]); n += 1
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    open(os.path.join(OUT, 'data', CSV_NAME), 'w', encoding='utf-8', newline='').write(buf.getvalue())
    return n


N_ROWS = write_csv(); DATES = sorted(r['date'] for p in PCS for r in p['runs'])

# ================= the main page's own numbers: scores, and speeds in short and long chats =================
IDX = load('index-home', 'page.json'); IM = IDX['meta']; NMOD = len(IDX['mod']) + len(IDX.get('more', []))   # 'more': models that need special software
RANKED = sorted((m for m in IDX['mod'] if 'all' in m['q']), key=lambda m: m['q']['all'])
def need(m): return m['g'] + 1                    # GB: the 4-bit file plus 1, as on the main page
def pct(m): return f"{int(m['s']['all'] + .5)}%"
# every model with a score, by score; the unsure ones are marked early and the maker-only ones say so; neither has a rank number
SCORED = sorted((m for m in IDX['mod'] if m['s'].get('all') is not None), key=lambda m: (m.get('own1', 0), -m['s']['all'], m['q'].get('all', 999)))
def fit(gb): return [m for m in RANKED if need(m) <= gb]
SH8 = next(m for m in RANKED if m.get('sp', 0) >= 19 and need(m) <= 8 + 32 - 6)  # the best one that shares an 8 GB card with 32 GB of RAM and still runs well, the main page's rule
BASKET = ', '.join(f'{b} ({a.lower()})' for a, b, _ in IM['basket'][:-1]) + f" and {IM['basket'][-1][1]} ({IM['basket'][-1][0].lower()})"
LIC = {'apache-2.0': 'Apache 2.0', 'mit': 'MIT', 'gemma': 'Gemma licence', 'llama3': 'Llama 3 licence', 'llama3.1': 'Llama 3.1 licence', 'llama3.2': 'Llama 3.2 licence', 'llama3.3': 'Llama 3.3 licence', 'cc-by-nc-4.0': 'CC BY-NC 4.0', 'cc-by-nc-sa-4.0': 'CC BY-NC-SA 4.0', 'cc-by-sa-4.0': 'CC BY-SA 4.0', 'llama2': 'Llama 2 licence', 'agpl-3.0': 'AGPL 3.0', 'wtfpl': 'WTFPL', 'openrail': 'OpenRAIL', 'bigcode-openrail-m': 'BigCode OpenRAIL-M', 'apple-amlr': 'Apple research licence'}
def licence(m): return LIC.get(m['lic'], 'own licence')
KINDS = {d['n']: d['k'] for d in IDX['dev']}
# t = the middle of the tests in short chats, l = the middle of at least two tests at 32,000 tokens or more
LONG = [dict(dev=d.replace('Apple ', ''), kind=KINDS[d], mod=m['n'], t=v['t'], l=v['l'], n=v['n']) for m in IDX['mod'] for d, v in m['v'].items() if v.get('l') and v['n'] >= 5]
KEPT = statistics.median(x['l'] / x['t'] for x in LONG)

# ================= outside numbers =================
OD = load('data', 'index_outside.json'); REP = load('data', 'index_reports.json'); READ = day(OD['fetched'])
KIND = {'desktop': 'Desktop card', 'laptop': 'Laptop card', 'igpu': 'Built-in graphics', 'apple': 'Apple chip', 'pro': 'Workstation card'}
BOARDS = {'CUDA': 15013, 'Vulkan': 10879, 'ROCm': 15021, 'Metal': 4167, 'SYCL': 23313}
BOARD_LINKS = ', '.join(link(f'https://github.com/ggml-org/llama.cpp/discussions/{n}', b) for b, n in BOARDS.items())
chip = {}                                         # one row per chip: its fastest backend for answers, and that backend's reading speed
for g in OD['gpus']:
    if g['name'] not in chip or g['tg'] > chip[g['name']]['tg']: chip[g['name']] = g
GPUS = sorted(chip.values(), key=lambda g: -g['tg']); N_GPU = len(GPUS)
TOP = next(g for g in GPUS if g['kind'] == 'desktop')
ARENA = [('Gemma 4 31B', 82), ('Gemma 4 26B A4B', 131), ('gpt-oss 120B', 193), ('Llama 4 Maverick', 226), ('gpt-oss 20B', 247)]   # Spanish text board, 20 Nov 2026
AA = 'https://artificialanalysis.ai/'
WRITES = [('Gemma 4 31B', 39, 39), ('Qwen3.5 27B', 98, 98), ('LFM3 1.7B', 172, 172), ('Qwen3.5 small models', 240, 390)]   # million tokens to finish the same test
WRITES_SRC = ', '.join([link(AA + 'articles/gemma-4-everything-you-need-to-know', 'Gemma 4 and Qwen3.5 27B'), link(AA + 'models/lfm3-1-7b', 'LFM3'), link(AA + 'articles/qwen3-5-small-models', 'small Qwen3.5')])
# energy: RTX 4060 Ti, Ollama (FH Aachen study): joules per token with thinking off, tokens a second; then joules per answer, thinking off and on
ENERGY = [('Qwen2.5 0.5B', 0.275, 329.0), ('TinyLlama 1.1B', 0.323, 325.1), ('Gemma 3 1B', 0.537, 206.8), ('DeepSeek-R1 1.5B', 0.611, 213.5), ('Qwen3.5 0.8B', 0.621, 169.6), ('Llama 3.2 1B', 0.647, 173.9), ('Granite 3.1 2B', 0.928, 135.9),
          ('Gemma 2 2B', 0.969, 131.2), ('Gemma 4 E2B', 0.992, 129.0), ('Qwen2.5 3B', 1.173, 115.4), ('Phi-3 mini', 1.196, 103.4), ('Llama 3.2 3B', 1.204, 112.9), ('Phi-4 mini 3.8B', 1.45, 93.7),
          ('Gemma 3 4B', 1.529, 81.2), ('Qwen3.5 4B', 1.866, 69.3), ('Mistral 7B', 2.36, 57.1), ('DeepSeek-R1 7B', 2.438, 57.9), ('Qwen2.5 7B', 2.478, 57.5)]
THINK = [('Qwen3.5 0.8B', 319.31, 2244.17), ('DeepSeek-R1 1.5B', 156.92, 621.27), ('Qwen3.5 4B', 878.74, 3589.98), ('DeepSeek-R1 7B', 747.73, 1838.71), ('Gemma 4 E2B', 539.32, 908.24)]
KWH = 18.2                                        # US cents per kWh, EIA 2026 average (the price XDA used)
def cents(j): return j * 1e6 / 3.6e6 * KWH        # joules a token -> US cents for a million tokens
STUDY = link('https://arxiv.org/abs/2608.00008', 'FH Aachen study (CC BY 4.0)'); XDA = link('https://www.xda-developers.com/', 'XDA Developers')

# ================= charts: the same bars as on the main page =================
C_CARD, C_CPU, C_LONG = '#6B8E3D', '#4F7CC4', '#D0703F'   # checked as a set for colour-blind readers


def width(v, vmax): return f'calc((100% - var(--tail))*{v / vmax:.4f})'
def label(name, sub=''): return f'<span class="lb"><b>{esc(name)}</b>' + (f'<small>{sub}</small>' if sub else '') + '</span>'
def tipa(tip): return f' tabindex="0" data-tip="{esc(tip)}"' if tip else ''
def small(t): return f'<small>{t}</small>' if t else ''


def bar(name, sub, v, vmax, text, lo=None, c=C_CARD, tip='', side='', cls=''):
    """One bar. With lo, the part up to lo is solid and the rest light. side = small words after the number."""
    parts_ = f'<i style="flex:{lo};background:{c}"></i><i style="flex:{v - lo};background:color-mix(in srgb,{c} 42%,#fff)"></i>' if lo is not None and lo < v else f'<i style="flex:1;background:{c}"></i>'
    drawn = f'<u style="width:{width(v, vmax)}">{parts_}</u><b>{text}</b>' if v else f'<b class="off">{text}</b>'
    return f'<div class="hb sc {cls}"{tipa(tip)}>{label(name, sub)}<span class="b">{drawn}{small(side)}</span></div>'


def twin(name, sub, vals, vmax, tip=''):
    """Two bars for one row. vals: (value, colour, text, small words)."""
    b = ''.join(f'<span><i style="width:{width(v, vmax)};background:{c}"></i><b>{t}</b>{small(s)}</span>' for v, c, t, s in vals)
    return f'<div class="hb sc tw"{tipa(tip)}>{label(name, sub)}<span class="b">{b}</span></div>'


def room(tail): return f' style="--t:{tail}px;--p:{64 if tail > 120 else tail}px"'   # for the words after the longest bar; on a phone, long words go under it
def bars(rows, first=0, tail=64, what='rows'):
    """first = how many to show before the button."""
    if not first or len(rows) <= first + 2: return f'<div class="bars"{room(tail)}>{"".join(rows)}</div>'
    return f'<div class="bars"{room(tail)}>{"".join(rows[:first])}<div class="rest" hidden>{"".join(rows[first:])}</div></div><button class="txtbtn" type="button" data-rest>Show all {len(rows)} {what}</button>'


def key(*items): return '<div class="key flat">' + ''.join(f'<span><i class="d sq" style="background:{c}"></i>{t}</span>' for c, t in items) + '</div>'
def tabs(what, panels):
    """panels: (button, html). The first one shows."""
    buttons = ''.join(f'<button type="button" class="one" aria-pressed="{"false" if i else "true"}">{t}</button>' for i, (t, _) in enumerate(panels))
    return f'<div class="tabs"><div class="kinds" role="group" aria-label="{what}">{buttons}</div>' + ''.join(f'<div class="pane"{" hidden" if i else ""}>{h}</div>' for i, (_, h) in enumerate(panels)) + '</div>'
def table(heads, rows):
    """On a phone each row of a wide table becomes a small card, with the column names from data-l."""
    wide = ' wide' if len(heads) > 2 and heads[0] != 'Month' else ''
    body = ''.join('<tr>' + ''.join(f'<td data-l="{h}">{c}</td>' for h, c in zip(heads, r)) + '</tr>' for r in rows)
    return f'<div class="sheet pad"><table class="t{wide}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in heads) + f'</tr></thead><tbody>{body}</tbody></table></div>'
def fold(title, h): return f'<details class="own"><summary>{title}</summary>{h}</details>'
def note(h): return f'<p class="note">{h}</p>'


def board(rows, title, find, groups, what, switch=(), vmax=0):
    """The big list at the top of a page: search, a group filter and, for two measures, a switch.
    rows: n name, sub, k groups it is in, v values, t texts, tip, and maybe c colour, rk fixed rank"""
    top = vmax or max(r['v'][0] for r in rows); out = ''
    for i, r in enumerate(rows):
        data = ''.join(f' data-v{j}="{v:.2f}" data-t{j}="{t}"' for j, (v, t) in enumerate(zip(r['v'], r['t']))) + (f' data-rk="{r["rk"]}"' if 'rk' in r else '')
        out += (f'<div class="hb sc gl" data-k="{r["k"]}" data-n="{esc(r["n"].lower())}"{data}{tipa(r["tip"])}{" hidden" if i >= 15 else ""}><span class="rn num">{r.get("rk", i + 1)}</span>{label(r["n"], r["sub"])}'
                f'<span class="b"><i style="width:{width(r["v"][0], top)};background:{r.get("c", C_CARD)}"></i><b>{r["t"][0]}</b></span></div>')
    seg = '<div class="seg" role="group" aria-label="What to compare">' + ''.join(f'<button type="button" aria-pressed="{"false" if i else "true"}">{t}</button>' for i, t in enumerate(switch)) + '</div>' if switch else ''
    return (f'<div class="sheet glb" data-max="{vmax}"><div class="bar"><h2>{title}</h2>{seg}<label class="fld">Show<select>' + ''.join(f'<option value="{k}">{t}</option>' for k, t in groups) + '</select></label>'
            f'<label class="fld find">{find[0]}<input type="search" placeholder="{find[1]}" autocomplete="off"></label></div><div class="bars"{room(64)}>{out}</div>'
            f'<p class="none" hidden>No match. Try a shorter name.</p><button class="more" type="button" data-what="{what}">Show all {len(rows)} {what}</button></div>')


# ================= hardware =================
def mine(processor): return C_CPU if processor else C_CARD
def gpu_short(n):
    n = re.sub(r'^(NVIDIA|Nvidia)\s+(GeForce\s+)?|^AMD\s+(Radeon\s+)?(?=RX)', '', n.strip())
    n = re.sub(r'\s*\([^)]*\)|,? 6,144-core Blackwell GPU|\s+\d+\s?GB$', '', n)
    if n.strip() in ('None', ''): return 'No graphics card'
    return re.sub(r'^AMD Radeon (?=8060S|890M|780M)', 'Radeon ', n.replace('SUPER', 'Super')).strip()
def steam_key(n):
    n = re.sub(r'^(NVIDIA|Nvidia)\s+(GeForce\s+)?|^AMD\s+(Radeon\s+)?(?=RX)', '', re.sub(r'\((?:R|TM)\)', '', n)).strip()
    return re.sub(r'\s+', ' ', n.replace('SUPER', 'Super').replace('Laptop GPU', 'Laptop'))
def best_by(rows, name, field):
    """the best result of each chip, fastest first"""
    out = {}
    for x in rows:
        n = gpu_short(x[name])
        if n not in out or x[field] > out[n][field]: out[n] = x
    return out


gpu_board = board([dict(n=g['name'], sub=KIND[g['kind']], k=g['kind'] + ('' if g['kind'] == 'pro' else ' home'), v=[g['tg'], g['pp']], t=[f"{g['tg']:.0f}", f"{g['pp']:,.0f}"],
                        tip=f"<b>{esc(g['name'])}</b><br>{KIND[g['kind']]}{', ' + esc(g['detail']) if g['detail'] else ''}<br>Writes <b>{g['tg']:.0f}</b> tokens a second<br>Reads <b>{g['pp']:,.0f}</b> tokens a second<br>llama.cpp {g['backend']}, build {esc(g['commit'] or 'not stated')}") for g in GPUS],
                  'Fastest first, in tokens a second', ('Find your card', 'RTX 3060, 780M, M4'),
                  [('all', 'Everything'), ('home', 'Home PCs and Macs'), ('desktop', 'Desktop cards'), ('laptop', 'Laptop cards'), ('igpu', 'Built-in graphics'), ('apple', 'Apple chips'), ('pro', 'Workstation cards')],
                  'cards and chips', ('Writing speed', 'Reading speed'))

common, missing = [], 0
for r in OD['steam_cards']['rows'][:30]:
    k = steam_key(r['name']); g = chip.get(k) or chip.get(k.replace(' Laptop', ' Mobile')); o = ours.get(k); missing += not g
    common.append(bar(k, f"{r['shares'][-1]:.1f}% of Steam PCs", g['tg'] if g else 0, 200, f"{g['tg']:.0f}" if g else 'No public test yet', side=f"{'about ' if o['approx'] else ''}{rng(o['lo'], o['hi'])} on our PC" if o else ''))

OWN_KEY = key((C_CARD, 'Graphics card'), (C_CPU, 'Processor only'))
own_speed = bars([bar(s['name'], s['eng'].split(' (')[0] + (', card and processor' if '+' in s['on'] else ''), s['hi'], 80, ('about ' if s['approx'] else '') + rng(s['lo'], s['hi']), s['lo'], mine(s['on'] == 'processor only'),
                      f"<b>{esc(s['name'])}</b><br>{esc(s['sub'])}<br>{esc(s['eng'])} on the {esc(s['on'])}<br><b>{rng(s['lo'], s['hi'])} tokens a second</b><br>{esc(s['method'])}, {day(s['date'])}") for s in speed], tail=90)
own_pairs = bars([twin(x['name'], f"{x['card'] / x['cpu']:.1f} times faster", [(x['cpu'], C_CPU, f"{x['cpu']:g}", ''), (x['card'], C_CARD, f"{x['card']:g}", '')], 80,
                       f"<b>{esc(x['name'])}</b><br>Processor only: {x['cpu']:g}<br>Graphics card: {x['card']:g}<br>Cube 4B, {esc(x['method'])}, {day(x['date'])}") for x in pairs])
own_reads = bars([bar(x['name'], x['eng'].split(' (')[0], x['hi'], reads[0]['hi'], rng(x['lo'], x['hi']), x['lo'], mine(x['cpu'])) for x in reads], tail=110)
own_table = table(['PC', 'Hardware', 'AI model', 'Ran on', 'Tokens a second', 'Measured with', 'Date'],
                  [[f"<b>{esc(s['name'])}</b>", esc(s['sub']), esc(s['eng']), esc(s['on']), ('about ' if s['approx'] else '') + rng(s['lo'], s['hi']), esc(s['method']), day(s['date'], True)] for s in speed])
fits_table = table(['Model', 'File', 'What we saw'], [
    ['<b>Cube 2B</b> (Gemma 4 E2B)', f"{ENG['e2b']['gb']} GB", f"Runs on an 8 GB laptop with no graphics card ({rng(lap8['lo'], lap8['hi'])} tokens a second) and on a 16 GB one ({rng(lap16['lo'], lap16['hi'])})."],
    ['<b>Cube 4B</b> (Gemma 4 E4B)', f"{ENG['e4b']['gb']} GB", 'Fits every graphics card we measured from 6 GB up. On a 4 GB card it splits between the card and the processor, at about 20 tokens a second.'],
    ['<b>Cube 12B</b> (Gemma 4 12B)', f"{ENG['12b']['gb']} GB", 'Ran on an 8 GB RX 5700 XT at 20 to 36 tokens a second, and crashed when we raised its chat memory to 8,192 tokens.']])

rig_tabs, N_RIG = [], 0
for m in ('gpt-oss 20B', 'Qwen3.5 9B', 'Gemma 4 12B', 'Llama 3.2 3B'):
    best = sorted(best_by([x for x in OD['rigbase'] if x['model'] == m], 'gpu', 'tps').items(), key=lambda t: -t[1]['tps'])
    if not best: continue
    N_RIG += len(best)
    rig_tabs.append((m, key((C_CARD, 'PC'), (C_CPU, 'Apple chip')) + bars([bar(n, esc(re.split(r' \(|, ', x['quant'] or '')[0][:28]), x['tps'], best[0][1]['tps'], f"{x['tps']:.0f}", c=mine(x['gpu'].startswith('Apple')),
        tip=f"<b>{esc(n)}</b><br>{esc(m)}, {esc(x['quant'] or 'compression not stated')}<br><b>{x['tps']:.0f} tokens a second</b><br>{esc(x['engine'])}. Checked by RigBase: {esc(x['checked'] or 'no')}") for n, x in best], 12, what='results')))
ls_tabs = []
def home_card(n): return re.search(r'RTX \d0[5-9]0|RTX 20|RTX 30|RTX 40|RTX 50', n) and not re.search(r'PRO|Ada|A\d000|Quadro', n)
for m in ('Llama 3.1 8B', 'Llama 3.2 1B', 'Qwen2.5 14B'):
    best = sorted(best_by([x for x in OD['localscore'] if x['board'] == m], 'name', 'score').items(), key=lambda t: -t[1]['tg'])
    ls_tabs.append((m, key((C_CARD, 'Home graphics card'), (C_CPU, 'Workstation or server card')) + bars([bar(n, f"{x['gb']} GB", x['tg'], best[0][1]['tg'], f"{x['tg']:.0f}", c=mine(not home_card(x['name'])),
        tip=f"<b>{esc(n)}</b> ({x['gb']} GB)<br>Writes <b>{x['tg']:g}</b> tokens a second<br>Reads {x['pp']:,.0f}<br>First word after {x['ttft_ms']:,.0f} ms") for n, x in best], 12, what='results')))


def report_table(kind):
    maker = kind == 'maker'; rows = [r for r in REP['rows'] if r['kind'] == kind]
    extra = lambda r, k, pre='': f' <small>{pre}{esc(r[k])}</small>' if r.get(k) else ''
    return table(['PC', 'Model', 'Engine', 'Tokens a second'] + (['Plain llama.cpp, or before'] if maker else []) + ['Post'],
                 [[f"<b>{esc(r['hw'])}</b>", esc(r['model']) + extra(r, 'quant'), esc(r['engine']), f"<b>{esc(r['tg'])}</b>" + extra(r, 'pp', 'reading ') + extra(r, 'ctx')] + ([esc(r.get('base', ''))] if maker else [])
                  + [link(esc(r['url']), f"X,&nbsp;{day(r['date'], True)}", ' nofollow')] for r in rows])


SH = OD['steam']; SH_KEYS = sorted(SH, key=lambda m: (int(m.split()[1]), MONTHS.index(m.split()[0])))
def gbnum(k):
    m = re.match(r'(Less than )?(\d+(?:\.\d+)?) ?(MB|GB)', k)
    if not m: return None
    v = float(m[2]) / (1024 if m[3] == 'MB' else 1)
    return v - 0.5 if m[1] else v
def steam(cat, groups): return [(name, [sum(v for k, v in SH[mo][cat].items() if gbnum(k) is not None and lo <= gbnum(k) <= hi) for mo in SH_KEYS]) for name, lo, hi in groups]
RAM = steam('System RAM', [('8 GB or less', 0, 8), ('12 to 16 GB', 9, 16), ('24 GB or more', 17, 9999)])
VRAM = steam('VRAM', [('8 GB or less', 0, 8), ('10 to 12 GB', 9, 12), ('16 GB or more', 13, 9999)])
def steam_bars(S): return bars([bar(n, '', v[-1], 70, f'{v[-1]:.0f}%') for n, v in S], tail=54)
def steam_table(S): return table(['Month'] + [n for n, _ in S], [[m] + [f'{v[i]:.1f}%' for _, v in S] for i, m in enumerate(SH_KEYS)])


HARDWARE = dict(
    title='Local LLM speed by graphics card and laptop | Local AI Index', desc=f'How fast {N_GPU} graphics cards and chips run AI on the same test, plus our own speeds on {N_PCS} real home PCs, from laptops with no graphics card to gaming PCs.',
    h1='How fast is AI on <em>your graphics card?</em>', lead=f'The same AI model and the same test on {N_GPU} graphics cards and chips. Below it, the speeds we measured ourselves on {N_PCS} PCs people use every day.',
    say=f"The {TOP['name']} is the fastest card for a home PC. It writes <b>{TOP['tg']:.0f} tokens a second</b>, and an RTX 3060 writes {chip['RTX 3060']['tg']:.0f}. You read about 5. A token is about three quarters of a word.",
    board=gpu_board, under=note(f"This is llama.cpp’s standard test with Llama 2 7B, an older and small model, so use it to compare cards. Real chats are slower. The RTX 3060 gets {chip['RTX 3060']['tg']:.0f} here, and it wrote {rng(r3060['lo'], r3060['hi'])} tokens a second in real chats with a 4B model on our own PC.")
    + fold('Where these numbers come from', f"<p>From the llama.cpp community scoreboards on GitHub ({BOARD_LINKS}), read {READ}. Owners post their results and the people who run the boards check them. Each card is shown with its fastest software, with flash attention off. Writing is the 128-token test and reading is the 512-token test. The driver, the system and the speed of your memory change the result for the same card.</p>"),
    secs=[
        ('common', 'Cards people own', '#CFE2F3', 'The cards people own most', f'The {len(common)} most common graphics cards on Steam, with their speed on the same test. {missing} of them have no public result yet.',
         bars(common, 12, 170, 'cards') + note(f"Shares from {link('https://store.steampowered.com/hwsurvey/videocard/', 'Steam’s survey')}, {OD['steam_cards']['months'][-1].title()} 2026. Where we measured the same card ourselves, our number is next to the bar. It’s with a newer 4B model, so don’t compare it with the bar.")),
        ('speed', 'Our own PCs', '#DCE7C5', f'What we measured on {N_PCS} everyday PCs', f'PCs people own and use. The desktops ran Cube 4B (Gemma 4 E4B) on the graphics card, and the laptops ran Cube 2B (Gemma 4 E2B) on the processor. {sum("real chats" in s["method"] for s in speed)} of the numbers come from real chats and the rest from a test we repeat.',
         tabs('What to show', [('Writing speed', OWN_KEY + own_speed), ('Card or processor', OWN_KEY + own_pairs), ('Reading your message', OWN_KEY + own_reads)])
         + note('Tokens a second. The solid part is the slow end of what we saw and the light part is the fast end. People read about 4 words a second (' + link('https://doi.org/10.1016/j.jml.2019.104047', 'Brysbaert, 2019') + '), roughly 5 tokens.')
         + fold('Every PC in a table, and what fits on each', own_table + fits_table)),
        ('rigs', 'Newer models', '#FBEDC0', 'The same cards with newer models', 'Results people published for one graphics card or chip. The fastest one for each is shown.',
         tabs('AI model', rig_tabs)
         + note(f"Tokens a second, from {link('https://getrigbase.com', 'RigBase')} (CC BY 4.0), read {READ}. We kept {N_RIG} llama.cpp results without guessing ahead, out of {OD['rigbase_rows']:,}. Settings differ from one to the next, so a small gap means nothing.")
         + fold('Top results on LocalScore', tabs('AI model', ls_tabs)
                + note(f"Tokens a second, from {link('https://www.localscore.ai', 'LocalScore')}, an open test by Mozilla Builders, read {READ}. It only lists its top results, so most of them are expensive cards. Each bar is one run, and one slow setup can land low, like the RTX 5090 here."))),
        ('reports', 'What owners say', '#FBDDCB', 'What owners of everyday PCs say', 'Speeds people posted for their own PCs, mostly with cards the public tests miss. We read every post and kept the ones with a measured number.',
         tabs('Who posted it', [('Owners', report_table('owner')), ('Makers of AI software', report_table('maker'))])
         + note(f"Found on X, checked {day(REP['checked'])}. Models and settings differ from row to row. The makers’ numbers are their own claims. For Qwen4 35B A3B, we wrote down <a href=\"https://blog.greencube.app/blog/qwen4-35b-a3b-requirements\">what each PC needs</a>.")),
        ('home-pcs', 'PCs people have', '#DDD6F3', 'What PCs people have', f'Share of PCs in Steam’s survey, {SH_KEYS[-1]}.',
         f'<div class="duo"><div><h3>Memory (RAM)</h3>{steam_bars(RAM)}</div><div><h3>Memory on the graphics card</h3>{steam_bars(VRAM)}</div></div>'
         + note(f"From the {link('https://store.steampowered.com/hwsurvey/', 'Steam Hardware &amp; Software Survey')}. Steam only counts gamers, so it misses most laptops without a graphics card. In the {link('https://selfh.st/survey/2026-results/', 'selfh.st 2026 survey')}, 849 of the 3,761 people who run their own server and use AI (23%) run the AI themselves too.")
         + fold('Month by month', f"<h3>Memory (RAM)</h3>{steam_table(RAM)}<h3>Memory on the graphics card</h3>{steam_table(VRAM)}<p>Past months come from {link('https://web.archive.org/web/2026/https://store.steampowered.com/hwsurvey/', 'saved copies')} of Steam’s page. The survey jumps in some months, and the jump in graphics memory in November 2026 may be a reporting error, so look at the trend and not at one month.</p>")),
    ])

# ================= models =================
SIZES = (4, 6, 8, 12, 16, 24)
model_board = board([dict(n=m['n'], rk=m['q'].get('all', ''), sub=f"{esc(m['m'])}, {need(m):,.0f} GB, {licence(m)}{'' if m['q'].get('all') else ', only its maker’s tests' if m.get('own1') else ', early score'}", k=' '.join(f'c{g}' for g in SIZES if need(m) <= g), v=[m['s']['all']], t=[pct(m)], c=mine(need(m) > 24),
                          tip=f"<b>{esc(m['n'])}</b><br>{esc(m['m'])}, {licence(m)}<br><b>{pct(m)}</b> of questions right, give or take {max(1, round(m['se']))}<br>Needs {need(m):,.0f} GB at 4-bit") for m in SCORED],
                    f'All {len(SCORED)} models with a score', ('Find a model', 'Qwen, Gemma, Llama'), [('all', 'Every size')] + [(f'c{g}', f'Fits {"an" if g == 8 else "a"} {g} GB card') for g in reversed(SIZES)], 'models', vmax=100)
by_card = []
for g in SIZES:
    a, b = fit(g)[:2]
    by_card.append(bar(f'{g} GB card', '', a['s']['all'], 100, pct(a), side=f"<strong>{esc(a['n'])}</strong>, then {esc(b['n'])} with {pct(b)}", cls='says'))
kg_tabs = []
for lbl, m in (('RTX 4070 Ti, 12 GB', 'Rented RTX 4070 Ti'), ('Mac mini, 16 GB', 'Mac mini (16 GB)'), ('Ryzen AI Max+ 395, 128 GB', 'Lucy AI Studio')):
    rows = sorted([x for x in OD['kingy'] if x['machine'] == m], key=lambda x: -float(x['score']))
    kg_tabs.append((lbl, bars([bar(re.sub(r'\s*\([^)]*\)', '', x['model']), f"{float(x['file_size_gb']):g} GB file, {float(x['tokens_per_second']):.0f} tokens/s", float(x['score']), 100, f"{float(x['score']):.0f}",
                                   tip=f"<b>{esc(x['model'])}</b> ({esc(x['maker'])})<br>{esc(x['compression'])}<br><b>{float(x['score']):.1f} of 100</b> on nine jobs<br>{esc(x['chip'])}, {esc(x['memory'])}") for x in rows], 12, what='models')))
OLLAMA_FAM = [(r'^qwen|qwq', 'Qwen (Alibaba)'), (r'^gemma|codegemma|embeddinggemma', 'Gemma (Google)'), (r'^llama|codellama', 'Llama (Meta)'), (r'deepseek', 'DeepSeek'), (r'^mistral|mixtral|codestral|ministral|devstral|magistral', 'Mistral'),
              (r'^phi', 'Phi (Microsoft)'), (r'gpt-oss', 'gpt-oss (OpenAI)'), (r'^glm', 'GLM (Z.ai)'), (r'granite', 'Granite (IBM)'), (r'nemotron', 'Nemotron (NVIDIA)')]
HF_FAM = [(r'qwen-image|z-image|wan2|hyperflow|umt5|-image', 'Picture and video models'), (r'asr|whisper|parakeet|tts|audio|yue|ace-step', 'Speech and music models'), (r'embed', 'Search (embedding) models'), (r'qwen', 'Qwen (Alibaba)'), (r'gemma', 'Gemma (Google)'),
          (r'inkling', 'Inkling'), (r'ornith', 'Ornith'), (r'minimax', 'MiniMax'), (r'deepseek', 'DeepSeek'), (r'glm', 'GLM (Z.ai)'), (r'lfm', 'LFM (Liquid)'), (r'nemotron', 'Nemotron (NVIDIA)'), (r'bonsai', 'Bonsai')]
def families(items, rules):
    """[(file, downloads)] -> [(family, downloads)], biggest first, without the files that belong to no family"""
    out = {}
    for name, v in items:
        f = next((f for rx, f in rules if re.search(rx, name.lower())), '')
        out[f] = out.get(f, 0) + v
    return sorted(((f, v) for f, v in out.items() if f), key=lambda x: -x[1])
def family_bars(F): return bars([bar(f, '', v, F[0][1], f'{v / 1e6:.0f}M') for f, v in F[:8]])
CHAT = [m for m in OD['ollama'] if 'embedding' not in m['caps']]
o_fam = families([(m['model'], m['pulls']) for m in CHAT], OLLAMA_FAM); h_fam = families([(m['id'], m['downloads']) for m in OD['hf']], HF_FAM)
QWEN = dict(h_fam)['Qwen (Alibaba)'] / sum(m['downloads'] for m in OD['hf']) * 100

MODELS = dict(
    title='Best open LLMs, ranked by score and memory | Local AI Index', desc=f'{len(SCORED)} open-source AI models ranked by the questions they get right, with the memory each one needs, its licence, its maker and how it does on real jobs.',
    h1='Every open AI model, <em>ranked</em>', lead=f'The {len(SCORED)} models with a score, out of {NMOD} in the Index, by the share of test questions they get right, with who makes each one, the memory it needs and its licence.',
    say=f"The smartest one that fits a 24 GB card is <b>{esc(fit(24)[0]['n'])}</b>. It gets {pct(fit(24)[0])} of the questions right. An 8 GB card runs <b>{esc(SH8['n'])}</b> together with 32 GB of RAM, with {pct(SH8)}.",
    board=model_board, under=key((C_CARD, 'Fits a 24 GB graphics card'), (C_CPU, 'Needs more memory'))
    + note(f"The score is the average of six public tests, the same one as on <a href=\"/local-ai-index#best\">the Index’s main page</a>: {BASKET}. A gap of {IM['serr']} points or less is a tie. Early score: few independent tests so far. <a href=\"/local-ai-index/methods#score\">How the score works</a>. The memory is for the 4-bit version, and long chats need more.")
    + note(f"The Index has {NMOD - len(SCORED)} more models. They’re all in <a href=\"/local-ai-index/data/{CSV_ALL}\" download>the full data</a>."),
    secs=[
        ('intelligence', 'Best for your card', '#CFE2F3', 'The smartest model for each card', 'The highest score that fits in the card’s memory, and the next one.', bars(by_card, tail=400)
         + note('<a href="/local-ai-index">Choose your own computer</a> on the main page to see how fast each one writes on it.')),
        ('jobs', 'Real jobs', '#FBDDCB', 'Can they do real jobs?', 'Nine jobs, like building a web app, fixing a bug, answering questions about a long report and cutting a video. Hidden checks score each one, out of 100.',
         tabs('Computer', kg_tabs) + note(f"From the {link('https://kingy.ai/local-ai-scoreboard/', 'Kingy Local AI Scoreboard')} (CC BY 4.0), 14 November to 7 December 2026. Every job runs three times. A smaller computer only fits smaller or more compressed files, so the same model can score lower there.")),
        ('popularity', 'What people use', '#DCE7C5', 'What people download', 'Downloads by family, in millions.',
         f'<div class="duo"><div><h3>On Ollama, since the start</h3>{family_bars(o_fam)}</div><div><h3>On Hugging Face, in the last 30 days</h3>{family_bars(h_fam)}</div></div>'
         + note(f"From the {link('https://ollama.com/library?sort=popular', 'Ollama library')} ({len(CHAT)} chat models) and the 100 most downloaded GGUF files on {link('https://huggingface.co/models?library=gguf&sort=downloads', 'Hugging Face')}, read {READ}. Older models had more time to collect downloads on Ollama. Files based on Qwen make up {QWEN:.0f}% of the Hugging Face ones.")),
        ('people', 'Votes and length', '#FBEDC0', 'What people prefer, and how much models write', '',
         f'<div class="duo"><div><h3>Place in votes by Spanish speakers</h3>{table(["Model", "Place"], [[f"<b>{esc(n)}</b>", r] for n, r in ARENA])}' + note(link('https://arena.ai/leaderboard/text/spanish', 'Arena') + ', 192,055 votes, 20 November 2026. People choose the answer they like better. The votes aren’t in our score.')
         + '</div><div id="length"><h3>Millions of tokens written to finish the same test</h3>' + bars([bar(n, '', hi, 390, f'{lo}' if lo == hi else f'{lo} to {hi}', lo) for n, lo, hi in WRITES], tail=96)
         + note(f'A model that writes less finishes sooner at the same speed. From Artificial Analysis: {WRITES_SRC}.') + '</div></div>'),
    ])


# ================= long chats =================
def long_rows(kind, n=12):
    xs = sorted(sorted((x for x in LONG if x['kind'] == kind), key=lambda x: -x['n'])[:n], key=lambda x: -x['t'])
    def slower(x): d = round((1 - x['l'] / x['t']) * 100); return f'{d}% slower' if d > 2 else 'about the same'
    return key((C_CARD, 'Short chat'), (C_LONG, 'Long chat, 32,000 tokens or more')) + bars([twin(x['dev'], esc(x['mod']), [(x['t'], C_CARD, f"{x['t']:.0f}", ''), (x['l'], C_LONG, f"{x['l']:.0f}", slower(x))], xs[0]['t'],
        f"<b>{esc(x['mod'])}</b> on {esc(x['dev'])}<br>Short chats: {x['t']:g} tokens a second, {x['n']} tests<br>32,000 tokens or more: {x['l']:g}") for x in xs], tail=150)


LONGCHATS = dict(
    title='Can a small local AI hold a long conversation? | Local AI Index', desc='What happens to a local AI when the chat gets long: how much slower it writes on graphics cards and Macs, and what it forgets on a laptop with little memory.',
    h1='Can a local AI hold <em>a long chat?</em>', lead='Two things happen as a chat grows. The AI writes more slowly, and on a small PC the start of the chat stops fitting in its memory.',
    say='On a 16 GB laptop, by about <b>the tenth message</b> only your last question and its answer still fit word for word. The app has to bring back the rest.',
    board='<div class="sheet pad lg"><h2>Speed in a short chat and in a long one</h2>' + tabs('Kind of computer', [('Graphics cards', long_rows('PC card')), ('Macs', long_rows('Mac'))]) + '</div>',
    under=note(f'Tokens a second, higher is faster. For each new word the AI looks back at the whole chat, so a longer chat is slower. We have {len(LONG)} pairs of model and computer with five tests or more, and the middle one keeps {KEPT * 100:.0f}% of its speed. 32,000 tokens is about 24,000 words.')
    + note('The short and the long tests of a pair often come from different people with different settings, so read this as a rough picture. <a href="/local-ai-index#how">Who ran the tests</a>.'),
    secs=[
        ('result', 'What it forgets', '#FBDDCB', 'What it forgets on a small PC', 'An AI only sees a limited amount of the chat at once. On a 16 GB laptop with no graphics card that’s about 4,096 tokens, and roughly 2,000 of them are left for the conversation.',
         '<div class="duo"><div><h3>Mistakes in six long chats, 81 messages</h3>' + bars([bar('Before', '7 December, morning', 16, 16, 'about 16', c=C_CPU), bar('After a day of fixes', '7 December, evening', 6, 16, 'about 6')], tail=90)
         + note('Only the mistakes where GreenCube gave the AI the wrong part of the chat. Qwen 3.5 4B on a 16 GB laptop. Our team wrote the chats and read every answer. A set written by somebody else is next.') + '</div>'
         '<div><h3>What fixed them</h3><p class="sub">We changed GreenCube, not the AI. Now it brings back the parts of your earlier notes that matter for each new question. It brings back the first answer when you point to it. And it checks some facts itself, like whether a number solves an equation.</p>'
         '<p class="sub">The smallest AI in GreenCube, Cube 2B, held a chat in Catalan for 12 turns and carried a piece of code through 11 changes. <a href="https://blog.greencube.app/blog/local-ai-long-conversations">Read the lab notes</a>.</p></div></div>'
         + fold('What the six chats were', '<p>Planning a trip and changing the budget halfway, maths revision in Spanish, 12 rounds of edits to an essay, fixing code over 11 turns, biology revision in Catalan, and one chat that mixes several jobs. We marked each mistake as GreenCube’s, because it gave the AI the wrong things, or as the AI’s.</p>')),
        ('help', 'What you can do', '#DCE7C5', 'What you can do about it', '',
         '<div class="tips"><p><b>Start a new chat for a new subject.</b>The AI stops carrying the old one along, so it’s faster and gets less mixed up.</p><p><b>Paste the part that matters again.</b>If something from the start is important now, put it in your new message.</p>'
         '<p><b>Look at the memory when you buy.</b>A bigger graphics card leaves more room for the chat, next to the model itself.</p></div>'),
    ])

# ================= pictures, energy and methods =================
pic_bars = bars([bar(x['name'], x['sub'].split(', ')[0], x['hi'], pics[-1]['hi'], rng(x['lo'], x['hi'], ' s'), x['lo'], mine(x['chip']),
                     f"<b>{esc(x['name'])}</b><br>{esc(x['sub'])}<br><b>{rng(x['lo'], x['hi'], ' s')} a picture</b>" + (f"<br>The first one after starting: {x['first']} s" if x['first'] else '') + f"<br>{day(x['date'])}") for x in pics], tail=96)
cost_bars = bars([bar(n, f'{t:.0f} tokens/s', cents(j), cents(ENERGY[-1][1]), f'{cents(j):.1f}¢', tip=f'<b>{esc(n)}</b><br>{j:.2f} joules a token<br>{cents(j):.1f}¢ for a million tokens') for n, j, t in ENERGY], 10, what='models')
think_bars = bars([twin(n, f'{on / off:.1f} times the energy', [(off, C_CPU, f'{off:,.0f} J', ''), (on, C_CARD, f'{on:,.0f} J', '')], 3600) for n, off, on in THINK], tail=80)
cost_table = table(['Step', 'PC and model', 'Measured', 'A million tokens', 'Source'], [
    ['Reading your message', 'RTX 4070 Ti Super, 35B model (3B at a time), llama.cpp', '2,855 tokens a second at 237.5 W', '<b>0.42¢</b>', XDA],
    ['Writing the answer', 'RTX 4070 Ti Super, 35B model (3B at a time), llama.cpp', '85.5 tokens a second at 251.9 W', '<b>14.9¢</b>', XDA],
    ['Writing the answer', 'RTX 4060 Ti, Gemma 4 E2B, Ollama', '0.99 J a token', f'<b>{cents(.992):.1f}¢</b>', STUDY],
    ['Writing the answer', 'RTX 4060 Ti, Qwen2.5 7B, Ollama', '2.48 J a token', f'<b>{cents(2.478):.1f}¢</b>', STUDY]])
hosts = sorted((h for h in IM['hosts'] if h[0] != 'GreenCube'), key=lambda h: -h[1]); us = next(h for h in IM['hosts'] if h[0] == 'GreenCube')[1]
HOW = [
    ('what', 'What is in the Index', f"<p>{NMOD} open-source AI models and {len(IDX['dev'])} computers: graphics cards, laptops, Macs, mini PCs, bigger machines and phones. {len(SCORED)} of the models have a score, and {len(RANKED)} have a rank. The speeds come from {IM['tests']:,} tests.</p><p>{parts.RULE}</p>"),
    ('score', 'The score', f"""<ul>
<li><strong>What it is:</strong> the share of questions a model gets right, averaged over six public tests, one per skill: {BASKET}. Each one counts the same. Nobody votes.</li>
<li><strong>Missing tests:</strong> no model has taken all six. Where one is missing, we work it out from the other tests that model has taken. To check that, we hid the results we did have for {IM['nhid']} models and worked them out again. Half came within {IM['hid50']:.0f} points and 8 in 10 within {IM['hid80']:.0f}.</li>
<li><strong>Who gets a rank:</strong> a model is ranked once two testers other than its maker have tested it, or one has and that tester’s results alone pin the score to within 5 points. If it’s less sure, it is marked “early”. If only its maker has tested it, the score says so and has no rank. When a maker’s numbers and other people’s are more than 10 points apart, we use the other people’s. Coding and following instructions are mostly the makers’ own numbers, because few others run those tests.</li>
<li><strong>Too close to call:</strong> a gap of {IM['serr']} points or less.</li></ul>"""),
    ('speeds', 'The speeds', f"""<ul>
<li><strong>Who ran them:</strong> {len(hosts)} people and projects who publish their results. The largest are {hosts[0][0]} ({hosts[0][1]:,} tests) and the {hosts[1][0]} ({hosts[1][1]:,}). {us} results are ours. <a href="/local-ai-index#how">See the list</a>, or open any model on the main page to see its sources.</li>
<li><strong>What we compare:</strong> the 4-bit version of each model, without guessing ahead. The section on big machines is the exception.</li>
<li><strong>What we leave out:</strong> {IM['bad']} results faster than the computer’s memory can deliver, {IM['aside'] - 1} from an app that clearly wasn’t using the graphics card properly, 1 with a 30,000-token chat already open, {IM['swap']} where the model ran from the disk, and {IM['odd']} about three times away from everything else we know about that model and computer.</li>
<li><strong>Estimates:</strong> a speed with ~ in front comes from that model on other computers and that computer with other models. We checked it against real tests: half came within {IM['e50']}% and 8 in 10 within {IM['e80']}%. It’s rougher when a model is too big for the card: half came within {IM['s50']}%. For laptops, that estimate rests on one laptop, an RTX 4050.</li></ul>"""),
    ('pcs', 'Our own PCs', f"""<p>{N_PCS} computers people own and use every day, from an 8 GB laptop with no graphics card to desktops with an RTX 2080 Ti. The drivers, the programs in the background and the settings are whatever their owners have.</p><ul>
<li><strong>Real chats:</strong> speeds from GreenCube’s log in normal use, for answers of 100 tokens or more. We leave out the slowest and the fastest tenth, so one odd answer doesn’t move the range.</li>
<li><strong>GreenCube’s speed test</strong> and a <strong>fixed test prompt:</strong> one test we can repeat, to compare the processor and the graphics card of the same PC.</li>
<li>All of these runs used GreenCube’s engine, from the open llama.cpp family. The model, version and date are on every row of the file.</li></ul>"""),
    ('outside', 'Numbers from other people', f"""<p>Each one is shown with its source and the date we read it.</p><ul>
<li><strong>Every graphics card on one test:</strong> the llama.cpp community scoreboards on GitHub ({BOARD_LINKS}), {link('https://getrigbase.com', 'RigBase')} (CC BY 4.0) and {link('https://www.localscore.ai', 'LocalScore')}.</li>
<li><strong>What owners say:</strong> posts on X with a measured number and the hardware, each read in the original on {day(REP['checked'])}.</li>
<li><strong>Real jobs:</strong> the {link('https://kingy.ai/local-ai-scoreboard/', 'Kingy Local AI Scoreboard')} (CC BY 4.0).</li>
<li><strong>Votes:</strong> {link('https://arena.ai/leaderboard/text/spanish', 'Arena')}. They aren’t in the score.</li>
<li><strong>Answer length and picture models:</strong> {link(AA + 'models/open-source', 'Artificial Analysis')}. Not in the score either.</li>
<li><strong>What people use:</strong> the Ollama library and Hugging Face.</li>
<li><strong>Energy:</strong> the {STUDY} and {XDA}. We work out the cost at {KWH}¢ per kWh, the US average for 2026.</li>
<li><strong>Home PCs:</strong> Steam’s survey month by month, and the selfh.st 2026 survey.</li></ul>"""),
    ('limits', 'Limits', '<p>The speeds come from different people with different versions and settings, so we show the slowest and the fastest result next to the middle one. A small gap means nothing. We measured one PC per graphics card, from September to December 2026 and with several versions of GreenCube, so another PC with the same card can be faster or slower.</p>'),
    ('reuse', 'Download and reuse', f"""<p>Our own measurements are free to quote, chart and republish under {link('https://creativecommons.org/licenses/by/4.0/', 'CC BY 4.0')}, and the whole Index is free to quote. Either way, link to <a href="/local-ai-index">the Index</a>.</p>
<div class="acts"><a class="btn k" href="/local-ai-index/data/{CSV_ALL}" download>Download every model and computer</a><a class="btn w" href="/local-ai-index/data/{CSV_NAME}" download>Only our own measurements ({N_ROWS} rows)</a><a class="btn w" href="{parts.REPO}" target="_blank" rel="noopener">See it on GitHub</a></div>
<p class="quote" id="cite-text">{esc(CITE)}</p><button class="txtbtn" type="button" id="cite-copy">Copy the citation</button>"""),
    ('changelog', 'Changes', f"""<p><strong>31 December 2026:</strong> 6 models added, 703 in total: Agnes 3.1 Flash and Agnes 3.1 Pro, out today, Agnes 3.0 Flash (Preview), MiniCPM o 5.5 35B A3B, Xing 4.1 Flash and LLaDA 3.0 Air (Preview). Three of them have a score from their makers’ own tests, marked and without a rank. Agnes 3.1 Flash and MiniCPM o 5.5 come with five speed tests from people who own the computers. Agent Venus 35B A3B and ThinkingCap Qwen4 35B A3B need about 23 GB of memory, not 35 or 36: like Qwen4 35B A3B, part of their file is a lookup table that stays on the disk.</p>
<p><strong>29 December 2026, second update:</strong> many more results for the models already here. 467 models now have a score, up from 310, and 305 have a rank, up from 225. The new results come from what makers publish about their own models, Hugging Face’s Open LLM Leaderboard, EvalPlus, BigCodeBench and the MMLU-Pro leaderboard. One tester who isn’t the maker is now enough for a rank, when that tester’s results alone pin the score to within 5 points. Before, it took two. Models that only their maker has tested now show that score, marked and without a rank. Small and older models moved the most, usually down, because real results replaced our estimates. There are also 978 more speed tests: 210 models now have a tested speed, up from 160.</p>
<p><strong>29 December 2026:</strong> 248 models added, 697 in total: every model we used to leave out because the usual apps don’t open it, and older ones people still ask about. 157 of them have a normal 4-bit file, such as DeepSeek R1 Zero, Command R+, LLaVA 1.6 and Grok 1. 91 need special software, such as BitNet, DiffusionGemma, Molmo3 and MiniMax M1: they have their own tab, with what they run on. None of the 248 has a score or a rank, and we show no speed for them until somebody has timed one.</p>
<p><strong>26 December 2026:</strong> 3 models added, 449 in total: Ling 3.3 Flash, LLM-jp 4.2 8B Thinking and RepressedMouse 12B. None has a rank yet.</p>
<p><strong>25 December 2026:</strong> 136 models added, 446 in total and 225 with a rank. New ones from this year, such as Ripple 65B Preview, Swift 1.5, Maxwell V1 Flash and DeepSeek V4 Flash Vision, and older ones people still use, such as Mistral Nemo, Qwen3 VL, DeepSeek R1 Distill 32B and TinyLlama. Three versions of Inkling 2 Mini made for 8 GB cards are here with our own speeds, measured on an NVIDIA L4 with 8 GB free: Neutrino-2, Majorana 1 and Inkling 2 Mini dondon. The only timing of GLM 4 9B came from a very long chat, so it no longer counts.</p>
<p><strong>24 December 2026:</strong> 20 models added: GLM 5.4, LongCat 2.5, Nex N2.6, Hy4.1 Flash, Nemotron Labs Dory 2.0 4B, Matilda Quokka 1 40B, Relic Y2K 20B Chat, Sage A1.5 27B and 35B, Sage Evolve 35B, SmolSwarm 9B, edama petit 31B A3B, EKA-1, Raon 1 Mini and Nano, GigaChat 4 37B A4B, Bienenelfe 1.1, Xing 4.1 (preview), and Nemotron 3.5 Bolt E4B and E2B. New test results from Epoch AI, UGI, EuroEval and, for the first time, <a href="https://openweightsbench.com" target="_blank" rel="noopener">OpenWeights Bench</a>: 184 models now have a rank, among them Muse Glimmer 1.5 30B, Muse Glimmer 30B, Ornith 1.5 35B A3B, GLM 5.4 and both Mistral 5 previews. Models that only their maker has tested no longer get a score. New look, and a link you can share for any computer and model.</p>
<p><strong>19 December 2026:</strong> 12 models added: Muse Glimmer 1.5 30B, Nemotron Cascade 3 30B A3B, Mistral 5 Nano and Mistral 5 Flash (both previews), INTELLECT-4, Hydra 1 Flash, Nanbeige4.3 3B, ZAYA1.5 8B, Sabi Noema 1.5, MedGemma 2 26B A4B and E4B, and Bienenelfe Mini. Mistral 5 Nano comes with 20 speed tests on five computers, Nemotron Cascade 3 with five on a Snapdragon laptop that has no graphics card and an M5 Max Mac, and Muse Glimmer 1.5 with three on an 8 GB RTX 3050 and two of our own on an NVIDIA L4. The notes for Muse Glimmer 1.5 and both Mistral 5 previews quote the Artificial Analysis Intelligence Index, with a link; it is not part of our score.</p>
<p><strong>14 December 2026:</strong> these four pages look like the new main page and use the Index’s own score. Before, they showed the Artificial Analysis Intelligence Index. Pictures and energy moved here from the graphics card page, and the long chats page now shows how much slower a long chat is. DeepSeek V4.1 Flash (1214), out that day, is in the list without a rank, because only its maker has tested it.</p>
<p><strong>13 December 2026:</strong> new main page. Choose a computer and see every model it can run. 277 models, 200 computers, 7,803 speed tests and our own score.</p>
<p><strong>8 December 2026:</strong> first edition.</p>"""),
    ('next', 'Coming next', '<p>More laptops without a graphics card, a set of long chats written by somebody else, and real everyday jobs: how many steps a person needs to get a finished result.</p>')]
DATASET = {
    '@context': 'https://schema.org', '@type': 'Dataset', 'name': f'GreenCube home PC speed measurements, {EDITION}',
    'description': f'How fast local AI models run on {N_PCS} real home PCs (graphics cards from a 4 GB GTX 1650 to an 11 GB RTX 2080 Ti, and laptops with no graphics card): answer speed in tokens per second, reading speed and picture times, each with hardware, model, app version, method and date.',
    'url': f'{URL}/methods', 'creator': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}, 'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'},
    'datePublished': EDITION_DATE, 'dateModified': UPDATED, 'temporalCoverage': f'{DATES[0]}/{DATES[-1]}', 'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True,
    'keywords': ['local AI', 'local AI assistant', 'LLM speed', 'tokens per second', 'GPU', 'laptop', 'VRAM'], 'variableMeasured': ['answer speed (tokens per second)', 'prompt reading speed (tokens per second)', 'time per picture (seconds)'],
    'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'{URL}/data/{CSV_NAME}'}]}

METHODS = dict(
    title='Pictures, energy and how we test | Local AI Index', desc='How long a home PC takes to make a picture with AI, what the electricity costs, and how every number in the Local AI Index is measured.', ld=[DATASET],
    h1='Pictures, energy and <em>how we test</em>', lead='How long a home PC takes to make a picture, what the electricity costs, and where every number in the Index comes from.',
    say=f'A million tokens is about 750,000 words. Writing that many costs <b>{cents(ENERGY[0][1]):.0f} to 15 cents</b> of electricity on a home graphics card.',
    board=f"<div class=\"sheet pad lg\" id=\"pictures\"><h2>Seconds to make one picture</h2>{key((C_CARD, 'Graphics card'), (C_CPU, 'Graphics built into the processor'))}{pic_bars}</div>",
    under=note(f"Shorter is faster. One 512 × 512 picture with Z-Image Turbo in 8 steps, on our own PCs, from the click to the finished picture. The first one after you start takes longer, because the model has to load. On the processor alone, the 16 GB laptop took {rng(pic_cpu['lo'], pic_cpu['hi'])} seconds. An 8 GB laptop can’t do it, because the picture model needs about 7 GB for itself.")
    + fold('Picture models that are free for business too', table(['Model', 'Licence', 'Score from votes', 'Place'], [['<b>Z-Image Turbo</b>', 'Apache 2.0', '936', '19'], ['<b>FLUX.2 [klein] 4B</b>', 'Apache 2.0', '840', '29']]) + note(link(AA + 'text-to-image/arena', 'Artificial Analysis picture leaderboard') + ', 21 November 2026. The place is among open models.')),
    secs=[
        ('energy', 'Energy', '#FBEDC0', 'What the electricity costs', f'US cents for the graphics card to write a million tokens, at {KWH}¢ per kWh.',
         tabs('What to show', [('A million tokens', cost_bars), ('With thinking on and off', key((C_CPU, 'Thinking off'), (C_CARD, 'Thinking on')) + think_bars)])
         + note(f'Energy from the {STUDY}: {len(ENERGY)} models in Ollama on an RTX 4060 Ti, 45 prompts each. We worked out the cost at the US average price for 2026. When a model thinks first it writes far more before it answers, so one answer takes 1.7 to 7 times the energy. J is joules, for one answer.')
         + fold('Two PCs, step by step', cost_table)),
        ('how', 'How we test', '#CFE2F3', 'How we test', '', '<div class="how"><nav aria-label="How we test">' + ''.join(f'<a href="#{i}">{t}</a>' for i, t, _ in HOW) + '</nav><div class="prose">' + ''.join(f'<h3 id="{i}">{t}</h3>{h}' for i, t, h in HOW) + '</div></div>'),
    ])

# ================= the page =================
PAGES = {'hardware': ('Every graphics card', 'Speed on one standard test, card by card', 'sky', HARDWARE), 'models': ('Every model', 'Size, maker, licence and scores', 'sage', MODELS),
         'long-chats': ('Long chats', 'What happens when a chat keeps growing', 'peach', LONGCHATS), 'methods': ('Pictures, energy and methods', 'How long a picture takes, what it costs, how we test', 'butter', METHODS)}
CSS, JS = (open(os.path.join(ROOT, 'blog-archive', 'index-home', f), encoding='utf-8').read() for f in ('pages.css', 'pages.js'))


def body(slug, p):
    jump = ''.join(f'<a href="#{i}">{t}</a>' for i, t, *_ in p['secs'])
    secs = ''.join(f'<section class="s tint" id="{i}" style="--c:{c}"><div class="wrap"><h2>{h}</h2>' + (f'<p class="sub">{sub}</p>' if sub else '') + f'{inner}</div></section>\n' for i, _, c, h, sub, inner in p['secs'])
    links = '<a style="background:#fff" href="/local-ai-index"><b>Back to the Index</b><span>Choose your computer and see what it can run</span></a>' + ''.join(f'<a style="background:var(--{c})" href="/local-ai-index/{s}"><b>{t}</b><span>{d}</span></a>' for s, (t, d, c, _) in PAGES.items() if s != slug)
    return f'''{parts.head('/local-ai-index/' + slug)}
<main id="top">
<div class="hero">
{parts.hills()}
<div class="wrap">
 <div>
  <p class="kick"><a href="/local-ai-index">Local AI Index</a></p>
  <h1>{p['h1']}</h1>
  <p class="ans">{p['lead']}</p>
  <nav class="jumps" aria-label="On this page">{jump}</nav>
 </div>
 <div class="say"><div class="bub"><p>{p['say']}</p></div>{parts.turtle('turtle')}</div>
</div></div>
<div class="wrap board">{p['board']}{p['under']}</div>
{secs}<section class="s tint last" id="dig" style="--c:#CFE4EF"><div class="wrap"><h2>More from the Index</h2>
 <div class="links">{links}</div>
 <div class="cite"><p>Updated {UPDATED_HUMAN}. Free to quote with a link: Local AI Index, greencube.app/local-ai-index.</p><div class="acts"><a class="btn w" href="/local-ai-index/data/{CSV_ALL}" download>Download all the data</a><a class="btn w" href="{parts.REPO}" target="_blank" rel="noopener">See it on GitHub</a></div></div>
</div></section>
</main>
{parts.FOOT}
'''


for slug, (_, _, _, p) in PAGES.items():
    pg = parts.page(f'{URL}/{slug}', p['title'], p['desc'], body(slug, p), f'<script>\n{JS}</script>\n{parts.ANALYTICS}', p.get('ld', ()), CSS)
    assert '—' not in pg.split('<main')[1].split('<footer')[0], slug
    os.makedirs(os.path.join(OUT, slug), exist_ok=True); open(os.path.join(OUT, slug, 'index.html'), 'w', encoding='utf-8', newline='\n').write(pg)
    print(f'{slug}: {len(pg.encode()) // 1024} KB')
print(f'data/{CSV_NAME}: {N_ROWS} rows')
