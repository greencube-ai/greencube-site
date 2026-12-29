"""What every Local AI Index page shares (index_home.py and index_page.py): the page frame, header, footer and the
homepage's hills and turtle. Styles: blog-archive/index-home/ header.css, style.css, footer.css."""
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def _read(*p): return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def hills():
    """the hills drawing of the homepage's old hero, without its soft shadows; kept in its own file (21 Dec 2026)
    so a homepage redesign cannot break the Index"""
    return _read('blog-archive', 'index-home', 'hills.svg').strip()


def hills2(): return hills().replace('gcPencil', 'gcPencil2').replace('gcPine', 'gcPine2')   # a second one on the same page


def turtle(c): return re.sub(r'<svg [^>]*>', f'<svg class="{c}" viewBox="0 0 120 104" aria-hidden="true">', _read('img', 'turtle.svg'), count=1)


NAV = (('/local-ai-index', 'Local AI Index'), ('/local-ai-index/models', 'Models'), ('/local-ai-index/hardware', 'Graphics cards'),
       ('/local-ai-index/long-chats', 'Long chats'), ('/local-ai-index/methods', 'How we test'))


REPO = 'https://github.com/greencube-ai/Local-AI-Index'   # the public data
# which models are listed (Hector, 27 Dec 2026: a model nobody's app opens yet belongs here too)
RULE = 'Models you can download that answer in text, whatever software they need. We leave out copies and other file formats of a model that is here, copies with the refusals cut out, base versions when the chat version is here, helper files, and remixes and hobby projects with few users. Most models made only to read scanned pages, translate or check safety are not here yet.'
GH = '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>'

HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5C5.2 15.7 3 12.5 3 9.1A4.9 4.9 0 0 1 12 6.4a4.9 4.9 0 0 1 9 2.7c0 3.4-2.2 6.6-9 11.4z"/></svg>'   # the site's Donate heart


def head(here=''):
    """the Index's header: the logo goes to GreenCube (Hector 24 Dec 2026); here = the page's address"""
    links = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if u == here else ""}>{t}</a>' for u, t in NAV)
    return f'''<header id="header">
  <a href="/" class="brand" aria-label="GreenCube home"><span class="mark" aria-hidden="true"></span><span>GreenCube</span></a>
  <nav class="header-nav" aria-label="Local AI Index">{links}</nav>
  <div class="h-right"><a class="gh" href="{REPO}" target="_blank" rel="noopener">{GH}<span>GitHub</span></a><a class="gh give" href="/support">{HEART}<span>Donate</span></a></div>
</header>'''
FOOT = f'''<footer class="ix"><div class="f-wrap">
  <p>The Local AI Index is made by <a href="/">GreenCube</a>, the app that runs AI models on your PC.</p>
  <p><a href="mailto:support@greencube.app?subject=Local%20AI%20Index">Report a mistake</a><a href="{REPO}">Data on GitHub</a><a href="https://legal.greencube.app/privacy">Privacy</a><a href="https://legal.greencube.app/terms">Terms</a><span>© 2026 Edunexis SL</span></p>
</div></footer>'''


def css(extra=''): return ''.join(_read('blog-archive', 'index-home', f) for f in ('header.css', 'style.css', 'footer.css')) + extra


# the Index's own share picture (Hector 21 Dec 2026: not the homepage's); bump ?v= whenever og-index.jpg changes
OG_IMAGE, OG_ALT = 'https://greencube.app/og-index.jpg?v=1', 'Local AI Index: can I run AI locally? Speed and smarts of open AI models on your computer'


def page(url, title, desc, body, scripts, ld=(), extra_css='', alternate=''):
    e = html.escape
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#CFE4EF">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta property="og:site_name" content="Local AI Index">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">{alternate}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/general-sans-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/geist-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)}
<style>
{css(extra_css)}
</style>
<link rel="stylesheet" href="/mobile.css">
</head>
<body>
{body}{scripts}
</body>
</html>
'''


ANALYTICS = '''<script src="/src.js" defer></script>
<!-- Cloudflare Web Analytics (no cookies) --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "a952881922b046ed9632baede7821ad9"}'></script><!-- End Cloudflare Web Analytics -->'''
