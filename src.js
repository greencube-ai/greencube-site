/* Where a visitor came from, carried to the purchase, so we can tell which pages and which AI answers bring buyers.
   Nothing is stored on the device (no cookie, no localStorage): the source travels in the links themselves.
   - On arrival, the source is ?utm_source (ChatGPT adds utm_source=chatgpt.com), or ?src, or the site that linked here.
   - Every link to greencube.app or blog.greencube.app on the page gets ?src=…&lp=… (lp = the page they first landed on).
   - On /buy, the checkout button sends both to Stripe as client_reference_id, which shows on each payment.
   Values are only a site name and a path, never anything about the person. */
(function () {
  var ours = /(^|\.)greencube\.app$/;
  var p = new URLSearchParams(location.search);
  var src = p.get('src') || p.get('utm_source');
  if (!src && document.referrer) {
    try {
      var h = new URL(document.referrer).hostname.replace(/^www\./, '');
      if (!ours.test(h)) src = h;
    } catch (e) {}
  }
  if (!src) return;
  var clean = function (s, n) { return String(s).toLowerCase().replace(/[^a-z0-9./-]/g, '').slice(0, n); };
  src = clean(src, 40);
  var lp = clean(p.get('lp') || location.pathname, 80);
  window.GC_SRC = { src: src, lp: lp };
  function carry() {
    [].forEach.call(document.querySelectorAll('a[href]'), function (a) {
      try {
        var u = new URL(a.getAttribute('href'), location.href);
        if (!ours.test(u.hostname) || u.protocol.indexOf('http') !== 0) return;
        if (u.pathname === location.pathname && u.hostname === location.hostname) return;  // same-page anchors stay as they are
        u.searchParams.set('src', src);
        u.searchParams.set('lp', lp);
        a.setAttribute('href', u.toString());
      } catch (e) {}
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', carry); else carry();
})();

/* How far people read and what they try, counted the same cookie-free way as visits.
   Each moment below shows in Cloudflare Web Analytics as its own page: the page's address plus /~name
   (/~s50 = scrolled half the page, /es/buy/~click-download, ...). The address is swapped in and straight back with
   replaceState, the way /buy and /get count their steps, so Back, links and sharing are unchanged.
   Nothing is stored and nothing about the person is sent: only "this page, this moment", once per page view.
   - s25 s50 s75 s100: how far down the page they got
   - t30 t120: 30 s / 2 min with the page on screen
   - demo, demo-run, demo-chip-*, demo-open-*, demo-tab-*, demo-flip, demo-quiz, demo-style, demo-image, demo-follow, demo-save
   - click-buy, click-download, click-get, click-checkout: links they clicked (best effort, the next page may load first)
   - file-windows, file-linux: they started downloading the app itself (click-download only opens the Download page)
   - ix-*: on the Local AI Index, a part they used (pick, find, row, best, apps, slider, copy, shared) or a link they
     followed (greencube, github, data, source)
   Read them with ~/greencube-bench/gsc/cf_events.py. */
(function () {
  if (!window.history || !history.replaceState) return;
  var ours = /(^|\.)greencube\.app$/;
  var done = {}, queue = [], busy = true;  // held until Cloudflare's counter has loaded (below)
  function page() { return location.pathname.replace(/\/~[a-z0-9-]+$/, '').replace(/\/+$/, ''); }
  function flush() {
    if (busy || !queue.length) return;
    busy = true;
    var ev = queue.shift(), here = location.pathname + location.search + location.hash, st = history.state;
    try {
      history.replaceState(st, '', page() + '/~' + ev + location.search);
      history.replaceState(st, '', here);
    } catch (e) {}
    setTimeout(function () { busy = false; flush(); }, 1200);  // spaced out so the counter sees each one
  }
  function mark(ev) {
    ev = String(ev).toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 40);
    if (!ev || done[ev]) return;
    done[ev] = 1; queue.push(ev); flush();
    if (window.gcTrail) window.gcTrail(ev);  // the same moment, into the visit trail (below)
  }
  window.gcMark = mark;

  // how far down
  var steps = [25, 50, 75, 100], ticking = false;
  function depth() {
    ticking = false;
    var d = document.documentElement, h = Math.max(d.scrollHeight, document.body ? document.body.scrollHeight : 0);
    if (h < 1) return;
    var pct = (window.scrollY + window.innerHeight) / h * 100;
    for (var i = 0; i < steps.length; i++) if (pct >= (steps[i] === 100 ? 97 : steps[i])) mark('s' + steps[i]);
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(depth); } }, { passive: true });

  // time with the page on screen
  var seen = 0, clock = setInterval(function () {
    if (document.visibilityState !== 'visible') return;
    seen++;
    if (seen === 30) mark('t30');
    if (seen === 120) { mark('t120'); clearInterval(clock); }
  }, 1000);

  // what they click: the demo window and the links that matter
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t) return;
    var demo = t.closest('#gd');
    if (demo) {
      mark('demo');
      var x;
      if ((x = t.closest('[data-job]'))) mark('demo-chip-' + x.getAttribute('data-job'));
      else if (t.closest('.gd-send, .gd-input')) mark('demo-run');
      else if ((x = t.closest('[data-tab]'))) mark('demo-tab-' + x.getAttribute('data-tab'));
      else if ((x = t.closest('[data-open]'))) mark('demo-open-' + x.getAttribute('data-open'));
      else if (t.closest('.fd-card, [data-fc]')) mark('demo-flip');
      else if (t.closest('.qz button')) mark('demo-quiz');
      else if (t.closest('[data-style], .gd-style')) mark('demo-style');
      else if (t.closest('[data-ipick], .gi-go, .gi-in')) mark('demo-image');
      else if (t.closest('[data-follow]')) mark('demo-follow');
      else if (t.closest('.gd-save')) mark('demo-save');
      return;
    }
    var a = t.closest('a[href]');
    if (!a) return;
    // links that scroll down to the demo window: the one in the answer box vs the "Try it right here" ones
    if (/^#(gd|try)$/.test(a.getAttribute('href') || '')) { mark(a.closest('.answer') ? 'click-answer-demo' : 'click-try-demo'); return; }
    if (a.classList.contains('gc-try')) mark('click-gc-word');  // 'GreenCube' in a blog post's text, linking to the site
    try {
      var u = new URL(a.getAttribute('href'), location.href), p = u.pathname.replace(/\/+$/, '');
      if (/(^|\.)stripe\.com$/.test(u.hostname)) mark('click-checkout');
      else if (/(^|\.)greencube\.app$/.test(u.hostname)) {
        if (/(^|\/)buy$/.test(p)) mark('click-buy');
        else if (/(^|\/)download$/.test(p)) mark('click-download');
        else if (/\.exe$/i.test(p)) mark('file-windows');
        else if (/\.(appimage|deb)$/i.test(p)) mark('file-linux');
        else if (/(^|\/)get(\/[ab])?$/.test(p)) mark('click-get');
      }
    } catch (e2) {}
  }, true);

  // the Local AI Index: which parts people use. Only that a control was used, never which computer or model was chosen.
  if (/^\/local-ai-index(\/|$)/.test(location.pathname)) {
    if (/[?&]pc=/.test(location.search)) setTimeout(mark, 0, 'ix-shared');  // opened from a "Copy link to this" link
    document.addEventListener('change', function (e) {
      var id = e.target && e.target.id;
      if (id === 'mixw') mark('ix-slider');
      else if (/^(dev|ram|pick|dev2|mod|gMod)$/.test(id)) mark('ix-pick');
    }, true);
    document.addEventListener('click', function (e) {
      var t = e.target && e.target.closest ? e.target : null, a = t && t.closest('a[href]');
      if (!t || t.closest('dialog')) return;
      if (a) {
        var u; try { u = new URL(a.getAttribute('href'), location.href); } catch (e3) { return; }
        if (a.hasAttribute('download')) mark('ix-data');
        else if (/^\/greencube-ai(\/|$)/i.test(u.pathname) && u.hostname === 'github.com') mark('ix-github');
        else if (u.hostname === location.hostname && u.pathname === '/') mark('ix-greencube');
        else if (/^http/.test(u.protocol) && !ours.test(u.hostname)) mark('ix-source');
      }
      else if (t.closest('#findB')) mark('ix-find');
      else if (t.closest('#copyL')) mark('ix-copy');
      else if (t.closest('#rows')) mark('ix-row');
      else if (t.closest('#best button')) mark('ix-best');
      else if (t.closest('#apps button')) mark('ix-apps');
    }, true);
  }

  function start() { depth(); setTimeout(function () { busy = false; flush(); }, 3000); }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();

/* Visit trails (privacy policy, "Our website"): the pages one visit opened, in order, how long each was on screen,
   how far down, and the moments above. No cookie and nothing stored on the device: the server turns the IP address and
   browser into a code that changes every 30 days, and never keeps the IP. Read with ~/greencube-bench/visits/visits.py. */
(function () {
  var E = 'https://gc-visits.greencube.workers.dev';
  if (!navigator.sendBeacon || !window.JSON || !window.Blob) return;
  var pv = Math.random().toString(36).slice(2, 12);
  var pg = location.hostname.replace(/^www\./, '') + (location.pathname.replace(/\/~[a-z0-9-]+$/, '').replace(/\/+$/, '') || '/');
  function send(o) { o.pv = pv; o.p = pg; try { navigator.sendBeacon(E + '/e', new Blob([JSON.stringify(o)], { type: 'text/plain' })); } catch (e) {} }
  var q = new URLSearchParams(location.search);
  send({ k: 'view', r: (document.referrer || '').slice(0, 200), q: ((q.get('via') === 'phone' ? 'via-phone ' : '') + (q.get('src') || q.get('utm_source') || '')).slice(0, 40), l: (document.documentElement.lang || '').slice(0, 8) });
  window.gcTrail = function (ev) { send({ k: 'ev', e: ev }); };
  var ms = 0, since = document.visibilityState === 'visible' ? Date.now() : 0, top = 0;
  window.addEventListener('scroll', function () {
    var h = document.documentElement.scrollHeight;
    if (h > 0) top = Math.max(top, Math.min(100, Math.round((window.scrollY + window.innerHeight) / h * 100)));
  }, { passive: true });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') { if (since) { ms += Date.now() - since; since = 0; } send({ k: 'leave', ms: ms, s: top }); }
    else since = Date.now();
  });
  if (/\/(buy|get)(\/[ab])?\/?$/.test(location.pathname)) {
    fetch(E + '/v', { credentials: 'omit' }).then(function (r) { return r.json(); }).then(function (j) { if (j && j.v) window.GC_VISIT = j.v; }).catch(function () {});
  }
})();
