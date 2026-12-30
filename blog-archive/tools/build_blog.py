"""Build our own copy of the blog (blog.greencube.app/blog/...) from the saved posts.

    python3 -I blog-archive/tools/build_blog.py            (run from the repo root)

Reads blog-archive/ (index.json, posts/, images/) and writes blog/:
one page per post at the same address BabyLoveGrowth used, the list page,
a sitemap, a shared stylesheet and resized images. Safe to re-run: blog/ is
rebuilt from scratch every time, so new posts saved later go through the
same fixes.
"""
import html, json, os, re, shutil, sys
from datetime import date
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'i18n'))
import facts
import pc_pages
import pc_report
import to_md
import versus
from i18n import LANGS as SITE_LANGS, NAMES  # the main site's languages: (menu label, html lang, ...), and their own names
WD = pc_pages.WD  # words/<lang>.json: every word the blog shows, one file per language
BLOG_LANGS = [l for l in SITE_LANGS if l in WD]  # a language is on the blog once its words file exists
def html_lang(lang): return SITE_LANGS[lang][1]

SRC, OUT = 'blog-archive', 'blog'
HOST = 'https://blog.greencube.app'
TODAY = '2026-10-10'  # the day the archived posts were corrected; rebuilding must not re-date them
MAX_W = 1200

idx = json.load(open(f'{SRC}/index.json', encoding='utf-8'))
idx.sort(key=lambda p: (p['date_published'] or p['sitemap_lastmod'] or ''), reverse=True)

# old posts link to the test that measured their topic (our own posts, by slug)
TESTED = {
    'hardware-for-local-ai': ['can-my-pc-run-ai', 'how-much-vram-for-ai'],
    'best-local-ai-models': ['gemma-4-requirements', 'how-much-vram-for-ai'],
    'llama-3-vs-gemma': ['gemma-4-requirements', 'gemma-4-e2b-vs-e4b'],
    'llm-models': ['gemma-4-requirements'],
    'best-small-llm': ['gemma-4-e2b-vs-e4b'],
    'local-ai-models-explained': ['gemma-4-e2b-vs-e4b'],
    'best-laptop-ai-assistant': ['run-ai-on-8gb-ram', 'ai-on-laptop-without-gpu'],
    'offline-ai-setup-windows': ['can-my-pc-run-ai'],
    'install-local-ai': ['can-my-pc-run-ai'],
    'local-ai-chatbot-windows': ['can-my-pc-run-ai'],
    'best-offline-ai-chatbot': ['can-my-pc-run-ai'],
    'ai-without-internet': ['can-my-pc-run-ai'],
    'unlimited-ai': ['chatgpt-free-limits'],
    'no-rate-limit-ai': ['chatgpt-free-limits'],
    'ai-without-subscription': ['chatgpt-free-limits'],
    'local-ai-vs-chatgpt': ['chatgpt-free-limits'],
    'chatgpt-alternatives-5': ['chatgpt-free-limits'],
    'best-ai-for-students': ['ai-to-study-from-pdf', 'flashcards-from-pdf', 'chatgpt-free-limits', 'can-my-pc-run-ai'],
    'offline-ai-for-students': ['can-my-pc-run-ai', 'run-ai-on-8gb-ram'],
    'ollama-vs-lm-studio': ['how-much-vram-for-ai'],
    'study-guide-from-pdf': ['ai-to-study-from-pdf', 'flashcards-from-pdf'],
    'flashcards-from-pdf': ['ai-to-study-from-pdf'],
    'best-pdf-summarizer': ['ai-to-study-from-pdf'],
    'notebooklm-alternatives': ['ai-to-study-from-pdf', 'flashcards-from-pdf'],
    'humata-ai-alternatives': ['ai-to-study-from-pdf'],
    'ai-study-planner-offline': ['ai-to-study-from-pdf', 'flashcards-from-pdf'],
    'best-ai-for-computer-science-students': ['ai-to-study-from-pdf'],
}
# old posts link to the page where we checked their topic against the companies' own pages (2026-10-18)
TRAINING, NOTES, SUBSCRIPTION = 'ai-that-doesnt-train-on-your-data', 'ai-to-summarize-notes', 'ai-without-subscription'
CHECKED = {
    'is-chatgpt-private': [TRAINING], 'best-private-ai': [TRAINING], 'private-ai-assistant': [TRAINING],
    'best-private-chat-ai': [TRAINING, SUBSCRIPTION], 'secure-ai-on-pc': [TRAINING], 'is-local-ai-safe': [TRAINING],
    'microsoft-copilot-alternatives': [TRAINING], 'gemini-alternatives': [TRAINING], 'meta-ai-alternatives': [TRAINING],
    'deepseek-alternatives': [TRAINING], 'monica-ai-alternatives': [TRAINING],
    'claude-vs-greencube': [TRAINING, SUBSCRIPTION], 'greencube-vs-claude': [TRAINING, SUBSCRIPTION],
    'chatgpt-vs-greencube': [TRAINING, SUBSCRIPTION], 'chatgpt-vs-greencube-offline-privacy-for-students-and-professionals': [TRAINING],
    'gemini-vs-greencube': [TRAINING, NOTES], 'ollama-vs-greencube': [SUBSCRIPTION],
    'best-pdf-summarizer': [NOTES], 'notebooklm-alternatives': [NOTES, TRAINING], 'humata-ai-alternatives': [NOTES],
    'pdfai-alternatives': [NOTES], 'best-private-pdf-ai': [NOTES, TRAINING], 'study-guide-from-pdf': [NOTES],
    'lifetime-ai-software': [SUBSCRIPTION], 'unlimited-ai': [SUBSCRIPTION], 'no-rate-limit-ai': [SUBSCRIPTION],
    'best-ai-for-students': [NOTES, SUBSCRIPTION], 'notion-ai-alternatives': [SUBSCRIPTION],
}
# Old "GreenCube vs X" pages written before our "test it first" rule: kept online for anyone with the link, but out of
# search (noindex) and out of the sitemap until honest, dated fact tables replace them after 14 Nov (Hector, 2026-10-19)
# ollama-, chatgpt-, claude- and gemini-vs-greencube rewritten honestly as our own posts and back in search 8 Dec 2026 (Hector: 'ok go')
NOINDEX = {
           # off-topic for gamer students, written by BabyLoveGrowth, ~0 clicks (Hector, 2026-10-25: "do A and B");
           # none of them is among the topics Copilot cites us for (Bing AI Performance, 25 Oct)
           # lawyers, researchers and teachers rewritten and back in search 6 Dec 2026 (Hector: 'yes remove the no index')
           'teacher-prompts-for-ai',
           'school-ai-policy', 'ferpa-compliant-ai', 'hipaa-compliant-ai', 'gdpr-compliant-ai', 'offline-ai-for-business',
           'air-gapped-ai', 'rag-vs-fine-tuning', 'llm-quantization', 'ai-for-homeschooling', 'best-ai-for-freelancers'}
# Our base: the only posts we show Google, in every language (English keys). On 13 Dec 2026 Google stopped showing
# most of our machine-translated posts. Any post outside this base, in any language, is hidden from Google only (Bing
# and AI search keep it), left out of the sitemap, the blog lists, the author pages and the related cards, and stays
# online for readers. Hector, 15 Dec 2026: "we have 31 as our complete base" (translations outside it hidden that
# morning); the same evening the English posts outside it too, and private-ai-assistant joined (a buyer's search).
CORE = {
    'chatgpt-offline', 'best-offline-ai-chatbot', 'unlimited-ai', 'claude-usage-limit', 'chatgpt-free-limits',
    'gemini-free-limits', 'ai-that-doesnt-train-on-your-data', 'ai-without-login', 'ollama-vs-lm-studio',
    'ai-on-gtx-1660-super', 'ai-on-gtx-1650', 'ai-on-rtx-3060', 'ai-on-rtx-5060', 'ai-on-rtx-2080-ti', 'ai-on-rx-6600',
    'ai-on-rx-580', 'ai-on-rx-5700-xt', 'ai-on-intel-iris-xe-laptop', 'ai-on-intel-core-ultra-5-laptop',
    'gemma-4-requirements', 'qwen4-35b-a3b-requirements', 'qwen3-8-27b-requirements', 'deepseek-requirements',
    'inkling-2-mini-requirements',
    'chatgpt-vs-greencube', 'claude-vs-greencube', 'gemini-vs-greencube', 'ollama-vs-greencube', 'lm-studio-vs-greencube',
    'jan-vs-greencube', 'why-greencube', 'private-ai-assistant'}
# English pages for the searches the Local AI Index answers; their translations stay hidden (26 Dec 2026)
ENGLISH_ONLY = {'can-my-pc-run-ai', 'best-local-ai-models', 'gpu-for-local-ai', 'local-ai-chatbot-windows'}
def hidden_from_google(key, lang='en'): return key not in CORE and not (lang == 'en' and key in ENGLISH_ONLY)
# Old posts merged into a stronger page on the same search (2026-10-23): not built, out of the sitemap and lists;
# vercel.json sends their address to the target with a permanent redirect, so their ranking signals carry over
MERGED = {'offline-ai-setup-windows': 'local-ai-chatbot-windows', 'install-local-ai': 'local-ai-chatbot-windows',
          'ai-without-internet': 'best-offline-ai-chatbot', 'best-private-ai': 'private-ai-assistant',
          'no-rate-limit-ai': 'unlimited-ai', 'local-ai-models-explained': 'best-local-ai-models',
          'best-private-chat-ai': 'private-ai-assistant', 'local-ai-vs-chatgpt': 'chatgpt-offline',
          # healthcare/HIPAA is not our field (trademark: we never market for health; Hector 2026-11-05)
          'hipaa-compliant-ai': 'private-ai-assistant',
          # the old second ChatGPT-vs-GreenCube post joins the honest rewrite (8 Dec 2026)
          'chatgpt-vs-greencube-offline-privacy-for-students-and-professionals': 'chatgpt-vs-greencube',
          'greencube-vs-claude': 'claude-vs-greencube'}
OWN_TITLES = {}
for fn in os.listdir(f'{SRC}/own') if os.path.isdir(f'{SRC}/own') else []:
    if fn.endswith('.html'):
        m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->', open(f'{SRC}/own/{fn}', encoding='utf-8').read(), re.S)
        OWN_TITLES[fn[:-5]] = json.loads(m.group(1))['title'].replace('{{pcs}}', str(pc_pages.count()))

def tested_box(slug):
    def items(slugs): return ''.join(f'<li><a href="/blog/{s}">{html.escape(OWN_TITLES[s])}</a></li>' for s in slugs if s in OWN_TITLES)
    tested, checked = items(TESTED.get(slug, [])), items(CHECKED.get(slug, []))
    out = f'<aside class="tested"><strong>We tested this</strong><ul>{tested}</ul></aside>\n' if tested else ''
    return out + (f'<aside class="tested"><strong>We checked this</strong><ul>{checked}</ul></aside>\n' if checked else '')

# ---------- the bridge to the app: each post ends with the box that fits why its reader came, and shows a real output ----------
#     (Hector, 2026-11-09: the blog brings ~all search visits, but almost none reach /buy). Words: words/<lang>.json
#     post.bridge.<group>; a language without them keeps its old cta_* box. Pictures are real GreenCube outputs.
BRIDGE_OF = {  # English slug -> group; anything not listed falls to BRIDGE_RULES
    'pc': ('best-laptop-ai-assistant', 'gpu-for-local-ai', 'laptop-for-local-ai', 'can-my-pc-run-ai', 'gemma-4-e2b-vs-e4b', 'gguf-vs-ggml', 'hardware-for-local-ai',
           'how-much-vram-for-ai', 'llm-quantization', 'offline-ai-mac', 'run-ai-on-8gb-ram', 'gemma-4-requirements',
           'best-local-ai-models', 'best-small-llm', 'llm-models', 'context-window-llm', 'how-does-local-ai-work',
           'local-ai-image-generator-speed', 'local-ai-chatbot-windows', 'no-setup-ai', 'llama-3-vs-gemma'),
    'limits': ('ai-without-subscription', 'chatgpt-free-limits', 'claude-usage-limit', 'unlimited-ai', 'lifetime-ai-software',
               'best-ai-for-freelancers'),
    'private': ('ai-that-doesnt-train-on-your-data', 'best-private-pdf-ai', 'chatgpt-vs-greencube-offline-privacy-for-students-and-professionals',
                'gdpr-compliant-ai', 'is-chatgpt-private', 'is-local-ai-safe', 'private-ai-assistant', 'private-document-ai',
                'secure-ai-on-pc', 'ai-without-login', 'air-gapped-ai', 'ferpa-compliant-ai', 'offline-ai-security',
                'offline-ai-for-business',
                'self-hosted-ai-assistant', 'ai-image-analysis-offline'),
    'jobs': ('ai-for-homeschooling', 'ai-study-planner-offline', 'ai-to-study-from-pdf', 'best-ai-for-computer-science-students',
             'best-ai-for-students', 'best-ai-for-teachers', 'flashcards-from-pdf', 'offline-ai-for-students', 'school-ai-policy',
             'study-guide-from-pdf', 'teacher-prompts-for-ai', 'best-ai-for-writers', 'best-pdf-summarizer', 'ai-to-summarize-notes',
             'best-ai-for-lawyers', 'best-ai-for-researchers'),
    'offline': ('chatgpt-offline', 'why-offline-ai', 'offline-ai-for-travelers'),
    'about': ('hector-gras', 'how-we-measure-ai-speed'),
}
BRIDGE_OF = {s: g for g, slugs in BRIDGE_OF.items() for s in slugs}
BRIDGE_RULES = [('pc', r'^ai-on-'), ('compare', r'alternatives|-vs-|^best-|^ollama|^gemini|^rag-')]
# What it makes, readable in a blink (Hector, 10 Nov: "understand it in .1 seconds", mock-ups, not a real screenshot):
# four of the drawn tiles the home pages had until 17 Dec 2026, with their colour and translated label. They live in
# blog-archive/data/home-tiles.json ({lang: {English kind: [tint class, drawing, label]}}), saved from the home pages
# of 77b1ed4e, so a home page redesign can no longer empty them. Will-it-run readers get the four PC levels instead.
BRIDGE_TILES = {'limits': ('Chat', 'Images', 'Slides', 'Code'), 'compare': ('Slides', 'Images', 'Diagrams', 'Web pages'),
                'jobs': ('Slides', 'Diagrams', 'Study', 'Documents'), 'private': ('Chat', 'Files', 'Documents', 'Slides'),
                'offline': ('Chat', 'Slides', 'Images', 'Files')}
_TILES = json.load(open('blog-archive/data/home-tiles.json', encoding='utf-8'))
assert all(len(t) == 13 for t in _TILES.values()), 'every language keeps all 13 drawn tiles'
def tiles_for(lang):
    """English kind -> (tint class, drawing, label in this language)"""
    return {kind: tuple(v) for kind, v in _TILES[lang].items()}
TILES = {}
# where each group's main button goes (the second button goes to the other page)
BRIDGE_URL = {'pc': ('what-you-get', 'download'), 'limits': ('download', 'what-you-get'), 'private': ('download', 'your-data'),
              'compare': ('download', 'what-you-get'), 'jobs': ('download', 'what-you-get'), 'about': ('download', None),
              'offline': ('download', '#try')}

def bridge_group(slug):
    if slug in BRIDGE_OF: return BRIDGE_OF[slug]
    for g, rx in BRIDGE_RULES:
        if re.search(rx, slug): return g
    return 'about'

# posts about a card, a laptop or a model's needs (English slug); can-my-pc-run-ai has its own checker
TURTLE_SVG = open('blog-archive/data/waving-turtle.svg', encoding='utf-8').read().strip()  # from the download page of e9064e51
HW_CARD = re.compile(r'^ai-on-|^(gpu|laptop|hardware)-for-local-ai$|^how-much-vram|^run-ai-on-|-requirements$')

# English posts about hardware or which model to run: their side card opens the Local AI Index (in English only).
# Every other English post's side card opens the GreenCube homepage (Hector, 26 Dec 2026)
INDEX_CARD = re.compile(HW_CARD.pattern + r'|^(can-my-pc-run-ai|best-local-ai-models|best-small-llm|llm-models|ollama-models|llama-3-vs-gemma'
                        r'|gemma-4-e2b-vs-e4b|local-ai-chatbot-windows|how-we-measure-ai-speed|llm-quantization|gguf-vs-ggml|context-window-llm)$')
INDEX_CARD_WORDS = ('Local AI Index', 'Hundreds of AI models ranked: how smart each one is and how fast it runs on your computer. Free.', 'Check it out')

def site_url(lang, p):
    if p == '#try': return 'https://greencube.app/#try' if lang == 'en' else f'https://greencube.app/{lang}/#try'  # the clickable demo
    if p == '#here': return '#try'  # the demo inside this post
    return f'https://greencube.app/{p}' if lang == 'en' or not os.path.exists(f'{lang}/{p}.html') else f'https://greencube.app/{lang}/{p}'

def bridge_box(lang, slug):
    """The end-of-post box for this post's group, in this language (None if the language has no bridge words yet)."""
    B = WD[lang]['post'].get('bridge')
    if not B: return None
    g = bridge_group(slug)
    if g == 'offline' and 'h' not in B.get(g, {}): g = 'private'  # offline words may be top-strip only
    w = B[g]; main, second = BRIDGE_URL[g]
    if group_try(lang, slug): second = '#here'
    fig = ''
    if g in BRIDGE_TILES:
        if lang not in TILES: TILES[lang] = tiles_for(lang)
        T = TILES[lang]
        fig = '<ul class="bridge-tiles">' + ''.join(
            f'<li class="{tint}"><span class="bt-art" aria-hidden="true">{T[k][1]}</span><span class="bt-name">{T[k][2]}</span></li>'
            for k, tint in zip([k for k in BRIDGE_TILES[g] if k in T], ('t-sage', 't-tangerine', 't-wisteria', 't-jasmine'))) + '</ul>'
    elif g == 'pc':
        fig = '<ul class="bridge-tiers">' + ''.join(f'<li><b>{n}</b><span>{need}</span><em>{does}</em></li>' for n, need, does in B['tiers']) + '</ul>'
    two = f'<a class="bridge-2" href="{site_url(lang, second)}">{w["a2"]}</a>' if second and w.get('a2') else ''
    return (f'\n<div class="cta-box bridge" data-group="{g}"><h3>{w["h"]}</h3>{fig}<p>{w["p"]}</p>'
            f'<p class="bridge-btns"><a class="cta" href="{site_url(lang, main)}">{w["a"]} <span aria-hidden="true">&rarr;</span></a>{two}</p>{send_pc(lang)}</div>\n')

def send_pc(lang, where='post'):
    """Phones only (filled by greencube.app/send-to-pc.js in the reader's language; empty and hidden elsewhere):
    "On your phone? Send it to your PC" opens the phone's own share menu with this language's buy page."""
    return f'<p class="send-pc" data-from="{where}" data-send-pc="{site_url(lang, "download")}"></p>'

def bridge_mid(lang, slug, body):
    """One short line once the post has answered its question: before its second <h2>, only in posts with 3 or more."""
    if NO_MID: return body
    B = WD[lang]['post'].get('bridge')
    g = bridge_group(slug)
    if B and g == 'offline' and 'h' not in B.get(g, {}): g = 'private'
    if not B or 'mid' not in B[g]: return body
    heads = [m.start() for m in re.finditer(r'<h2\b', body)]
    if len(heads) < 3: return body
    w = B[g]
    to = ('#here' if group_try(lang, slug) else '#try') if BRIDGE_URL[g][1] == '#try' else BRIDGE_URL[g][0]  # offline readers: the demo, the easy step
    line = (f'<p class="bridge-mid">{w["mid"]} <a href="{site_url(lang, to)}">{w["mid_a"]}'
            f' <span aria-hidden="true">&rarr;</span></a></p>\n')
    return body[:heads[1]] + line + body[heads[1]:]

_G = open('index.html', encoding='utf-8').read()
DEMO_WIN = re.search(r'  <div class="gd-win" id="gd">.*?\n  </div>\n(?=\s*</div>\s*<p class="gd-label">)', _G, re.S).group(0)
def group_try(lang, slug):
    """This post's group has its own demo words: its buttons that said 'try it in your browser' scroll to the demo."""
    B = WD[lang]['post'].get('bridge'); g = bridge_group(slug)
    return bool(B and g in B and 'try_h' in B[g])
def has_try(lang, slug):
    """Every post ends with the clickable app (Hector's rule, 12 Nov) when its language has the words."""
    B = WD[lang]['post'].get('bridge')
    return bool(B and ('try_h' in B or group_try(lang, slug)))
def try_box(lang, slug):
    """The clickable app (the home page's demo window, replaying example answers) inside the post: the easiest first step."""
    if not has_try(lang, slug): return ''
    B = WD[lang]['post']['bridge']; w = B[bridge_group(slug)] if group_try(lang, slug) else B
    lab = json.load(open(f'demo/i18n/{lang}.json', encoding='utf-8'))['ui']['label']
    # outside the <article> so the post's text styles (p, img, h3) don't touch the app window
    return (f'</article>\n<section class="post-try gd" id="try"><h2>{w["try_h"]}</h2><p>{w["try_p"]}</p>\n<div class="gd-wrap">\n{DEMO_WIN}</div>\n'
            f'<p class="gd-label">{lab}</p>\n<link rel="stylesheet" href="https://greencube.app/demo/app-demo.css"/><script src="https://greencube.app/demo/app-demo.js" defer></script></section>\n<article class="after-try">')

COVERS = os.path.join(SRC, 'covers')
def cover_of(lang, en_slug):
    """(published path, absolute url) of this post's cover: headline cover in English, the drawing alone elsewhere"""
    kind = 'en' if lang == 'en' else 'art'
    if not os.path.exists(os.path.join(COVERS, kind, en_slug + '.webp')): return None
    return f'/blog/covers/{kind}/{en_slug}.webp', f'{HOST}/blog/covers/{kind}/{en_slug}.jpg'  # share image as JPEG: every app shows it
def cover_img(lang, en_slug, cls='cover', lazy=False):
    c = cover_of(lang, en_slug)
    if not c: return ''
    return (f'<img class="{cls}" src="{c[0]}" alt="" width="800" height="420"'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + '/>')

# ---------- post frame (18 Nov, Hector: "like Whop's blog"): header band with crumbs, title, author photo and cover;
#     on wide screens a sticky side column with the contents and a small GreenCube card; "key takeaways" where written;
#     6 related posts at the end ----------
UI = {  # contents, key takeaways, keep reading, try it here
    'en': ('Contents', 'Key takeaways', 'Keep reading', 'Try it right here'),
    'es': ('Contenido', 'Lo esencial', 'Sigue leyendo', 'Pruébalo aquí'),
    'de': ('Inhalt', 'Das Wichtigste', 'Weiterlesen', 'Gleich hier ausprobieren'),
    'fr': ('Sommaire', "L'essentiel", 'À lire aussi', 'Essayez-le ici'),
    'it': ('Indice', 'In breve', 'Continua a leggere', 'Provalo qui'),
    'pt': ('Índice', 'O essencial', 'Continue lendo', 'Experimente aqui'),
    'nl': ('Inhoud', 'Het belangrijkste', 'Lees verder', 'Probeer het hier'),
    'pl': ('Spis treści', 'Najważniejsze', 'Czytaj dalej', 'Wypróbuj tutaj'),
    'tr': ('İçindekiler', 'Öne çıkanlar', 'Okumaya devam et', 'Burada deneyin'),
    'ru': ('Содержание', 'Главное', 'Читать дальше', 'Попробуйте здесь'),
    'uk': ('Зміст', 'Головне', 'Читати далі', 'Спробуйте тут'),
    'ar': ('المحتويات', 'أهم النقاط', 'تابع القراءة', 'جرّبه هنا'),
    'hi': ('विषय-सूची', 'मुख्य बातें', 'आगे पढ़ें', 'यहीं आज़माएँ'),
    'id': ('Daftar isi', 'Poin penting', 'Baca juga', 'Coba di sini'),
    'vi': ('Mục lục', 'Ý chính', 'Đọc tiếp', 'Dùng thử ngay tại đây'),
    'th': ('สารบัญ', 'ประเด็นสำคัญ', 'อ่านต่อ', 'ลองได้ที่นี่'),
    'ja': ('目次', '要点', '続けて読む', 'ここで試す'),
    'ko': ('목차', '핵심 요약', '계속 읽기', '여기서 바로 써 보기'),
    'zh': ('目录', '要点', '继续阅读', '在这里试试'),
    'zh-tw': ('目錄', '重點', '繼續閱讀', '在這裡試試'),
}
_TK = os.path.join(SRC, 'takeaways.json')  # {lang: {en-slug: [bullet, ...]}}: written by hand, only where checked
TAKEAWAYS = json.load(open(_TK, encoding='utf-8')) if os.path.exists(_TK) else {}
AVATAR = '/blog/author/hector.webp' if os.path.exists(os.path.join(SRC, 'author', 'hector.webp')) else None  # Hector's photo (sent 18 Nov)

TOPICS = [  # (key, tint class, words in the slug that put a post there); first match wins
    ('study', 'b', ('student', 'study', 'flashcard', 'pdf', 'notebooklm', 'humata', 'exam', 'writers', 'grammarly', 'homeschool', 'teacher', 'researcher')),
    ('limits', 'y', ('limit', 'unlimited', 'subscription', 'lifetime', 'limites', 'chatgpt-free')),
    ('pc', 'g', ('gaming-pc', 'pc-gaming', 'hardware', 'laptop', 'models', 'small-llm', 'llm', 'gguf', 'quantization',
                 'setup', 'install', 'windows', 'mac', 'context-window', 'internet', 'offline', 'local-ai', 'llama', 'air-gapped', 'secure-ai')),
    ('tools', 'p', ('alternatives', '-vs-', 'ollama', 'lm-studio', 'desktop-apps', 'chatbot', 'ui', 'gemini', 'claude', 'chatgpt')),
]
def topic_of(slug):
    for key, tint, words in TOPICS:
        if any(w in slug for w in words): return key, tint
    return 'more', 'p'
def h2_ids(body):
    """Give every <h2> an id (kept if it has one) and return the body and the (id, text) list for the contents."""
    seen, out = set(), []
    def one(m):
        attrs, inner = m.group(1), m.group(2)
        text = re.sub(r'<[^>]+>', '', inner).strip()
        idm = re.search(r'\bid="([^"]+)"', attrs)
        if idm: hid = idm.group(1)
        else:
            hid = re.sub(r'[^\w]+', '-', text.lower(), flags=re.U).strip('-')[:60] or 's'
            base, n = hid, 2
            while hid in seen: hid, n = f'{base}-{n}', n + 1
            attrs += f' id="{hid}"'
        seen.add(hid); out.append((hid, text))
        return f'<h2{attrs}>{inner}</h2>'
    return re.sub(r'<h2([^>]*)>(.*?)</h2>', one, body, flags=re.S), out

NO_MID = True  # Hector 7 Dec: no ad line in the middle of the text, on every post
DEMO_UP = set()  # posts whose clickable app sits right after the answer box (tried 30 Nov; Hector: not that high)
# Funnel prototype (Hector 30 Nov): no "buy" strip after the answer (the side card already sells), and every mention of
# GreenCube in the text is a link to the GreenCube site, once per paragraph. Starts on these posts (English key).
PROTO = {'chatgpt-offline', 'claude-usage-limit', 'best-offline-ai-chatbot', 'private-ai-assistant', 'ai-without-subscription', 'best-ai-desktop-apps',
         'gemma-4-requirements', 'ollama-vs-lm-studio', 'openwebui-alternatives', 'best-local-ai-models', 'can-my-pc-run-ai',
         'how-much-vram-for-ai', 'offline-ai-mac', 'ai-to-summarize-notes', 'best-ai-for-students', 'local-ai-chatbot-windows',
         'best-ai-for-lawyers', 'best-ai-for-researchers',
         'lm-studio-alternatives', 'best-ai-for-writers', 'ai-that-doesnt-train-on-your-data', 'local-ai-image-generator-speed', 'run-ai-on-8gb-ram',
         'ia-para-hacer-presentaciones', 'ia-para-hacer-esquemas', 'gemini-free-limits'}
class _Every(set):
    """Hector 7 Dec: EVERY post gets the new structure (key points first, no strip, GreenCube words link), not a list."""
    def __contains__(self, key): return True
PROTO = _Every(PROTO)
KEY_POINTS = {'en': 'Key points', 'es': 'Puntos clave', 'de': 'Das Wichtigste', 'fr': 'Points clés', 'it': 'Punti chiave',
              'pt': 'Pontos-chave', 'nl': 'Belangrijkste punten', 'pl': 'Najważniejsze', 'tr': 'Önemli noktalar', 'ru': 'Главное',
              'uk': 'Головне', 'ar': 'أهم النقاط', 'hi': 'मुख्य बातें', 'id': 'Poin penting', 'vi': 'Ý chính', 'th': 'ประเด็นสำคัญ',
              'ja': '要点', 'ko': '핵심', 'zh': '要点', 'zh-tw': '重點'}
def gc_home(lang): return 'https://greencube.app/' + ('' if lang == 'en' else lang + '/')
def link_gc(body, lang):
    """Turn the first 'GreenCube' of each <p>/<li>/<td> into a link to the GreenCube site, skipping text already in a link."""
    def para(m):
        open_t, inner, close_t = m.group(1), m.group(2), m.group(3)
        if 'class="gc-try"' in inner: return m.group(0)
        parts = re.split(r'(<a\b.*?</a>|<[^>]+>)', inner, flags=re.S)
        for i, part in enumerate(parts):
            if part.startswith('<'): continue
            j = part.find('GreenCube')
            if j >= 0:
                parts[i] = part[:j] + f'<a class="gc-try" href="{gc_home(lang)}">GreenCube</a>' + part[j + 9:]
                break
        return open_t + ''.join(parts) + close_t
    return re.sub(r'(<(?:p|li|td)\b[^>]*>)(.*?)(</(?:p|li|td)>)', para, body, flags=re.S)

def frame(lang, key, title, byline, cover, body, tail):
    """The whole post: header band, side column + text, then whatever follows (the demo section, the end box).
    body = the text from the answer box down to the FAQ; tail = try box + end box (may close/reopen <article>)."""
    W, U, L = WD[lang]['post'], UI.get(lang, UI['en']), WD[lang]['list']
    body, heads = h2_ids(body)
    topic = topic_of(key)[0]
    crumbs = f'<a href="{W["home"]}">{W["kicker"]}</a>'
    if topic != 'more': crumbs += f'<span aria-hidden="true">&rsaquo;</span><a href="{W["home"]}#t-{topic}">{L["topics"][topic]}</a>'
    av = (f'<img class="av" src="{AVATAR}" alt="Hector Gras" width="32" height="32"/>' if AVATAR
          else '<span class="av" aria-hidden="true">HG</span>')
    tk = TAKEAWAYS.get(lang, {}).get(key)
    tk_html = (f'<div class="takeaways"><p class="tk-h">{U[1]}</p><ul>' + ''.join(f'<li>{t}</li>' for t in tk) + '</ul></div>\n') if tk else ''
    if tk_html and key in PROTO: tk_html = link_gc(tk_html, lang)  # funnel prototype: GreenCube in the takeaways links to the app too
    if key in PROTO:  # the opening list of main points gets a small 'Key points' heading
        body = body.replace('<div class="answer"><ul>', f'<div class="answer kp"><p class="tk-h">{KEY_POINTS.get(lang, KEY_POINTS["en"])}</p><ul>', 1)
    if 'class="answer kp"' in body: tk_html = ''  # the post already opens with key points: no second bullet box
    toc = ''
    if len(heads) >= 3:
        toc = (f'<nav class="toc" aria-label="{U[0]}"><p class="toc-h">{U[0]}</p><ol>'
               + ''.join(f'<li><a href="#{h}">{esc(t)}</a></li>' for h, t in heads) + '</ol></nav>')
    B = W.get('bridge') or {}
    side_btn = (f'<a class="cta" href="#try">{U[3]} <span aria-hidden="true">&rarr;</span></a>' if has_try(lang, key)
                else f'<a class="cta" href="{W["cta_url"]}">{W["cta_a"]} <span aria-hidden="true">&rarr;</span></a>')
    # Hardware readers ask "will it run on my PC?": their side card answers that (two questions on /what-you-get) instead of the general pitch
    pc = B.get('pc') if HW_CARD.search(key) else None
    ch, cp = (pc['h'], pc['p']) if pc else (W['cta_h'], W['cta_p'])
    if pc: side_btn = f'<a class="cta" href="{site_url(lang, "what-you-get")}">{pc["a"]} <span aria-hidden="true">&rarr;</span></a>'
    phone = send_pc(lang, 'card')
    index = lang == 'en' and INDEX_CARD.search(key)
    if index:
        ch, cp, a = INDEX_CARD_WORDS
        side_btn, phone = f'<a class="cta" href="https://greencube.app/local-ai-index">{a} <span aria-hidden="true">&rarr;</span></a>', ''
    elif lang == 'en': side_btn = '<a class="cta" href="https://greencube.app/">See GreenCube <span aria-hidden="true">&rarr;</span></a>'
    pic = (f'<span class="card-turtle" aria-hidden="true">{TURTLE_SVG}</span>' if pc or index  # it waves from the 'will it run on your PC?' card
           else '<img src="https://greencube.app/icon-512.png" alt="" width="40" height="40" loading="lazy"/>')
    card = (f'<div class="side-card">{pic}'
            f'<b>{ch}</b><p>{cp}</p>{side_btn}{phone}</div>')
    head = (f'<div class="post-head{" no-cover" if not cover else ""}"><div class="ph-in"><div class="ph-text">'  # a div: the site's header rule is sticky
            f'<p class="crumbs">{crumbs}</p>\n<h1>{esc(title)}</h1>\n<p class="byline">{av}<span>{byline}</span></p></div>'
            + (f'<div class="ph-cover">{cover}</div>' if cover else '') + '</div></div>\n')
    tail = tail.replace('</article>\n<section class="post-try', '</article></div></div>\n<section class="post-try', 1)
    closed = '</article></div></div>' in tail
    if tk_html:  # Whop's order: the short answer, then the takeaways (posts with no answer box get them first)
        m = re.search(r'<div class="answer">.*?</div>\n?', body, re.S)
        body = (body[:m.end()] + tk_html + body[m.end():]) if m else tk_html + body
    return (head + f'<div class="post-grid"><aside class="post-side">{toc}{card}</aside><div class="post-main">\n<article>\n'
            + body + tail + '<!--related-->' + ('</article>\n' if closed else '</article></div></div>\n'))

def related_html(lang, key, entries, key_of):
    """6 cards from the same topic, spreading links evenly (including no-cover posts like
    comparison, model-requirement, and hardware pages) instead of starving them."""
    topic = topic_of(key)[0]
    same = [e for e in entries if key_of(e[0]) != key and e[0] not in NOINDEX and in_search(lang, e[0]) and topic_of(key_of(e[0]))[0] == topic]
    same.sort(key=lambda e: (key_of(e[0]) in ENGLISH_ONLY, e[3] and -int(e[3].replace('-', '')), e[0]))  # the base first
    if len(same) < 3: return ''
    if len(same) <= 6:
        picked = same
    else:
        # 3 newest + 3 deterministically rotated across the rest of the topic so
        # every post (including warm pages & no-cover posts) receives real internal links.
        tail = same[3:]
        offset = sum((i + 1) * ord(c) for i, c in enumerate(key)) % len(tail)
        rotated = tail[offset:] + tail[:offset]
        picked = same[:3] + rotated[:3]
    base = WD[lang]['post']['home'].rstrip('/') + '/'
    cards = ''.join(f'<a class="rel-card" href="{base}{e[0]}">' + (cover_img(lang, key_of(e[0]), cls='rel-img', lazy=True) or '<span class="rel-img rel-none"></span>')
                    + f'<span class="rel-t">{esc(e[1])}</span></a>' for e in picked)
    return f'<section class="related"><h2>{UI.get(lang, UI["en"])[2]}</h2><div class="rel-grid">{cards}</div></section>'

def bridge_top(lang, slug, body):
    """A short strip right after the answer box, for groups whose words have 'top_h': the reader just learned the
    answer; show them the app that does it, with the clickable demo as the easy first step."""
    B = WD[lang]['post'].get('bridge'); g = bridge_group(slug)
    if not B or g not in B or 'top_h' not in B[g]: return body
    m = re.search(r'<div class="answer">.*?</div>\n?', body, re.S)
    if not m: return body
    w = B[g]; main, second = BRIDGE_URL[g]
    second = '#here' if has_try(lang, slug) else (second if second == '#try' else main)  # the easy first step
    main = 'download'
    strip = (f'<aside class="bridge-top"><img src="https://greencube.app/icon-512.png" alt="" width="44" height="44"/>'
             f'<div class="bt-text"><b>{w["top_h"]}</b><span>{w["top_p"]}</span></div>'
             f'<div class="bt-btns"><a class="cta" href="{site_url(lang, second)}">{w["top_a"]} <span aria-hidden="true">&rarr;</span></a>'
             f'<a class="bridge-2" href="{site_url(lang, main)}">{w["top_a2"]}</a></div>{send_pc(lang)}</aside>\n')
    return body[:m.end()] + strip + body[m.end():]

# The limits posts bring the most readers and no downloads (30 Dec 2026): one box after the key points, only in languages
# whose words have post.bridge.limits_top. On a phone the button gives way to "send it to your PC" (blog.css).
LIMITS_TOP = {'chatgpt-free-limits', 'claude-usage-limit', 'gemini-free-limits'}
def limits_top(lang, slug, body):
    w = (WD[lang]['post'].get('bridge') or {}).get('limits_top')
    m = re.search(r'<div class="answer">.*?</div>\n?', body, re.S)
    if slug not in LIMITS_TOP or not w or not m: return body
    box = (f'<aside class="limits-top"><div class="lt-text"><b>{w["h"]}</b><span>{w["p"]}</span></div>'
           f'<a class="cta" href="{site_url(lang, "download")}">{w["a"]} <span aria-hidden="true">&darr;</span></a>{send_pc(lang, "limits")}</aside>\n')
    return body[:m.end()] + box + body[m.end():]

# Someone who just hit a limit is often looking for an AI without one: the limits posts, in every language, point to
# the unlimited AI post near the top, after the key points (and after the Download box where there is one). The words
# are that post's own title, so there is nothing extra to translate.
LIMITS_NEXT = LIMITS_TOP | {'copilot-free-limits', 'deepseek-free-limits'}
def limits_next(lang, slug, body):
    to = next(((s, m) for l, s, m, _ in own if l == lang and group_key(l, s, m) == 'unlimited-ai'), None)
    m = re.search(r'<aside class="limits-top">.*?</aside>\n?', body, re.S) or re.search(r'<div class="answer">.*?</div>\n?', body, re.S)
    if slug not in LIMITS_NEXT or not to or not m: return body
    link = f'<p class="next-post"><a href="{pc_pages.blog_path(lang, to[0])}">{esc(to[1]["title"])}</a></p>\n'
    return body[:m.end()] + link + body[m.end():]

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(f'{OUT}/images')
for css in ('blog.css', 'versus.css'): shutil.copy(os.path.join(os.path.dirname(__file__), css), f'{OUT}/{css}')
if os.path.isdir(os.path.join(SRC, 'covers')): shutil.copytree(os.path.join(SRC, 'covers'), f'{OUT}/covers')
if os.path.isdir(os.path.join(SRC, 'author')): shutil.copytree(os.path.join(SRC, 'author'), f'{OUT}/author')

# ---------- images: max 1200 px wide, real JPEG unless it needs transparency ----------
sizes = {}
def image(rel):
    """rel is 'images/<name>' from the archive; returns (published path, w, h)."""
    if rel in sizes: return sizes[rel]
    name = os.path.basename(rel)
    im = Image.open(f'{SRC}/{rel}')
    alpha = im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info)
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    base = os.path.splitext(name)[0]
    if alpha:
        out = base + '.png'; im.save(f'{OUT}/images/{out}', optimize=True)
    else:
        out = base + '.jpg'; im.convert('RGB').save(f'{OUT}/images/{out}', 'JPEG', quality=80, optimize=True, progressive=True)
    sizes[rel] = (f'/blog/images/{out}', im.width, im.height)
    return sizes[rel]

def img_tag(m):
    """An <img> pointing at images/ in the archive: resized copy, real size, lazy (our own posts use it too)."""
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag).group(1)
    if not src.startswith('images/'): return tag
    path, w, h = image(src)
    alt = re.search(r'alt="([^"]*)"', tag)
    return f'<img src="{path}" alt="{alt.group(1) if alt else ""}" width="{w}" height="{h}" loading="lazy" decoding="async"/>'

def cf_email(hexs):
    k = int(hexs[:2], 16)
    return ''.join(chr(int(hexs[i:i + 2], 16) ^ k) for i in range(2, len(hexs), 2))

# ---------- body clean-up ----------
def clean(body):
    body = body.replace(' node="[object Object]"', '')
    body = body.replace('<div class="my-4 w-full overflow-x-auto">', '<div class="tbl-wrap">')
    body = body.replace(' class="min-w-full border-collapse"', '')
    # Cloudflare's email obfuscation mangled "python@3.11" into a fake email link
    body = re.sub(r'<a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail="([0-9a-f]+)">[^<]*</a>',
                  lambda m: html.escape(cf_email(m.group(1))), body)
    # BabyLoveGrowth's links to its own tools: keep the words, drop the link
    body = re.sub(r'<p><a [^>]*href="https://(www\.)?babylovegrowth\.ai/?"[^>]*>Article generated by BabyLoveGrowth</a></p>\n?', '', body)
    body = re.sub(r'<a [^>]*href="https://(www\.)?babylovegrowth\.ai[^"]*"[^>]*>([\s\S]*?)</a>', r'\2', body)
    # BabyLoveGrowth placed some followed links to other sites in its network; Google's link-spam policy covers
    # links "to or from" a site, so every outside link in these archived posts passes no credit (nofollow)
    def nofollow(m):
        tag = m.group(0)
        if 'greencube.app' in tag or 'nofollow' in tag: return tag
        if ' rel="' in tag: return tag.replace(' rel="', ' rel="nofollow ', 1)
        return tag[:-1] + ' rel="nofollow noopener">'
    body = re.sub(r'<a [^>]*href="https?://[^"]+"[^>]*>', nofollow, body)
    def img(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag).group(1)
        if not src.startswith('images/'): return tag
        path, w, h = image(src)
        alt = re.search(r'alt="([^"]*)"', tag)
        return f'<img src="{path}" alt="{alt.group(1) if alt else ""}" width="{w}" height="{h}" loading="lazy" decoding="async"/>'
    return re.sub(r'<img\b[^>]*>', img, body)

NOTE_PARTS = {
    'models': 'today GreenCube picks the right AI model for your computer automatically '
              '(Cube 2B on smaller PCs, Cube 4B with a graphics card, both built on Google’s Gemma), so you no longer choose between two models',
    'account': 'today the first launch downloads the AI model; '
               'after that it works offline, and your chats and files stay on your PC',
}

def note(kinds):
    return ''  # Hector 12 Nov: the box read machine-made; fix the text instead
    if not kinds: return ''
    parts = [NOTE_PARTS[k] for k in kinds]
    text = parts[0][0].upper() + parts[0][1:] + ('. Also, ' + parts[1].replace('today you', 'you') if len(parts) > 1 else '')
    return ('<aside class="update" role="note"><strong>Updated October 2026</strong>'
            '<p>Parts of this article describe an earlier version of GreenCube. ' + text + '. '
            '<a href="https://greencube.app/what-you-get">Check what runs on your PC</a></p></aside>')

def nice_date(iso):
    d = date.fromisoformat(iso[:10]); return f'{d.day} {d.strftime("%B %Y")}'

def esc(s): return html.escape(s, quote=True)

HEAD = open(os.path.join(os.path.dirname(__file__), 'blog_shell.html'), encoding='utf-8').read()
shell_top, shell_bottom = HEAD.split('<!-- CONTENT -->')

# every other language: the same page, its own menu and footer words (words/<lang>.json "shell"), links to its own pages
def shell_words(lang):
    """Menu and footer words: Spanish has its own list; the others take the main site's own translations (i18n/<lang>.json)."""
    if 'shell' in WD[lang]: return WD[lang]['shell']
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', '..', 'i18n', f'{lang}.json'), encoding='utf-8'))
    pairs = [(f'>{k}<', f'>{d[k]}<') for k in ('AI &amp; the planet', 'Your data', 'Our mission', 'Donate', 'Download',
                                               'Will it run on my computer?', 'ChatGPT &amp; your data', 'Contact', 'Privacy policy', 'Terms of use')]
    pairs += [(f'<h3>{k}</h3>', f'<h3>{d[k]}</h3>') for k in ('Product', 'Learn', 'Company')]
    ai = d["AI that's"]
    pairs.append(("AI that's <em>owned,</em> not rented.", f"{ai} <em>{d['owned,']}</em> {d['not rented.']}"))
    made = next(v for k, v in d.items() if k.endswith('Edunexis SL. Made in Spain.'))
    pairs.append(('Made in Spain.', made.split('Edunexis SL. ', 1)[1]))
    return pairs

def make_shell(lang):
    s = HEAD
    if lang != 'en':
        for p in ('ai-environmental-impact', 'your-data', 'mission', 'download', 'what-you-get'):
            s = s.replace(f'href="https://greencube.app/{p}"', f'href="https://greencube.app/{lang}/{p}"')
        for a, b in [('<html lang="en">', f'<html lang="{html_lang(lang)}"' + (' dir="rtl"' if lang == 'ar' else '') + '>'),
                     ('href="https://greencube.app/" class="brand"', f'href="https://greencube.app/{lang}/" class="brand"'),
                     ('href="https://greencube.app/" class="brand-lock"', f'href="https://greencube.app/{lang}/" class="brand-lock"'),
                     ('<a href="/blog" class="on">', f'<a href="/blog/{lang}" class="on">'), ('<li><a href="/blog">', f'<li><a href="/blog/{lang}">')] + shell_words(lang):
            assert a in s, (lang, a)
            s = s.replace(a, b)
        if WD[lang].get('f_prompt'):  # the footer's prompt line, in the page's language
            s = s.replace('&gt; ai you own. no limits <span', '&gt; ' + WD[lang]['f_prompt'] + ' <span')
    return tuple(s.split('<!-- CONTENT -->'))
SHELLS = {lang: make_shell(lang) for lang in BLOG_LANGS}

CODE_OF = {v[1]: k for k, v in SITE_LANGS.items()}  # html lang -> our code

def lang_menu(lang, alts):
    """The header's language menu, listing only the languages this page exists in (from its hreflang links)."""
    have = [(CODE_OF[h], u.replace(HOST, '')) for h, u in alts if h != 'x-default']
    if len(have) < 2: return ''
    items = ''.join(f'<a href="{u}" hreflang="{SITE_LANGS[l][1]}" lang="{SITE_LANGS[l][1]}"' + (' aria-current="true"' if l == lang else '')
                    + f'>{NAMES[l]}</a>' for l, u in have)
    return (f'<details class="lang-pick"><summary class="lang" aria-label="Language">{SITE_LANGS[lang][0]}</summary>'
            f'<div class="lang-list">{items}</div></details>')

def page(title, desc, url, og_image, ld, content, og_type='article', lang='en', alts=(), md=False, vs=False, menu=None, google_noindex=False):
    """alts: hreflang links (pages in search only); menu: the reader's language menu, every language (defaults to alts)."""
    top, bottom = SHELLS[lang]
    top = top.replace('<!-- LANGS -->', lang_menu(lang, alts if menu is None else menu))
    if vs: top = top.replace('/blog/blog.css" />', '/blog/blog.css" />\n  <link rel="stylesheet" href="/blog/versus.css" />').replace('content="#F5F1E8"', 'content="#CFE4EF"')
    links = ''.join(f'\n  <link rel="alternate" hreflang="{l}" href="{u}" />' for l, u in alts)
    if md: links += f'\n  <link rel="alternate" type="text/markdown" href="{url}.md" />'  # the same page as plain text, for AI agents
    top = (top.replace('<link rel="canonical" href="{{URL}}" />', '<link rel="canonical" href="{{URL}}" />' + links)
           .replace('{{TITLE}}', esc(title)).replace('{{DESC}}', esc(desc))
           .replace('{{URL}}', url).replace('{{OG_IMAGE}}', og_image).replace('{{OG_TYPE}}', og_type)
           .replace('{{LD}}', '\n'.join(f'  <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)))
    if any(url.endswith('/' + slug) for slug in NOINDEX):
        top = top.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow" />\n  <link rel="canonical"', 1)
    elif google_noindex:
        top = top.replace('<link rel="canonical"', '<meta name="googlebot" content="noindex, follow" />\n  <link rel="canonical"', 1)
    out = HAN_GAP.sub('', CJK_GAP.sub(r'\1', top + content + bottom))
    if lang == 'ar':  # right to left: arrows turn round, and '19.99 US$' keeps its own order (invisible left-to-right marks)
        head, body = out.split('</head>', 1)
        body = body.replace('→', '←').replace('&rarr;', '&larr;')
        out = head + '</head>' + re.sub(r'(19\.99(?:&nbsp;|\u00a0| )US\$)', '\u200e\\1\u200e', body)
    for old, new in MERGED.items():  # link straight to the page a merged post now redirects to
        out = re.sub(r'(/blog/)' + re.escape(old) + r'(?=["#?])', r'\g<1>' + new, out)
    return out

CJK_GAP = re.compile(r'([。、！？：；）])[ ]+')  # Chinese and Japanese put no space after their own punctuation (a joined fragment brings one)
HAN_GAP = re.compile(r'(?<=[一-鿿]) (?=[约約] ?\d)')  # nor before 'about' when it lands after a word ('每秒 约 20' -> '每秒约 20')

report = []
listing = []
framed = []  # (path, lang, slug) of every framed post: related cards go in once every post is known
for p in idx:
    slug = p['slug']
    if slug in OWN_TITLES:  # rewritten as our own tested post at the same address; that version is built below
        continue
    if slug in MERGED:
        continue
    raw = open(f'{SRC}/posts/{slug}.html', encoding='utf-8').read()
    kinds = facts.notes_for(p['title'] + '\n' + raw + '\n' + '\n'.join(f['q'] + ' ' + f['a'] for f in p['faq']))
    body, ch1 = facts.fix_text(clean(raw))
    title, ch2 = facts.fix_text(p['title'])
    desc, ch3 = facts.fix_text(p['description'] or '')
    faq = []
    for f in p['faq']:
        q, _ = facts.fix_text(f['q']); a, _ = facts.fix_text(f['a']); faq.append((q, a))
    changed = bool(ch1 or ch2 or ch3 or kinds)
    published = (p['date_published'] or p['sitemap_lastmod'])[:10]
    # corrected posts count as updated on TODAY, but never before they were published (posts saved after 10-10)
    modified = max(TODAY, published) if changed else (p['date_modified'] or p['sitemap_lastmod'] or published)[:10]
    url = f'{HOST}/blog/{slug}'
    cover = image(p['cover_image']) if p['cover_image'] else None
    og = cover_of('en', slug)[1] if cover_of('en', slug) else (HOST + cover[0] if cover else 'https://greencube.app/og.jpg?v=3')
    ld = [{
        '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': title, 'description': desc,
        'image': og, 'datePublished': published, 'dateModified': modified, 'inLanguage': 'en',
        'mainEntityOfPage': url,
        'author': {'@type': 'Person', 'name': 'Hector Gras', 'url': HOST + '/blog/hector-gras'},
        'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app',
                      'logo': {'@type': 'ImageObject', 'url': 'https://greencube.app/icon-512.png'}},
    }]
    if faq:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
    # rewritten in Hector's voice (12 Nov): his byline, and the FAQ shown on the page like our own posts (Google wants
    # FAQ structured data to match visible text)
    byline = (f'By <a href="/blog/hector-gras">Hector Gras</a> &middot; {nice_date(published)}'
              + (f' &middot; updated {nice_date(modified)}' if modified != published and changed else ''))
    faq_html = ('<h2>Questions</h2>\n<div class="faq">\n' + '\n'.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
                + '\n</div>\n') if faq else ''
    cover_html = (cover_img('en', slug) if cover_of('en', slug) else (f'<img class="cover" src="{cover[0]}" alt="{esc(p["cover_alt"] or "")}" width="{cover[1]}" height="{cover[2]}" fetchpriority="high"/>' if cover else ''))
    aproto = slug in PROTO and has_try('en', slug)  # archived post in the new structure: GreenCube links, no strip
    if aproto: body = link_gc(body, 'en')
    content = frame('en', slug, title, byline, cover_html,
                    f'{note(kinds)}\n{tested_box(slug)}' + bridge_mid('en', slug, body if aproto else bridge_top('en', slug, body)) + faq_html,
                    try_box('en', slug) + bridge_box('en', slug))
    framed.append((f'{OUT}/{slug}.html', 'en', slug))
    open(f'{OUT}/{slug}.html', 'w', encoding='utf-8').write(page(f'{title} | GreenCube blog', desc, url, og, ld, content, google_noindex=hidden_from_google(slug)))
    listing.append((slug, title, desc, published, modified))
    report.append({'slug': slug, 'note': kinds, 'text_fixes': [list(c) for c in ch1 + ch2 + ch3]})

# ---------- our own posts: blog-archive/own/<slug>.html, a <!--meta {json} --> block then the body ----------
#     Spanish ones live in blog-archive/own/es/ and are served at /blog/es/<slug>; "alt" in the meta names the
#     other language's slug, which links the pair with hreflang (x-default = English).
def date_in(lang): return lambda iso: pc_pages.date(iso[:10], lang)
WORDS = {lang: dict(WD[lang]['post'], date=date_in(lang)) for lang in BLOG_LANGS}
def post_url(lang, slug): return HOST + pc_pages.blog_path(lang, slug)
AUTHOR = 'Hector Gras'  # every post is his (the archived posts were rewritten in his voice, 12 Nov)
def author_url(lang): return post_url(lang, 'hector-gras')
AUTHOR_PAGE = {lang: WD[lang]['author'] for lang in BLOG_LANGS}
MD_LANGS = ('en', 'es')  # markdown copies for AI agents: our own English and Spanish pages only (Hector, 2026-10-25: "lean")
own = []
for lang in BLOG_LANGS:
    folder = f'{SRC}/own' if lang == 'en' else f'{SRC}/own/{lang}'
    for fn in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if fn.endswith('.html'):
            raw = open(f'{folder}/{fn}', encoding='utf-8').read()
            m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->\s*', raw, re.S)
            body = (raw[m.end():].replace('<!--pcs:table-->', pc_pages.table(lang)).replace('<!--pcs:checker-->', pc_pages.checker(lang))
                    .replace('{{pcs}}', str(pc_pages.count())))
            meta = json.loads(m.group(1).replace('{{pcs}}', str(pc_pages.count())))
            body = re.sub(r'<img[^>]*>', img_tag, body)  # screenshots in our own posts (the changelog)
            own.append((lang, fn[:-5], meta, body))
    own += [(lang, s, m, b) for s, m, b in pc_pages.pages(lang)]  # one page per measured PC, written from data/pcs.json
# a post and its translations share one key, the English slug: other languages name it in "alt"
def group_key(lang, slug, meta): return slug if lang == 'en' else meta.get('alt', slug)
groups = {}
for lang, slug, meta, body in own:
    groups.setdefault(group_key(lang, slug, meta), {})[lang] = post_url(lang, slug)
listings = {lang: [] for lang in BLOG_LANGS}
own_meta = {}
def in_search(lang, slug):
    """False for a post outside CORE (see there): no sitemap, blog list, author page or related card."""
    return not hidden_from_google(slug if lang == 'en' else own_meta.get((lang, slug), {}).get('alt', slug), lang)

def localize_links(body, lang):
    """A translated post is written with the English links; point each one at this language's page when it exists."""
    if lang in ('en', 'es'): return body  # English needs nothing; the Spanish posts carry their own links
    def blog(m):
        g = groups.get(m.group(1), {})
        return f'href="{g[lang].replace(HOST, "")}{m.group(2) or ""}"' if lang in g else m.group(0)
    def site(m):
        p = m.group(1) or ''
        if not p: return f'href="https://greencube.app/{lang}/{m.group(2) or ""}"'
        return f'href="https://greencube.app/{lang}/{p}{m.group(2) or ""}"' if os.path.exists(f'{lang}/{p}.html') else m.group(0)
    body = re.sub(r'href="/blog/([a-z0-9-]+)(#[^"]*)?"', blog, body)
    return re.sub(r'href="https://greencube\.app/?([a-z0-9-]*)(#[^"]*)?"', site, body)

for lang, slug, meta, body in own:
    W = WORDS[lang]
    body = localize_links(body, lang)
    title, desc, published = meta['title'], meta['description'], meta['date']
    url = post_url(lang, slug)
    group = groups[group_key(lang, slug, meta)]
    key = group_key(lang, slug, meta)
    hide = hidden_from_google(key, lang)
    def lang_links(langs):
        if len(langs) < 2: return ()
        return tuple((html_lang(l), group[l]) for l in langs) + ((('x-default', group['en']),) if 'en' in langs else ())
    menu = lang_links([l for l in BLOG_LANGS if l in group])  # readers can still switch to any language
    alts = () if hide else lang_links([l for l in BLOG_LANGS if l in group and not hidden_from_google(key, l)])
    faq = [(f['q'], f['a']) for f in meta.get('faq', [])]
    ld = [{
        '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': title, 'description': desc,
        'image': (cover_of(lang, group_key(lang, slug, meta)) or (0, 'https://greencube.app/og.jpg?v=3'))[1], 'datePublished': published, 'dateModified': meta.get('modified', published),
        'inLanguage': html_lang(lang), 'mainEntityOfPage': url,
        'author': {'@type': 'Person', 'name': AUTHOR, 'url': author_url(lang)},
        'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app',
                      'logo': {'@type': 'ImageObject', 'url': 'https://greencube.app/icon-512.png'}},
    }]
    faq_html = ''
    if faq:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})
        faq_html = (f'<h2>{W["questions"]}</h2>\n<div class="faq">\n'
                    + '\n'.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq) + '\n</div>\n')
    key = group_key(lang, slug, meta)
    byline = (f'{W["by"]} <a href="{author_url(lang).replace(HOST, "")}">{AUTHOR}</a> &middot; {W["date"](published)}'
              + (f' &middot; {W["updated"]} {W["date"](meta["modified"])}' if meta.get('modified', published) != published else ''))
    up = key in DEMO_UP and has_try(lang, key) and re.search(r'<div class="answer">.*?</div>\n?', body, re.S)
    if up:  # pipeline test (30 Nov): the clickable app right after the answer, where readers still are, instead of the strip
        body = body[:up.end()] + try_box(lang, key) + body[up.end():]
    proto = key in PROTO and has_try(lang, key)
    vs = meta.get('layout') == 'versus'  # "GreenCube vs another app": its own full-width page (versus.py), same demo and links
    if proto and not vs: body = limits_top(lang, key, link_gc(body, lang))
    if not vs: body = limits_next(lang, key, body)
    if vs:
        rival = key.replace('-vs-greencube', '')
        body = versus.fill(body, key, lang)
        demo = re.search(r'<section class="post-try.*</section>', try_box(lang, key), re.S)
        def app_page(app):  # that app's page in this language, if there is one
            g = groups.get(f'{app}-vs-greencube', {}); return g[lang].replace(HOST, '') if lang in g else None
        vs_by = f'{byline} &middot; {versus.T[lang]["by_app"]}'
        content = versus.frame(lang, rival, meta['h1'], vs_by, body, faq, demo.group(0) if demo else '', TURTLE_SVG, send_pc(lang), app_page)
    else: content = frame(lang, key, meta.get('h1') or title, byline, cover_img(lang, key),  # meta "h1": a short heading; the long title stays in <title>
                    bridge_mid(lang, key, body if (up or proto) else bridge_top(lang, key, body)) + faq_html,
                    ('' if up else try_box(lang, key))
                    + (bridge_box(lang, key)
                       or f'\n<div class="cta-box"><h3>{W["cta_h"]}</h3><p>{W["cta_p"]}</p>'
                          f'<a class="cta" href="{W["cta_url"]}">{W["cta_a"]} <span aria-hidden="true">&rarr;</span></a></div>\n'))
    path = f'{OUT}/{slug}.html' if lang == 'en' else f'{OUT}/{lang}/{slug}.html'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    framed.append((path, lang, slug))
    md = lang in MD_LANGS
    open(path, 'w', encoding='utf-8').write(page(f'{title} | {W["kicker"]}', desc, url, (cover_of(lang, group_key(lang, slug, meta)) or (0, 'https://greencube.app/og.jpg?v=3'))[1], ld, content, lang=lang, alts=alts, md=md, vs=vs, menu=menu, google_noindex=hide))
    if md:  # a plain markdown copy at <address>.md (noindex via vercel.json, never in the sitemap)
        open(path[:-5] + '.md', 'w', encoding='utf-8', newline='\n').write(
            to_md.page(title, desc, url, body, published, meta.get('modified'), AUTHOR, faq))
    (listing if lang == 'en' else listings[lang]).append((slug, title, desc, published, meta.get('modified', published)))
    own_meta[(lang, slug)] = meta
listings['en'] = listing
for ls in listings.values():
    ls.sort(key=lambda l: l[3], reverse=True)
for path, lang, slug in framed:  # the related cards, now that every post of every language is known
    key_of = (lambda s, lang=lang: s if lang == 'en' else own_meta.get((lang, s), {}).get('alt', s))
    page_html = open(path, encoding='utf-8').read()
    open(path, 'w', encoding='utf-8').write(page_html.replace('<!--related-->', related_html(lang, key_of(slug), listings[lang], key_of), 1))
def home_url(lang): return f'{HOST}/blog' if lang == 'en' else f'{HOST}/blog/{lang}'

# ---------- the list pages: short hero, "start here" cards, then one short list of titles per topic ----------
_svg = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ICONS = {  # one small line icon per topic
    'pc': _svg.format('<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'),
    'study': _svg.format('<path d="M3 5.5C5.5 4.5 8.5 4.5 12 6.5c3.5-2 6.5-2 9-1V19c-2.5-1-5.5-1-9 1-3.5-2-6.5-2-9-1z"/><path d="M12 6.5V20"/>'),
    'limits': _svg.format('<path d="M7.5 15.5c-2 0-3.5-1.6-3.5-3.5s1.5-3.5 3.5-3.5c3.5 0 5.5 7 9 7 2 0 3.5-1.6 3.5-3.5S18.5 8.5 16.5 8.5c-3.5 0-5.5 7-9 7z"/>'),
    'tools': _svg.format('<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>'),
    'more': _svg.format('<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>'),
}

LIST_WORDS = {lang: WD[lang]['list'] for lang in BLOG_LANGS}
SHOW = 6  # titles shown per topic before "Show all"
# the best posts per topic, shown first under short plain names; every other post sits behind "Show all"
PICKS = {'en': {
    'pc': [('best-local-ai-models', 'Best AI models to run on your PC'), ('hardware-for-local-ai', 'What PC you need for AI'),
           ('best-small-llm', 'Best small AI models'), ('local-ai-chatbot-windows', 'Offline AI on Windows'),
           ('offline-ai-mac', 'Offline AI on Mac'), ('best-laptop-ai-assistant', 'AI on a laptop')],
    'study': [('best-ai-for-students', 'Best AI for students'), ('study-guide-from-pdf', 'Turn a PDF into a study guide'),
              ('flashcards-from-pdf', 'Make flashcards from a PDF'), ('notebooklm-alternatives', 'NotebookLM alternatives'),
              ('offline-ai-for-students', 'Offline AI for students'), ('ai-study-planner-offline', 'Plan your study week with AI')],
    'limits': [('unlimited-ai', 'AI with no usage limits'), ('ai-without-subscription', 'AI without a subscription'),
               ('chatgpt-free-limits', 'ChatGPT free limits'), ('lifetime-ai-software', 'Pay once, keep it')],
    'tools': [('best-offline-ai-chatbot', 'Best offline AI chatbots'), ('best-ai-desktop-apps', 'Best AI desktop apps'),
              ('ollama-vs-lm-studio', 'Ollama vs LM Studio'), ('lm-studio-alternatives', 'LM Studio alternatives'),
              ('chatgpt-offline', 'ChatGPT offline?'), ('private-ai-assistant', 'Most private AI assistant')],
}}
# the blog home asks the questions students ask; each tile opens the post that answers it
QUESTIONS = {'en': [('best-ai-for-students', 'Best AI for students?'), ('study-guide-from-pdf', 'PDF to a study guide?'),
                    ('unlimited-ai', 'AI with no limits?'), ('ollama-vs-lm-studio', 'Ollama or LM Studio?'),
                    ('hardware-for-local-ai', 'What PC do I need?'), ('flashcards-from-pdf', 'Flashcards from a PDF?'),
                    ('ai-without-subscription', 'AI without a subscription?'), ('chatgpt-offline', 'ChatGPT offline?')]}
GUIDE_WORDS = {'en': dict(lib='Library', lib_sub='All {n} guides, A to Z.')}
SCROLL_TO = {'en': 'Scroll down to discover our articles', 'es': 'Baja para descubrir nuestros artículos',
             'de': 'Scroll nach unten und entdecke unsere Artikel', 'fr': 'Faites défiler pour découvrir nos articles',
             'it': 'Scorri per scoprire i nostri articoli', 'pt': 'Role para descobrir nossos artigos',
             'nl': 'Scroll omlaag en ontdek onze artikelen', 'pl': 'Przewiń w dół, aby odkryć nasze artykuły',
             'tr': 'Makalelerimizi keşfetmek için aşağı kaydırın', 'ru': 'Прокрутите вниз, чтобы открыть наши статьи',
             'uk': 'Прокрутіть униз, щоб відкрити наші статті', 'ar': 'مرّر للأسفل لتكتشف مقالاتنا',
             'hi': 'हमारे लेख देखने के लिए नीचे स्क्रॉल करें', 'id': 'Gulir ke bawah untuk menemukan artikel kami',
             'vi': 'Cuộn xuống để khám phá các bài viết của chúng tôi', 'th': 'เลื่อนลงเพื่อดูบทความของเรา',
             'ja': '下にスクロールして記事を読む', 'ko': '아래로 스크롤해 글을 둘러보세요', 'zh': '向下滚动，发现我们的文章',
             'zh-tw': '向下捲動，探索我們的文章'}
BY_TOPIC = {'en': 'Browse by topic', 'es': 'Por temas', 'de': 'Nach Thema', 'fr': 'Par thème', 'it': 'Per argomento',
            'pt': 'Por tema', 'nl': 'Per onderwerp', 'pl': 'Według tematu', 'tr': 'Konuya göre', 'ru': 'По темам',
            'uk': 'За темами', 'ar': 'حسب الموضوع', 'hi': 'विषय के अनुसार', 'id': 'Menurut topik', 'vi': 'Theo chủ đề',
            'th': 'ตามหัวข้อ', 'ja': 'テーマ別', 'ko': '주제별', 'zh': '按主题', 'zh-tw': '依主題'}

def topic_sections(lang, rest, L):
    pinned = {s: key for key, picks in PICKS.get(lang, {}).items() for s, _ in picks}
    tint_of = {k: tn for k, tn, _ in TOPICS}
    groups = {}
    for e in rest:
        where = (pinned[e[0]], tint_of[pinned[e[0]]]) if e[0] in pinned else topic_of(e[0])
        groups.setdefault(where, []).append(e)
    sections = []
    for key, tint in [(k, t) for k, t, _ in TOPICS] + [('more', 'p')]:
        posts = groups.get((key, tint), [])
        if not posts: continue
        have = {e[0] for e in posts}
        top = [(s, label) for s, label in PICKS.get(lang, {}).get(key, []) if s in have]
        others = [(e[0], e[1]) for e in posts if e[0] not in dict(top)]
        items = ''.join(f'<li><a href="{L["base"]}{s}">{esc(label)}</a></li>' for s, label in (top + others)[:8])
        sections.append(f'<section class="hub-topic {tint}" id="t-{key}"><h2><span class="dot" aria-hidden="true"></span>{L["topics"][key]}</h2>'
                        f'<ul class="hub-list">{items}</ul></section>')
    return sections

def list_page(lang, entries, url, path):
    L = LIST_WORDS[lang]
    hidden = ('pc', 'guide') if lang in GUIDE_WORDS else ('pc',)  # with no library (Spanish), a rewritten old post shows as a card
    entries = [e for e in entries if in_search(lang, e[0])]
    feat = [e for e in entries if (lang, e[0]) in own_meta and own_meta[(lang, e[0])].get('kind') not in hidden]
    feat.sort(key=lambda e: own_meta[(lang, e[0])].get('rank', 99))
    # PC pages are reached from their test, not listed here; an old post we rewrote ("guide") stays in the library
    # Exclude NOINDEX pages from the blog hub so crawl equity flows only to indexable pages.
    rest = [e for e in entries if e[0] not in NOINDEX and ((lang, e[0]) not in own_meta or own_meta[(lang, e[0])].get('kind') == 'guide')]
    cards = []
    for i, (s, t, d, pub, _) in enumerate(feat):
        m = own_meta[(lang, s)]
        stat = f'<b class="hub-stat">{m["stat"]}</b>' if m.get('stat') else ''
        en = m.get('alt', s) if lang != 'en' else s
        top = cover_img(lang, en, 'hub-thumb', True) or f'<span class="hub-top">{stat}</span>'
        cards.append(f'<a class="hub-feat {("g", "b", "y", "p")[i % 4]}" href="{L["base"]}{s}">{top}'
                     f'<span class="hub-body"><h3>{esc(t)}</h3><p>{esc(m.get("teaser", d))}</p>'
                     f'<span class="hub-go">{L["read"]} <span aria-hidden="true">&rarr;</span></span></span></a>')
    # the library: every other guide, A to Z, plain titles (leading numbers and prices ignored when sorting)
    G = GUIDE_WORDS.get(lang)
    guides = ''
    if rest and G:
        sort_key = lambda e: re.sub(r'^[^A-Za-z]+', '', e[1]).lower()
        pinned = {s: key for key, picks in PICKS.get(lang, {}).items() for s, _ in picks}
        tint_of = dict((k, tn) for k, tn, _ in TOPICS)
        def where(s):
            return (pinned[s], tint_of[pinned[s]]) if s in pinned else topic_of(s)
        books = ''.join(f'<li><a href="{L["base"]}{s}">' + (cover_img(lang, (own_meta[(lang, s)].get('alt', s) if lang != 'en' and (lang, s) in own_meta else s), 'lib-thumb', True) or f'<span class="lib-ico {where(s)[1]}">{ICONS[where(s)[0]]}</span>') +
                        (f'<span class="lib-txt vh"><h3>{esc(t)}</h3></span></a></li>' if cover_of(lang, (own_meta[(lang, s)].get('alt', s) if lang != 'en' and (lang, s) in own_meta else s)) and lang == 'en'
                         else f'<span class="lib-txt"><h3>{esc(t)}</h3><p>{esc(d)}</p></span></a></li>')
                        for s, t, d, *_ in sorted(rest, key=sort_key))
        guides = (f'<section class="hub-sec" id="library"><h2>{G["lib"]}</h2><p class="hub-sub">{G["lib_sub"].format(n=len(rest))}</p>'
                  f'<ul class="library">{books}</ul></section>\n')
    topics = topic_sections(lang, rest, L)
    jump = ((f'<a href="#tests">{L["tests"]}</a>' if cards else '')
            + ''.join(f'<a href="#t-{k}">{L["topics"][k]}</a>' for k in [t[0] for t in TOPICS] + ['more'] if f'id="t-{k}"' in ''.join(topics))
            + (f'<a href="#library">{G["lib"]}</a>' if guides else ''))
    content = (
        '<article class="list hub">\n'
        # Hector 30 Nov: the banner is the GreenCube wordmark + "you are infinite"; the old words stay as a hidden heading
        f'<section class="hub-hero hub-inf"><h1 class="vh">{L["kicker"]}: {re.sub(r"<[^>]+>", "", L["h1"])} {L["lede"]}</h1>'
        '<figure class="hub-quote"><blockquote class="hub-big">&ldquo;you are infinite&rdquo;</blockquote>'
        f'<figcaption>&mdash; Hector Gras</figcaption></figure><p class="hub-name">{L["kicker"]}</p>'
        f'<a class="hub-scroll" href="#tests">{SCROLL_TO.get(lang, SCROLL_TO["en"])} <span aria-hidden="true">&darr;</span></a></section>\n'
        + (f'<section class="hub-sec" id="tests"><h2>{L["tests"]}</h2><p class="hub-sub">{L["tests_sub"]}</p>'
           f'<div class="hub-feats">{"".join(cards)}</div></section>\n' if cards else '')
        + (f'<section class="hub-sec" id="topics"><h2>{BY_TOPIC.get(lang, BY_TOPIC["en"])}</h2>'
           f'<div class="hub-topics">{"".join(topics)}</div></section>\n' if topics else '')
        + guides
        + '</article>\n')
    open(path, 'w', encoding='utf-8').write(page(L['title'], L['desc'], url, 'https://greencube.app/og.jpg?v=3',
        [{'@context': 'https://schema.org', '@type': 'Blog', 'name': L['kicker'], 'url': url, 'inLanguage': html_lang(lang)}],
        content, og_type='website', lang=lang, alts=all_langs(home_url, [l for l in BLOG_LANGS if listings[l]])))

def all_langs(url_of, langs):
    """hreflang links for a page that exists in every language listed, English as the default"""
    if len(langs) < 2: return ()
    return tuple((html_lang(l), url_of(l)) for l in langs) + (('x-default', url_of('en')),)

def mine_of(lang):
    return sorted([e for e in listings[lang] if (lang, e[0]) in own_meta and own_meta[(lang, e[0])].get('kind') != 'pc' and in_search(lang, e[0])],
                  key=lambda e: own_meta[(lang, e[0])].get('rank', 99))

# ---------- the author page, one per language ----------
authors = [l for l in BLOG_LANGS if mine_of(l)]
for lang in authors:
    entries = listings[lang]
    A, W = AUTHOR_PAGE[lang], WORDS[lang]
    mine = mine_of(lang)
    url = author_url(lang)
    items = ''.join(f'<li><a href="{post_url(lang, s).replace(HOST, "")}"><h3>{esc(t)}</h3><p>{esc(own_meta[(lang, s)].get("teaser", d))}</p></a></li>'
                    for s, t, d, *_ in mine)
    content = (f'<article class="list hub">\n<section class="hub-sec hub-allpage" style="padding:48px 0 64px;"><p class="kicker"><a href="{W["home"]}">{A["kicker"]}</a></p>'
               + (f'<img class="author-photo" src="/blog/author/hector-256.webp?v=2" alt="{AUTHOR}" width="112" height="112"/>' if AVATAR else '') + f'<h1>{AUTHOR}</h1><p class="hub-sub">{A["role"]}</p>'
               + ''.join(f'<p style="font-size:1.35rem;line-height:1.6;max-width:600px;margin:24px 0 20px;font-weight:500;">{x}</p>' for x in A['bio'])
               + f'<p style="font-size:1.05rem;">{A["contact"]} <a href="mailto:hector.gras@greencube.app">hector.gras@greencube.app</a>.</p></section>\n</article>\n')
    ld = [{'@context': 'https://schema.org', '@type': 'ProfilePage', 'url': url, 'inLanguage': html_lang(lang),
           'mainEntity': {'@type': 'Person', 'name': AUTHOR, 'url': url, 'jobTitle': A['role'], **({'image': 'https://blog.greencube.app/blog/author/hector-256.webp?v=2'} if AVATAR else {}),
                          'worksFor': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app'}}}]
    path = f'{OUT}/hector-gras.html' if lang == 'en' else f'{OUT}/{lang}/hector-gras.html'
    open(path, 'w', encoding='utf-8').write(page(A['title'], A['desc'], url, 'https://greencube.app/og.jpg?v=3', ld, content,
        og_type='profile', lang=lang, alts=all_langs(author_url, authors)))

for lang in BLOG_LANGS[1:]:
    if listings[lang]:
        list_page(lang, listings[lang], home_url(lang), f'{OUT}/{lang}/index.html')
list_page('en', listing, f'{HOST}/blog', f'{OUT}/index.html')

open(f'{OUT}/{pc_pages.CSV_NAME}', 'w', encoding='utf-8', newline='').write(pc_pages.csv_text())  # every measurement, for anyone to download

# ---------- changelog: blog-archive/changelog/<version>.html (a <!--meta {json} --> block, then the body), one page per
#     update at /blog/changelog/0-1-48, and a list of every update at /blog/changelog. Pictures open full size.
CL_SRC = f'{SRC}/changelog'
cl = []
for fn in sorted(os.listdir(CL_SRC)) if os.path.isdir(CL_SRC) else []:
    if fn.endswith('.html') and not fn.startswith('_'):
        raw = open(f'{CL_SRC}/{fn}', encoding='utf-8').read()
        m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->\s*', raw, re.S)
        cl.append((json.loads(m.group(1)), raw[m.end():]))
cl.sort(key=lambda x: [int(n) for n in x[0]['version'].split('.')], reverse=True)
def cl_path(v): return '/blog/changelog/' + v.replace('.', '-')
def cl_body(body):
    body = re.sub(r'href="(images/[^"]+)"', lambda m: f'href="{image(m.group(1))[0]}"', body)
    return re.sub(r'<img\b[^>]*>', img_tag, body)
CL_VIEW = ('<div class="cl-view" role="dialog" aria-modal="true" aria-label="Picture" hidden>'
           '<button type="button" class="cl-x" aria-label="Close">&times;</button>'
           '<button type="button" class="cl-prev" aria-label="Previous picture">&lsaquo;</button>'
           '<figure><img alt=""/><figcaption></figcaption><span class="cl-count"></span></figure>'
           '<button type="button" class="cl-next" aria-label="Next picture">&rsaquo;</button></div>\n'
           '<script>' + open(os.path.join(os.path.dirname(__file__), 'changelog_view.js'), encoding='utf-8').read() + '</script>\n')
CL_CTA = ('<div class="cta-box"><h3>Run AI models on your PC</h3><p>Every update reaches you inside the app: a message appears, '
          'you click once, and it installs.</p>'
          '<a class="cta" href="https://greencube.app/download">Download <span aria-hidden="true">&rarr;</span></a></div>\n')
CL_DOTS = ['#8EA674', '#FA9F75', '#8EABE1', '#E9C54A']  # the site's four pastels, one per update in turn
cl_urls = []
for i, (meta, body) in enumerate(cl):
    v = meta['version']; url = HOST + cl_path(v)
    older = cl[i + 1][0] if i + 1 < len(cl) else None
    newer = cl[i - 1][0] if i > 0 else None
    nav = ('<nav class="cl-nav" aria-label="Updates">'
           + (f'<a href="{cl_path(older["version"])}">&larr; {esc(older["version"])}</a>' if older else '<span></span>')
           + '<a href="/blog/changelog">All updates</a>'
           + (f'<a href="{cl_path(newer["version"])}">{esc(newer["version"])} &rarr;</a>' if newer else '<span></span>') + '</nav>\n')
    title = f'GreenCube {v}: {meta["title"]}'
    ld = [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': title, 'description': meta['summary'],
           'image': 'https://greencube.app/og.jpg?v=3', 'datePublished': meta['date'], 'dateModified': meta.get('modified', meta['date']),
           'inLanguage': 'en', 'mainEntityOfPage': url,
           'author': {'@type': 'Person', 'name': AUTHOR, 'url': author_url('en')},
           'publisher': {'@type': 'Organization', 'name': 'GreenCube', 'url': 'https://greencube.app',
                         'logo': {'@type': 'ImageObject', 'url': 'https://greencube.app/icon-512.png'}}}]
    content = (f'<article class="cl-page" style="--dot:{CL_DOTS[i % 4]}">\n<a class="cl-back" href="/blog/changelog"><span aria-hidden="true">&larr;</span> All updates</a>\n'
               f'<h1 class="cl-h1"><span class="cl-num">{esc(v)}</span><span class="cl-name">{esc(meta["title"])}</span></h1>\n'
               f'<p class="byline">{nice_date(meta["date"])}' + (f' &middot; {esc(meta["size"])}' if meta.get('size') else '')
               + f'</p>\n{cl_body(body)}\n{nav}{CL_CTA}</article>\n{CL_VIEW}')
    os.makedirs(f'{OUT}/changelog', exist_ok=True)
    html_out = page(f'{title} | GreenCube changelog', meta['summary'], url, 'https://greencube.app/og.jpg?v=3', ld, content)
    if i > 0:  # only the newest update page is for search; older ones stay online for readers (noindex, out of the sitemap). Hector, 10 Dec 2026
        html_out = html_out.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow" />\n  <link rel="canonical"', 1)
    open(f'{OUT}{cl_path(v)[5:]}.html', 'w', encoding='utf-8').write(html_out)
    if i == 0:
        cl_urls.append(f'  <url><loc>{url}</loc><lastmod>{meta.get("modified", meta["date"])}</lastmod></url>')
if cl:
    rows = ''
    for i, (meta, _) in enumerate(cl):
        thumb = meta.get('thumb')
        rows += (f'<li><a href="{cl_path(meta["version"])}" style="--dot:{CL_DOTS[i % 4]}"><span class="cl-v">{esc(meta["version"])}</span>'
                 f'<span class="cl-t">{esc(meta["title"])}</span><span class="cl-s">{esc(meta["summary"])}</span><span class="cl-date">{nice_date(meta["date"])}</span>'
                 + (img_tag(re.match(r'.*', f'<img src="images/{thumb}" alt=""/>')) if thumb else '') + '</a></li>\n')
    start = open(f'{CL_SRC}/_start.html', encoding='utf-8').read() if os.path.exists(f'{CL_SRC}/_start.html') else ''
    url = f'{HOST}/blog/changelog'
    desc = (f'Every GreenCube update since September 2026: what is new, what broke and how we fixed it, with real screenshots and the numbers we measured.')
    content = (f'<article class="cl-list">\n<p class="kicker"><a href="/blog">GreenCube blog</a></p>\n<h1>Changelog</h1>\n'
               f'<p class="cl-lede">Every GreenCube update, newest first: what you can do now, what broke and how we fixed it, '
               f'and what we measured before and after. {len(cl)} updates since {nice_date(cl[-1][0]["date"])}.</p>\n'
               f'<ol class="cl-rows">\n{rows}</ol>\n{start}{CL_CTA}</article>\n')
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'GreenCube changelog', 'description': desc, 'url': url, 'inLanguage': 'en'}]
    open(f'{OUT}/changelog/index.html', 'w', encoding='utf-8').write(page('GreenCube changelog: every update | GreenCube blog', desc, url, 'https://greencube.app/og.jpg?v=3', ld, content, og_type='website'))
    cl_urls.insert(0, f'  <url><loc>{url}</loc><lastmod>{max(m.get("modified", m["date"]) for m, _ in cl)}</lastmod></url>')

# ---------- sitemap ----------
urls = [f'  <url><loc>{HOST}/blog</loc><lastmod>{max(l[4] for l in listing)}</lastmod></url>'] + \
       [f'  <url><loc>{HOST}/blog/{s}</loc><lastmod>{m}</lastmod></url>' for s, _, _, _, m in listing if s not in NOINDEX and in_search('en', s)] + \
       [f'  <url><loc>{author_url(lg)}</loc><lastmod>{max(e[4] for e in listings[lg])}</lastmod></url>' for lg in authors]
urls += cl_urls
for lg in BLOG_LANGS[1:]:
    if listings[lg]:
        urls += [f'  <url><loc>{home_url(lg)}</loc><lastmod>{max(l[4] for l in listings[lg])}</lastmod></url>'] + \
                [f'  <url><loc>{post_url(lg, s)}</loc><lastmod>{m}</lastmod></url>' for s, _, _, _, m in listings[lg] if in_search(lg, s)]
open(f'{OUT}/sitemap.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n')

json.dump(report, open(f'{SRC}/build-report.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
mb = sum(os.path.getsize(f'{OUT}/images/{f}') for f in os.listdir(f'{OUT}/images')) / 1e6
missing = sorted(CORE - set(groups) - {l[0] for l in listing})
print(f'base: {len(CORE)} topics' + (f', NOT FOUND: {missing}' if missing else '') + f'; posts hidden from Google: English {sum(1 for e in listing if not in_search("en", e[0]))}, translations '
      f'{sum(1 for lg in BLOG_LANGS[1:] for e in listings[lg] if not in_search(lg, e[0]))}, in search: '
      f'{sum(1 for lg in BLOG_LANGS[1:] for e in listings[lg] if in_search(lg, e[0]))}')
print(f'{len(listing)} posts, {len(os.listdir(OUT + "/images"))} images ({mb:.1f} MB), '
      f'{sum(1 for r in report if r["note"])} with an update note, {sum(1 for r in report if r["text_fixes"])} with text fixes')

# llms.txt (site root, written by hand) must only point AI at blog pages that exist and are in search
for path in sorted(set(re.findall(r'https://blog\.greencube\.app(/blog/[a-z0-9/-]+)(?![.\w/-])', open('llms.txt', encoding='utf-8').read()))):
    slug = path.rstrip('/').split('/')[-1]
    if not os.path.exists(f'{OUT}{path[5:]}.html') and not os.path.exists(f'{OUT}{path[5:]}/index.html') or slug in NOINDEX:
        print(f'llms.txt problem: {path} is gone or not in search')

# markdown copies of the main site's long reads (English and Spanish), from the built pages' <main>
for name in ('how-much-water-does-ai-use', 'ai-environmental-impact', 'does-chatgpt-train-on-your-data'):
    for lang in MD_LANGS:
        src = f'{name}.html' if lang == 'en' else f'{lang}/{name}.html'
        if not os.path.exists(src): continue
        h = open(src, encoding='utf-8').read()
        title = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).split(' | ')[0]
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
        url = re.search(r'<link rel="canonical" href="([^"]+)"', h).group(1)
        pub, mod = (re.search(rf'"date{k}": *"([^"]+)"', h).group(1)[:10] for k in ('Published', 'Modified'))
        open(src[:-5] + '.md', 'w', encoding='utf-8', newline='\n').write(
            to_md.page(title, desc, url, re.search(r'<main[^>]*>(.*)</main>', h, re.S).group(1), pub, mod))

# the personal report on /what-you-get reads the same data as the hardware pages and the Index
pc_report.main()
