"""What every Local AI Index page shares (index_home.py and index_page.py): the page frame, header, footer and the
homepage's hills and turtle. Styles: blog-archive/index-home/ header.css, style.css, footer.css."""
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def _read(*p): return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def hills():
    """the drawing behind the homepage's hero, without its soft shadows"""
    home = _read('index.html'); i = home.find('class="hero-landscape"'); s = home[home.rfind('<svg', 0, i):home.find('</svg>', i) + 6]
    pencil = re.search(r'<filter id="gcPencil".*?</filter>', s, re.S)[0]; pine = re.search(r'<symbol id="gcPine".*?</symbol>', s, re.S)[0]
    g = s[s.find('<g filter="url(#gcPencil)">'):]; depth = 0
    for t in re.finditer(r'<g\b|</g>', g):
        depth += 1 if t[0] != '</g>' else -1
        if depth == 0: g = g[:t.end()]; break
    g = re.sub(r'<!--.*?-->', '', re.sub(r'<(?:rect|ellipse)[^>]*gcSoft[^>]*/>', '', g), flags=re.S)
    return f'<svg class="hills" viewBox="0 560 1440 330" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{pencil}{pine}</defs>{g}</svg>'


def hills2(): return hills().replace('gcPencil', 'gcPencil2').replace('gcPine', 'gcPine2')   # a second one on the same page


def turtle(c): return re.sub(r'<svg [^>]*>', f'<svg class="{c}" viewBox="0 0 120 104" aria-hidden="true">', _read('img', 'turtle.svg'), count=1)


HEAD = '''<header id="header">
  <a href="/" class="brand" aria-label="GreenCube home"><span class="mark" aria-hidden="true"></span><span>GreenCube</span></a>
  <nav class="header-nav" aria-label="Primary">
    <a href="/local-ai-index" aria-current="page">Local AI Index</a>
    <a href="/ai-environmental-impact">AI &amp; the planet</a>
    <a href="/your-data">Your data</a>
    <a href="/mission">Our mission</a>
    <a href="/buy">Price</a>
  </nav>
  <div class="head-right"><a href="/buy" class="nav-cta">Buy now</a></div>
</header>'''
FOOT = re.search(r'<footer>.*?</footer>', _read('index.html'), re.S)[0].replace('href="#top"', 'href="/"')


def end():
    """the last block of every page, above the footer"""
    return '''<div class="gc">@@HILLS2@@<div class="wrap">@@TURTLE2@@<div><h2>Local AI on your PC, with nothing to set up.</h2><p>GreenCube reads your Windows PC and sets itself up for it. Then it writes your emails, tidies your files and makes PowerPoints and flashcards. 100% private, works offline, €19.99 once.</p><div class="acts"><a class="btn k" href="/buy">Buy now</a><a class="btn w" href="https://blog.greencube.app/blog/why-greencube">Why GreenCube</a></div></div></div></div>'''.replace('@@HILLS2@@', hills2()).replace('@@TURTLE2@@', turtle('turtle2'))


def css(extra=''): return ''.join(_read('blog-archive', 'index-home', f) for f in ('header.css', 'style.css', 'footer.css')) + extra


def page(url, title, desc, body, scripts, ld=(), extra_css='', alternate=''):
    e = html.escape
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)} | GreenCube</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#CFE4EF">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://greencube.app/og.jpg?v=2">
<meta property="og:site_name" content="GreenCube">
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
