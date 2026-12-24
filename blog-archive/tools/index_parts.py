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


def head(here=''):
    """the Index's header: the logo and the button go to GreenCube (Hector 24 Dec 2026); here = the page's address"""
    links = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if u == here else ""}>{t}</a>' for u, t in NAV)
    return f'''<header id="header">
  <a href="/" class="brand" aria-label="GreenCube home"><span class="mark" aria-hidden="true"></span><span>GreenCube</span></a>
  <nav class="header-nav" aria-label="Local AI Index">{links}</nav>
  <div class="head-right"><a href="/" class="nav-cta">Get GreenCube</a></div>
</header>'''
FOOT = '''<footer class="ix"><div class="f-wrap">
  <p>The Local AI Index is made by <a href="/">GreenCube</a>, the app that runs AI models on your PC.</p>
  <p><a href="mailto:support@greencube.app?subject=Local%20AI%20Index">Report a mistake</a><a href="https://legal.greencube.app/privacy">Privacy</a><a href="https://legal.greencube.app/terms">Terms</a><span>© 2026 Edunexis SL</span></p>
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
