// Opens a Stripe Checkout Session for the custom /support page (one-time or monthly).
// Reuses the exact same Vercel env keys already configured for /checkout:
//   STRIPE_CHECKOUT_KEY     restricted key (Checkout Sessions: write)
//   STRIPE_PUBLISHABLE_KEY  public publishable key
// Tagged metadata[kind]=support so support contributions stay cleanly separate
// from historical €19.99 license sales in Stripe and analytics scripts.
const API = 'https://api.stripe.com/v1/checkout/sessions';
const LANGS = new Set(['es', 'pt', 'fr', 'de', 'it', 'nl', 'pl', 'tr', 'ru', 'uk', 'ar', 'hi', 'id', 'vi', 'th', 'ja', 'ko', 'zh', 'zh-tw']);
const MIN_CENTS = 100;     // €1.00
const MAX_CENTS = 500000;  // €5,000.00

function monthlyTierName(cents) {
  if (cents >= 15000) return 'GreenCube Diamond Supporter';
  if (cents >= 5000) return 'GreenCube Gold Supporter';
  if (cents >= 1500) return 'GreenCube Silver Supporter';
  if (cents >= 500) return 'GreenCube Bronze Supporter';
  return 'GreenCube Monthly Supporter';
}

export async function POST(request) {
  const key = (process.env.STRIPE_CHECKOUT_KEY || '').trim();
  const pub = (process.env.STRIPE_PUBLISHABLE_KEY || '').trim();
  if (!key || !pub) return Response.json({ error: 'not set up' }, { status: 503 });

  let mode = 'payment';
  let amount = 1000;
  let ref = '';
  let lang = '';
  try {
    const b = await request.json();
    if (b.mode === 'subscription') mode = 'subscription';
    const parsed = Math.round(Number(b.amount));
    if (Number.isFinite(parsed)) amount = Math.max(MIN_CENTS, Math.min(MAX_CENTS, parsed));
    ref = String(b.ref || '');
    lang = String(b.lang || '').toLowerCase();
  } catch {
    // Empty or malformed body falls back to default €10 one-time support.
  }

  if (lang === 'pt-br') lang = 'pt';
  else if (lang === 'zh-cn') lang = 'zh';
  const home = LANGS.has(lang) ? '/' + lang : '';

  const isMonthly = mode === 'subscription';
  const returnUrl = new URL(`${home}/support?thanks=1&mode=${mode}&amount=${amount}`, request.url).href;

  const body = new URLSearchParams({
    ui_mode: 'elements',
    mode,
    'line_items[0][quantity]': '1',
    'line_items[0][price_data][currency]': 'eur',
    'line_items[0][price_data][unit_amount]': String(amount),
    'line_items[0][price_data][product_data][name]': isMonthly
      ? monthlyTierName(amount)
      : 'Support GreenCube',
    'line_items[0][price_data][product_data][description]': isMonthly
      ? 'Monthly support to keep GreenCube free, private, and independent.'
      : 'One-time support to keep GreenCube free, private, and independent.',
    'metadata[kind]': 'support',
    'metadata[frequency]': isMonthly ? 'monthly' : 'one_time',
    return_url: returnUrl,
  });

  if (isMonthly) {
    body.set('line_items[0][price_data][recurring][interval]', 'month');
  } else {
    body.set('adaptive_pricing[enabled]', 'true');
  }

  const cleanRef = ref.replace(/[^A-Za-z0-9_-]/g, '-').replace(/^-+|-+$/g, '').slice(0, 180);
  body.set('client_reference_id', cleanRef ? `support_${cleanRef}` : 'support');

  const res = await fetch(API, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${key}`,
      'Stripe-Version': '2026-11-18.endive',
      'Content-Type': 'application/x-www-form-urlencoded',
    },
    body,
  });
  const session = await res.json();
  if (!res.ok) {
    console.error('stripe support', res.status, session.error?.code, session.error?.message);
    const why = String(session.error?.message || '')
      .replace(/\b(sk|rk|pk)_(live|test)_[A-Za-z0-9*]+/g, '[key]')
      .slice(0, 300);
    return Response.json(
      { error: 'stripe', status: res.status, code: session.error?.code || '', param: session.error?.param || '', why },
      { status: 502 },
    );
  }

  return Response.json(
    { clientSecret: session.client_secret, key: pub, amount, mode },
    { headers: { 'Cache-Control': 'no-store' } },
  );
}
