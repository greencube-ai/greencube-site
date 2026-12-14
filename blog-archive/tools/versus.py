"""The "GreenCube vs another app" pages, and Ollama vs LM Studio: one layout in the site's colours, for posts whose meta says "layout": "versus".

A post keeps its text in blog-archive/own/<slug>.html like any other. <!--/top--> ends the part shown on the sky.
<!--vs:speed--> and <!--vs:numbers--> become the chart and the full table, written from blog-archive/data/app-tests.json,
so every number on every page and in every language comes from the one test file. Styles: versus.css.
"""
import html, json, os, re

D = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'app-tests.json'), encoding='utf-8'))
NAME = {'greencube': 'GreenCube', 'ollama': 'Ollama', 'lmstudio': 'LM Studio'}
OTHERS = ['chatgpt', 'claude', 'gemini', 'ollama', 'lm-studio', 'jan']  # the pages of this kind, in the order the links show
LABEL = {'chatgpt': 'ChatGPT', 'claude': 'Claude', 'gemini': 'Gemini', 'ollama': 'Ollama', 'lm-studio': 'LM Studio', 'jan': 'Jan'}
T = {'en': {
    'jobs': {'long_text': 'Summarise a two-page report', 'code_edit': 'Edit a piece of code', 'rewrite': 'Rewrite a message politely', 'follow_up': 'Answer a follow-up question',
             'chat_en': 'Answer a question', 'chat_es': 'Answer a question in Spanish', 'story': 'Write a 300-word story'},
    'chart_h': 'Seconds until the answer was finished', 'chart_p': 'Shorter is faster. Choose the AI model both apps ran:', 'pick': 'AI model', 'wrote': '{} wrote {} words, {} wrote {}', 's': 's', 'unit': 'seconds', 'words': 'words',
    'job': 'Job', 'igpu': '{}, built-in graphics on', 'mem': 'Memory used', 'cap': 'Seconds and words written, the middle of five rounds.', 'bold': ('The faster one is in bold.', 'The faster of the first two is in bold.'),
    'also': 'GreenCube next to', 'questions': 'Questions', 'by_app': 'Published by GreenCube'},
     'es': {
    'jobs': {'long_text': 'Resumir un informe de dos páginas', 'code_edit': 'Cambiar un trozo de código', 'rewrite': 'Reescribir un mensaje con educación', 'follow_up': 'Responder a otra pregunta sobre lo mismo',
             'chat_en': 'Responder a una pregunta en inglés', 'chat_es': 'Responder a una pregunta en español', 'story': 'Escribir un cuento de 300 palabras'},
    'chart_h': 'Segundos hasta terminar la respuesta', 'chart_p': 'Cuanto más corta la barra, más rápido. Elige el modelo de IA que usaron las dos:', 'pick': 'Modelo de IA', 'wrote': '{} escribió {} palabras y {}, {}', 's': 's', 'unit': 'segundos', 'words': 'palabras',
    'job': 'Tarea', 'igpu': '{} con la gráfica integrada activada', 'mem': 'Memoria usada', 'cap': 'Segundos y palabras escritas, el valor del medio de cinco rondas.', 'bold': ('En negrita, la más rápida.', 'En negrita, la más rápida de las dos primeras.'),
    'also': 'GreenCube frente a', 'questions': 'Preguntas', 'by_app': 'Publicado por GreenCube'}}

def sec(x): return int(x + .5)
def winner(a, b, f): return None if sec(f(a[1])) == sec(f(b[1])) else min(a, b, key=lambda t: f(t[1]))[0]  # bold; nobody wins when the page shows the same number

def dec(x, lang): return x if lang == 'en' else x.replace('.', ',')  # 6.4 GB, 6,4 GB

def apps(key):
    """the two apps of a page, by their names in the test file: ('greencube', 'ollama') or ('ollama', 'lmstudio')"""
    a, b = (x.replace('-', '') for x in key.split('-vs-')); return (b, a) if b == 'greencube' else (a, b)

def speed(one, rival, lang):
    """Seven jobs, two bars each, one model at a time. The scale is the same for every model, so switching stays fair.
    No total: some answers are twice as long as others (two versions of the same message), so a sum would mislead. Those rows say so."""
    w = T[lang]; M = D['models']; top = max(M[m]['apps'][a]['s'][j] for m in M for a in (one, rival) for j in D['jobs'])
    color = {one: 'g', rival: 'r'} if one == 'greencube' else {one: 'r', rival: 'o'}
    tabs = ''.join(f'<input type="radio" name="vsm" id="vsm{i}"{" checked" if not i else ""}/><label for="vsm{i}">{M[m]["name"]}</label>' for i, m in enumerate(M))
    panes = ''
    for i, m in enumerate(M):
        A = M[m]['apps']; rows = ''
        for j in D['jobs']:
            g, r = A[one], A[rival]; first = winner((one, g), (rival, r), lambda x: x['s'][j])
            bars = ''.join(f'<span class="vs-bar {color[a]}" title="{NAME[a]}: {dec(format(x["s"][j], "g"), lang)} {w["unit"]}, {x["w"][j]} {w["words"]}"><i style="width:{100 * x["s"][j] / top:.1f}%"></i>'
                           f'<b{" class=win" if a == first else ""}><span class="sr">{NAME[a]} </span>{sec(x["s"][j])} {w["s"]}</b></span>' for a, x in ((one, g), (rival, r)))
            long = f'<small>{w["wrote"].format(NAME[rival], r["w"][j], NAME[one], g["w"][j])}</small>' if max(r['w'][j], g['w'][j]) >= 1.5 * min(r['w'][j], g['w'][j]) else ''
            rows += f'<li><span class="vs-job">{w["jobs"][j]}{long}</span><span class="vs-bars">{bars}</span></li>'
        panes += f'<div class="vs-pane" id="vsp{i}"><ul>{rows}</ul></div>'
    return (f'<section class="vs-sheet" aria-labelledby="vs-chart"><h3 id="vs-chart">{w["chart_h"]}</h3><p>{w["chart_p"]}</p><div class="vs-tabs" role="radiogroup" aria-label="{w["pick"]}">{tabs}'
            f'<span class="vs-key"><span><i class="k {color[one]}"></i>{NAME[one]}</span><span><i class="k {color[rival]}"></i>{NAME[rival]}</span></span>{panes}</div></section>')

def numbers(one, rival, lang):
    w = T[lang]; cols = [one, rival] + [a + '-gpu' for a in (one, rival) if a + '-gpu' in D['models']['e2b']['apps']]
    head = ''.join(f'<th scope="col">{NAME.get(a) or w["igpu"].format(NAME[a[:-4]])}</th>' for a in cols); body = ''
    for m in D['models'].values():
        A = m['apps']
        def row(label, cell, best=None): return f'<tr><td>{label}</td>' + ''.join(f'<td>{"<b>" if a == best else ""}{cell(A[a])}{"</b>" if a == best else ""}</td>' for a in cols) + '</tr>'
        def quick(f): return winner(*((a, A[a]) for a in cols[:2]), f)
        body += f'<tr class="vs-m"><th colspan="{len(cols) + 1}" scope="colgroup">{m["name"]}</th></tr>'
        for j in D['jobs']: body += row(w['jobs'][j], lambda x: f'{sec(x["s"][j])} {w["s"]}, {x["w"][j]} {w["words"]}', quick(lambda x: x['s'][j]))
        body += row(w['mem'], lambda x: dec(f'{x["gb"]:.1f} GB', lang))
    return f'<p>{w["cap"]} {w["bold"][len(cols) > 2]}</p><div class="tbl-wrap"><table><thead><tr><th scope="col">{w["job"]}</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'

def fill(body, key, lang):
    for tag, part in (('<!--vs:speed-->', speed), ('<!--vs:numbers-->', numbers)):
        if tag in body: body = body.replace(tag, part(*apps(key), lang))
    return body

def frame(lang, me, h1, byline, body, faq, demo, turtle, send, link):
    """me = this page's other app ('ollama'), or a page about two others; link(app) = the address of that app's page in this language, or None."""
    w = T[lang]; top, rest = body.split('<!--/top-->'); rest, end = rest.split('<!--/body-->')
    kick = re.search(r'<p class="kick">.*?</p>\s*', top, re.S); top = top.replace(kick[0], '', 1)
    also = ''.join(f'<a href="{link(a)}">{LABEL[a]}</a>' for a in OTHERS if a != me and link(a))
    qs = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
    return (f'<div class="vs">\n<div class="vs-top"><div class="vs-w"><span class="vs-turtle" aria-hidden="true">{turtle}</span>{kick[0].strip()}<h1>{h1}</h1>\n{top.strip()}\n<p class="vs-by">{byline}</p></div></div>\n'
            f'<div class="vs-w">{rest.strip()}</div>\n</div>\n{demo}\n<div class="vs"><div class="vs-w"><h2 id="questions">{w["questions"]}</h2><div class="faq">{qs}</div>\n'
            f'<div class="vs-end"><span class="vs-turtle" aria-hidden="true">{turtle}</span>{end.strip()}{send}</div>\n'
            f'<p class="vs-also"><span>{w["also"]}</span>{also}</p></div>\n</div>\n')
