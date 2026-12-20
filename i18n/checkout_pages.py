"""Build /<lang>/checkout.html (our payment page) from the English checkout.html.

Words come from i18n/checkout.json. Run after changing checkout.html or the words:
    python -X utf8 i18n/checkout_pages.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STRIPE = 'https://buy.stripe.com/4gMdRb3wh9BV2HUe4m3Nm02'
HTML_LANG = {'pt': 'pt-BR', 'zh': 'zh-CN', 'zh-tw': 'zh-TW'}
# Stripe's own page (the fallback) in the same language as each buy page used before.
STRIPE_LOCALE = {'pt': 'pt-BR', 'zh-tw': 'zh-TW', 'ar': None, 'hi': None, 'uk': None}
DOT_PRICE = {'ar', 'hi', 'th', 'ja', 'ko', 'zh', 'zh-tw'}   # the rest write 19,99

EN_SAFE = ('Stripe handles the payment. We never see your card.<br>By paying you accept our '
           '<a href="https://legal.greencube.app/terms" target="_blank" rel="noopener">terms</a>.')
EN_QUOTE = ('<blockquote>“I’d tried Ollama and LM Studio for local models, but the context window and speed never fit '
            'my computer. GreenCube is noticeably faster and adapts itself to my PC. Worth the small one-time fee.”</blockquote>')


def js(s):
    return json.dumps(s, ensure_ascii=False)


def build(src, lang, w):
    comma = lang not in DOT_PRICE
    sum_ = '€19,99' if comma else '€19.99'
    loc = STRIPE_LOCALE.get(lang, lang)
    page = STRIPE + ('?locale=' + loc if loc else '')
    pre, post = w['stars'].split('{n}')
    assert not any(c in pre + post for c in '\'"<>&'), lang
    n = "String(n).replace('.', ',')" if comma else 'n'
    rating = "String(RATING).replace('.', ',')" if comma else 'RATING'
    terms = w['safe2'].replace('<a>', '<a href="https://legal.greencube.app/terms" target="_blank" rel="noopener">')
    dir_ = ' dir="rtl"' if lang == 'ar' else ''
    swaps = [
        ('<html lang="en">', '<html lang="%s"%s>' % (HTML_LANG.get(lang, lang), dir_)),
        ('<title>Pay for GreenCube: €19.99 once</title>', '<title>%s</title>' % w['title'].replace('{sum}', sum_)),
        ('aria-label="What you are buying"', 'aria-label="%s"' % w['what']),
        ('href="/buy" aria-label="Back"', 'href="/%s/buy" aria-label="%s"' % (lang, w['back'])),
        ('<h1>Your private AI assistant for your PC</h1>', '<h1>%s</h1>' % w['h1']),
        ('<span class="sum">€19.99</span><small>once.</small>', '<span class="sum">%s</span><small>%s</small>' % (sum_, w['once'])),
        ('<p class="never">Tax included. No subscription, ever.</p>', '<p class="never">%s</p>' % w['never']),
        ('<b>15 days to change your mind, full refund</b>', '<b>%s</b>' % w['t_refund']),
        ('<b>Fully private and offline</b>', '<b>%s</b>' % w['t_private']),
        ('<b>Everything included, with no message limits</b>', '<b>%s</b>' % w['t_all']),
        ('<b>For Windows</b><span class="on-phone">Pay here, then install it on your PC</span>',
         '<b>%s</b><span class="on-phone">%s</span>' % (w['t_win'], w['t_phone'])),
        (EN_QUOTE, '<blockquote>%s</blockquote>' % w['quote']),
        ('aria-label="Payment"', 'aria-label="%s"' % w['pay']),
        ('Secure checkout by Stripe</div>', '%s</div>' % w['secure']),
        ('<label for="email">Your email</label>', '<label for="email">%s</label>' % w['email_h']),
        ("Use the Google or Microsoft email you'll sign in with.", w['hint']),
        ('<h2>How you want to pay</h2>', '<h2>%s</h2>' % w['how']),
        ('<summary>I have a code</summary>', '<summary>%s</summary>' % w['code_sum']),
        ('aria-label="Code"', 'aria-label="%s"' % w['code_aria']),
        ('>Use it</button>', '>%s</button>' % w['use_it']),
        ('>Pay <span class="sum">€19.99</span></button>', '>%s</button>' % w['pay_btn'].replace('{sum}', '<span class="sum">%s</span>' % sum_)),
        (EN_SAFE, w['safe1'] + '<br>' + terms),
        ("aria-label=\"' + n + ' out of 5 stars\"", "aria-label=\"%s' + %s + '%s\"" % (pre, n, post)),
        ("'<b>' + RATING + '</b>'", "'<b>' + %s + '</b>'" % rating),
        ("locale: 'en'", "locale: '%s'" % w['locale'], 2),
        ("const STRIPE_PAGE = '%s';" % STRIPE, "const STRIPE_PAGE = '%s';" % page),
        ("msg('This is a preview. Nothing is charged.')", 'msg(%s)' % js(w['preview'])),
        ("out.type === 'error' ? \"That code doesn't work.\" : 'Done, the new price is above.'",
         "out.type === 'error' ? %s : %s" % (js(w['code_bad']), js(w['code_ok']))),
        ("msg('Please check your email.')", 'msg(%s)' % js(w['check_email'])),
    ]
    out = src
    for s in swaps:
        old, new, times = (s + (1,))[:3]
        found = out.count(old)
        if found != times:
            sys.exit('%s: expected %d of %r, found %d' % (lang, times, old[:60], found))
        out = out.replace(old, new)
    assert '—' not in out, lang
    return out


def main():
    src = open(os.path.join(ROOT, 'checkout.html'), encoding='utf-8', newline='').read()
    words = json.load(open(os.path.join(ROOT, 'i18n', 'checkout.json'), encoding='utf-8'))
    for lang, w in words.items():
        if lang.startswith('_'):
            continue
        path = os.path.join(ROOT, lang, 'checkout.html')
        page = build(src, lang, w)   # first: a swap that no longer fits stops here, before the page is emptied
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(page)
        print('wrote', os.path.relpath(path, ROOT))


if __name__ == '__main__':
    main()
