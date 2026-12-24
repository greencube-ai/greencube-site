"""The data behind the personal report on greencube.app/what-you-get (pc-report.js): one small file, /pc-report-data.js.

Everything comes from files the rest of the site already uses, so the report, the Local AI Index and the hardware
pages always show the same numbers:
  - blog-archive/index-home/page.json  the Index: devices, models, scores, every public speed test, its speed formula
  - blog-archive/data/pcs.json          our own measurements on testers' PCs
  - blog-archive/data/power.json        electricity prices and measured whole-PC power
  - tier-quiz.js                        the card list people pick from (mapped here to the Index's devices)

    python blog-archive/tools/pc_report.py      (build_blog.py runs it too)
"""
import json, os, re

TOOLS = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(TOOLS, '..')
ROOT = os.path.join(SRC, '..')
INDEX = json.load(open(f'{SRC}/index-home/page.json', encoding='utf-8'))
PCS = json.load(open(f'{SRC}/data/pcs.json', encoding='utf-8'))
POWER = json.load(open(f'{SRC}/data/power.json', encoding='utf-8'))
QUIZ = open(f'{ROOT}/tier-quiz.js', encoding='utf-8').read()

KINDS = {'PC card', 'workstation card', 'laptop', 'built-in graphics', 'no graphics card'}  # what a Windows PC can be
CUBE = {'e2b': 'google/gemma-4-E2B-it', 'e4b': 'google/gemma-4-E4B-it', '12b': 'google/gemma-4-12B-it'}  # our engines in the Index
CUBE_NAME = {'e2b': 'Cube 2B', 'e4b': 'Cube 4B', '12b': 'Cube 12B'}
# Built-in chips in the quiz's list, and the Index device that stands for each (the Index's own NEAR rules)
BUILT_IN = {'Intel HD Graphics (built in)': 'Old PC, Core i5-6500T', 'Intel UHD Graphics (built in)': 'Intel laptop, Iris Xe',
            'Intel Iris Plus (built in)': 'Intel laptop, Iris Xe', 'Intel Iris Xe (built in)': 'Intel laptop, Iris Xe',
            'Intel Arc Graphics, laptop chip (built in)': 'Intel Core Ultra laptop',
            'AMD Radeon Vega, in a Ryzen chip (built in)': 'AMD Ryzen laptop',
            'AMD Radeon 660M / 680M (built in)': 'Radeon 660M (built in)', 'AMD Radeon 760M / 780M (built in)': 'Radeon 760M (built in)',
            'AMD Radeon 860M / 890M (built in)': 'Radeon 860M (built in)'}  # the slower of each pair: never promise the faster chip
NO_CARD = {8: 'Intel laptop, Iris Xe', 16: 'Intel Core Ultra laptop'}  # no card at all: the laptop we measured with that much RAM
PAGES = ['what-you-get.html', 'es/what-you-get.html', 'index.html'] + [f'{l}/index.html' for l in 'es pt fr de it nl pl tr ru uk ar hi id vi th ja ko zh zh-tw'.split()]
OUR_DEV = {'intel-iris-xe-laptop': 'Intel laptop, Iris Xe', 'intel-core-ultra-5-laptop': 'Intel Core Ultra laptop'}


def r1(x): return round(x, 1)


def main():
    devs = [d for d in INDEX['dev'] if d['k'] in KINDS]
    di = {d['n']: i for i, d in enumerate(devs)}
    mods = [m for m in INDEX['mod'] if m.get('m0') is not None and m.get('g')]
    mi = {m['id']: i for i, m in enumerate(mods)}

    # the quiz's card names -> Index devices
    quiz = re.findall(r"\['([^']+)', (-?\d+)\]", QUIZ[QUIZ.index('const CARDS'):QUIZ.index('].map(')])
    cards = {}
    for name, vram in quiz:
        if int(vram) < 0: continue  # Apple: GreenCube is Windows only
        n = BUILT_IN.get(name) or re.sub(r'^(GeForce|Radeon|NVIDIA|Intel) ', '', name)
        if n in di: cards[name] = di[n]

    # every public test, per device and model: [middle, lowest, highest, tests]
    meas = {}
    for m in mods:
        for dn, v in (m.get('v') or {}).items():
            if dn in di:
                meas.setdefault(di[dn], {})[mi[m['id']]] = [r1(v['t']), r1(v['lo']), r1(v['hi']), v['n']]

    # our own runs on testers' PCs, by Index device
    ours = {}
    for p in PCS['pcs']:
        dn = OUR_DEV.get(p['id'], p['gpu'])
        if dn not in di: continue
        o = {'ram': p['ram'], 'en': p['slug']['en'], 'es': p['slug'].get('es', p['slug']['en'])}
        for r in p['runs']:
            if 'engine' in r and not r.get('second') and r['on'] in (('cpu',) if p['kind'] == 'laptop' else ('card', 'split')):
                k = r['engine']
                if k not in o or r['method'] != 'app-test': o[k] = [r1(r['writes'][0]), r1(r['writes'][1])]
            if 'picture' in r and r['on'] in ('card', 'chip'): o.setdefault('pic', [round(r['picture'][0]), round(r['picture'][1])])
        ours[di[dn]] = o

    power = {}
    for pid, c in POWER['cards'].items():
        p = next((x for x in PCS['pcs'] if x['id'] == pid), None)
        if p and p['gpu'] in di and c.get('measured') and c['measured'].get('scope', 'pc') == 'pc':  # whole-PC readings only
            mm = c['measured']; power[di[p['gpu']]] = {'w': mm['hi'], 'lo': mm['lo'], 'who': mm['who'], 'url': mm['url']}
    prices = {k: [v, p['cur']] for p in POWER['prices'].values() for k, v in p['per_kwh'].items()}

    data = {
        'read': INDEX['read'],
        # device: [name, kind, VRAM GB, memory bandwidth GB/s, speed constant]
        'devs': [[d['n'], d['k'], d['v'], d['b'], d['x0']] for d in devs],
        # model: [name, score, memory GB, m0, m1, MoE]
        'mods': [[m['n'], round(m['s']['all']) if (m.get('s') or {}).get('all') is not None else None, m['g'], m['m0'], m['m1'], 1 if m.get('moe') else 0] for m in mods],
        'meas': meas, 'ours': ours,
        'cards': cards, 'noCard': {str(k): di[v] for k, v in NO_CARD.items()},
        'cube': {k: mi[v] for k, v in CUBE.items() if v in mi}, 'cubeName': CUBE_NAME,
        'gb': {k: PCS['engines'][k]['gb'] for k in CUBE},
        'power': power, 'prices': prices, 'focus': POWER['focus'], 'places': POWER['places'], 'plus': {k: POWER['plus'][k] for k in ('EUR', 'USD')},
    }
    out = '/* Made by blog-archive/tools/pc_report.py from the Local AI Index, our tests and data/power.json. Do not edit. */\nwindow.PCR=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(f'{ROOT}/pc-report-data.js', 'w', encoding='utf-8', newline='\n').write(out)
    print(f'pc-report-data.js: {len(devs)} devices, {len(mods)} models, {sum(len(v) for v in meas.values())} measured pairs, {len(cards)} quiz cards mapped, {len(out) // 1024} KB')
    # the pages that load the report ask for these files by version, so a browser never keeps an old copy.
    # Hashed with LF line ends, as git stores and the site serves them, so a Windows checkout gives the same versions
    import hashlib
    ver = {f: hashlib.sha256(open(f'{ROOT}/{f}', 'rb').read().replace(b'\r\n', b'\n')).hexdigest()[:8] for f in ('pc-report-data.js', 'pc-report.js', 'pc-report.css')}
    for page in PAGES:
        path = f'{ROOT}/{page}'
        h = open(path, encoding='utf-8', newline='').read()
        for f, v in ver.items(): h = re.sub(r'/' + re.escape(f) + r'\?v=[0-9a-f]{8}', f'/{f}?v={v}', h)
        open(path, 'w', encoding='utf-8', newline='').write(h)
    missing = [n for n, v in quiz if int(v) >= 0 and n not in cards]
    if missing: print('quiz cards with no Index device (they get no speeds):', ', '.join(missing))


if __name__ == '__main__':
    main()
