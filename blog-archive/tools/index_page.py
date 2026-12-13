"""Build the four pages under the GreenCube Local AI Index (hardware, models, long-chats, methods) and the CSV of
our own measurements. The main page (local-ai-index/index.html) and local-ai-index.md come from index_home.py.

Our numbers come from blog-archive/data/pcs.json (the same file the blog's PC pages use),
so a number changes here and on the blog at once. Outside numbers are typed in below,
each with its source link. Run from the site root:  python -I blog-archive/tools/index_page.py
"""
import csv, html, io, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'local-ai-index')
EDITION = 'December 2026'
EDITION_DATE = '2026-12-08'
CSV_NAME = 'local-ai-index-2026-12.csv'
URL = 'https://greencube.app/local-ai-index'

D = json.load(open(os.path.join(ROOT, 'blog-archive', 'data', 'pcs.json'), encoding='utf-8'))
ENG = D['engines']
PCS = D['pcs']
esc = html.escape


def rng(a, b, unit=''):
    f = lambda x: (f'{x:.1f}'.rstrip('0').rstrip('.') if isinstance(x, float) else str(x))
    return (f(a) if a == b else f'{f(a)}–{f(b)}') + unit


def pc_name(p):
    if p['kind'] == 'laptop':
        return f"{p['ram']} GB laptop", f"{p.get('chip', p['gpu'])}, no graphics card"
    return p['gpu'], f"{p['vram']} GB graphics card · {p['ram']} GB RAM"


METHOD = {'app': 'real chats (app log)', 'app-test': "the app's speed test", 'bench': 'fixed benchmark prompt', 'picture': 'timed picture'}
ON = {'card': 'graphics card', 'cpu': 'processor only', 'split': 'card + processor', 'chip': 'built-in graphics'}


def pick(p, engine, on, order=('app', 'bench', 'app-test')):
    runs = [r for r in p['runs'] if r.get('engine') == engine and r.get('on') == on and not r.get('second')]
    for m in order:
        for r in runs:
            if r['method'] == m:
                return r
    return None


# ---------- Figure 1: how fast AI writes, one bar per PC ----------
speed = []
for p in PCS:
    if p['kind'] == 'laptop':
        r = pick(p, 'e2b', 'cpu')
    else:
        r = pick(p, 'e4b', 'card') or pick(p, 'e4b', 'split')
    if not r:
        continue
    name, sub = pc_name(p)
    lo, hi = r['writes']
    speed.append(dict(name=name, sub=sub, lo=lo, hi=hi, eng=ENG[r['engine']]['name'], on=ON[r['on']],
                      method=METHOD[r['method']], v=r.get('v', ''), date=r['date'], approx=r.get('approx')))
speed.sort(key=lambda x: -x['hi'])
SMAX = 80


def fig_speed():
    rows = []
    for s in speed:
        val = ('~' if s['approx'] else '') + rng(s['lo'], s['hi'])
        tip = (f"<b>{esc(s['name'])}</b><br>{esc(s['sub'])}<br>{esc(s['eng'])} on the {esc(s['on'])}"
               f"<br><b>{val} tokens/s</b><br><span>{esc(s['method'])}, {s['date']}</span>")
        w_hi = s['hi'] / SMAX * 100
        seg = (f'<i class="lo" style="flex:{s["lo"]}"></i><i class="hi" style="flex:{s["hi"] - s["lo"]}"></i>'
               if s['hi'] > s['lo'] else f'<i class="lo" style="flex:1"></i>')
        rows.append(f'''<div class="hb-row" tabindex="0" data-tip="{esc(tip)}">
  <div class="hb-lbl">{esc(s['name'])}<small>{esc(s['sub'])}</small></div>
  <div class="hb-area"><span class="hb-ref" style="left:{5 / SMAX * 100:.2f}%"></span><span class="hb-bar" style="width:{w_hi:.2f}%">{seg}</span><b class="hb-val" style="left:{w_hi:.2f}%">{val}</b></div>
</div>''')
    ticks = ''.join(f'<span style="left:{t / SMAX * 100:.2f}%">{t}</span>' for t in range(0, SMAX + 1, 20))
    table = ''.join(f"<tr><td>{esc(s['name'])}</td><td>{esc(s['sub'])}</td><td>{esc(s['eng'])}</td><td>{esc(s['on'])}</td>"
                    f"<td>{('~' if s['approx'] else '') + rng(s['lo'], s['hi'])}</td><td>{esc(s['method'])}</td><td>{s['date']}</td></tr>" for s in speed)
    return f'''<figure class="ix-fig" id="fig-1">
<figcaption><span class="fig-n">Figure 1</span> How fast AI writes on 10 home PCs<span class="fig-u">Tokens per second (higher is faster). Solid = typical low end, light = typical high end.</span></figcaption>
<div class="hb">{''.join(rows)}
<div class="hb-row hb-axisrow" aria-hidden="true"><div class="hb-lbl"></div><div class="hb-area hb-axis">{ticks}<em class="hb-reflbl" style="left:{5 / SMAX * 100:.2f}%">reading speed</em></div></div>
</div>
<details class="ix-table"><summary>Show as a table</summary><div class="tbl"><table><thead><tr><th>PC</th><th>Hardware</th><th>AI model</th><th>Ran on</th><th>Tokens/s</th><th>Measured with</th><th>Date</th></tr></thead><tbody>{table}</tbody></table></div></details>
</figure>'''


# ---------- Figure 2: graphics card vs processor, same PC, same AI ----------
pairs = []
for p in PCS:
    if p['kind'] == 'laptop':
        continue
    for m in ('app-test', 'bench'):
        c = next((r for r in p['runs'] if r.get('engine') == 'e4b' and r.get('on') == 'card' and r['method'] == m), None)
        u = next((r for r in p['runs'] if r.get('engine') == 'e4b' and r.get('on') == 'cpu' and r['method'] == m), None)
        if c and u:
            pairs.append(dict(name=p['gpu'], cpu=u['writes'][1], card=c['writes'][1], method=METHOD[m], date=c['date']))
            break
pairs.sort(key=lambda x: -x['card'] / x['cpu'])
times = [x['card'] / x['cpu'] for x in pairs]


def fig_pairs():
    rows = []
    for x in pairs:
        k = x['card'] / x['cpu']
        tip = (f"<b>{esc(x['name'])}</b><br>Processor only: {x['cpu']:g} tokens/s<br>Graphics card: {x['card']:g} tokens/s"
               f"<br><b>{k:.1f}× faster on the card</b><br><span>Cube 4B, {esc(x['method'])}, {x['date']}</span>")
        a, b = x['cpu'] / SMAX * 100, x['card'] / SMAX * 100
        rows.append(f'''<div class="hb-row" tabindex="0" data-tip="{esc(tip)}">
  <div class="hb-lbl">{esc(x['name'])}</div>
  <div class="hb-area"><span class="db-line" style="left:{a:.2f}%;width:{b - a:.2f}%"></span><span class="db-dot cpu" style="left:{a:.2f}%"></span><span class="db-dot card" style="left:{b:.2f}%"></span><b class="hb-val" style="left:{b:.2f}%">{k:.1f}×</b></div>
</div>''')
    ticks = ''.join(f'<span style="left:{t / SMAX * 100:.2f}%">{t}</span>' for t in range(0, SMAX + 1, 20))
    table = ''.join(f"<tr><td>{esc(x['name'])}</td><td>{x['cpu']:g}</td><td>{x['card']:g}</td><td>{x['card'] / x['cpu']:.1f}×</td><td>{esc(x['method'])}</td><td>{x['date']}</td></tr>" for x in pairs)
    return f'''<figure class="ix-fig" id="fig-2">
<figcaption><span class="fig-n">Figure 2</span> The same AI on the processor alone and on the graphics card<span class="fig-u">Tokens per second, Cube 4B (Gemma 4 E4B), same PC, same test.</span></figcaption>
<div class="ix-legend"><span><i class="db-dot cpu"></i>Processor only</span><span><i class="db-dot card"></i>Graphics card</span></div>
<div class="hb">{''.join(rows)}
<div class="hb-row hb-axisrow" aria-hidden="true"><div class="hb-lbl"></div><div class="hb-area hb-axis">{ticks}</div></div>
</div>
<details class="ix-table"><summary>Show as a table</summary><div class="tbl"><table><thead><tr><th>Graphics card</th><th>Processor only</th><th>Graphics card</th><th>Faster by</th><th>Measured with</th><th>Date</th></tr></thead><tbody>{table}</tbody></table></div></details>
</figure>'''


# ---------- Figure 3: time to make one picture ----------
pics, pic_cpu, no_pic = [], None, []
for p in PCS:
    name, sub = pc_name(p)
    got = False
    for r in p['runs']:
        if r.get('method') != 'picture':
            continue
        got = True
        if r['on'] == 'cpu':
            pic_cpu = dict(name=name, lo=r['picture'][0], hi=r['picture'][1], date=r['date'])
            continue
        pics.append(dict(name=name, sub=sub if r['on'] == 'card' else f"{p.get('chip', '')}, built-in graphics",
                         lo=r['picture'][0], hi=r['picture'][1], first=r.get('first'), date=r['date']))
    if not got and p['kind'] == 'laptop' and p['ram'] <= 8:
        no_pic.append(name)
pics.sort(key=lambda x: x['hi'])
PMAX = 180


def fig_pics():
    rows = []
    for x in pics:
        val = rng(x['lo'], x['hi'], ' s')
        extra = f"<br>First picture after start: {x['first']} s (the model loads)" if x.get('first') else ''
        tip = f"<b>{esc(x['name'])}</b><br>{esc(x['sub'])}<br><b>{val} per picture</b>{extra}<br><span>{x['date']}</span>"
        w = x['hi'] / PMAX * 100
        seg = (f'<i class="lo" style="flex:{x["lo"]}"></i><i class="hi" style="flex:{x["hi"] - x["lo"]}"></i>' if x['hi'] > x['lo'] else '<i class="lo" style="flex:1"></i>')
        rows.append(f'''<div class="hb-row" tabindex="0" data-tip="{esc(tip)}">
  <div class="hb-lbl">{esc(x['name'])}<small>{esc(x['sub'])}</small></div>
  <div class="hb-area"><span class="hb-bar" style="width:{w:.2f}%">{seg}</span><b class="hb-val" style="left:{w:.2f}%">{val}</b></div>
</div>''')
    ticks = ''.join(f'<span style="left:{t / PMAX * 100:.2f}%">{t} s</span>' for t in range(0, PMAX + 1, 60))
    trows = ''.join(f"<tr><td>{esc(x['name'])}</td><td>{esc(x['sub'])}</td><td>{rng(x['lo'], x['hi'], ' s')}</td><td>{x['first'] or ''}{' s' if x['first'] else ''}</td><td>{x['date']}</td></tr>" for x in pics)
    if pic_cpu:
        trows += f"<tr><td>{esc(pic_cpu['name'])}</td><td>processor only</td><td>{rng(pic_cpu['lo'], pic_cpu['hi'], ' s')}</td><td></td><td>{pic_cpu['date']}</td></tr>"
    for n in no_pic:
        trows += f"<tr><td>{esc(n)}</td><td>8 GB of memory</td><td>can't: the picture AI alone needs about 7 GB</td><td></td><td></td></tr>"
    return f'''<figure class="ix-fig" id="fig-3">
<figcaption><span class="fig-n">Figure 3</span> Time to make one picture<span class="fig-u">Seconds (lower is faster). One 512 × 512 picture, Z-Image Turbo, 8 steps.</span></figcaption>
<div class="hb">{''.join(rows)}
<div class="hb-row hb-axisrow" aria-hidden="true"><div class="hb-lbl"></div><div class="hb-area hb-axis">{ticks}</div></div>
</div>
<details class="ix-table"><summary>Show as a table</summary><div class="tbl"><table><thead><tr><th>PC</th><th>Ran on</th><th>Per picture</th><th>First picture</th><th>Date</th></tr></thead><tbody>{trows}</tbody></table></div></details>
</figure>'''


# ---------- Figure 4: what home PCs have (Steam Hardware Survey, November 2026) ----------
STEAM = {
    'ram': [('16 GB', 41.39), ('32 GB', 37.38), ('Everything else', 21.23)],
    'vram': [('8 GB', 35.01), ('12 GB', 20.81), ('16 GB', 17.07), ('Everything else', 27.11)],
}
STEAM_SRC = ('<a href="https://store.steampowered.com/hwsurvey/" rel="noopener">Steam Hardware &amp; Software Survey</a>, November 2026, '
             'as reported by <a href="https://www.techpowerup.com/355460/steam-hardware-survey-rtx-5070-retakes-top-spot-as-linux-keeps-climbing" rel="noopener">TechPowerUp</a> '
             'and <a href="https://shiftdelete.net/en/steam-hardware-survey-november-2026-nvidia-rtx-5070" rel="noopener">ShiftDelete</a>')


def mini(rows, title):
    out = []
    for lbl, v in rows:
        tip = f"<b>{esc(title)}: {esc(lbl)}</b><br>{v:.2f}% of Steam PCs"
        out.append(f'''<div class="hb-row" tabindex="0" data-tip="{esc(tip)}"><div class="hb-lbl">{esc(lbl)}</div>
<div class="hb-area"><span class="hb-bar" style="width:{v / 50 * 100:.2f}%"><i class="lo" style="flex:1"></i></span><b class="hb-val" style="left:{v / 50 * 100:.2f}%">{v:.1f}%</b></div></div>''')
    return ''.join(out)


def fig_steam():
    return f'''<figure class="ix-fig" id="fig-4">
<figcaption><span class="fig-n">Figure 4</span> What gaming PCs have: memory and graphics memory<span class="fig-u">Share of PCs in Steam's survey, November 2026.</span></figcaption>
<div class="ix-two">
<div><h4>Memory (RAM)</h4><div class="hb hb-mini">{mini(STEAM['ram'], 'RAM')}</div></div>
<div><h4>Graphics memory (VRAM)</h4><div class="hb hb-mini">{mini(STEAM['vram'], 'VRAM')}</div></div>
</div>
<p class="src">Source: {STEAM_SRC}. Valve's VRAM shares moved by about 8 to 9 points in one month, which TechPowerUp says may be a reporting error; treat the VRAM split as approximate.</p>
</figure>'''


# ---------- the open models that fit a home PC (our November 2026 review) ----------
MODELS = [
    ('Gemma 4 E2B', 'Google', 'Mar 2026', '5.1B', 'Apache 2.0', '~4 GB', 'https://gemma.ai/models/releases/'),
    ('Gemma 4 E4B', 'Google', 'Mar 2026', '8B', 'Apache 2.0', '~6 GB', 'https://gemma.ai/models/releases/'),
    ('Ling-3.0-tiny', 'inclusionAI', 'Oct 2026', '7.9B (1.3B active)', 'MIT', '4.9 GB', 'https://huggingface.co/inclusionAI/Ling-3.0-tiny'),
    ('Gemma 4 12B', 'Google', 'Jun 2026', '12B', 'Apache 2.0', '7–8 GB', 'https://gemma.ai/models/releases/'),
    ('Muse Glimmer 30B', 'Meta', 'Aug 2026', '30B', 'Apache 2.0', '14.8 GiB', 'https://huggingface.co/blog/muse-glimmer'),
    ('Qwen3.8-27B', 'Alibaba', 'Aug 2026', '27B', 'Apache 2.0', '16.6 GB', 'https://huggingface.co/Qwen/Qwen3.8-27B'),
    ('Gemma 4 26B-A4B', 'Google', 'Apr 2026', '25B (3.8B active)', 'Apache 2.0', '16–18 GB', 'https://gemma.ai/models/releases/'),
    ('Inkling 2 Mini', 'Thinking Machines', 'Nov 2026', '26.4B (3.4B active)', 'Apache 2.0 + use policy', '17.6 GB', 'https://huggingface.co/thinkingmachines'),
    ('Gemma 4 31B', 'Google', 'Jun 2026', '31B', 'Apache 2.0', '17–20 GB', 'https://gemma.ai/models/releases/'),
    ('Qwen3.6-35B-A3B', 'Alibaba', 'Apr 2026', '35B (3B active)', 'Apache 2.0', '22.1 GB', 'https://llamaperf.com/model/qwen3-6'),
]


def table_models():
    rows = ''.join(f'<tr><td><a href="{u}" rel="noopener">{esc(n)}</a></td><td>{esc(o)}</td><td>{esc(d)}</td><td>{esc(s)}</td><td>{esc(l)}</td><td>{esc(m)}</td></tr>'
                   for n, o, d, s, l, m, u in MODELS)
    return f'''<div class="tbl ix-plain"><table><thead><tr><th>Model</th><th>From</th><th>Released</th><th>Size (parameters)</th><th>Licence</th><th>Memory at 4-bit, before chat</th></tr></thead><tbody>{rows}</tbody></table></div>'''


# ---------- CSV ----------
def write_csv():
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    cols = ['pc', 'kind', 'graphics', 'vram_gb', 'ram_gb', 'processor', 'memory_bandwidth_gbs', 'ai_model', 'model_file_gb', 'ran_on',
            'writes_tok_s_low', 'writes_tok_s_high', 'reads_tok_s_low', 'reads_tok_s_high', 'picture_s_low', 'picture_s_high', 'first_picture_s',
            'measured_with', 'app_version', 'date', 'notes']
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(cols)
    n = 0
    for p in PCS:
        for r in p['runs']:
            e = ENG.get(r.get('engine'), {})
            notes = '; '.join(x for x in [
                'approximate' if r.get('approx') else '', 'shorter answers' if r.get('short') else '',
                'second sample' if r.get('second') else '', f"crashed at a {r['crash']}-token window" if r.get('crash') else ''] if x)
            w.writerow([p['id'], p['kind'], p.get('chip') or p['gpu'], p['vram'], p['ram'], p.get('cpu', ''), p.get('bw') or '',
                        e.get('name', 'Z-Image Turbo (512x512, 8 steps)' if r['method'] == 'picture' else ''), e.get('gb', ''), ON.get(r['on'], r['on']),
                        *(r.get('writes') or ['', '']), *(r.get('reads') or ['', '']), *(r.get('picture') or ['', '']), r.get('first', ''),
                        METHOD[r['method']], r.get('v', ''), r['date'], notes])
            n += 1
    open(os.path.join(OUT, 'data', CSV_NAME), 'w', encoding='utf-8', newline='').write(buf.getvalue())
    return n


N_ROWS = write_csv()
DATES = sorted(r['date'] for p in PCS for r in p['runs'])
N_PCS = len(PCS)


def mkey(name):
    """one key per model across sources: 'Qwen4 35B-A3B', 'Qwen4 35B A3B (Xhigh)' -> 'qwen435ba3b'."""
    return re.sub(r'[^a-z0-9]', '', re.sub(r'\s*\([^)]*\)', '', name).lower())


def dm(k):
    return f' data-m="{k}"' if k else ''


# ---------- outside data: model intelligence (our review of public scoreboards, checked 21 Nov 2026) ----------
AA_V5 = [('Qwen4 35B-A3B', 'Alibaba · 35B, 3B active', 24.7), ('Qwen3.8-27B', 'Alibaba · 27B', 20), ('Inkling 2 Mini', 'Thinking Machines · 26.4B', 20), ('Muse Glimmer 30B', 'Meta · 30B', 6.3),
         ('LFM3-1.7B', 'Liquid AI · 1.7B', 6), ('Gemma 4 E4B', 'Google · 8B', 5), ('Gemma 4 31B', 'Google · 31B', 4.4)]
AA_PROGRESS = [('Qwen3.8-27B', 'small', 303), ('Muse Glimmer 30B', 'small', 267), ('Qwen3.6-35B-A3B', 'small', 261), ('Gemma 4 31B', 'small', 254),
               ('MiniCPM5-2B', 'tiny', 221), ('LFM3-1.7B', 'tiny', 216), ('Granite 4.2 3B', 'tiny', 191)]
ARENA_ES = [('Gemma 4 31B', 'Google', 82), ('Gemma 4 26B-A4B', 'Google', 131), ('gpt-oss-120b', 'OpenAI', 193), ('Llama 4 Maverick', 'Meta', 226), ('gpt-oss-20b', 'OpenAI', 247)]
WRITES = [('Gemma 4 31B', '39M', "Artificial Analysis spring index", 'https://artificialanalysis.ai/articles/gemma-4-everything-you-need-to-know'),
          ('Qwen3.5-27B', '98M', "Artificial Analysis spring index", 'https://artificialanalysis.ai/articles/gemma-4-everything-you-need-to-know'),
          ('LFM3-1.7B', '172M (class median 55.9M)', 'Artificial Analysis model page', 'https://artificialanalysis.ai/models/lfm3-1-7b'),
          ('Qwen3.5 small models', '240M–390M', 'Artificial Analysis', 'https://artificialanalysis.ai/articles/qwen3-5-small-models')]
AA_SRC = '<a href="https://artificialanalysis.ai/models/open-source" rel="noopener">Artificial Analysis</a>'
ARENA_SRC = '<a href="https://arena.ai/leaderboard/text/spanish" rel="noopener">Arena, Spanish text leaderboard</a>'


def bars(rows, vmax, fmt, tipf, ticks, tickfmt=str, lbl=230):
    """Single-series horizontal bars. rows: (label, sublabel, value)."""
    out = []
    for name, sub, v in rows:
        w = v / vmax * 100
        out.append(f'''<div class="hb-row" tabindex="0" data-tip="{esc(tipf(name, sub, v))}">
  <div class="hb-lbl">{esc(name)}{f'<small>{esc(sub)}</small>' if sub else ''}</div>
  <div class="hb-area"><span class="hb-bar" style="width:{w:.2f}%"><i class="lo" style="flex:1"></i></span><b class="hb-val" style="left:{w:.2f}%">{fmt(v)}</b></div>
</div>''')
    t = ''.join(f'<span style="left:{x / vmax * 100:.2f}%">{tickfmt(x)}</span>' for x in ticks)
    return f'<div class="hb" style="--lbl:{lbl}px">{"".join(out)}<div class="hb-row hb-axisrow" aria-hidden="true"><div class="hb-lbl"></div><div class="hb-area hb-axis">{t}</div></div></div>'


def fig(n, title, unit, body, table_head=None, table_rows=None, src=''):
    tbl = ''
    if table_head:
        tbl = (f'<details class="ix-table"><summary>Show as a table</summary><div class="tbl"><table><thead><tr>'
               + ''.join(f'<th>{h}</th>' for h in table_head) + '</tr></thead><tbody>'
               + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in table_rows) + '</tbody></table></div></details>')
    return (f'<figure class="ix-fig" id="fig-{n.replace(".", "-")}"><figcaption><span class="fig-n">Figure {n}</span> {title}<span class="fig-u">{unit}</span></figcaption>'
            f'{body}{tbl}{f"<p class=src>{src}</p>" if src else ""}</figure>')


def renum(html_fig, n):
    return re.sub(r'<span class="fig-n">Figure \d+</span>', f'<span class="fig-n">Figure {n}</span>', html_fig, count=1)


CITE = f'GreenCube Local AI Index, {EDITION} edition. GreenCube, 2026. {URL}'
TOOLTIP_JS = r'''<script>
(() => {
  const tip = document.createElement('div'); tip.className = 'ix-tip'; tip.setAttribute('role', 'tooltip'); document.body.appendChild(tip);
  const show = (el, x, y) => {
    tip.innerHTML = el.dataset.tip; tip.classList.add('on');
    const r = tip.getBoundingClientRect(); let L = x + 14, T = y + 14;
    if (L + r.width > innerWidth - 8) L = x - r.width - 14;
    if (T + r.height > innerHeight - 8) T = y - r.height - 14;
    tip.style.left = Math.max(8, L) + 'px'; tip.style.top = Math.max(8, T) + 'px';
  };
  const hide = () => tip.classList.remove('on');
  document.querySelectorAll('[data-tip]').forEach((el) => {
    el.addEventListener('mousemove', (e) => show(el, e.clientX, e.clientY));
    el.addEventListener('mouseleave', hide);
    el.addEventListener('focus', () => { const r = el.getBoundingClientRect(); show(el, r.left + 240, r.top + r.height / 2); });
    el.addEventListener('blur', hide);
  });
  const b = document.getElementById('cite-copy'), t = document.getElementById('cite-text');
  if (b && t) b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(t.textContent); b.textContent = 'Copied'; } catch (e) { b.textContent = 'Select the text to copy'; }
    setTimeout(() => (b.textContent = 'Copy the citation'), 1800);
  });
})();
</script>'''

speed_by = {s['name']: s for s in speed}
lap16 = next(s for s in speed if s['name'].startswith('16 GB'))
lap8 = next(s for s in speed if s['name'].startswith('8 GB'))
rtx3060 = speed_by['RTX 3060']

# ================= dashboard layout (chart cards with tabs, columns, scatter) =================
PC_N = f'{N_PCS} of {N_PCS} PCs'
C_CARD, C_CPU = '#6B8E3D', '#4F7CC4'   # validated pair: graphics card / processor only


def vcol(rows, vmax, ticks, fmt, tickfmt=str, h=250):
    """Vertical columns. rows: dict(name, sub, lo, hi, cls, tip, val)."""
    grid = ''.join(f'<span class="vc-g" style="bottom:{t / vmax * 100:.3f}%"><em>{tickfmt(t)}</em></span>' for t in ticks)
    cols = []
    for r in rows:
        hp = min(r['hi'], vmax) / vmax * 100
        seg = (f'<i class="lo" style="flex:{r["lo"]}"></i><i class="hi" style="flex:{r["hi"] - r["lo"]}"></i>' if r['hi'] > r['lo'] else '<i class="lo" style="flex:1"></i>')
        sub_html = f'<small>{esc(r["sub"])}</small>' if r.get('sub') else ''
        cols.append(f'<div class="vc-col {r.get("cls", "")}"{dm(r.get("m"))} tabindex="0" data-tip="{esc(r["tip"])}"><div class="vc-plot">'
                    f'<b class="vc-val" style="bottom:calc({hp:.2f}% + 6px)">{r["val"]}</b><span class="vc-bar" style="height:{hp:.2f}%">{seg}</span></div>'
                    f'<div class="vc-lbl">{esc(r["name"])}{sub_html}</div></div>')
    return f'<div class="vc"><div class="vc-in" style="--h:{h}px;--n:{len(rows)}"><div class="vc-axis">{grid}</div><div class="vc-cols">{"".join(cols)}</div></div></div>'


def legend(items):
    return '<div class="cc-leg">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in items) + '</div>'


MODEL_CARDS = {'intel-card', 'aa-open-card', 'kingy-card'}


def card(cid, title, sub, count, panels, desc='', tag=''):
    """panels: list of (tab label, html). One panel = no tabs."""
    tabs = ''
    if len(panels) > 1:
        tabs = '<div class="cc-tabs" role="tablist">' + ''.join(
            f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{t}</button>' for i, (t, _) in enumerate(panels)) + '</div>'
    body = ''.join(f'<div class="cc-p" data-i="{i}"{"" if i == 0 else " hidden"}>{h}</div>' for i, (_, h) in enumerate(panels))
    mp = '<button type="button" class="cc-mp">Choose models</button>' if cid in MODEL_CARDS else ''
    cnt = f'<div class="cc-count">{count}{" · " if count and mp else ""}{mp}</div>' if (count or mp) else ''
    foot = (f'<div class="cc-foot"><span class="wm"><i></i>GreenCube Local AI Index</span>'
            f'<span>{tag + " · " if tag else ""}<a href="/local-ai-index/methods">Methodology</a></span></div>')
    return (f'<div class="cc" id="{cid}"><div class="cc-head"><h3>{title}</h3><div class="cc-sub">{sub}</div>{cnt}</div>{tabs}{body}{foot}'
            f'{f"<p class=cc-desc>{desc}</p>" if desc else ""}</div>')


# ---- speed: writes per PC (colour = what it ran on) ----
def speed_cols(h=250):
    rows = []
    for s in speed:
        cpu = s['on'] == 'processor only'
        val = ('~' if s['approx'] else '') + rng(s['lo'], s['hi'])
        rows.append(dict(name=s['name'], sub=s['eng'].split(' (')[0], lo=s['lo'], hi=s['hi'], cls='cpu' if cpu else '', val=val,
                         tip=f"<b>{esc(s['name'])}</b><br>{esc(s['sub'])}<br>{esc(s['eng'])} on the {esc(s['on'])}<br><b>{val} tokens/s</b><br><span>{esc(s['method'])}, {s['date']}</span>"))
    return vcol(rows, 80, [0, 20, 40, 60, 80], None, h=h)


def speed_table():
    return ('<div class="tbl"><table><thead><tr><th>PC</th><th>Hardware</th><th>AI model</th><th>Ran on</th><th>Tokens/s</th><th>Measured with</th><th>Date</th></tr></thead><tbody>'
            + ''.join(f"<tr><td>{esc(s['name'])}</td><td>{esc(s['sub'])}</td><td>{esc(s['eng'])}</td><td>{esc(s['on'])}</td><td>{('~' if s['approx'] else '') + rng(s['lo'], s['hi'])}</td><td>{esc(s['method'])}</td><td>{s['date']}</td></tr>" for s in speed)
            + '</tbody></table></div>')


def pairs_cols():
    rows = []
    for x in pairs:
        k = x['card'] / x['cpu']
        tip = f"<b>{esc(x['name'])}</b><br>Processor only: {x['cpu']:g} tokens/s<br>Graphics card: {x['card']:g} tokens/s<br><b>{k:.1f}× faster on the card</b><br><span>Cube 4B, {esc(x['method'])}, {x['date']}</span>"
        rows.append(dict(name=x['name'], sub=f'{k:.1f}× faster', lo=x['card'], hi=x['card'], val=f"{x['card']:g}", tip=tip, cpu=x['cpu']))
    # grouped: two bars per PC, processor then card
    grid = ''.join(f'<span class="vc-g" style="bottom:{t / 80 * 100:.3f}%"><em>{t}</em></span>' for t in [0, 20, 40, 60, 80])
    cols = ''.join(f'''<div class="vc-col vc-pair" tabindex="0" data-tip="{esc(r['tip'])}"><div class="vc-plot">
<span class="vc-bar cpu" style="height:{r['cpu'] / 80 * 100:.2f}%;left:calc(50% - 13px)"><i class="lo" style="flex:1"></i></span><b class="vc-val sm" style="bottom:calc({r['cpu'] / 80 * 100:.2f}% + 5px);left:calc(50% - 13px)">{r['cpu']:g}</b>
<span class="vc-bar" style="height:{r['hi'] / 80 * 100:.2f}%;left:calc(50% + 13px)"><i class="lo" style="flex:1"></i></span><b class="vc-val sm" style="bottom:calc({r['hi'] / 80 * 100:.2f}% + 5px);left:calc(50% + 13px)">{r['val']}</b>
</div><div class="vc-lbl">{esc(r['name'])}<small>{r['sub']}</small></div></div>''' for r in rows)
    return legend([(C_CPU, 'Processor only'), (C_CARD, 'Graphics card')]) + f'<div class="vc"><div class="vc-in" style="--h:250px;--n:{len(rows)}"><div class="vc-axis">{grid}</div><div class="vc-cols">{cols}</div></div></div>'


def reads_cols():
    rows = []
    for p in PCS:
        r = next((r for r in p['runs'] if r.get('reads') and not r.get('second') and r.get('on') in ('card', 'split', 'cpu') and r['method'] in ('app', 'bench')
                  and (r.get('engine') == 'e4b' and r['on'] != 'cpu' or p['kind'] == 'laptop')), None)
        if not r:
            continue
        name, sub = pc_name(p)
        lo, hi = r['reads']
        rows.append(dict(name=name, sub=ENG[r['engine']]['name'].split(' (')[0], lo=lo, hi=hi, cls='cpu' if r['on'] == 'cpu' else '', val=rng(lo, hi),
                         tip=f"<b>{esc(name)}</b><br>{esc(sub)}<br>Reads {rng(lo, hi)} tokens/s<br><span>{esc(METHOD[r['method']])}, {r['date']}</span>"))
    rows.sort(key=lambda x: -x['hi'])
    return vcol(rows, 2000, [0, 500, 1000, 1500, 2000], None, tickfmt=lambda t: f'{t:,}')


def pics_cols():
    rows = []
    for x in pics:
        val = rng(x['lo'], x['hi'], ' s')
        extra = f"<br>First picture after start: {x['first']} s" if x.get('first') else ''
        rows.append(dict(name=x['name'], sub='built-in graphics' if 'built-in' in x['sub'] else x['sub'].split(' · ')[0], lo=x['lo'], hi=x['hi'],
                         cls='cpu' if 'built-in' in x['sub'] else '', val=val, tip=f"<b>{esc(x['name'])}</b><br>{esc(x['sub'])}<br><b>{val} per picture</b>{extra}<br><span>{x['date']}</span>"))
    return vcol(rows, 180, [0, 60, 120, 180], None, tickfmt=lambda t: f'{t} s')


# ---- intelligence ----
def aa_cols(h=250, n_max=None, pick=True):
    rows = [dict(name=n, sub=s.split(' · ')[0], lo=v, hi=v, val=f'{v:g}', m=mkey(n) if pick else '', tip=f'<b>{esc(n)}</b><br>{esc(s)}<br><b>{v:g}</b> on Intelligence Index v5.0.1') for n, s, v in AA_V5[:n_max]]
    return vcol(rows, 30, [0, 10, 20, 30], None, h=h)


def progress_cols():
    rows = [dict(name=n, sub=f'{c} model', lo=v, hi=v, val=str(v), m=mkey(n), tip=f'<b>{esc(n)}</b><br>{c} model<br><b>{v}</b> on Progress Index v1') for n, c, v in AA_PROGRESS]
    return vcol(rows, 350, [0, 100, 200, 300], None)


# memory at 4-bit (GB) for the scatter; ranges plotted at their middle, shown in full in the tooltip
SCAT = [('Qwen4 35B-A3B', 22.5, 'about 20–25 GB', 24.7, 'l'), ('Qwen3.8-27B', 16.6, '16.6 GB', 20, 'l'), ('Inkling 2 Mini', 17.6, '17.6 GB', 20, 'r'), ('Muse Glimmer 30B', 15.9, '14.8 GiB (15.9 GB)', 6.3, 'l'),
        ('Gemma 4 31B', 18.5, '17–20 GB', 4.4, 'r'), ('Gemma 4 E4B', 6, 'about 6 GB', 5, 'r')]


def scatter():
    W, H, L, R, T, B = 800, 380, 56, 24, 18, 46
    xmax, ymax = 25, 30
    X = lambda v: L + v / xmax * (W - L - R)
    Y = lambda v: H - B - v / ymax * (H - T - B)
    g = ''.join(f'<line x1="{L}" x2="{W - R}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" class="sg"/><text x="{L - 10}" y="{Y(t) + 4:.1f}" text-anchor="end" class="st">{t}</text>' for t in range(0, 31, 5))
    g += ''.join(f'<text x="{X(t):.1f}" y="{H - B + 20}" text-anchor="middle" class="st">{t} GB</text>' for t in range(0, 26, 5))
    quad = f'<rect x="{L}" y="{T}" width="{X(12) - L:.1f}" height="{Y(12.5) - T:.1f}" class="sq"/><text x="{L + 12}" y="{T + 22}" class="sql">Best for home PCs: smarter and smaller</text>'
    dots = ''
    for n, x, mem, v, side in SCAT:
        tip = f'<b>{esc(n)}</b><br>Intelligence Index v5.0.1: <b>{v:g}</b><br>Memory at 4-bit: {mem}'
        tx, anc = (X(x) - 12, 'end') if side == 'l' else (X(x) + 12, 'start')
        dots += f'<g tabindex="0" data-tip="{esc(tip)}" class="sd"{dm(mkey(n))}><circle cx="{X(x):.1f}" cy="{Y(v):.1f}" r="13" fill="transparent"/><circle cx="{X(x):.1f}" cy="{Y(v):.1f}" r="6.5" fill="{C_CARD}" stroke="#FFFFFF" stroke-width="2"/><text x="{tx:.1f}" y="{Y(v) + 4:.1f}" text-anchor="{anc}" class="sl">{esc(n)}</text></g>'
    axes = f'<text x="{(L + W - R) / 2:.0f}" y="{H - 6}" text-anchor="middle" class="sa">Memory the model needs at 4-bit, before any chat (lower is better)</text><text transform="translate(14 {(T + H - B) / 2:.0f}) rotate(-90)" text-anchor="middle" class="sa">Intelligence Index v5.0.1</text>'
    return f'<div class="sc"><svg viewBox="0 0 {W} {H}" role="img" aria-label="Intelligence Index v5 score against memory needed, for open models that fit a PC">{quad}{g}{axes}{dots}</svg></div>'


def arena_table():
    return ('<div class="tbl"><table><thead><tr><th>Model</th><th>From</th><th>Rank on the Spanish board</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{esc(n)}</td><td>{esc(o)}</td><td>#{r}</td></tr>' for n, o, r in ARENA_ES) + '</tbody></table></div>')


def writes_table():
    return ('<div class="tbl"><table><thead><tr><th>Model</th><th>Output tokens to finish the test</th><th>Source</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{esc(n)}</td><td>{esc(t)}</td><td><a href="{u}" rel="noopener">{esc(s)}</a></td></tr>' for n, t, s, u in WRITES) + '</tbody></table></div>')


def lc_cols():
    rows = [dict(name='Before', sub='7 Dec, morning build', lo=16, hi=16, val='~16', cls='cpu', tip='<b>Before</b><br>About 16 mistakes caused by the app<br>6 chats, 81 messages'),
            dict(name='After one day', sub='7 Dec, evening build', lo=6, hi=6, val='~6', tip='<b>After one day of changes</b><br>About 6 mistakes caused by the app<br>6 chats, 81 messages')]
    return vcol(rows, 20, [0, 5, 10, 15, 20], None, h=200)


STEAM_BARS = (f'<div class="ix-two"><div><h4>Memory (RAM)</h4><div class="hb hb-mini">{mini(STEAM["ram"], "RAM")}</div></div>'
              f'<div><h4>Graphics memory (VRAM)</h4><div class="hb hb-mini">{mini(STEAM["vram"], "VRAM")}</div></div></div>')

TABS_JS = r'''<script>
document.querySelectorAll('.cc').forEach((c) => {
  const bs = c.querySelectorAll('.cc-tabs button'), ps = c.querySelectorAll(':scope > .cc-p');
  bs.forEach((b) => b.addEventListener('click', () => {
    bs.forEach((x) => x.setAttribute('aria-selected', x === b ? 'true' : 'false'));
    ps.forEach((p) => (p.hidden = p.dataset.i !== b.dataset.i));
  }));
});
</script>'''

CH_LEG = legend([(C_CARD, 'Graphics card'), (C_CPU, 'Processor only (no graphics card)')])
LIGHT_NOTE = 'Solid = typical low end, light = typical high end.'

# ---------- cards ----------
c_speed = card('speed-card', 'Our measurements: real chats on 10 everyday PCs', 'Tokens per second with a small AI model, measured by us on PCs people own, from 8 GB laptops to gaming PCs · Higher is better · Reading speed is about 5', PC_N, [
    ('By PC', CH_LEG + speed_cols()),
    ('Graphics card vs processor', pairs_cols()),
    ('Reading your message', CH_LEG + reads_cols()),
    ('Table', speed_table()),
], desc=f'<strong>Answer speed</strong> is how fast the answer appears. Desktops ran Cube 4B (Gemma 4 E4B, {ENG["e4b"]["gb"]} GB) on the graphics card; laptops ran Cube 2B (Gemma 4 E2B, {ENG["e2b"]["gb"]} GB) on the processor. {LIGHT_NOTE} <strong>Reading your message</strong> is how fast the AI takes in what you send before it starts answering; it varies with message length. People read about 4 words a second (<a href="https://doi.org/10.1016/j.jml.2019.104047" rel="noopener">Brysbaert, 2019</a>), roughly 5 tokens.')

c_pics = card('pictures-card', 'Time to make one picture', 'Seconds per 512 × 512 picture, Z-Image Turbo, 8 steps · Lower is better', f'{len(pics)} of {N_PCS} PCs',
              [('By PC', CH_LEG + pics_cols())],
              desc=f'Timed from pressing the button to the finished picture. The first picture after starting takes longer while the model loads (83 s on the RTX 2080 Ti). On the processor alone, the 16 GB laptop took {rng(pic_cpu["lo"], pic_cpu["hi"])} s; an 8 GB laptop can\'t make pictures, because the picture AI needs about 7 GB by itself.')

c_intel = card('intel-card', 'Intelligence of open models that fit a PC', 'Artificial Analysis Intelligence Index v5.0.1, mostly reasoning and agent tasks · Higher is better', f'{len(AA_V5)} open models',
               [('Intelligence Index', aa_cols()), ('Intelligence vs memory', scatter()), ('Progress Index (small and tiny)', progress_cols())],
               desc=f'Scores from {AA_SRC}, checked 21 November 2026 (Qwen4 35B-A3B, released 4 December, read 8 December); the Progress Index v1 is a separate 100–300 scale for models up to 40B. <strong>Scores only compare within one version</strong>: Gemma 4 31B scored 39 on the April index and 4.4 on v5, and Qwen3.8-27B went from 52 to 20. Memory is roughly what the model needs at 4-bit before any chat.',
               tag='Outside data')

c_arena = card('arena-card', 'Which answers Spanish speakers prefer', 'Rank on the Arena Spanish leaderboard, 192,055 human votes · Lower is better', f'{len(ARENA_ES)} open models', [('Ranks', arena_table())],
               desc=f'Source: {ARENA_SRC}, 20 November 2026. Human votes reward the answer a person would rather read; agent tests reward solving hard problems with tools. Qwen3.8-27B does not appear in the readable part of the ranking.', tag='Outside data')

c_writes = card('writes-card', 'How much each model writes', 'Output tokens to run Artificial Analysis\'s whole test · Lower answers sooner on a PC', f'{len(WRITES)} entries', [('Output tokens', writes_table())],
                desc='On a home PC, time to a full answer is speed × length, so a model that writes less finishes sooner.', tag='Outside data')

c_long = card('long-card', 'Mistakes caused by the app in long chats', '6 long chats, 81 messages, Qwen 3.5 4B on a 16 GB laptop with a 4,096-token window · Lower is better', '1 test set', [('Before and after', lc_cols())],
              desc='Mistakes where the app gave the AI the wrong things, before and after one day of changes on 7 December 2026, with no extra instructions added to ordinary messages. The chats were written by our team; an independent set is next. Details in our <a href="https://blog.greencube.app/blog/local-ai-long-conversations">lab notes</a>.')

fits_card = card('fits-card', 'What fits on which PC', 'The models we measured, their file size, and what we saw at the edges', '3 models', [('Models', f'''<div class="tbl"><table><thead><tr><th>Model</th><th>File size</th><th>What we saw</th></tr></thead><tbody>
<tr><td>Cube 2B (Gemma 4 E2B)</td><td>{ENG['e2b']['gb']} GB</td><td>Runs on an 8 GB laptop with no graphics card ({rng(lap8['lo'], lap8['hi'])} tokens/s) and a 16 GB one ({rng(lap16['lo'], lap16['hi'])}).</td></tr>
<tr><td>Cube 4B (Gemma 4 E4B)</td><td>{ENG['e4b']['gb']} GB</td><td>Fits every graphics card we measured from 6 GB up; on a 4 GB card it splits between card and processor (about 20 tokens/s).</td></tr>
<tr><td>Cube 12B (Gemma 4 12B)</td><td>{ENG['12b']['gb']} GB</td><td>Ran on an 8 GB RX 5700 XT at 20 to 36 tokens/s, and crashed when the chat memory was raised to 8,192 tokens.</td></tr>
</tbody></table></div>''')], desc='On a 16 GB laptop whose graphics share the system memory, the AI gets a working memory of about 4,096 tokens, roughly 2,000 tokens of conversation.')

models_card = card('open-models', 'Open models that fit a home PC', 'Notable 2026 open models, smallest first · Memory at 4-bit before any chat', f'{len(MODELS)} models', [('Models', table_models().replace('class="tbl ix-plain"', 'class="tbl"'))],
                   desc='From each model\'s official page, checked 21 November 2026. Sizes are approximate; the chat itself needs more memory.', tag='Outside data')
img_card = card('img-models', 'Open picture models free for commercial use', 'Elo on Artificial Analysis\'s open-weights image leaderboard · Higher is better', '2 models',
                [('Elo', '<div class="tbl"><table><thead><tr><th>Model</th><th>Licence</th><th>Elo</th><th>Rank (open weights)</th></tr></thead><tbody><tr><td>Z-Image Turbo</td><td>Apache 2.0</td><td>936</td><td>#19</td></tr><tr><td>FLUX.2 [klein] 4B</td><td>Apache 2.0</td><td>840</td><td>#29</td></tr></tbody></table></div>')],
                desc='Source: <a href="https://artificialanalysis.ai/text-to-image/arena" rel="noopener">Artificial Analysis image leaderboard</a>, checked 21 November 2026.', tag='Outside data')


# ================= community and popularity data (blog-archive/data/index_outside.json, from index_fetch.py) =================
OD = json.load(open(os.path.join(ROOT, 'blog-archive', 'data', 'index_outside.json'), encoding='utf-8'))
KIND = {'desktop': 'Desktop card', 'laptop': 'Laptop card', 'igpu': 'Built-in graphics', 'apple': 'Apple', 'pro': 'Workstation / datacenter'}
BOARD_URL = {'CUDA': 'https://github.com/ggml-org/llama.cpp/discussions/15013', 'Vulkan': 'https://github.com/ggml-org/llama.cpp/discussions/10879',
             'ROCm': 'https://github.com/ggml-org/llama.cpp/discussions/15021', 'Metal': 'https://github.com/ggml-org/llama.cpp/discussions/4167',
             'SYCL': 'https://github.com/ggml-org/llama.cpp/discussions/23313'}
BOARD_LINKS = ', '.join(f'<a href="{u}" rel="noopener">{b}</a>' for b, u in BOARD_URL.items())

# one row per chip: the fastest backend for answer speed (and its reading speed)
_chip = {}
for g in OD['gpus']:
    if g['name'] not in _chip or g['tg'] > _chip[g['name']]['tg']:
        _chip[g['name']] = g
GPUS = sorted(_chip.values(), key=lambda g: -g['tg'])
N_GPU = len(GPUS)
N_CONSUMER = sum(1 for g in GPUS if g['kind'] != 'pro')


def gl_block(metric, label, unit):
    rows = sorted(GPUS, key=lambda g: -g[metric])
    out = []
    for g in rows:
        other = 'pp' if metric == 'tg' else 'tg'
        tip = (f"<b>{esc(g['name'])}</b><br>{KIND[g['kind']]}{(' · ' + esc(g['detail'])) if g['detail'] else ''}<br>"
               f"Answer speed: <b>{g['tg']:.0f}</b> tokens/s<br>Reading speed: <b>{g['pp']:,.0f}</b> tokens/s<br><span>llama.cpp {g['backend']} board, build {esc(g['commit'] or '?')}</span>")
        out.append(f'<div class="gl-row" data-k="{g["kind"]}" data-n="{esc(g["name"].lower())}" data-v="{g[metric]:.2f}" tabindex="0" data-tip="{esc(tip)}">'
                   f'<span class="gl-rk"></span><span class="gl-nm">{esc(g["name"])}<small>{KIND[g["kind"]]} · {g["backend"]}</small></span>'
                   f'<span class="gl-tr"><i></i></span><b>{g[metric]:,.0f}</b></div>')
    chips = ''.join(f'<option value="{k}"{" selected" if k == "all" else ""}>{t}</option>' for k, t in
                    [('all', 'All graphics cards and chips'), ('home', 'Home PCs (no workstation cards)'), ('desktop', 'Desktop cards'), ('laptop', 'Laptop cards'), ('igpu', 'Built-in graphics'), ('apple', 'Apple'), ('pro', 'Workstation &amp; datacenter')])
    return (f'<div class="gl"><div class="gl-ctl"><input type="search" class="gl-q" placeholder="Find your graphics card or chip, e.g. RTX 3060" aria-label="Find your graphics card">'
            f'<label class="gl-sel"><span>Show</span><select class="gl-k">{chips}</select></label></div><div class="gl-hd"><span>#</span><span>Graphics card or chip</span><span>{label} ({unit})</span></div>'
            f'<div class="gl-list">{"".join(out)}</div><p class="gl-none" hidden>No match. Try a shorter name, like "3060" or "780M".</p>'
            f'<button type="button" class="gl-more">Show all</button></div>')


r3060 = _chip.get('RTX 3060')
c_gpu = card('gpu-board', 'Speed by graphics card: community leaderboard',
             'Llama 2 7B at 4-bit (a 3.8 GB file), llama.cpp\'s standard test · Higher is better', f'{N_GPU} graphics cards and chips ({N_CONSUMER} for home PCs)', [
                 ('Answer speed', gl_block('tg', 'Answer speed', 'tokens/s')),
                 ('Reading speed', gl_block('pp', 'Reading speed', 'tokens/s')),
             ], tag='Community data',
             desc=(f'From the llama.cpp community scoreboards ({BOARD_LINKS}), read {OD["fetched"]}: the same model and test on every chip, posted by owners and checked by the board maintainers. '
                   f'Each chip is shown with its fastest backend, flash attention off. Answer speed is the 128-token generation test; reading speed is the 512-token prompt test. '
                   f'<strong>This is a short fixed test with an older 7B model, so it ranks chips fairly but runs faster than real chats</strong>: '
                   + (f'the RTX 3060 scores {r3060["tg"]:.0f} here, and wrote {rng(rtx3060["lo"], rtx3060["hi"])} tokens a second in real chats with a 4B model in our own tests. ' if r3060 else '')
                   + 'Driver, operating system and memory speed move results for the same chip.'))

# ---- Ollama: all-time pulls ----
def fam(name):
    n = name.lower()
    for rx, f in [(r'^qwen|qwq', 'Qwen (Alibaba)'), (r'^gemma|codegemma|embeddinggemma', 'Gemma (Google)'), (r'^llama|codellama', 'Llama (Meta)'), (r'deepseek', 'DeepSeek'),
                  (r'^mistral|mixtral|codestral|ministral|devstral|magistral', 'Mistral'), (r'^phi', 'Phi (Microsoft)'), (r'gpt-oss', 'gpt-oss (OpenAI)'),
                  (r'^glm', 'GLM (Z.ai)'), (r'granite', 'Granite (IBM)'), (r'nemotron', 'Nemotron (NVIDIA)')]:
        if re.search(rx, n):
            return f
    return 'Other'


chat = [m for m in OD['ollama'] if 'embedding' not in m['caps']]
fam_sum = {}
for m in chat:
    fam_sum[fam(m['model'])] = fam_sum.get(fam(m['model']), 0) + m['pulls']
fam_rows = sorted(((f, v) for f, v in fam_sum.items() if f != 'Other'), key=lambda x: -x[1])[:10]
fmt_m = lambda v: f'{v / 1e6:.1f}M'
o_models = bars([(m['model'], ', '.join(m['sizes'][:4]), m['pulls']) for m in chat[:15]], max(m['pulls'] for m in chat[:15]) * 1.12, fmt_m,
                lambda n, s, v: f'<b>{esc(n)}</b><br>{esc(s)}<br><b>{v / 1e6:.1f}M</b> downloads (all time)', [0, 50e6, 100e6], lambda t: f'{t / 1e6:.0f}M', lbl=170)
o_fams = bars([(f, '', v) for f, v in fam_rows], fam_rows[0][1] * 1.12, fmt_m, lambda n, s, v: f'<b>{esc(n)}</b><br><b>{v / 1e6:.1f}M</b> downloads, all models in the family',
              [0, 100e6, 200e6, 300e6], lambda t: f'{t / 1e6:.0f}M', lbl=170)
c_ollama = card('ollama-card', 'Most downloaded local models (Ollama)', 'All-time downloads ("pulls") in the Ollama library · Chat models, embedding models left out',
                f'{len(chat)} chat models', [('By model', o_models), ('By family', o_fams)], tag='Outside data',
                desc=f'From the public <a href="https://ollama.com/library?sort=popular" rel="noopener">Ollama library</a>, read {OD["fetched"]}. All-time totals favour older models: Llama 3.1 has had more than a year longer to collect downloads than Gemma 4.')

# ---- Hugging Face: last 30 days, GGUF files, by family ----
def hf_fam(i):
    n = i.lower()
    for rx, f in [(r'qwen-image|z-image|wan2|hyperflow|umt5|-image', 'Picture and video models'), (r'asr|whisper|parakeet|tts|audio|yue|ace-step', 'Speech and music models'),
                  (r'embed', 'Embedding models'), (r'qwen', 'Qwen'), (r'gemma', 'Gemma'), (r'inkling', 'Inkling'), (r'ornith', 'Ornith'), (r'minimax', 'MiniMax'),
                  (r'deepseek', 'DeepSeek'), (r'glm', 'GLM'), (r'lfm', 'LFM (Liquid)'), (r'nemotron', 'Nemotron'), (r'bonsai', 'Bonsai')]:
        if re.search(rx, n):
            return f
    return 'Other text models'


hf_sum = {}
for m in OD['hf']:
    hf_sum[hf_fam(m['id'])] = hf_sum.get(hf_fam(m['id']), 0) + m['downloads']
hf_total = sum(hf_sum.values())
hf_rows = sorted(hf_sum.items(), key=lambda x: -x[1])[:10]
qwen_share = hf_sum.get('Qwen', 0) / hf_total * 100
c_hf = card('hf-card', 'What people are downloading now (Hugging Face)', 'Downloads in the last 30 days of the 100 most downloaded local model files (GGUF), by family',
            f'{len(OD["hf"])} model files', [('By family', bars([(f, f'{v / hf_total * 100:.0f}% of the top 100', v) for f, v in hf_rows], hf_rows[0][1] * 1.12, fmt_m,
                                                               lambda n, s, v: f'<b>{esc(n)}</b><br>{v / 1e6:.1f}M downloads in 30 days<br>{esc(s)}', [0, 50e6, 100e6, 150e6], lambda t: f'{t / 1e6:.0f}M', lbl=190))],
            tag='Outside data',
            desc=f'From the <a href="https://huggingface.co/models?library=gguf&sort=downloads" rel="noopener">Hugging Face model hub</a> API, read {OD["fetched"]}. GGUF is the file format most local AI apps run. '
                 f'Qwen-based files make up {qwen_share:.0f}% of these downloads, including community re-uploads and fine-tunes. The most downloaded single file was {esc(OD["hf"][0]["id"].split("/")[-1].replace("-GGUF", ""))}.')

GL_JS = r'''<script>
document.querySelectorAll('.gl').forEach((g) => {
  const rows = [...g.querySelectorAll('.gl-row')], q = g.querySelector('.gl-q'), more = g.querySelector('.gl-more'), none = g.querySelector('.gl-none');
  let kind = 'all', all = false;
  const paint = () => {
    const t = q.value.trim().toLowerCase();
    const vis = rows.filter((r) => (kind === 'all' || (kind === 'home' ? r.dataset.k !== 'pro' : r.dataset.k === kind)) && (!t || r.dataset.n.includes(t)));
    const max = Math.max(1, ...vis.map((r) => +r.dataset.v));
    rows.forEach((r) => (r.hidden = true));
    vis.forEach((r, i) => {
      r.hidden = !all && !t && i >= 25;
      r.querySelector('.gl-rk').textContent = i + 1;
      r.querySelector('.gl-tr i').style.width = (+r.dataset.v / max * 100).toFixed(1) + '%';
    });
    none.hidden = vis.length > 0;
    more.hidden = all || !!t || vis.length <= 25;
    more.textContent = 'Show all ' + vis.length;
  };
  g.querySelector('.gl-k').addEventListener('change', (e) => { kind = e.target.value; paint(); });
  q.addEventListener('input', paint);
  more.addEventListener('click', () => { all = true; paint(); });
  paint();
});
</script>'''

# ================= more outside data: RigBase, Kingy, LocalScore, AA open list, Steam trend, energy =================
C_THIRD = '#D0703F'   # validated with C_CARD and C_CPU (order card, cpu, third)


def bars2(rows, vmax, fmt, ticks, tickfmt=str, lbl=230, tight=True):
    """Horizontal bars with a per-row colour class and tooltip. rows: dict(name, sub, v, tip, cls)."""
    out = []
    for r in rows:
        w = min(r['v'], vmax) / vmax * 100
        out.append(f'<div class="hb-row {r.get("cls", "")}"{dm(r.get("m"))} tabindex="0" data-tip="{esc(r["tip"])}"><div class="hb-lbl">{esc(r["name"])}{"<small>" + esc(r["sub"]) + "</small>" if r.get("sub") else ""}</div>'
                   f'<div class="hb-area"><span class="hb-bar" style="width:{w:.2f}%"><i class="lo" style="flex:1"></i></span><b class="hb-val" style="left:{w:.2f}%">{fmt(r["v"])}</b></div></div>')
    t = ''.join(f'<span style="left:{x / vmax * 100:.2f}%">{tickfmt(x)}</span>' for x in ticks)
    return f'<div class="hb{" hb-tight" if tight else ""}" style="--lbl:{lbl}px">{"".join(out)}<div class="hb-row hb-axisrow" aria-hidden="true"><div class="hb-lbl"></div><div class="hb-area hb-axis">{t}</div></div></div>'


def gpu_short(n):
    n = re.sub(r'^(NVIDIA|Nvidia)\s+(GeForce\s+)?|^AMD\s+(Radeon\s+)?(?=RX)', '', n.strip())
    n = re.sub(r'\s*\([^)]*\)|,? 6,144-core Blackwell GPU|\s+\d+\s?GB$', '', n)
    return re.sub(r'^AMD Radeon (?=8060S|890M|780M)', 'Radeon ', n.replace('SUPER', 'Super')).strip()


# ---- RigBase: one model across many home rigs ----
RIG = OD.get('rigbase', [])
RIG_MODELS = [('gpt-oss 20B', 'gpt-oss 20B'), ('Qwen3.5 9B', 'Qwen3.5 9B'), ('Gemma 4 12B', 'Gemma 4 12B'), ('Llama 3.2 3B', 'Llama 3.2 3B')]


def rig_panel(model):
    best = {}
    for x in RIG:
        if x['model'] != model: continue
        g = gpu_short(x['gpu'])
        if g not in best or x['tps'] > best[g]['tps']:
            best[g] = x
    rows = sorted(best.values(), key=lambda x: -x['tps'])
    vmax = max(x['tps'] for x in rows) * 1.12
    step = 100 if vmax > 250 else 50 if vmax > 120 else 25
    return len(rows), bars2([dict(name=gpu_short(x['gpu']), sub=re.split(r' \(|, ', x['quant'] or 'quant not stated')[0][:28], v=x['tps'], cls='cpu' if x['gpu'].startswith('Apple') else '',
                                  tip=f"<b>{esc(gpu_short(x['gpu']))}</b><br>{esc(model)}, {esc(x['quant'] or 'quant not stated')}<br><b>{x['tps']:.0f} tokens/s</b><br><span>{esc(x['engine'])} · checked by RigBase: {esc(x['checked'] or 'no')}</span>") for x in rows],
                            vmax, lambda v: f'{v:.0f}', list(range(0, int(vmax) + 1, step)), lbl=210)


_rig_panels = [(m, rig_panel(m)) for m, _ in RIG_MODELS if any(x['model'] == m for x in RIG)]
c_rig = card('rig-card', 'One model, many home rigs', 'Answer speed in tokens per second, one graphics card or chip, llama.cpp, no speculative decoding · Higher is better',
             f'{sum(n for _, (n, _) in _rig_panels)} results from {OD.get("rigbase_rows", 0):,} on RigBase',
             [(f'{m} ({n})', legend([(C_CARD, 'PC graphics card'), (C_CPU, 'Apple chip')]) + h) for m, (n, h) in _rig_panels], tag='Community data',
             desc='From <a href="https://getrigbase.com" rel="noopener">RigBase (getrigbase.com)</a>, CC BY 4.0, read ' + OD['fetched'] + ': results people published (benchmarks, forum posts, READMEs), each linked to its source on RigBase. '
                  'We kept single-card llama.cpp results without speculative decoding and the fastest one per chip. Quantisation and settings differ between rows, so read these as a range for each chip, not a ranking to the decimal.')

# ---- Kingy: practical jobs ----
KG = OD.get('kingy', [])


def kingy_panel(machine):
    rows = sorted([x for x in KG if x['machine'] == machine], key=lambda x: -float(x['score']))
    return bars2([dict(name=x['model'], m=mkey(x['model']), sub=f"{x['compression'].split(' (')[0]} · {float(x['file_size_gb']):g} GB file · {float(x['tokens_per_second']):.0f} tokens/s", v=float(x['score']),
                       tip=f"<b>{esc(x['model'])}</b> ({esc(x['maker'])})<br>{esc(x['compression'])}, {float(x['file_size_gb']):g} GB file<br><b>{float(x['score']):.1f} of 100</b> on 9 practical jobs<br>Writes {float(x['tokens_per_second']):.0f} tokens/s on this machine{('<br>' + esc(x['lucy_group'])) if x['lucy_group'] else ''}<br><span>{esc(x['machine'])}: {esc(x['chip'])}, {esc(x['memory'])}</span>") for x in rows],
                 100, lambda v: f'{v:.0f}', [0, 25, 50, 75, 100], lbl=250), len(rows)


_kg = [(lbl, kingy_panel(m)) for lbl, m in [('Ryzen AI Max+ 395, 128 GB', 'Lucy AI Studio'), ('Mac mini, 16 GB', 'Mac mini (16 GB)'), ('RTX 4070 Ti, 12 GB', 'Rented RTX 4070 Ti')] if any(x['machine'] == m for x in KG)]
c_kingy = card('kingy-card', 'Can it do real jobs? Nine practical tasks', 'Score out of 100 on nine jobs (build a web app, fix a bug, answer questions on a long report, cut a video…), hidden automatic checks · Higher is better',
               f'{len(KG)} model and machine pairs', [(f'{l} ({n})', h) for l, (h, n) in _kg], tag='Outside data',
               desc='From the <a href="https://kingy.ai/local-ai-scoreboard/" rel="noopener">Kingy Local AI Scoreboard</a> (Kingy AI, CC BY 4.0), job set 0.3, measured 14 November to 7 December 2026. Every job runs three times per model. '
                    '<strong>On smaller machines only smaller files fit</strong>, so models are squeezed to fewer bits: on a 16 GB Mac mini the best result was ' +
                    (lambda r: f'{esc(r["model"])} at {float(r["score"]):.0f}, from a {float(r["file_size_gb"]):g} GB file' if r else 'not available')(max((x for x in KG if x['machine'] == 'Mac mini (16 GB)'), key=lambda x: float(x['score']), default=None)) + '. Small models (4B) land near 50.')

# ---- LocalScore ----
LS = OD.get('localscore', [])


def ls_panel(board):
    best = {}
    for x in LS:
        if x['board'] != board: continue
        n = gpu_short(x['name'])
        if n not in best or x['score'] > best[n]['score']:
            best[n] = x
    rows = sorted(best.values(), key=lambda x: -x['tg'])
    vmax = max(x['tg'] for x in rows) * 1.12
    return bars2([dict(name=gpu_short(x['name']), sub=f"{x['gb']} GB · LocalScore {x['score']:,.0f}", v=x['tg'], cls='' if re.search(r'RTX \d0[5-9]0|RTX 20|RTX 30|RTX 40|RTX 50', x['name']) and not re.search(r'PRO|Ada|A\d000|Quadro', x['name']) else 'cpu',
                       tip=f"<b>{esc(gpu_short(x['name']))}</b> ({x['gb']} GB)<br>{esc(board)} at 4-bit<br>Answer speed: <b>{x['tg']:g}</b> tokens/s<br>Reading speed: {x['pp']:,.0f} tokens/s<br>Time to first word: {x['ttft_ms']:,.0f} ms<br><span>LocalScore {x['score']:,.0f}</span>") for x in rows],
                 vmax, lambda v: f'{v:.0f}', list(range(0, int(vmax) + 1, 100 if vmax > 250 else 25)), lbl=230), len(rows)


_ls = [(b, ls_panel(b)) for b in ('Llama 3.1 8B', 'Llama 3.2 1B', 'Qwen2.5 14B') if any(x['board'] == b for x in LS)]
c_ls = card('localscore-card', 'Top results on LocalScore', 'Answer speed in tokens per second for three model sizes, the same test on every machine · Higher is better',
            f'{len(LS)} leaderboard entries', [(f'{b} ({n})', legend([(C_CARD, 'Home graphics card'), (C_CPU, 'Workstation or datacenter')]) + h) for b, (h, n) in _ls], tag='Community data',
            desc='From the public leaderboard of <a href="https://www.localscore.ai" rel="noopener">LocalScore</a>, an open-source benchmark from Mozilla Builders, read ' + OD['fetched'] + '. The leaderboard shows the top results only, so most entries are high-end cards. '
                 'Each bar is one submitted run, so one slow setup can land low (the RTX 5090 here). Going from a 1B to an 8B model cuts answer speed by roughly two thirds on the same card, and a 14B model roughly halves it again.')

# ---- Artificial Analysis: every open model it scores ----
AAO = OD.get('aa_open', [])


AAO_KNOWN = {'gemma-4-e4b': '8B total, about 6 GB at 4-bit (our Cube 4B)'}   # sizes the page leaves out, from the model's own page


def aao_rows():
    out = []
    for m in AAO:
        p = m.get('params')
        fits = (p is not None and p <= 40) or m['slug'] in AAO_KNOWN
        size = (f'{p:g}B total' + (f', {m["active"]:g}B active' if m.get('active') and m['active'] != p else '')) if p else AAO_KNOWN.get(m['slug'], 'size not listed')
        out.append(dict(name=re.sub(r'\s*\((Max|Xhigh|High|Low|Reasoning)\)', '', m['name']), sub=size, v=m['ii'], cls='' if fits else 'cpu', m=mkey(m['name']),
                        tip=f"<b>{esc(m['name'])}</b><br>{esc(size)}<br>Released {m['date']}<br><b>{m['ii']:g}</b> on the Intelligence Index<br><span>{'Fits a home PC' if fits else 'Too big for a home PC' if p else 'Size not listed'}</span>"))
    return out


c_aao = card('aa-open-card', 'Every open model on the Intelligence Index', 'Artificial Analysis Intelligence Index, open-weights models it currently scores · Higher is better', f'{len(AAO)} open models',
             [('All open models', legend([(C_CARD, '40B or less: runs on a high-end home PC at 4-bit'), (C_CPU, 'Bigger, or size not listed')]) + bars2(
                 aao_rows(),
                 50, lambda v: f'{v:g}', [0, 10, 20, 30, 40, 50], lbl=250))], tag='Outside data',
             desc=f'From the open-weights page of {AA_SRC}, read {OD["fetched"]}. Most of the smartest open models need datacenter hardware; '
                  + (lambda q: f'<strong>{esc(q["name"].split(" (")[0])}</strong> ({q["params"]:g}B total, {q["active"]:g}B active, released {q["date"]}) is the highest-scoring one small enough for a high-end home PC: about 20 to 25 GB at 4-bit, so a 24 GB graphics card or a PC with 32 GB or more of shared memory. ' if q else '')(next((m for m in AAO if m.get('params') and m['params'] <= 40), None))
                  + 'Sizes come from the same page; where it lists none we leave the bar blue.')

# ---- Steam: what PCs people have, month by month ----
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SH = OD.get('steam', {})
SH_KEYS = sorted(SH, key=lambda m: (int(m.split()[1]), MONTHS.index(m.split()[0])))


def gbnum(k):
    m = re.match(r'(Less than )?(\d+(?:\.\d+)?) ?(MB|GB)', k)
    if not m: return None
    v = float(m.group(2)) / (1024 if m.group(3) == 'MB' else 1)
    return v - 0.5 if m.group(1) else v


def steam_series(cat, groups):
    out = []
    for name, lo, hi in groups:
        out.append((name, [round(sum(v for k, v in SH[mo][cat].items() if gbnum(k) is not None and lo <= gbnum(k) <= hi), 2) for mo in SH_KEYS]))
    return out


def line_chart(series, ymax, yticks, unit='%', label=''):
    W, H, L, R, T, B = 820, 300, 44, 118, 16, 40
    n = len(SH_KEYS)
    X = lambda i: L + i * (W - L - R) / max(1, n - 1)
    Y = lambda v: H - B - v / ymax * (H - T - B)
    cols = [C_CARD, C_CPU, C_THIRD]
    g = ''.join(f'<line x1="{L}" x2="{W - R}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" class="sg"/><text x="{L - 8}" y="{Y(t) + 4:.1f}" text-anchor="end" class="st">{t}{unit}</text>' for t in yticks)
    g += ''.join(f'<text x="{X(i):.1f}" y="{H - B + 18}" text-anchor="middle" class="st">{m.split()[0][:3]}{(" " + m.split()[1][2:]) if (i == 0 or m.startswith("January")) else ""}</text>' for i, m in enumerate(SH_KEYS))
    lines, ends = '', []
    for (name, vals), c in zip(series, cols):
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals))
        lines += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
        lines += ''.join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{c}" stroke="#FFFFFF" stroke-width="2"/>' for i, v in enumerate(vals))
        ends.append([Y(vals[-1]) + 4, name, vals[-1], c])
    ends.sort()
    for i in range(1, len(ends)):   # keep end labels apart
        if ends[i][0] - ends[i - 1][0] < 15: ends[i][0] = ends[i - 1][0] + 15
    lbls = ''.join(f'<text x="{X(n - 1) + 10:.1f}" y="{y:.1f}" class="sl2">{esc(nm)} · {v:.0f}%</text>' for y, nm, v, c in ends)
    hits = ''
    step = (W - L - R) / max(1, n - 1)
    for i, m in enumerate(SH_KEYS):
        tip = f'<b>{esc(m)}</b>' + ''.join(f'<br>{esc(nm)}: <b>{vals[i]:.1f}%</b>' for nm, vals in series)
        hits += f'<g class="lx" tabindex="0" data-tip="{esc(tip)}"><rect x="{X(i) - step / 2:.1f}" y="{T}" width="{step:.1f}" height="{H - T - B}" fill="transparent"/><line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{T}" y2="{H - B}"/></g>'
    leg = legend([(c, nm) for (nm, _), c in zip(series, cols)])
    return leg + f'<div class="sc lc"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">{g}{hits}{lines}{lbls}</svg></div>'


def steam_table(series):
    return ('<details class="ix-table"><summary>Show as a table</summary><div class="tbl"><table><thead><tr><th>Month</th>' + ''.join(f'<th>{esc(n)}</th>' for n, _ in series) + '</tr></thead><tbody>'
            + ''.join(f'<tr><td>{m}</td>' + ''.join(f'<td>{v[i]:.1f}%</td>' for _, v in series) + '</tr>' for i, m in enumerate(SH_KEYS)) + '</tbody></table></div></details>')


if SH_KEYS:
    ram_s = steam_series('System RAM', [('8 GB or less', 0, 8), ('12 to 16 GB', 9, 16), ('24 GB or more', 17, 9999)])
    vram_s = steam_series('VRAM', [('8 GB or less', 0, 8), ('10 to 12 GB', 9, 12), ('16 GB or more', 13, 9999)])
    STEAM_TREND = [('Memory (RAM), by month', line_chart(ram_s, 70, [0, 20, 40, 60], label='Share of Steam PCs by system memory, month by month') + steam_table(ram_s)),
                   ('Graphics memory (VRAM), by month', line_chart(vram_s, 70, [0, 20, 40, 60], label='Share of Steam PCs by graphics memory, month by month') + steam_table(vram_s))]
else:
    STEAM_TREND = []
c_steam = card('steam-card', 'What gaming PCs have', f'Share of PCs in Steam\'s survey, {SH_KEYS[0] if SH_KEYS else ""} to {SH_KEYS[-1] if SH_KEYS else "November 2026"}, all platforms', 'Steam Hardware &amp; Software Survey',
               STEAM_TREND + [('November 2026', STEAM_BARS)],
               desc=f'Source: <a href="https://store.steampowered.com/hwsurvey/" rel="noopener">Steam Hardware &amp; Software Survey</a>; past months from <a href="https://web.archive.org/web/2026/https://store.steampowered.com/hwsurvey/" rel="noopener">Wayback Machine copies</a> of Valve\'s summary page. '
                    'Valve\'s sample swings some months (memory in February and September 2026, graphics memory in November 2026, which TechPowerUp called a possible reporting error), so read the trend, not one month. '
                    f'Steam covers gamers; laptops without a graphics card barely appear. On our RTX 3060, one of the two most common cards, a 4B model wrote {rng(rtx3060["lo"], rtx3060["hi"])} tokens a second.', tag='Outside data')

# ---- AI speed on the graphics cards people actually own (Steam's top cards x llama.cpp boards x our PCs) ----
SC = OD.get('steam_cards', {'months': [], 'rows': []})
_ours = {s['name']: s for s in speed}


def steam_key(n):
    n = re.sub(r'\((?:R|TM)\)', '', n)
    n = re.sub(r'^(NVIDIA|Nvidia)\s+(GeForce\s+)?|^AMD\s+(Radeon\s+)?(?=RX)', '', n).strip()
    return re.sub(r'\s+', ' ', n.replace('SUPER', 'Super').replace('Laptop GPU', 'Laptop'))


def common_rows(n=30):
    out = []
    for r in SC['rows'][:n]:
        k = steam_key(r['name'])
        g = _chip.get(k) or _chip.get(k.replace(' Laptop', ' Mobile'))
        share = r['shares'][-1]
        o = _ours.get(k)
        ours = f"our PC: {('~' if o['approx'] else '') + rng(o['lo'], o['hi'])} tokens/s with a 4B model" if o else ''
        if g:
            out.append(dict(name=k, sub=f'{share:.2f}% of Steam PCs' + (f' · {ours}' if ours else ''), v=g['tg'], share=share,
                            tip=f"<b>{esc(k)}</b><br>{share:.2f}% of Steam PCs ({SC['months'][-1].title()})<br>Answer speed: <b>{g['tg']:.0f}</b> tokens/s<br>Reading speed: {g['pp']:,.0f} tokens/s{('<br>' + esc(ours[0].upper() + ours[1:])) if ours else ''}<br><span>llama.cpp {g['backend']} board, Llama 2 7B 4-bit</span>"))
        else:
            out.append(dict(name=k, sub=f'{share:.2f}% of Steam PCs · ' + (ours if ours else 'no public result yet'), v=0, cls='none', share=share,
                            tip=f"<b>{esc(k)}</b><br>{share:.2f}% of Steam PCs<br>No result on the llama.cpp boards yet{('<br>' + esc(ours[0].upper() + ours[1:])) if ours else ''}"))
    return out


_cr = common_rows()
_cov = sum(r['share'] for r in _cr if r['v'])
_tot = sum(r['share'] for r in _cr)
_miss = [r['name'] for r in _cr if not r['v']]
_mon = SC['months'][-1].title() if SC['months'] else ''
c_common = card('common-card', 'AI speed on the graphics cards people own', f"The 30 most common graphics cards in Steam's survey ({_mon} 2026), with their speed on llama.cpp's standard test · Higher is better",
                f"{len(_cr) - len(_miss)} of 30 cards have a public result", [('Most common first', bars2(_cr, 200, lambda v: f'{v:.0f}' if v else '—', [0, 50, 100, 150, 200], lbl=300))],
                tag='Outside data + ours',
                desc=f"Shares from the <a href=\"https://store.steampowered.com/hwsurvey/videocard/\" rel=\"noopener\">Steam survey's video card page</a>, speeds from the llama.cpp community boards (Llama 2 7B at 4-bit, the same test as the leaderboard above). "
                     f"<strong>Many of the cards people own most have no public result</strong>: {', '.join(_miss[:6])} and others. The 30 cards cover {_tot:.0f}% of Steam PCs; the ones with a result, {_cov:.0f}%. "
                     "Where we measured one of these cards ourselves, our number is shown underneath; it comes from real chats with a 4B model, so it is not on the same scale as the bar.")

# ---- what owners report on X (checked by hand, blog-archive/data/index_reports.json) ----
REP = json.load(open(os.path.join(ROOT, 'blog-archive', 'data', 'index_reports.json'), encoding='utf-8'))


def rep_table(kind):
    rows = [r for r in REP['rows'] if r['kind'] == kind]
    base_col = kind == 'maker'
    head = '<tr><th>Hardware</th><th>Model</th><th>Engine</th><th>Answer speed (tokens/s)</th>' + ('<th>Plain llama.cpp or before</th>' if base_col else '') + '<th>Post</th></tr>'
    body = ''.join(
        f"<tr><td>{esc(r['hw'])}</td><td>{esc(r['model'])}{(' <small>' + esc(r['quant']) + '</small>') if r.get('quant') else ''}</td><td>{esc(r['engine'])}</td>"
        f"<td><b>{esc(r['tg'])}</b>{(' <small>reading ' + esc(r['pp']) + '</small>') if r.get('pp') else ''}{(' <small>' + esc(r['ctx']) + '</small>') if r.get('ctx') else ''}</td>"
        + (f"<td>{esc(r.get('base', ''))}</td>" if base_col else '')
        + f"<td><a href=\"{esc(r['url'])}\" rel=\"noopener nofollow\">X, {r['date'][8:].lstrip('0')} Dec</a></td></tr>" for r in rows)
    return f'<div class="tbl"><table><thead>{head}</thead><tbody>{body}</tbody></table></div>', len(rows)


_ro, _no = rep_table('owner')
_rm, _nm = rep_table('maker')
c_reports = card('reports-card', 'What owners of everyday PCs report', 'Answer speed people posted for their own PCs, mostly cards the public boards miss · Every post read in the original',
                 f'{_no + _nm} posts checked {REP["checked"]}', [(f"Owners' own PCs ({_no})", _ro), (f'Engine makers\' claims ({_nm})', _rm)], tag='Community data',
                 desc='Found on X and checked one by one: we kept only posts with a measured number and the hardware, and wrote down only what the post says. Models, settings and engines differ from row to row, so compare a row with its own post, not with the bars above. '
                      '<strong>The smartest open model that fits a PC, Qwen4 35B-A3B, already runs at about 15 to 37 tokens a second on 8 to 16 GB cards and on built-in Radeon graphics</strong>, because only 3B of its weights work on each word and the rest can sit in system memory. '
                      'Engine makers\' numbers are their own claims; their "plain llama.cpp" baselines are the useful part. <a href="https://blog.greencube.app/blog/qwen4-35b-a3b-requirements">What each PC needs to run Qwen4 35B-A3B</a>.')

# ---- who runs AI at home (survey) ----
c_selfh = card('selfhost-card', 'Who runs AI on their own hardware', 'Self-hosters who use AI, selfh.st 2026 survey', '6,221 responses', [('Share', '''<div class="big-n"><b>23%</b><span>of self-hosters who use AI run the models on their own hardware: 849 of 3,761.</span></div>''')],
                desc='From the <a href="https://selfh.st/survey/2026-results/" rel="noopener">selfh.st 2026 self-hosting survey</a> (published 12 November 2026), as summarised by <a href="https://pipelinemonk.com/local-llms/self-hosters-ai-usage-2026-survey/" rel="noopener">Pipeline Monk</a>. Self-hosters run their own servers at home, so they are far more technical than most PC owners.', tag='Outside data')

# ---- energy and electricity ----
ENERGY = [('qwen2.5:0.5b', 0.275, 329.0), ('tinyllama:1.1b', 0.323, 325.1), ('gemma3:1b', 0.537, 206.8), ('deepseek-r1:1.5b', 0.611, 213.5), ('qwen3.5:0.8b', 0.621, 169.6), ('llama3.2:1b', 0.647, 173.9), ('granite3.1-dense:2b', 0.928, 135.9),
          ('gemma2:2b', 0.969, 131.2), ('gemma4:e2b', 0.992, 129.0), ('qwen2.5:3b', 1.173, 115.4), ('phi3:mini', 1.196, 103.4), ('llama3.2:3b', 1.204, 112.9), ('phi4-mini:3.8b', 1.45, 93.7),
          ('gemma3:4b', 1.529, 81.2), ('qwen3.5:4b', 1.866, 69.3), ('mistral:7b', 2.36, 57.1), ('deepseek-r1:7b', 2.438, 57.9), ('qwen2.5:7b', 2.478, 57.5)]
THINK = [('qwen3.5:0.8b', 319.31, 2244.17), ('deepseek-r1:1.5b', 156.92, 621.27), ('qwen3.5:4b', 878.74, 3589.98), ('deepseek-r1:7b', 747.73, 1838.71), ('gemma4:e2b', 539.32, 908.24)]
KWH = 18.2   # US cents per kWh, EIA 2026 average (the price XDA used)
ARXIV = '<a href="https://arxiv.org/abs/2608.00008" rel="noopener">FH Aachen study (arXiv 2608.00008, CC BY 4.0)</a>'
XDA = '<a href="https://www.xda-developers.com/" rel="noopener">XDA Developers</a>'
cents = lambda j: j * 1e6 / 3.6e6 * KWH   # J per token -> US cents per million tokens

e_tok = bars2([dict(name=n, sub=f'{t:.0f} tokens/s', v=j, tip=f'<b>{esc(n)}</b><br><b>{j:.2f} J</b> per token written<br>≈ {cents(j):.1f}¢ of electricity per million tokens (calculated)<br>{t:.0f} tokens/s<br><span>RTX 4060 Ti, Ollama, mean of 45 prompts</span>') for n, j, t in ENERGY],
              3, lambda v: f'{v:.2f} J', [0, 1, 2, 3], lambda t: f'{t} J', lbl=170)


def think_cols():
    vmax = 4000
    grid = ''.join(f'<span class="vc-g" style="bottom:{t / vmax * 100:.3f}%"><em>{t:,} J</em></span>' for t in [0, 1000, 2000, 3000, 4000])
    cols = ''
    for n, off, on in THINK:
        tip = f'<b>{esc(n)}</b><br>Thinking off: {off:,.0f} J per answer<br>Thinking on: {on:,.0f} J per answer<br><b>{on / off:.1f}× the energy with thinking on</b><br><span>RTX 4060 Ti, Ollama</span>'
        cols += (f'<div class="vc-col vc-pair" tabindex="0" data-tip="{esc(tip)}"><div class="vc-plot">'
                 f'<span class="vc-bar cpu" style="height:{off / vmax * 100:.2f}%;left:calc(50% - 13px)"><i class="lo" style="flex:1"></i></span><b class="vc-val sm" style="bottom:calc({off / vmax * 100:.2f}% + 5px);left:calc(50% - 13px)">{off:,.0f}</b>'
                 f'<span class="vc-bar" style="height:{on / vmax * 100:.2f}%;left:calc(50% + 13px)"><i class="lo" style="flex:1"></i></span><b class="vc-val sm" style="bottom:calc({on / vmax * 100:.2f}% + 5px);left:calc(50% + 13px)">{on:,.0f}</b>'
                 f'</div><div class="vc-lbl">{esc(n)}<small>{on / off:.1f}× with thinking</small></div></div>')
    return legend([(C_CPU, 'Thinking off'), (C_CARD, 'Thinking on')]) + f'<div class="vc"><div class="vc-in" style="--h:250px;--n:{len(THINK)}"><div class="vc-axis">{grid}</div><div class="vc-cols">{cols}</div></div></div>'


COST = [('Reading your message', 'RTX 4070 Ti Super, 35B model (3B active), llama.cpp', '2,855 tokens/s at 237.5 W', 0.42, 'measured', XDA),
        ('Writing the answer', 'RTX 4070 Ti Super, 35B model (3B active), llama.cpp', '85.5 tokens/s at 251.9 W', 14.9, 'measured', XDA),
        ('Writing the answer', 'RTX 4060 Ti, Gemma 4 E2B, Ollama', '0.99 J per token', round(cents(0.992), 1), 'calculated from the study\'s J per token', ARXIV),
        ('Writing the answer', 'RTX 4060 Ti, 7B model (Qwen2.5 7B), Ollama', '2.48 J per token', round(cents(2.478), 1), 'calculated from the study\'s J per token', ARXIV)]
cost_tbl = ('<div class="tbl"><table><thead><tr><th>Step</th><th>Setup</th><th>Measured</th><th>Electricity per million tokens</th><th>Source</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{a}</td><td>{esc(b)}</td><td>{c}</td><td><b>{d:g}¢</b> <small>({e})</small></td><td>{s}</td></tr>' for a, b, c, d, e, s in COST) + '</tbody></table></div>')
c_energy = card('energy-card', 'Energy and electricity', 'Graphics card energy per token written, and what the electricity costs · Lower is better', f'{len(ENERGY)} models measured on one PC (thinking off)', [
    ('Energy per token', e_tok), ('Thinking on vs off', think_cols()), ('Electricity cost', cost_tbl)], tag='Outside data',
    desc=f'Energy per token and per answer from the {ARXIV}: graphics card power only, RTX 4060 Ti, 18 models in Ollama, 45 prompts each. Cost per million tokens uses {KWH}¢ per kWh (the US average for 2026 from the EIA, the price {XDA} used); the XDA rows are their own wall measurements. '
         '<strong>A million tokens, roughly 750,000 words, costs cents of electricity on a home PC.</strong> Turning thinking on multiplied the energy per answer by 1.7 to 7 because the model writes far more before it answers.')

# ================= overview highlights =================
H_PICK = ('RX 5700 XT', 'RTX 3060', 'RX 6600', 'GTX 1650', '16 GB laptop', '8 GB laptop')
_full_speed = speed
speed = [s for s in _full_speed if s['name'] in H_PICK]
_h_speed_cols = speed_cols(h=170)
speed = _full_speed
H_GPU = [n for n in ('RTX 5090', 'RTX PRO 6000 Blackwell', 'RTX 4090', 'RTX 3090', 'RTX 4070', 'RTX 3060') if n in _chip]
_h_gpu_cols = vcol([dict(name=n.replace(' Blackwell', ''), lo=_chip[n]['tg'], hi=_chip[n]['tg'], val=f"{_chip[n]['tg']:.0f}", cls='cpu' if _chip[n]['kind'] == 'pro' else '',
                         tip=f"<b>{esc(n)}</b><br>{KIND[_chip[n]['kind']]}<br><b>{_chip[n]['tg']:.0f}</b> tokens/s<br><span>llama.cpp {_chip[n]['backend']} board, Llama 2 7B 4-bit</span>") for n in H_GPU],
                    300, [0, 100, 200, 300], None, h=170)

TOP3 = [('Fastest graphics cards', f'<strong>RTX 5090: {_chip["RTX 5090"]["tg"]:.0f} tokens a second</strong>RTX PRO 6000 Blackwell {_chip["RTX PRO 6000 Blackwell"]["tg"]:.0f}, on llama.cpp’s standard test. The RTX 3060, one of the two most common cards, does {_chip["RTX 3060"]["tg"]:.0f}.'),
        ('Smartest open model for a home PC', '<strong>Qwen4 35B-A3B: 24.7</strong>on the Intelligence Index, released 4 December. Owners run it at 15 to 37 tokens a second on 8 to 16 GB graphics cards, with the rest in system memory.'),
        ('No graphics card', f'<strong>{rng(lap16["lo"], lap16["hi"])} tokens a second</strong>on a 16 GB laptop with a 2B model: about three times faster than you read.')]


def hl_card(kicker, finding, chart='', link='', label=''):
    go = f'<a class="hlc-go" href="{link}">{label} →</a>' if link else ''
    ch = f'<div class="hlc-ch">{chart}</div>' if chart else ''
    return f'<div class="hlc"><p class="hlc-k">{kicker}</p><p class="hlc-f">{finding}</p>{ch}{go}</div>'


HL = ('<div class="hl3">'
      + hl_card(TOP3[0][0], TOP3[0][1], legend([(C_CARD, 'Home PC card'), (C_CPU, 'Workstation card')]) + _h_gpu_cols, '#gpus', 'Full leaderboard')
      + hl_card(TOP3[1][0], TOP3[1][1], aa_cols(h=170, n_max=5, pick=False), '#intelligence', 'All models')
      + hl_card(TOP3[2][0], TOP3[2][1], legend([(C_CARD, 'Graphics card'), (C_CPU, 'Processor only')]) + _h_speed_cols, '#speed', 'Our measurements')
      + '</div>')
HL_TEXT = lambda items: '<div class="hl3">' + ''.join(hl_card(h, p) for h, p in items) + '</div>'


_home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
TURTLE = re.search(r'<svg class="turtle".*?</svg>', _home, re.S).group(0)

# ================= quick answers: visible Q&A, FAQPage JSON-LD and the markdown copy =================
WHY_URL = 'https://blog.greencube.app/blog/why-greencube'
_r3060 = next(x for x in _full_speed if x['name'] == 'RTX 3060')
_vr = sorted(SH[SH_KEYS[-1]]['VRAM'].items(), key=lambda x: -x[1])
_pic = {p['name']: p for p in pics}
_wcost = [d for a, b, c, d, e, src in COST if a.startswith('Writing')]


def _t(n):
    return f'{_chip[n]["tg"]:.0f}'


def _pr(n):
    return rng(_pic[n]['lo'], _pic[n]['hi'])


QA = [
    ('How fast does a local AI model run on a gaming PC?', '#gpus',
     f'On llama.cpp’s standard test (Llama 2 7B at 4-bit), an RTX 3060 writes {_t("RTX 3060")} tokens a second, an RTX 4070 {_t("RTX 4070")}, an RTX 4090 {_t("RTX 4090")} and an RTX 5090 {_t("RTX 5090")}. '
     f'In real chats on our own RTX 3060 PC, a 4B model wrote {rng(_r3060["lo"], _r3060["hi"])} tokens a second. People read about 5 tokens a second, so all of these write faster than you read.'),
    ('Can I run AI on a laptop with no graphics card?', '#speed',
     f'Yes. A 16 GB laptop with an Intel Core Ultra 5 125U ran a 2B model (Gemma 4 E2B) at {rng(lap16["lo"], lap16["hi"])} tokens a second on the processor alone, about three times faster than people read. '
     f'An 8 GB laptop managed {rng(lap8["lo"], lap8["hi"])} tokens a second: usable, but slow.'),
    ('How much VRAM do I need to run AI locally?', '#home-pcs',
     f'A 4B model takes about {ENG["e4b"]["gb"]} GB and fit every graphics card we measured from 6 GB up; on a 4 GB card it split between card and processor and fell to about 20 tokens a second. '
     f'A 12B model ({ENG["12b"]["gb"]} GB) ran on an 8 GB card. On Steam in {SH_KEYS[-1]}, the most common amounts were {_vr[0][0]} ({_vr[0][1]:.0f}% of PCs) and {_vr[1][0]} ({_vr[1][1]:.0f}%).'),
    ('What is the smartest open-source model that runs on a home PC?', '#intelligence',
     f'On the Artificial Analysis Intelligence Index v5.0.1, {AA_V5[0][0]} scores {AA_V5[0][2]:g}, the highest of the open models that fit a home PC (read 8 December 2026). It doesn’t need a big graphics card: only 3B of its weights work on each word, and owners report about 30 tokens a second on an 8 GB card with 32 GB of RAM. '
     f'{AA_V5[1][0]} and {AA_V5[2][0]} follow at {AA_V5[1][2]:g}. <a href="https://blog.greencube.app/blog/qwen4-35b-a3b-requirements">Can your PC run Qwen4 35B-A3B?</a>'),
    ('How long does a PC take to make an AI picture?', '#pictures',
     f'One 512 × 512 picture with Z-Image Turbo (8 steps) took {_pr("RTX 2080 Ti")} seconds on an RTX 2080 Ti, {_pr("RTX 3060")} on an RTX 3060, {_pr("RX 6600")} on an RX 6600 and {_pr("GTX 1660 Super")} on a GTX 1660 Super. '
     f'A 16 GB laptop with no graphics card took {_pr("16 GB laptop")} seconds on its built-in graphics, and {rng(pic_cpu["lo"], pic_cpu["hi"])} on the processor alone.'),
    ('How much electricity does running AI at home use?', '#energy',
     f'Very little. Writing a million tokens, about 750,000 words, costs {round(min(_wcost))} to {round(max(_wcost))} US cents of electricity on a home graphics card at {KWH}¢ per kWh, from XDA Developers’ wall measurements and the FH Aachen study.'),
    ('What is the easiest way to run AI on my own PC?', None,
     'Model runners such as Ollama, LM Studio and Jan let you choose, download and run models yourself, and suit people who like to pick and tune. '
     f'GreenCube is a local AI assistant for Windows: it reads your PC, sets itself up for it, and does real jobs such as writing your emails, tidying your files and making PowerPoints, with nothing to set up, for €19.99 once. <a href="{WHY_URL}">Why GreenCube</a>.'),
]
QA_HTML = ('<div class="qa">' + ''.join(
    f'<div class="qa-c"><h3>{q}</h3><p>{a}</p>' + (f'<a class="qa-go" href="{lk}">See the data →</a>' if lk else '') + '</div>' for q, lk, a in QA) + '</div>')
_plain = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()
_mdl = lambda h: _plain(re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'[{m.group(2)}]({m.group(1) if m.group(1).startswith("http") else "https://greencube.app" + m.group(1)})', h))
_kf = lambda h: _mdl(re.sub(r'</strong>(\s*)(\w)', lambda m: ('. ' if m.group(2).isupper() else ' ') + m.group(2), h))
FAQ_LD = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': _plain(a)}} for q, lk, a in QA]}

GC_BLOCK = (f'<section class="ix-gc"><div class="ix-gc-in"><div class="ix-gc-art">{TURTLE}</div><div class="ix-gc-txt">'
            '<p class="ixh-k">From the team behind the Index</p>'
            '<h2>Local AI on your PC, <em>with nothing to set up.</em></h2>'
            '<p>We measure all of this because GreenCube has to run well on the PCs people really own. GreenCube reads your PC and sets itself up for it, then does real jobs: '
            'it writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.</p>'
            f'<div class="ixh-acts"><a class="btn-dark" href="{WHY_URL}">Why GreenCube</a><a class="btn-line" href="/buy">Buy now · €19.99</a></div>'
            '</div></div></section>')
SIDE_GC = (f'<div class="ixs-gc"><b>GreenCube</b><p>A private local AI assistant that sets itself up for your PC.</p><a href="{WHY_URL}">Why GreenCube →</a></div>')


def index_md():
    L = [f'# GreenCube Local AI Index ({EDITION} edition)', '',
         f'> Independent numbers on local AI: how fast AI runs on {N_GPU} graphics cards and chips and on {N_PCS} real home PCs, how smart the open models that fit a home PC are, picture times, energy, and what PCs people own.', '',
         f'Published by GreenCube on {EDITION_HUMAN}. Web page: {URL}. Data: {URL}/data/{CSV_NAME} (CSV, {N_ROWS} rows). Free to quote and republish under CC BY 4.0 with a link to the web page.', '',
         '## Key findings', '']
    L += [f'- **{k}**: {_kf(f)}' for k, f in TOP3] + ['', '## Quick answers', '']
    for q, lk, a in QA:
        L += [f'### {q}', '', _mdl(a), '']
    L += ["## Speed by graphics card (llama.cpp's standard test, Llama 2 7B at 4-bit, tokens per second writing the answer)", '',
          '| Graphics card or chip | Kind | Tokens/s | Backend |', '|---|---|---|---|']
    L += [f'| {g["name"]} | {KIND[g["kind"]]} | {g["tg"]:.0f} | {g["backend"]} |' for g in GPUS]
    L += ['', f'Source: the llama.cpp community scoreboards on GitHub ({", ".join(BOARD_URL.values())}).', '',
          f'## Our measurements on {N_PCS} everyday PCs (tokens per second)', '', '| PC | Hardware | Model | Ran on | Tokens/s | Method | Date |', '|---|---|---|---|---|---|---|']
    L += [f'| {x["name"]} | {x["sub"]} | {x["eng"]} | {x["on"]} | {rng(x["lo"], x["hi"])} | {x["method"]} | {x["date"]} |' for x in _full_speed]
    L += ['', '## Intelligence of open models that fit a home PC', '', 'Artificial Analysis Intelligence Index v5.0.1 (https://artificialanalysis.ai/models/open-source), higher is better. Scores only compare within one index version.', '',
          '| Model | Maker and size | Score |', '|---|---|---|']
    L += [f'| {n} | {m} | {v:g} |' for n, m, v in AA_V5]
    L += ['', '## Time to make one picture (512 × 512, Z-Image Turbo, 8 steps)', '', '| PC | Seconds |', '|---|---|']
    L += [f'| {p["name"]}{" (built-in graphics)" if "built-in" in p["sub"] else ""} | {rng(p["lo"], p["hi"])} |' for p in pics] + [f'| {pic_cpu["name"]} (processor only) | {rng(pic_cpu["lo"], pic_cpu["hi"])} |']
    L += ['', '## Cite', '', CITE, '', '## About GreenCube', '',
          'GreenCube is a private local AI assistant for Windows 10 and 11. It runs on your own PC, sets itself up for your hardware, and writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.', '',
          f'- Why GreenCube: {WHY_URL}', '- Price: https://greencube.app/buy', '- Methodology: https://greencube.app/local-ai-index/methods', '']
    return '\n'.join(L)

# ================= model picker: every model the model charts show =================
PICK = {}


def _pick_add(name, size, fits, ii=None):
    k = mkey(name)
    if not k:
        return
    disp = re.sub(r'\s*\([^)]*\)', '', name).strip()
    if k not in PICK:
        PICK[k] = dict(k=k, name=disp, size=size, fits=fits, ii=ii)
    elif PICK[k]['ii'] is None and ii is not None:
        PICK[k]['ii'] = ii


for n, s, v in AA_V5:
    _pick_add(n, s.split(' · ')[-1], True, v)
for m in AAO:
    p = m.get('params')
    _pick_add(m['name'], (f'{p:g}B' + (f', {m["active"]:g}B active' if m.get('active') and m['active'] != p else '')) if p else ('8B' if m['slug'] in AAO_KNOWN else 'size not listed'),
              (p is not None and p <= 40) or m['slug'] in AAO_KNOWN, m['ii'])
for n, c, v in AA_PROGRESS:
    _pick_add(n, f'{c} model', True)
for x in KG:
    b = re.search(r'(\d+(?:\.\d+)?)B', x['model'], re.I)
    _pick_add(x['model'], f'{b.group(1)}B' if b else '', bool(b) and float(b.group(1)) <= 40)
for m in PICK.values():
    m['on'] = True   # everything shows by default; the picker narrows it


def picker():
    groups = [('Fits a home PC (40B or less)', [m for m in PICK.values() if m['fits']]), ('Bigger, or size not listed', [m for m in PICK.values() if not m['fits']])]
    items = ''
    for g, ms in groups:
        ms = sorted(ms, key=lambda m: (-(m['ii'] or -1), m['name'].lower()))
        items += f'<p class="mp-g">{g}</p>' + ''.join(
            f'<label class="mp-it" data-n="{esc(m["name"].lower())}"><input type="checkbox" value="{m["k"]}"{" checked" if m["on"] else ""} data-fits="{1 if m["fits"] else 0}" data-def="{1 if m["on"] else 0}">'
            f'<span>{esc(m["name"])}<small>{esc(m["size"])}{(" · Intelligence Index " + format(m["ii"], "g")) if m["ii"] is not None else ""}</small></span></label>' for m in ms)
    n_on = sum(1 for m in PICK.values() if m['on'])
    return (f'<div class="mp" id="mp"><button type="button" class="mp-btn" aria-expanded="false" aria-controls="mp-panel">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>'
            f'Models <b class="mp-n">{n_on} of {len(PICK)}</b></button>'
            f'<div class="mp-panel" id="mp-panel" role="dialog" aria-label="Choose the models the charts show" hidden>'
            f'<div class="mp-top"><input type="search" class="mp-q" placeholder="Find a model" aria-label="Find a model">'
            f'<div class="mp-acts"><button type="button" data-a="all">All</button><button type="button" data-a="pc">Home PC size only</button><button type="button" data-a="none">None</button></div></div>'
            f'<div class="mp-list">{items}</div>'
            f'<div class="mp-foot"><span>Changes every model chart on the page.</span><button type="button" class="mp-done">Done</button></div></div></div>')


# ================= page parts =================
EDITION_HUMAN = '8 December 2026'
TILES = ['#C3D3F2', '#C9D8B4', '#FBC3A6', '#F9DD5E']   # sky, sage, peach, butter (the buy page's tiles)
ICON = {
    'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'chip': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    'laptop': '<rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2 19h20"/>',
    'spark': '<path d="M12 3l2.2 5.8L20 11l-5.8 2.2L12 19l-2.2-5.8L4 11l5.8-2.2z"/>',
    'check': '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8 12 3 3 5-6"/>',
    'download': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    'image': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 8"/>',
    'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
    'table': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 10v10"/>',
    'people': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 4.5a3 3 0 0 1 0 6M21 20c0-2.6-1.6-4.9-4-5.7"/>',
    'ruler': '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
    'book': '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
}


def sections(secs):
    out = []
    for i, (sid, title, intro, inner, link, icon) in enumerate(secs):
        go = f'<a class="ds-go" href="{link[0]}">{link[1]} →</a>' if link else ''
        out.append(f'<section class="ds" id="{sid}"><div class="ds-h"><span class="ds-ic" style="--tile:{TILES[i % 4]}" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON.get(icon, ICON["star"])}</svg></span>'
                   f'<div class="ds-t"><h2>{title}</h2>{f"<p>{intro}</p>" if intro else ""}</div>{go}</div><div class="ds-b">{inner}</div></section>')
    return ''.join(out), [(s[0], s[1]) for s in secs]


BOARD_ART = ('<svg class="ixh-board" viewBox="0 0 170 130" aria-hidden="true"><rect x="3" y="3" width="164" height="124" rx="14" fill="#fff" stroke="#1A1A1A" stroke-width="2.4"/>'
             '<g stroke="#1A1A1A" stroke-width="2.2" stroke-linejoin="round"><rect x="24" y="80" width="22" height="28" rx="4" fill="#C9D8B4"/><rect x="56" y="60" width="22" height="48" rx="4" fill="#C3D3F2"/>'
             '<rect x="88" y="45" width="22" height="63" rx="4" fill="#F9DD5E"/><rect x="120" y="24" width="22" height="84" rx="4" fill="#FBC3A6"/></g>'
             '<path d="M14 108h142" stroke="#1A1A1A" stroke-width="2.4" stroke-linecap="round"/></svg>')

PAGE_NAV = [('', 'Overview'), ('hardware', 'Hardware'), ('models', 'Models'), ('long-chats', 'Long chats'), ('methods', 'Methodology')]


def sidebar(active, nav):
    out = []
    for slug, label in PAGE_NAV:
        cur = slug == active
        out.append(f'<a class="ixs-p{" on" if cur else ""}" href="/local-ai-index{"/" + slug if slug else ""}"{" aria-current=page" if cur else ""}>{label}</a>')
        if cur and nav:
            out.append('<ol class="ixs-s">' + ''.join(f'<li><a href="#{sid}">{t}</a></li>' for sid, t in nav) + '</ol>')
    return '<p class="ixs-h">Local AI Index</p>' + ''.join(out) + SIDE_GC


def toolbar(nav, with_picker):
    jump = ('<select class="ixj" aria-label="Go to a section"><option value="">Go to a section</option>'
            + ''.join(f'<option value="{sid}">{t}</option>' for sid, t in nav) + '</select>') if nav else ''
    return (f'<div class="ixbar">{picker() if with_picker else ""}{jump}'
            f'<span class="ixbar-r">Updated {EDITION_HUMAN} · <a href="/local-ai-index/data/{CSV_NAME}" download>Download the data</a></span></div>')


def hero_main():
    stats = [(f'{N_GPU}', 'graphics cards and chips'), (f'{N_PCS}', 'home PCs we measured'), (f'{len(OD["ollama"]) + len(OD["hf"])}', 'models tracked'), (f'{len(SH_KEYS)}', 'months of Steam data')]
    return (f'<section class="ixh"><div class="ixh-in"><div class="ixh-txt"><p class="ixh-k">GreenCube Local AI Index · {EDITION}</p>'
            f'<h1>How well does AI run on <em>your own PC?</em></h1>'
            f'<p class="ixh-lead">How fast AI runs on the computers people own, how smart the open models that fit them are, and what it costs. Every number shows its hardware, method, date and source.</p>'
            f'<div class="ixh-acts"><a class="btn-dark" href="#highlights">See the results</a><a class="btn-line" href="/local-ai-index/data/{CSV_NAME}" download>Download the data</a></div></div>'
            f'<div class="ixh-art">{BOARD_ART}{TURTLE}</div></div>'
            f'<div class="ixh-stats">' + ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in stats) + '</div></section>')


def hero_sub(h1, lead):
    return (f'<section class="ixh ixh-sm"><div class="ixh-in"><div class="ixh-txt"><p class="ixh-k"><a href="/local-ai-index">Local AI Index</a> · {EDITION}</p>'
            f'<h1>{h1}</h1><p class="ixh-lead">{lead}</p></div><div class="ixh-art sm">{TURTLE}</div></div></section>')


USE_DATA = (f'<div class="ud"><div class="ud-c"><h3>Download</h3><p>Our own measurements in one CSV file ({N_ROWS} rows), each with its hardware, model, app version, method and date. Outside numbers link to their source.</p>'
            f'<a class="btn-dark" href="/local-ai-index/data/{CSV_NAME}" download>Download the CSV</a></div>'
            f'<div class="ud-c"><h3>Cite the Index</h3><p>Writing about local AI? Use this:</p><div class="ix-cite" id="cite-text">{esc(CITE)}</div><button class="btn-line" type="button" id="cite-copy">Copy the citation</button></div></div>'
            f'<p class="ud-lic">Free to quote, chart and republish under <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>, with a link to this page.</p>')

END = GC_BLOCK

# ================= pages =================
HUB_SECS = [
    ('highlights', 'Highlights', 'Three numbers to start with.', HL, None, 'star'),
    ('answers', 'Quick answers', 'The questions people ask most about running AI on their own PC, answered from the numbers on this page.', QA_HTML, None, 'chat'),
    ('gpus', 'Speed by graphics card', f'The same test on {N_GPU} graphics cards and chips, the cards people own most, and what owners report for the ones the tests miss.', c_gpu + c_common + c_reports + c_rig + c_ls, ('/local-ai-index/hardware', 'Hardware'), 'chip'),
    ('speed', 'Our measurements on everyday PCs', f'Real chats on {N_PCS} PCs people own, from 8 GB laptops to gaming PCs.', c_speed, ('/local-ai-index/hardware#speed', 'Hardware'), 'laptop'),
    ('intelligence', 'Intelligence', 'How smart the open models are on public scoreboards. Use Models at the top to choose which ones the charts show.', c_intel + c_aao + '<div class="ds-2">' + c_arena + c_writes + '</div>', ('/local-ai-index/models', 'Models'), 'spark'),
    ('jobs', 'Real jobs', 'Nine practical tasks, scored by hidden automatic checks.', c_kingy, ('/local-ai-index/models#jobs', 'Models'), 'check'),
    ('popularity', 'What people use', 'Downloads on Ollama and Hugging Face.', c_ollama + c_hf, ('/local-ai-index/models#popularity', 'Models'), 'download'),
    ('energy', 'Energy and electricity', 'What each token costs in power, and in money.', c_energy, ('/local-ai-index/hardware#energy', 'Hardware'), 'bolt'),
    ('pictures', 'Pictures', 'Time to make one picture on home PCs.', c_pics, ('/local-ai-index/hardware#pictures', 'Hardware'), 'image'),
    ('home-pcs', 'Home PCs', 'What computers people own, month by month.', c_steam + fits_card + c_selfh, ('/local-ai-index/hardware#home-pcs', 'Hardware'), 'monitor'),
    ('long-chats', 'Long chats', 'Can a small AI hold a long conversation?', c_long, ('/local-ai-index/long-chats', 'The evaluation'), 'chat'),
    ('data', 'Use the data', None, USE_DATA, ('/local-ai-index/methods', 'Methodology'), 'table'),
]

HW_SECS = [
    ('highlights', 'Highlights', None, HL_TEXT(TOP3), None, 'star'),
    ('gpus', 'Speed by graphics card', f'The same test on {N_GPU} graphics cards and chips.', c_gpu + c_common + c_reports, None, 'chip'),
    ('speed', 'Our measurements on everyday PCs', f'Real chats on {N_PCS} PCs people own.', c_speed, None, 'laptop'),
    ('rigs', 'Home rigs and LocalScore', 'Two more community leaderboards.', c_rig + c_ls, None, 'chip'),
    ('energy', 'Energy and electricity', 'What each token costs in power, and in money.', c_energy, None, 'bolt'),
    ('pictures', 'Pictures', 'Time to make one picture.', c_pics, None, 'image'),
    ('fits', 'What fits', 'Which model fits which PC.', fits_card, None, 'ruler'),
    ('home-pcs', 'Home PCs', 'What computers people own.', c_steam + c_selfh, None, 'monitor'),
]

MODELS_TOP = [('Smartest that fits a PC', '<strong>Qwen4 35B-A3B: 24.7</strong>on Intelligence Index v5.0.1, released 4 December.'),
              ('Best PC-size family for Spanish chat', '<strong>Gemma 4</strong>Its 31B model ranks #82 on the Arena Spanish board.'),
              ('Writes the least', '<strong>Gemma 4 31B: 39M tokens</strong>for a full test run, against 98M for Qwen3.5-27B.')]
MODELS_SECS = [
    ('highlights', 'Highlights', None, HL_TEXT(MODELS_TOP), None, 'star'),
    ('intelligence', 'Intelligence', 'Use Models at the top to choose which ones the charts show.', c_intel + c_aao, None, 'spark'),
    ('jobs', 'Real jobs', 'Nine practical tasks, scored by hidden automatic checks.', c_kingy, None, 'check'),
    ('people', 'Human preference', 'Which answers people prefer to read.', c_arena, None, 'people'),
    ('popularity', 'What people use', 'Downloads on Ollama and Hugging Face.', c_ollama + c_hf, None, 'download'),
    ('length', 'Answer length', 'A model that writes less finishes sooner.', c_writes, None, 'ruler'),
    ('sizes', 'Sizes and licences', None, models_card, None, 'book'),
    ('picture-models', 'Picture models', None, img_card, None, 'image'),
]

LONG_TOP = [('The problem', 'By about the <strong>tenth message</strong>only the last exchange still fits word for word in a 4,096-token window.'),
            ('The result', 'Mistakes caused by the app fell from <strong>about 16 to about 6</strong>after one day of changes.'),
            ('Smallest model', '<strong>Cube 2B</strong>held a Catalan chat for 12 turns and carried code through 11 changes.')]
LONG_SECS = [
    ('highlights', 'Highlights', None, HL_TEXT(LONG_TOP), None, 'star'),
    ('result', 'Result', None, c_long, None, 'check'),
    ('chats', 'What the chats were', 'The kind of conversations people really have.', '<div class="prose"><p>Planning a trip and changing the budget halfway; maths revision in Spanish; 12 rounds of edits to an essay; fixing code over 11 turns; biology revision in Catalan; and one chat that mixes several jobs. Every answer was read in full, and each mistake marked as the app’s fault (it gave the AI the wrong things) or the AI’s.</p><p>The fixes were in the app, not the AI: bringing back the parts of earlier notes that matter for each new question, the first answer when someone points back, and facts the app can check itself.</p></div>', None, 'chat'),
]

METHODS_NAV = [('pcs', 'The PCs'), ('ours', 'Our numbers'), ('outside', 'Outside numbers'), ('limits', 'Limits'), ('reuse', 'Download and reuse'), ('changelog', 'Changelog'), ('next', 'Coming next')]
METHODS_BODY = f'''<div class="prose" style="margin-top:36px">
  <h3 id="pcs">The PCs</h3>
  <p>{N_PCS} computers people own and use every day, from an 8 GB laptop with no graphics card to desktops with an RTX 2080 Ti. Not lab machines: drivers, background apps and settings are whatever their owners have. Each PC’s graphics card, memory and processor are in the CSV.</p>
  <h3 id="ours">Our numbers</h3>
  <ul>
    <li><strong>Answer speed</strong>: how fast the answer appears, in tokens per second. <strong>Reading speed</strong>: how fast the AI takes in your message before it starts answering.</li>
    <li><strong>Real chats</strong>: speeds from the app’s log during normal use, answers of 100 tokens or more, 10th to 90th percentile, so one odd answer doesn’t move the range.</li>
    <li><strong>The app’s speed test</strong> and a <strong>fixed benchmark prompt</strong>: one repeatable test, used to compare the processor and the graphics card on the same PC.</li>
    <li>All runs used GreenCube’s engine, from the open llama.cpp family. Model, app version and date are on every row.</li>
  </ul>
  <h3 id="outside">Outside numbers</h3>
  <p>Each outside number is shown with its source, version and the date we read it, and never mixed across versions:</p>
  <ul>
    <li><strong>Speed by chip</strong>: the llama.cpp community scoreboards on GitHub ({BOARD_LINKS}), <a href="https://getrigbase.com" rel="noopener">RigBase</a> (CC BY 4.0) and the <a href="https://www.localscore.ai" rel="noopener">LocalScore</a> leaderboard.</li>
    <li><strong>Owner reports</strong>: posts on X with a measured number and the hardware, each read in the original on {REP["checked"]}.</li>
    <li><strong>Intelligence and jobs</strong>: <a href="https://artificialanalysis.ai/models/open-source" rel="noopener">Artificial Analysis</a>, <a href="https://arena.ai/leaderboard/text/spanish" rel="noopener">Arena</a> and the <a href="https://kingy.ai/local-ai-scoreboard/" rel="noopener">Kingy Local AI Scoreboard</a> (CC BY 4.0).</li>
    <li><strong>What people use</strong>: the Ollama library and the Hugging Face model hub.</li>
    <li><strong>Energy</strong>: the <a href="https://arxiv.org/abs/2608.00008" rel="noopener">FH Aachen study</a> (CC BY 4.0) and XDA Developers’ wall measurements; cost per million tokens is calculated at {KWH}¢ per kWh.</li>
    <li><strong>Home PCs</strong>: Steam’s survey month by month, past months from Wayback Machine copies, and the selfh.st 2026 survey.</li>
  </ul>
  <h3 id="limits">Limits</h3>
  <p>One PC per graphics card, so a different PC with the same card can land higher or lower. Our measurements span September to December 2026 and several app versions. Ranges, not averages.</p>
  <h3 id="reuse">Download and reuse</h3>
  <p>Free to quote, chart and republish under <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>: just link to this page.</p>
  <div class="ud-row"><a class="btn-dark" href="/local-ai-index/data/{CSV_NAME}" download>Download the CSV ({N_ROWS} rows)</a><button class="btn-line" type="button" id="cite-copy">Copy the citation</button></div>
  <div class="ix-cite" id="cite-text">{esc(CITE)}</div>
  <h3 id="changelog">Changelog</h3>
  <p><strong>8 December 2026</strong>: first edition. Speed on {N_PCS} PCs, {N_GPU} chips from the community boards, RigBase and LocalScore, owner reports, model intelligence, nine practical jobs, energy, {len(SH_KEYS)} months of Steam data, long chats.</p>
  <h3 id="next">Coming next</h3>
  <p>The graphics cards people own most that have no public result yet (RTX 4060, RTX 3050, RTX 5060, GTX 1650), more laptops without a graphics card, an independent long-chat test set, and real everyday tasks: how many steps a person needs to get a finished result.</p>
</div>'''

DATASET = {
    '@context': 'https://schema.org', '@type': 'Dataset',
    'name': f'GreenCube Local AI Index, {EDITION} edition',
    'description': f'How fast local AI models run on {N_PCS} real home PCs (graphics cards from a 4 GB GTX 1650 to an 11 GB RTX 2080 Ti, and laptops with no graphics card): answer speed in tokens per second, reading speed and picture times, each with hardware, model, app version, method and date.',
    'url': URL, 'creator': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'},
    'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'},
    'datePublished': EDITION_DATE, 'dateModified': EDITION_DATE, 'temporalCoverage': f'{DATES[0]}/{DATES[-1]}',
    'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True,
    'keywords': ['local AI', 'local AI assistant', 'LLM speed', 'tokens per second', 'GPU', 'laptop', 'VRAM'],
    'variableMeasured': ['answer speed (tokens per second)', 'prompt reading speed (tokens per second)', 'time per picture (seconds)'],
    'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': f'{URL}/data/{CSV_NAME}'}],
}

UI_CSS = r'''
:root {
  --paper: #F5F1E8; --paper-soft: #FBF8F0; --paper-warm: #F0ECE3;
  --forest: #1A1A1A; --moss: #7E8A5A; --sage: #8EA674;
  --ink: #1A1A1A; --ink-soft: #555555; --ink-mute: #857E6B; --line: #DDD8CE; --line-soft: #ECE7DD; --card: #FFFFFF;
  --c1: #6B8E3D; --c2: #4F7CC4; --c3: #D0703F;
  --display: 'General Sans', 'Geist', -apple-system, system-ui, sans-serif;
  --serif: 'Instrument Serif', 'Times New Roman', Georgia, serif;
  --sans: 'Geist', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1); --ease: var(--ease-out);
  --hh: 67px;
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }
body { font-family: var(--sans); background: var(--paper); color: var(--ink); font-size: 16px; line-height: 1.5; -webkit-font-smoothing: antialiased; }
a { color: inherit; text-decoration: none; }
button, input, select { font: inherit; color: inherit; }
ol, ul { list-style: none; }

/* header: the site's own (homepage), always in its scrolled state */
header { position: fixed; top: 0; left: 0; right: 0; z-index: 100; padding: 14px 32px; display: flex; justify-content: space-between; align-items: center; gap: 16px;
  background: rgba(245,241,232,.86); backdrop-filter: saturate(140%) blur(14px); -webkit-backdrop-filter: saturate(140%) blur(14px); border-bottom: 1px solid var(--line); }
.brand { display: inline-flex; align-items: center; gap: 11px; font-family: var(--display); font-weight: 600; font-size: 20px; letter-spacing: -.01em; }
.brand .mark { width: 17px; height: 17px; border: 2.6px solid currentColor; border-radius: 4px; animation: brand-spin 14s linear infinite; }
@keyframes brand-spin { to { rotate: 360deg; } }
.header-nav { display: inline-flex; align-items: center; gap: 2px; font-size: 15px; font-weight: 600; }
.header-nav a { padding: 8px 14px; border-radius: 9px; white-space: nowrap; transition: color .3s var(--ease-out), background .3s var(--ease-out); }
.header-nav a:hover, .header-nav a[aria-current] { color: var(--moss); background: rgba(126,138,90,.12); }
.nav-cta { font-size: 14px; font-weight: 600; color: var(--paper); background: var(--forest); padding: 9px 18px; border-radius: 999px; white-space: nowrap;
  box-shadow: 0 1px 2px rgba(26,26,26,.12), 0 6px 16px -10px rgba(26,26,26,.5), inset 0 1px 0 rgba(255,255,255,.14); transition: transform .4s var(--ease-out), background .3s var(--ease-out); }
.nav-cta:hover { transform: translateY(-1px); background: #000; }
@media (max-width: 1040px) {
  :root { --hh: 104px; }
  header { flex-wrap: wrap; row-gap: 8px; }
  .brand { order: 1; } .head-right { order: 2; }
  .header-nav { order: 3; width: 100%; justify-content: center; flex-wrap: wrap; gap: 0; font-size: 12.5px; border-top: 1px solid var(--line); padding-top: 9px; }
  .header-nav a { padding: 6px 8px; }
}
@media (max-width: 760px) { :root { --hh: 0px; } header { position: absolute; } }

/* hero */
.ixh { background: linear-gradient(180deg, #CFE4EF 0%, #E3EFEE 34%, #F6F3DF 68%, var(--paper) 100%); padding: 128px 32px 36px; }
.ixh-in { max-width: 1256px; margin: 0 auto; display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 48px; align-items: center; }
.ixh-k { font-size: 13.5px; font-weight: 600; color: var(--moss); margin-bottom: 16px; }
.ixh-k a { border-bottom: 1px solid currentColor; }
.ixh h1 { font-family: var(--display); font-weight: 600; font-size: clamp(38px, 5.4vw, 66px); line-height: 1.02; letter-spacing: -.035em; max-width: 15ch; }
.ixh h1 em { font-family: var(--serif); font-style: italic; font-weight: 400; letter-spacing: -.01em; }
.ixh-lead { font-size: clamp(17px, 1.5vw, 19px); color: var(--ink-soft); max-width: 58ch; margin-top: 18px; line-height: 1.55; }
.ixh-acts { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 28px; }
.ixh-art { position: relative; width: 320px; height: 230px; }
.ixh-board { position: absolute; left: 0; top: 0; width: 200px; height: auto; }
.ixh-art .turtle { position: absolute; right: 0; bottom: 0; width: 150px; height: auto; scale: -1 1; }
.ixh-art.sm { width: 140px; height: 124px; }
.ixh-art.sm .turtle { width: 136px; }
.ixh-stats { max-width: 1256px; margin: 40px auto 0; display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid rgba(26,26,26,.14); }
.ixh-stats div { padding: 18px 20px 4px 0; }
.ixh-stats b { display: block; font-family: var(--display); font-weight: 600; font-size: 34px; letter-spacing: -.03em; line-height: 1; }
.ixh-stats span { display: block; font-size: 13.5px; color: var(--ink-soft); margin-top: 6px; }
.ixh-sm { padding-bottom: 24px; }
.ixh-sm h1 { font-size: clamp(32px, 4.2vw, 50px); max-width: 22ch; }
@media (max-width: 1040px) { .ixh { padding-top: 160px; } }
@media (max-width: 860px) { .ixh-in { grid-template-columns: 1fr; gap: 24px; } .ixh-art { width: 240px; height: 172px; } .ixh-board { width: 150px; } .ixh-art .turtle { width: 112px; } .ixh-art.sm { display: none; } .ixh-stats { grid-template-columns: 1fr 1fr; } }
@media (max-width: 760px) { .ixh { padding: 150px 18px 28px; } }

.btn-dark, .btn-line { display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; line-height: 1; padding: 13px 20px; border-radius: 12px; cursor: pointer; transition: transform .3s var(--ease-out), box-shadow .3s var(--ease-out), background .3s var(--ease-out); }
.btn-dark { background: var(--forest); color: var(--paper); border: 1.5px solid var(--forest); }
.btn-dark:hover { background: #000; transform: translateY(-1px); }
.btn-line { background: #fff; color: var(--ink); border: 1.5px solid var(--forest); box-shadow: 3px 3px 0 var(--forest); }
.btn-line:hover { transform: translate(-1px, -1px); box-shadow: 4px 4px 0 var(--forest); }

/* layout: sidebar + main */
.ixw { max-width: 1320px; margin: 0 auto; padding: 0 32px 24px; display: grid; grid-template-columns: 210px minmax(0, 1fr); gap: 48px; }
.ixs { position: sticky; top: calc(var(--hh) + 8px); align-self: start; max-height: calc(100vh - var(--hh) - 16px); overflow: auto; padding: 22px 0 30px; scrollbar-width: thin; }
.ixs-h { font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--ink-mute); margin-bottom: 8px; }
.ixs-p { display: block; font-size: 15px; font-weight: 600; color: var(--ink-soft); padding: 7px 0; }
.ixs-p:hover, .ixs-p.on { color: var(--ink); }
.ixs-s { margin: 2px 0 12px; border-left: 2px solid var(--line); }
.ixs-s a { display: block; font-size: 13.5px; color: var(--ink-soft); padding: 5px 0 5px 14px; margin-left: -2px; border-left: 2px solid transparent; line-height: 1.35; }
.ixs-s a:hover { color: var(--ink); }
.ixs-s a.on { color: var(--ink); font-weight: 600; border-left-color: var(--forest); }
.ixm { min-width: 0; }
.ixbar { position: sticky; top: var(--hh); z-index: 60; display: flex; align-items: center; gap: 14px; padding: 12px 0; background: rgba(245,241,232,.94); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-bottom: 1px solid var(--line); }
.ixbar-r { margin-left: auto; font-size: 13px; color: var(--ink-mute); white-space: nowrap; }
.ixbar-r a { color: var(--ink); font-weight: 600; border-bottom: 1px solid var(--line); }
.ixj { display: none; font-size: 14px; font-weight: 600; background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 8px 32px 8px 12px; appearance: none; -webkit-appearance: none; flex: 0 1 260px; min-width: 0;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231A1A1A' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E"); background-repeat: no-repeat; background-position: right 10px center; background-size: 14px; }
@media (max-width: 1000px) { .ixw { grid-template-columns: 1fr; gap: 0; } .ixs { display: none; } .ixj { display: block; } }
@media (max-width: 640px) { .ixw { padding: 0 14px 20px; } .ixbar-r { display: none; } .ixbar { gap: 10px; } }

/* model picker */
.mp { position: relative; }
.mp-btn { display: inline-flex; align-items: center; gap: 9px; font-size: 14px; font-weight: 600; background: #fff; border: 1.5px solid var(--forest); border-radius: 11px; padding: 8px 14px; cursor: pointer; box-shadow: 2px 2px 0 var(--forest); white-space: nowrap; }
.mp-btn:hover { box-shadow: 3px 3px 0 var(--forest); transform: translate(-1px, -1px); }
.mp-btn b { font-weight: 600; color: var(--ink-mute); }
.mp-btn svg { width: 17px; height: 17px; }
.mp-panel { position: absolute; left: 0; top: calc(100% + 10px); width: min(440px, calc(100vw - 28px)); max-height: min(72vh, 640px); display: flex; flex-direction: column; background: #fff; border: 1.5px solid var(--forest); border-radius: 16px; box-shadow: 5px 5px 0 var(--forest); z-index: 70; }
.mp-panel[hidden] { display: none; }
.mp-top { padding: 14px 16px 12px; border-bottom: 1px solid var(--line); }
.mp-q { width: 100%; font-size: 14px; border: 1px solid var(--line); border-radius: 10px; padding: 9px 12px; background: var(--paper-soft); outline: none; }
.mp-q:focus { border-color: var(--moss); background: #fff; }
.mp-acts { display: flex; flex-wrap: wrap; gap: 6px 16px; margin-top: 10px; font-size: 13px; }
.mp-acts button { background: none; border: 0; padding: 0; font-weight: 600; border-bottom: 1px solid var(--line); cursor: pointer; }
.mp-acts button:hover { border-bottom-color: var(--forest); }
.mp-list { overflow: auto; padding: 4px 12px 10px; }
.mp-g { font-size: 12px; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--ink-mute); margin: 14px 4px 4px; }
.mp-it { display: flex; align-items: flex-start; gap: 10px; padding: 7px 4px; border-radius: 8px; cursor: pointer; }
.mp-it:hover { background: var(--paper-soft); }
.mp-it[hidden] { display: none; }
.mp-it input { margin-top: 3px; width: 16px; height: 16px; flex: none; accent-color: var(--forest); }
.mp-it span { font-size: 14px; font-weight: 600; line-height: 1.3; }
.mp-it small { display: block; font-size: 12px; font-weight: 400; color: var(--ink-mute); margin-top: 1px; }
.mp-foot { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 10px 16px; border-top: 1px solid var(--line); font-size: 12.5px; color: var(--ink-mute); }
.mp-done { font-size: 13.5px; font-weight: 600; color: var(--paper); background: var(--forest); border: 0; border-radius: 9px; padding: 8px 16px; cursor: pointer; }
.m-off { display: none !important; }
.m-empty { font-size: 14px; color: var(--ink-soft); padding: 18px 0 6px; }
.m-empty[hidden] { display: none; }
.cc-mp { background: none; border: 0; padding: 0; font-size: 12.5px; font-weight: 600; color: var(--ink); border-bottom: 1px solid var(--line); cursor: pointer; }
.cc-mp:hover { border-bottom-color: var(--forest); }

/* sections */
.ds { padding: 44px 0 6px; scroll-margin-top: calc(var(--hh) + 64px); }
.ds-h { display: flex; align-items: flex-start; gap: 16px; margin-bottom: 20px; }
.ds-ic { flex: none; width: 44px; height: 44px; border-radius: 12px; border: 1.5px solid var(--forest); background: var(--tile); display: grid; place-items: center; }
.ds-ic svg { width: 22px; height: 22px; fill: none; stroke: var(--forest); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.ds-t { min-width: 0; }
.ds-h h2 { font-family: var(--display); font-weight: 600; font-size: clamp(24px, 2.6vw, 30px); letter-spacing: -.025em; line-height: 1.15; }
.ds-h p { font-size: 15px; color: var(--ink-soft); margin-top: 4px; max-width: 72ch; }
.ds-go { margin-left: auto; align-self: center; font-size: 14px; font-weight: 600; white-space: nowrap; border-bottom: 1px solid var(--line); }
.ds-go:hover { border-bottom-color: var(--forest); }
.ds-b > * + * { margin-top: 18px; }
.ds-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.ds-2 > .cc { margin: 0; }
@media (max-width: 900px) { .ds-2 { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .ds-go { display: none; } .ds-ic { width: 38px; height: 38px; } }

/* chart cards */
.cc { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 24px 26px 18px; min-width: 0; }
.cc-head h3 { font-family: var(--display); font-weight: 600; font-size: 19px; letter-spacing: -.015em; line-height: 1.25; }
.cc-sub { font-size: 13.5px; color: var(--ink-soft); margin-top: 5px; line-height: 1.5; }
.cc-count { font-size: 12.5px; color: var(--ink-mute); margin-top: 4px; }
.cc-tabs { display: flex; flex-wrap: wrap; gap: 0 10px; margin-top: 16px; border-bottom: 1px solid var(--line); }
.cc-tabs button { font-size: 13.5px; font-weight: 600; line-height: 1; color: var(--ink-mute); background: none; border: 0; border-bottom: 2px solid transparent; padding: 10px 4px 11px; margin-bottom: -1px; cursor: pointer; }
.cc-tabs button:hover { color: var(--ink); }
.cc-tabs button[aria-selected="true"] { color: var(--ink); border-bottom-color: var(--forest); }
.cc-p { padding-top: 18px; }
.cc-p[hidden] { display: none; }
.cc-leg { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: var(--ink-soft); margin: 0 0 12px; }
.cc-leg i { display: inline-block; width: 11px; height: 11px; border-radius: 3px; margin-right: 7px; vertical-align: -1px; }
.cc-foot { display: flex; justify-content: space-between; align-items: center; gap: 8px 12px; flex-wrap: wrap; margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--line-soft); font-size: 12px; color: var(--ink-mute); }
.cc-foot .wm { display: inline-flex; align-items: center; gap: 7px; font-weight: 600; color: var(--ink-soft); }
.cc-foot .wm i { width: 10px; height: 10px; border: 2px solid var(--moss); border-radius: 3px; }
.cc-foot a { font-weight: 600; color: var(--ink); border-bottom: 1px solid var(--line); }
.cc-desc { margin-top: 12px; font-size: 14px; color: var(--ink-soft); line-height: 1.65; max-width: 86ch; }
.cc-desc a { color: var(--ink); border-bottom: 1px solid var(--line); }
.cc-desc strong { color: var(--ink); font-weight: 600; }
@media (max-width: 640px) { .cc { padding: 20px 16px 14px; border-radius: 16px; } }

/* highlights */
.hl3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
.hlc { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 22px 20px 18px; display: flex; flex-direction: column; min-width: 0; }
.hlc-k { font-size: 12.5px; font-weight: 600; letter-spacing: .05em; text-transform: uppercase; color: var(--ink-mute); }
.hlc-f { font-size: 14.5px; line-height: 1.5; color: var(--ink-soft); margin: 8px 0 14px; }
.hlc-f strong { display: block; font-family: var(--display); font-size: 22px; line-height: 1.2; letter-spacing: -.02em; color: var(--ink); font-weight: 600; margin-bottom: 5px; }
.hlc-ch { margin-top: auto; }
.hlc .vc-in { min-width: 0; padding-left: 34px; }
.hlc .vc-axis { left: 34px; }
.hlc .vc-lbl { font-size: 10.5px; padding-left: 2px; padding-right: 2px; overflow-wrap: anywhere; hyphens: auto; }
.hlc .vc-lbl small { display: none; }
.hlc .vc-val { font-size: 11.5px; }
.hlc .cc-leg { font-size: 12px; gap: 4px 12px; }
.hlc-go { margin-top: 14px; font-size: 13.5px; font-weight: 600; align-self: flex-start; border-bottom: 1px solid var(--line); }
.hlc-go:hover { border-bottom-color: var(--forest); }
@media (max-width: 1100px) { .hl3 { grid-template-columns: 1fr; } }

/* vertical columns */
.vc { overflow-x: auto; overflow-y: hidden; scrollbar-width: thin; }
.vc-in { position: relative; padding-left: 44px; min-width: calc(var(--n) * 64px + 44px); }
.vc-axis { position: absolute; left: 44px; right: 0; top: 28px; height: var(--h); pointer-events: none; }
.vc-g { position: absolute; left: 0; right: 0; height: 0; border-top: 1px dashed #E2DCCF; }
.vc-g:first-child { border-top: 1px solid var(--ink-mute); }
.vc-g em { position: absolute; right: calc(100% + 10px); top: -8px; font-style: normal; font-size: 11.5px; color: var(--ink-mute); white-space: nowrap; }
.vc-cols { display: flex; padding-top: 28px; }
.vc-col { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; outline: none; border-radius: 10px; }
.vc-col:hover .vc-plot, .vc-col:focus-visible .vc-plot { background: rgba(107,142,61,.07); }
.vc-plot { position: relative; width: 100%; height: var(--h); border-radius: 8px 8px 0 0; }
.vc-bar { position: absolute; bottom: 0; left: 50%; transform: translateX(-50%); width: min(40px, 54%); display: flex; flex-direction: column-reverse; gap: 2px; }
.vc-bar i { display: block; width: 100%; background: var(--c1); min-height: 2px; }
.vc-bar i:last-child { border-radius: 5px 5px 0 0; }
.vc-bar i.hi { background: color-mix(in srgb, var(--c1) 40%, #fff); }
.vc-col.cpu .vc-bar i, .vc-bar.cpu i { background: var(--c2); }
.vc-col.cpu .vc-bar i.hi { background: color-mix(in srgb, var(--c2) 40%, #fff); }
.vc-pair .vc-bar { width: min(22px, 30%); }
.vc-val { position: absolute; left: 50%; transform: translateX(-50%); font-size: 12.5px; font-weight: 600; white-space: nowrap; }
.vc-val.sm { font-size: 11px; }
.vc-lbl { font-size: 12.5px; font-weight: 600; text-align: center; line-height: 1.25; padding: 9px 3px 2px; width: 100%; }
.vc-lbl small { display: block; font-weight: 400; font-size: 11.5px; color: var(--ink-mute); margin-top: 2px; }

/* horizontal bars */
.hb { --lbl: 230px; }
.hb-row { display: grid; grid-template-columns: var(--lbl) 1fr; align-items: center; min-height: 42px; border-radius: 8px; outline: none; }
.hb-row:not(.hb-axisrow):hover, .hb-row:focus-visible { background: rgba(107,142,61,.07); }
.hb-lbl { font-size: 13.5px; font-weight: 600; line-height: 1.25; padding: 5px 14px 5px 6px; }
.hb-lbl small { display: block; font-size: 12px; font-weight: 400; color: var(--ink-mute); margin-top: 2px; }
.hb-area { position: relative; height: 42px; margin-right: 64px; border-left: 1px solid var(--ink-mute); }
.hb-bar { position: absolute; top: 50%; left: 0; height: 18px; transform: translateY(-50%); display: flex; gap: 2px; }
.hb-bar i { display: block; height: 100%; background: var(--c1); min-width: 2px; }
.hb-bar i:last-child { border-radius: 0 5px 5px 0; }
.hb-bar i.hi { background: color-mix(in srgb, var(--c1) 40%, #fff); }
.hb-val { position: absolute; top: 50%; transform: translateY(-50%); margin-left: 9px; font-size: 13px; font-weight: 600; white-space: nowrap; }
.hb-ref { position: absolute; top: 0; bottom: 0; width: 0; border-left: 1px solid #C9B98F; }
.hb-axisrow { min-height: 28px; }
.hb-axis { height: 28px; border-left-color: transparent; border-top: 1px solid var(--line); }
.hb-axis span { position: absolute; top: 6px; transform: translateX(-50%); font-size: 11.5px; color: var(--ink-mute); white-space: nowrap; }
.hb-tight .hb-row { min-height: 36px; } .hb-tight .hb-area { height: 36px; } .hb-tight .hb-bar { height: 15px; } .hb-tight .hb-lbl { font-size: 13px; padding-top: 3px; padding-bottom: 3px; }
.hb-row.cpu .hb-bar i { background: var(--c2); }
.hb-row.none .hb-bar { display: none; } .hb-row.none .hb-val { color: var(--ink-mute); font-weight: 500; }
.ix-two { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.ix-two h4 { font-size: 13.5px; font-weight: 600; color: var(--ink-soft); margin: 0 0 6px 6px; }
.hb-mini { --lbl: 120px; }
@media (max-width: 760px) { .ix-two { grid-template-columns: 1fr; } }
@media (max-width: 640px) { .hb { --lbl: 128px !important; } .hb-mini { --lbl: 104px !important; } .hb-lbl { font-size: 12.5px; } .hb-lbl small { font-size: 11px; } .hb-area { margin-right: 50px; } }

/* leaderboard */
.gl-ctl { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 12px; }
.gl-q { flex: 1 1 260px; font-size: 14px; background: var(--paper-soft); border: 1px solid var(--line); border-radius: 10px; padding: 10px 13px; outline: none; }
.gl-q:focus { border-color: var(--moss); background: #fff; }
.gl-sel { display: inline-flex; align-items: center; gap: 8px; font-size: 13px; color: var(--ink-soft); }
.gl-sel select { font-size: 13.5px; font-weight: 600; color: var(--ink); background-color: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 9px 32px 9px 12px; appearance: none; -webkit-appearance: none; cursor: pointer;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231A1A1A' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E"); background-repeat: no-repeat; background-position: right 10px center; background-size: 14px; }
.gl-hd, .gl-row { display: grid; grid-template-columns: 34px minmax(150px, 250px) 1fr 64px; gap: 12px; align-items: center; }
.gl-hd { font-size: 12px; font-weight: 600; color: var(--ink-mute); padding: 6px 4px; border-bottom: 1.5px solid var(--forest); }
.gl-hd span:last-child { grid-column: 3 / 5; text-align: right; }
.gl-row { padding: 7px 4px; border-bottom: 1px solid var(--line-soft); border-radius: 6px; outline: none; }
.gl-row:hover, .gl-row:focus-visible { background: rgba(107,142,61,.07); }
.gl-rk { font-size: 12px; font-weight: 600; color: var(--ink-mute); text-align: right; }
.gl-nm { font-size: 13.5px; font-weight: 600; line-height: 1.25; }
.gl-nm small { display: block; font-size: 11.5px; font-weight: 400; color: var(--ink-mute); }
.gl-tr { height: 15px; }
.gl-tr i { display: block; height: 100%; background: var(--c1); border-radius: 0 5px 5px 0; min-width: 2px; transition: width .3s var(--ease); }
.gl-row b { font-size: 13.5px; font-weight: 600; text-align: right; }
.gl-more { margin-top: 14px; background: none; border: 0; padding: 0; font-size: 14px; font-weight: 600; border-bottom: 1px solid var(--line); cursor: pointer; }
.gl-more:hover { border-bottom-color: var(--forest); }
.gl-row[hidden], .gl-more[hidden], .gl-none[hidden] { display: none; }
.gl-none { font-size: 14px; color: var(--ink-soft); padding: 14px 4px; }
@media (max-width: 640px) { .gl-hd, .gl-row { grid-template-columns: 26px 1fr 52px; } .gl-tr { grid-column: 2 / 4; grid-row: 2; } .gl-hd span:nth-child(3) { display: none; } .gl-hd span:last-child { grid-column: 3; } }

/* scatter + line charts */
.sc svg { width: 100%; height: auto; display: block; overflow: visible; }
.sc .sg { stroke: #E2DCCF; stroke-width: 1; stroke-dasharray: 3 3; }
.sc .st { font-size: 11.5px; fill: var(--ink-mute); font-family: var(--sans); }
.sc .sa { font-size: 12.5px; fill: var(--ink-soft); font-family: var(--sans); }
.sc .sq { fill: rgba(107,142,61,.09); }
.sc .sql { font-size: 12.5px; font-weight: 600; fill: #4A6328; font-family: var(--sans); }
.sc .sl { font-size: 12.5px; font-weight: 600; fill: var(--ink); font-family: var(--sans); }
.sc .sd { outline: none; }
.sc .sd:hover circle:nth-child(2), .sc .sd:focus-visible circle:nth-child(2) { r: 8; }
.lc .sl2 { font-size: 12px; font-weight: 600; fill: var(--ink); font-family: var(--sans); }
.lc .lx { outline: none; } .lc .lx line { stroke: var(--ink-mute); stroke-width: 1; stroke-dasharray: 3 3; opacity: 0; }
.lc .lx:hover line, .lc .lx:focus-visible line { opacity: 1; }
.big-n { display: flex; align-items: baseline; gap: 16px; flex-wrap: wrap; padding: 10px 0 4px; }
.big-n b { font-family: var(--display); font-size: 64px; font-weight: 600; letter-spacing: -.04em; line-height: 1; }
.big-n span { font-size: 15px; color: var(--ink-soft); max-width: 34ch; line-height: 1.5; }

/* tables */
.tbl { overflow-x: auto; }
.tbl table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
.tbl th { text-align: left; font-weight: 600; font-size: 12.5px; color: var(--ink-soft); padding: 9px 12px; border-bottom: 1.5px solid var(--forest); white-space: nowrap; }
.tbl td { padding: 10px 12px; border-bottom: 1px solid var(--line-soft); color: var(--ink-soft); vertical-align: top; }
.tbl td:first-child { color: var(--ink); font-weight: 600; }
.tbl tr:hover td { background: var(--paper-soft); }
.tbl small { color: var(--ink-mute); }
.tbl a { color: var(--ink); border-bottom: 1px solid var(--line); }
.ix-table { margin-top: 14px; }
.ix-table summary { cursor: pointer; font-size: 13.5px; font-weight: 600; list-style: none; display: inline-block; padding: 2px 0; border-bottom: 1px solid var(--line); }
.ix-table summary::-webkit-details-marker { display: none; }
.ix-table .tbl { margin-top: 10px; }

/* tooltip */
.ix-tip { position: fixed; z-index: 200; pointer-events: none; max-width: 280px; background: var(--forest); color: #F5F1E8; font-size: 12.5px; line-height: 1.5; padding: 10px 12px; border-radius: 10px; box-shadow: 0 10px 30px -12px rgba(0,0,0,.45); opacity: 0; transition: opacity .15s; }
.ix-tip.on { opacity: 1; }
.ix-tip span { color: #B9B3A2; }

/* prose, data, end */
.prose { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 30px 34px; }
.prose h3 { font-family: var(--display); font-weight: 600; font-size: 20px; letter-spacing: -.02em; margin: 28px 0 8px; scroll-margin-top: calc(var(--hh) + 70px); }
.prose h3:first-child { margin-top: 0; }
.prose p, .prose li { font-size: 15.5px; color: var(--ink-soft); line-height: 1.7; }
.prose p + p { margin-top: 10px; }
.prose ul { list-style: disc; margin: 6px 0 0 20px; }
.prose a { color: var(--ink); border-bottom: 1px solid var(--line); }
.prose strong { color: var(--ink); font-weight: 600; }
@media (max-width: 640px) { .prose { padding: 22px 18px; } }
.ud { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.ud-c { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 24px 26px; }
.ud-c h3 { font-family: var(--display); font-weight: 600; font-size: 19px; letter-spacing: -.015em; margin-bottom: 6px; }
.ud-c p { font-size: 14.5px; color: var(--ink-soft); line-height: 1.6; margin-bottom: 16px; }
.ud-lic { font-size: 14px; color: var(--ink-soft); }
.ud-lic a { color: var(--ink); border-bottom: 1px solid var(--line); }
.ud-row { display: flex; flex-wrap: wrap; gap: 14px; margin: 16px 0 12px; }
.ix-cite { font-family: ui-monospace, 'Cascadia Mono', Consolas, monospace; font-size: 13px; background: var(--paper-soft); border: 1px solid var(--line); border-radius: 10px; padding: 12px 14px; margin-bottom: 16px; color: var(--ink); word-break: break-word; }
@media (max-width: 800px) { .ud { grid-template-columns: 1fr; } }
.qa { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.qa-c { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 22px 24px 20px; display: flex; flex-direction: column; }
.qa-c h3 { font-family: var(--display); font-weight: 600; font-size: 18px; line-height: 1.3; letter-spacing: -.015em; color: var(--ink); margin-bottom: 8px; }
.qa-c p { font-size: 14.5px; line-height: 1.65; color: var(--ink-soft); }
.qa-c p a { color: var(--ink); font-weight: 600; border-bottom: 1px solid var(--line); }
.qa-go { margin-top: auto; padding-top: 12px; font-size: 13.5px; font-weight: 600; align-self: flex-start; }
.qa-go:hover { text-decoration: underline; }
.qa-c:last-child { grid-column: 1 / -1; background: #FBF6DF; border: 1.5px solid var(--ink); box-shadow: 4px 4px 0 var(--ink); }
@media (max-width: 860px) { .qa { grid-template-columns: 1fr; } }
.ixs-gc { margin-top: 22px; background: #FBF6DF; border: 1.5px solid var(--ink); box-shadow: 3px 3px 0 var(--ink); border-radius: 14px; padding: 14px 14px 12px; }
.ixs-gc b { font-family: var(--display); font-size: 15px; }
.ixs-gc p { font-size: 13px; line-height: 1.45; color: var(--ink-soft); margin: 4px 0 8px; }
.ixs-gc a { font-size: 13px; font-weight: 600; }
.ix-gc { max-width: 1320px; margin: 0 auto; padding: 40px 32px 80px; }
.ix-gc-in { display: flex; align-items: center; gap: 34px; background: linear-gradient(180deg, #CFE4EF 0%, #E3EFEE 45%, #F6F3DF 100%); border: 1.5px solid var(--ink); box-shadow: 6px 6px 0 var(--ink); border-radius: 26px; padding: 38px 42px; }
.ix-gc-art .turtle { width: 150px; height: auto; display: block; }
.ix-gc h2 { font-family: var(--display); font-weight: 600; font-size: clamp(26px, 3vw, 38px); line-height: 1.1; letter-spacing: -.025em; margin: 6px 0 12px; text-wrap: balance; }
.ix-gc h2 em { font-family: 'Instrument Serif', serif; font-style: italic; font-weight: 400; }
.ix-gc p:not(.ixh-k) { font-size: 16px; line-height: 1.6; color: var(--ink-soft); max-width: 62ch; }
.ix-gc .ixh-acts { margin-top: 20px; }
@media (max-width: 760px) { .ix-gc { padding: 24px 16px 56px; } .ix-gc-in { flex-direction: column; align-items: flex-start; gap: 14px; padding: 26px 22px; } .ix-gc-art .turtle { width: 96px; } }
.ix-end { max-width: 1320px; margin: 0 auto; padding: 36px 32px 72px; display: flex; align-items: center; gap: 22px; }
.ix-end .turtle { width: 76px; height: auto; flex: none; }
.ix-end p { font-size: 15px; color: var(--ink-soft); max-width: 66ch; line-height: 1.6; }
.ix-end a { color: var(--ink); font-weight: 600; border-bottom: 1px solid var(--line); white-space: nowrap; }

/* turtle (the homepage's) */
.turtle { display: block; overflow: visible; }
.turtle .tt-eyes { transform-box: fill-box; transform-origin: center; animation: tt-blink 5.2s infinite; }
.turtle .tt-arm { transform-box: view-box; transform-origin: 88px 58px; animation: tt-wave 5s var(--ease-out) infinite; }
@keyframes tt-blink { 0%, 93%, 100% { transform: scaleY(1); } 96% { transform: scaleY(.1); } }
@keyframes tt-wave { 0%, 64%, 100% { transform: rotate(0); } 71% { transform: rotate(-28deg); } 78% { transform: rotate(2deg); } 85% { transform: rotate(-24deg); } }
@media (prefers-reduced-motion: reduce) { .turtle *, .brand .mark { animation: none !important; } html { scroll-behavior: auto; } }

/* footer (the homepage's) */
footer { padding: 76px 0 44px; color: var(--ink-soft); font-size: 14px; background: var(--paper); border-top: 1px solid var(--line); }
footer .f-wrap { max-width: 1240px; margin: 0 auto; padding: 0 32px; }
footer .f-top { display: grid; grid-template-columns: minmax(260px, 1.15fr) repeat(5, minmax(0, 1fr)); gap: 40px 32px; }
footer .f-brand .brand-lock { display: inline-flex; align-items: center; gap: 10px; font-family: var(--display); font-weight: 600; font-size: 19px; letter-spacing: -.01em; color: var(--forest); }
footer .f-brand .brand-lock .mark { width: 15px; height: 15px; border: 2.6px solid var(--moss); border-radius: 4px; }
footer .f-note { font-family: var(--serif); font-style: italic; font-size: 16px; color: var(--ink-soft); margin-top: 14px; }
footer .f-mail { display: inline-flex; align-items: center; gap: 9px; margin-top: 22px; padding: 11px 17px; border: 1px solid var(--line); border-radius: 12px; background: var(--paper-soft); font-size: 14px; font-weight: 500; color: var(--forest); }
footer .f-mail:hover, footer .f-mail.copied { border-color: var(--moss); background: #fff; }
footer .f-mail svg { width: 16px; height: 16px; color: var(--moss); }
footer h3 { font-family: var(--display); font-weight: 600; font-size: 13px; letter-spacing: .02em; color: var(--forest); margin-bottom: 15px; }
footer .f-col ul { display: grid; gap: 11px; }
footer .f-col a { color: var(--ink-soft); font-size: 14px; }
footer a:hover { color: var(--forest); }
footer .f-bottom { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px; margin-top: 56px; padding-top: 26px; border-top: 1px solid var(--line); font-size: 13px; color: var(--ink-mute); }
footer .f-legal { display: inline-flex; gap: 22px; flex-wrap: wrap; }
.f-prompt { margin-top: 18px; text-align: center; font-family: 'JetBrains Mono', Consolas, monospace; font-size: 13px; color: var(--ink-mute); }
.f-prompt .cur { display: inline-block; width: .6em; height: 1.05em; vertical-align: -2px; background: var(--moss); opacity: .6; animation: cur-blink 1.1s steps(1) infinite; }
@keyframes cur-blink { 50% { opacity: 0; } }
.f-ascii { margin: 44px 0 0; white-space: pre; overflow: hidden; user-select: none; direction: ltr; font-family: Consolas, 'Cascadia Mono', Menlo, 'DejaVu Sans Mono', 'Courier New', monospace; font-size: clamp(5px, 1.42vw, 17px); line-height: 1.05; color: #7E8A5A; opacity: .55; text-align: center; }
@media (max-width: 1100px) { footer .f-top { grid-template-columns: 1fr 1fr 1fr; } footer .f-brand { grid-column: 1 / -1; } }
@media (max-width: 640px) { footer { padding: 56px 0 36px; } footer .f-top { grid-template-columns: 1fr 1fr; gap: 34px 20px; } footer .f-bottom { flex-direction: column; align-items: flex-start; } }
'''

NAV_JS = r'''<script>
(() => {
  const links = [...document.querySelectorAll('.ixs-s a')];
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
  const targets = [...document.querySelectorAll('.ds[id], .prose h3[id]')].filter((t) => byId.has(t.id));
  const mark = () => {
    const line = (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--hh')) || 0) + 90;
    let cur = targets[0];
    for (const t of targets) { if (t.getBoundingClientRect().top - line <= 0) cur = t; }
    links.forEach((a) => a.classList.toggle('on', cur && a === byId.get(cur.id)));
  };
  if (targets.length) { addEventListener('scroll', mark, { passive: true }); addEventListener('resize', mark); mark(); }
  document.querySelectorAll('.ixj').forEach((s) => s.addEventListener('change', () => { if (s.value) { location.hash = s.value; s.value = ''; } }));
})();
</script>'''

PICK_JS = r'''<script>
(() => {
  const mp = document.getElementById('mp');
  if (!mp) return;
  const btn = mp.querySelector('.mp-btn'), panel = mp.querySelector('.mp-panel'), q = mp.querySelector('.mp-q'), n = mp.querySelector('.mp-n');
  const boxes = [...mp.querySelectorAll('.mp-list input')];
  const KEY = 'gc-local-ai-index-models-v1';
  try { const saved = JSON.parse(localStorage.getItem(KEY) || 'null'); if (Array.isArray(saved)) boxes.forEach((b) => (b.checked = saved.includes(b.value))); } catch (e) {}
  const apply = (save) => {
    const sel = new Set(boxes.filter((b) => b.checked).map((b) => b.value));
    document.querySelectorAll('[data-m]').forEach((el) => el.classList.toggle('m-off', !sel.has(el.dataset.m)));
    document.querySelectorAll('.cc-p').forEach((p) => {
      if (!p.querySelector('[data-m]')) return;
      let e = p.querySelector('.m-empty');
      if (!e) { e = document.createElement('p'); e.className = 'm-empty'; e.textContent = 'None of the models you picked are in this chart. Use Models at the top to add some.'; p.appendChild(e); }
      e.hidden = !!p.querySelector('[data-m]:not(.m-off)');
    });
    n.textContent = sel.size + ' of ' + boxes.length;
    if (save) { try { localStorage.setItem(KEY, JSON.stringify([...sel])); } catch (e) {} }
  };
  const open = (on) => { panel.hidden = !on; btn.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on) q.focus({ preventScroll: true }); };
  btn.addEventListener('click', () => open(panel.hidden));
  mp.querySelector('.mp-done').addEventListener('click', () => { open(false); btn.focus(); });
  document.addEventListener('click', (e) => { if (!panel.hidden && !mp.contains(e.target) && !e.target.closest('.cc-mp')) open(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !panel.hidden) { open(false); btn.focus(); } });
  document.querySelectorAll('.cc-mp').forEach((b) => b.addEventListener('click', () => open(true)));
  boxes.forEach((b) => b.addEventListener('change', () => apply(true)));
  mp.querySelectorAll('.mp-acts button').forEach((b) => b.addEventListener('click', () => {
    const a = b.dataset.a;
    boxes.forEach((x) => (x.checked = a === 'all' ? true : a === 'none' ? false : a === 'pc' ? x.dataset.fits === '1' : x.dataset.def === '1'));
    apply(true);
  }));
  q.addEventListener('input', () => { const t = q.value.trim().toLowerCase(); mp.querySelectorAll('.mp-it').forEach((l) => (l.hidden = !!t && !l.dataset.n.includes(t))); });
  apply(false);
})();
</script>'''

footer = re.search(r'<footer>.*?</footer>', _home, re.S).group(0).replace('href="#top"', 'href="/"')
tail_scripts = '\n'.join(re.findall(r'<script>\s*//\s*Brave.*?</script>', _home, re.S))


def shell(path, title, desc, hero, content, nav, ld=None, active='', with_picker=False):
    url = URL + (f'/{path}' if path else '')
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{esc(title)} | GreenCube</title>
  <meta name="description" content="{esc(desc)}" />
  <meta name="theme-color" content="#CFE4EF" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:image" content="https://greencube.app/og.jpg?v=2" />
  <meta property="og:site_name" content="GreenCube" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="canonical" href="{url}" />{'<link rel="alternate" type="text/markdown" href="/local-ai-index.md" />' if not path else ''}
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="icon" href="/favicon-96.png" type="image/png" sizes="96x96" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="preload" href="/fonts/general-sans-600.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="preload" href="/fonts/geist-normal-latin.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="/fonts/fonts.css" />
  {lds}
  <style>{UI_CSS}</style>
</head>
<body>
<header id="header">
  <a href="/" class="brand" aria-label="GreenCube home"><span class="mark" aria-hidden="true"></span><span>GreenCube</span></a>
  <nav class="header-nav" aria-label="Primary">
    <a href="/local-ai-index" aria-current="page">Local AI Index</a>
    <a href="/ai-environmental-impact">AI &amp; the planet</a>
    <a href="/your-data">Your data</a>
    <a href="/mission">Our mission</a>
    <a href="/buy">Price</a>
  </nav>
  <div class="head-right"><a href="/buy" class="nav-cta">Buy now</a></div>
</header>
<main>
{hero}
<div class="ixw">
  <nav class="ixs" aria-label="Local AI Index">{sidebar(active, nav)}</nav>
  <div class="ixm">
{toolbar(nav, with_picker)}
{content}
  </div>
</div>
{END}
</main>
{footer}
{TOOLTIP_JS}
{TABS_JS}
{GL_JS}
{NAV_JS}
{PICK_JS}
<script src="/src.js" defer></script>
<!-- Cloudflare Web Analytics (no cookies) --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a952881922b046ed9632baede7821ad9"}}'></script><!-- End Cloudflare Web Analytics -->
{tail_scripts}
</body>
</html>
'''


_hub, _hub_nav = sections(HUB_SECS)
_hw, _hw_nav = sections(HW_SECS)
_md, _md_nav = sections(MODELS_SECS)
_lc, _lc_nav = sections(LONG_SECS)
PAGES = [
    ('', f'GreenCube Local AI Index ({EDITION})', f'Independent numbers on local AI: speed on {N_GPU} graphics cards and {N_PCS} real home PCs, intelligence of the open models that fit them, what PCs people own and long chats. Free CSV.',
     hero_main(), _hub, _hub_nav, [DATASET, FAQ_LD], '', True),
    ('hardware', 'Local AI speed on graphics cards and laptops | Local AI Index', f'Answer speed on {N_GPU} graphics cards and chips and on {N_PCS} real home PCs, from laptops with no graphics card to gaming PCs, plus energy, pictures and what PCs people own.',
     hero_sub('Local AI on home hardware', f'Answer speed on {N_GPU} graphics cards and chips and on {N_PCS} real home PCs, energy and picture times, what fits in memory, and what PCs people own.'), _hw, _hw_nav, None, 'hardware', False),
    ('models', 'How smart are open-source models that fit a PC? | Local AI Index', 'Intelligence Index, real-job scores and Spanish human-preference ranks for open models that fit a home PC, with downloads, memory, licences and sources.',
     hero_sub('Open models that fit a home PC', 'How smart they are on the public scoreboards, how they do on real jobs, how much they write, how much memory they need, and the picture models.'), _md, _md_nav, None, 'models', True),
    ('long-chats', 'Can a small local AI hold a long conversation? | Local AI Index', 'What happens to long chats on a laptop with a small AI working memory, and what fixed most of the mistakes.',
     hero_sub('Can a small AI hold a long conversation?', 'Six long chats, 81 messages, on a 16 GB laptop with no graphics card and a 4,096-token working memory.'), _lc, _lc_nav, None, 'long-chats', False),
    ('methods', 'Methodology and data | Local AI Index', 'How the GreenCube Local AI Index is measured, its limits, and the full data as a CSV free to reuse.',
     hero_sub('Methodology and data', 'Real home PCs, real chats, ranges instead of single best runs. Outside numbers are always linked to their source, version and date.'), METHODS_BODY, METHODS_NAV, [DATASET], 'methods', False),
]
import shutil
for old in ('speed', 'hardware', 'models', 'long-chats', 'methods'):
    shutil.rmtree(os.path.join(OUT, old), ignore_errors=True)
for path, title, desc, hero, content, nav, ld, active, wp in PAGES:
    if not path:
        continue  # index_home.py builds the main page
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(shell(path, title, desc, hero, content, nav, ld, active, wp))
print(f'wrote {len(PAGES) - 1} pages in local-ai-index/ and data/{CSV_NAME} ({N_ROWS} rows), {len(PICK)} models in the picker')
