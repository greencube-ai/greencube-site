// Opens a Stripe Checkout Session for our own payment page (/checkout).
// Stripe still takes the money; the licence webhook listens to checkout.session.completed as before.
// Keys live in Vercel's environment, never in this repo:
//   STRIPE_CHECKOUT_KEY     restricted key, Checkout Sessions: write, nothing else
//   STRIPE_PUBLISHABLE_KEY  the public key the page needs
//   STRIPE_PRICE_ID         the GreenCube price (EUR and USD 19.99); without it a plain EUR 19.99 line is used (tests)
const API = 'https://api.stripe.com/v1/checkout/sessions';
// The site's languages (folders like /es/); after paying, the buyer lands on the download page in their own language.
const LANGS = new Set(['es', 'pt', 'fr', 'de', 'it', 'nl', 'pl', 'tr', 'ru', 'uk', 'ar', 'hi', 'id', 'vi', 'th', 'ja', 'ko', 'zh', 'zh-tw']);

export async function POST(request) {
  // .trim(): a value pasted into Vercel can carry a stray tab or space (it did, 15 Dec)
  const key = (process.env.STRIPE_CHECKOUT_KEY || '').trim(), pub = (process.env.STRIPE_PUBLISHABLE_KEY || '').trim();
  const price = (process.env.STRIPE_PRICE_ID || '').trim();
  if (!key || !pub) return Response.json({ error: 'not set up' }, { status: 503 });
  let ref = '', lang = '';
  try { const b = await request.json(); ref = String(b.ref || ''); lang = String(b.lang || '').toLowerCase(); } catch { /* no body: a sale without a source is still a sale */ }
  if (lang === 'pt-br') lang = 'pt'; else if (lang === 'zh-cn') lang = 'zh';
  const home = LANGS.has(lang) ? '/' + lang : '';
  const body = new URLSearchParams({
    ui_mode: 'elements',
    mode: 'payment',
    'line_items[0][quantity]': '1',
    allow_promotion_codes: 'true',
    'adaptive_pricing[enabled]': 'true',
    return_url: new URL(home + '/download?paid=1', request.url).href,
  });
  if (price) body.set('line_items[0][price]', price);
  else {
    body.set('line_items[0][price_data][currency]', 'eur');
    body.set('line_items[0][price_data][unit_amount]', '1999');
    body.set('line_items[0][price_data][product_data][name]', 'GreenCube');
  }
  ref = ref.replace(/[^A-Za-z0-9_-]/g, '-').slice(0, 200);
  if (ref) body.set('client_reference_id', ref);
  const res = await fetch(API, {
    method: 'POST',
    headers: { Authorization: `Bearer ${key}`, 'Stripe-Version': '2026-11-18.endive', 'Content-Type': 'application/x-www-form-urlencoded' },
    body,
  });
  const session = await res.json();
  if (!res.ok) {
    console.error('stripe', res.status, session.error?.code, session.error?.message);
    // Stripe's reason, without any key in it, so a failed setup can be read from the outside
    const why = String(session.error?.message || '').replace(/\b(sk|rk|pk)_(live|test)_[A-Za-z0-9*]+/g, '[key]').slice(0, 300);
    return Response.json({ error: 'stripe', status: res.status, code: session.error?.code || '', param: session.error?.param || '', why }, { status: 502 });
  }
  return Response.json({ clientSecret: session.client_secret, key: pub }, { headers: { 'Cache-Control': 'no-store' } });
}
