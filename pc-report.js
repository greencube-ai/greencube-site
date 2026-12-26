/* The personal report on /what-you-get: what GreenCube's models do on YOUR PC, and which other models fit it.
   Runs only in the browser; nothing about the PC is sent anywhere. Every number comes from /pc-report-data.js
   (made by blog-archive/tools/pc_report.py from the Local AI Index, our own tests and data/power.json), so the
   report, the Index and the hardware pages always agree. It listens for the two-question check in tier-quiz.js
   ('tier:reveal'), shows the report in its place (Hector, 16 Dec 2026: the report first, no tier names), and reads
   the graphics card from the browser to fill in question 2. English and Spanish. */
(function () {
  var P = window.PCR, box = document.getElementById('pcr'), game = document.getElementById('game');
  if (!P || !box || !game) return;
  var es = (document.documentElement.lang || 'en').toLowerCase().indexOf('es') === 0, L = es ? 'es' : 'en';
  var READ_WPS = 5;  // words a second people read, as on the hardware pages
  // other languages bring their own words: the page sets window.PCW (i18n/i18n.py home)
  var W = window.PCW || {
    en: {
      seen: 'We read this from your browser: <b>{n}</b>. Tap it below if that is right.',
      kicker: 'Your report', h: 'GreenCube on <em>your {pc}</em>', pcNone: 'PC', ram: 'with {ram} of RAM', guessRam: 'RAM we had to guess',
      faster: '<b>{m}</b> writes about <b>{w} words a second</b> on it, {x} times faster than you read. ({t} tokens a second.)',
      same: '<b>{m}</b> writes about <b>{w} words a second</b> on it, about as fast as you read. ({t} tokens a second.)',
      slower: '<b>{m}</b> writes about <b>{w} words a second</b> on it, a bit slower than you read. ({t} tokens a second.)',
      none: 'We have no speed tests for this card yet. The Local AI Index shows everything we know about it.',
      live: '{m} at your speed', again: 'Play again',
      demo: 'Sure. Here is a plan for your week: on Monday, read chapter three and make ten flashcards from it. On Tuesday, test yourself on the flashcards and write down the three you got wrong. On Wednesday, summarise the chapter in five lines, then ask me to quiz you on it. Every answer stays on your PC.',
      ours: '<a href="{u}">Measured on a tester’s PC</a> with this card.', oursLap: '<a href="{u}">Measured on a tester’s laptop</a> like this one.',
      pub: 'Measured by others ({n} {tt}).', test1: 'test', testN: 'tests', est: 'Worked out for your PC from other tests.',
      nofit: '', nofitRam: '', unknown: '',
      buy: 'Download GreenCube free', buyUrl: '/download', index: 'Every model on your PC, in the Local AI Index', restart: 'Start again'
    },
    es: {
      seen: 'Lo leímos de tu navegador: <b>{n}</b>. Tócala abajo si es correcta.',
      kicker: 'Tu informe', h: 'GreenCube en <em>tu {pc}</em>', pcNone: 'PC', ram: 'con {ram} de RAM', guessRam: 'una RAM que tuvimos que adivinar',
      faster: '<b>{m}</b> escribe unas <b>{w} palabras por segundo</b>, {x} veces más rápido de lo que lees. ({t} tokens por segundo.)',
      same: '<b>{m}</b> escribe unas <b>{w} palabras por segundo</b>, más o menos lo que tú lees. ({t} tokens por segundo.)',
      slower: '<b>{m}</b> escribe unas <b>{w} palabras por segundo</b>, algo más lento de lo que lees. ({t} tokens por segundo.)',
      none: 'Aún no tenemos pruebas de velocidad de esta tarjeta. El Local AI Index muestra todo lo que sabemos de ella.',
      live: '{m} a tu velocidad', again: 'Otra vez',
      demo: 'Claro. Aquí tienes un plan para la semana: el lunes, lee el tema tres y haz diez tarjetas de estudio. El martes, ponte a prueba con las tarjetas y apunta las tres que fallaste. El miércoles, resume el tema en cinco líneas y pídeme que te pregunte. Todas las respuestas se quedan en tu PC.',
      ours: '<a href="{u}">Medido en el PC de un tester</a> con esta tarjeta.', oursLap: '<a href="{u}">Medido en el portátil de un tester</a> como este.',
      pub: 'Medido por otros ({n} {tt}).', test1: 'prueba', testN: 'pruebas', est: 'Calculado para tu PC a partir de otras pruebas.',
      nofit: '', nofitRam: '', unknown: '',
      buy: 'Descarga GreenCube gratis', buyUrl: '/es/download', index: 'Todos los modelos en tu PC, en el Local AI Index', restart: 'Empezar de nuevo'
    }
  }[L];
  function f(s, o) { return s.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function n(x, d) { var s = (+x).toFixed(d || 0); s = s.replace(/\B(?=(\d{3})+(?!\d))/g, es ? '.' : ','); return es ? s.replace(/\.(\d+)$/, function (m, g) { return d ? ',' + g : m; }) : s; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- the card, read from the browser (same reading as the Index and the blog checker) ---------- */
  function renderer() {
    try { var g = document.createElement('canvas').getContext('webgl'); if (!g) return '';
      var x = g.getExtension('WEBGL_debug_renderer_info'); return String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER) || ''); } catch (e) { return ''; }
  }
  function clean(r) {
    var m = r.match(/ANGLE \([^,]*,\s*([^,]+?)(?:\s*\(0x[0-9a-f]+\))?(?:\s+Direct3D.*|\s+OpenGL.*|\s+Vulkan.*)?(?:,|\)$)/i);
    return (m ? m[1] : r).replace(/\((R|TM)\)/gi, '').replace(/\s+/g, ' ').trim();
  }
  var BUILT = [[/iris.*xe/i, 'Intel Iris Xe (built in)'], [/iris/i, 'Intel Iris Plus (built in)'], [/uhd/i, 'Intel UHD Graphics (built in)'],
    [/intel.*hd graphics/i, 'Intel HD Graphics (built in)'], [/intel.*(arc )?graphics$/i, 'Intel Arc Graphics, laptop chip (built in)'],
    [/radeon.*\b(66|68)0m\b/i, 'AMD Radeon 660M / 680M (built in)'], [/radeon.*\b(76|78)0m\b/i, 'AMD Radeon 760M / 780M (built in)'],
    [/radeon.*\b(86|89)0m\b/i, 'AMD Radeon 860M / 890M (built in)'], [/radeon( tm)? graphics|vega \d+ graphics|radeon vega/i, 'AMD Radeon Vega, in a Ryzen chip (built in)']];
  function norm(s) { return ' ' + s.toLowerCase().replace(/geforce|radeon|nvidia|amd|graphics|\(r\)|\(tm\)/g, ' ').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; }
  function detect() {
    var raw = renderer(), name = clean(raw);
    if (!name || /or similar|swiftshader|basic render|llvmpipe|apple/i.test(raw)) return null;
    var lap = /laptop|mobile|max-q/i.test(name), t = norm(name), best = null, len = 0;
    Object.keys(P.cards).forEach(function (c) {
      if (/built in/.test(c)) return;
      var isL = / Laptop$/.test(c), k = norm(c.replace(/ Laptop$/, ''));
      if (isL === lap && t.indexOf(k) >= 0 && k.length > len) { best = c; len = k.length; }
    });
    if (!best) for (var i = 0; i < BUILT.length; i++) if (BUILT[i][0].test(name) && !/arc a\d|arc b\d/i.test(name)) { best = BUILT[i][1]; break; }
    return best ? { seen: name, card: best } : null;
  }
  var found = detect(), inp = document.getElementById('gpu-in'), step2 = document.getElementById('s-gpu');
  if (found && inp && step2) {
    var p = document.createElement('p'); p.className = 'pcr-seen'; p.innerHTML = '✓ ' + f(W.seen, { n: esc(found.seen) });
    step2.insertBefore(p, step2.querySelector('.finder'));
    inp.value = found.card.replace(/ \(built in\)$/, '');
    inp.dispatchEvent(new Event('input'));
  }

  /* ---------- speeds: ours, then other people's tests, then the Index's formula ---------- */
  function est(mi, di, mem) {  // the Index's own estimate, only for a model that fits whole in memory
    var m = P.mods[mi], d = P.devs[di];
    if (!m || !d || m[2] < 0.5 || m[2] + 1 > mem) return 0;
    return Math.exp(d[4] + m[3] + m[4] * Math.log(d[3] / 300));
  }
  function speed(k, mi, di, mem) {  // {t: [lo, hi], how: html} or {none: text}
    var o = P.ours[di], m = (P.meas[di] || {})[mi];
    if (k && o && o[k]) return { t: o[k], how: f(P.devs[di][2] ? W.ours : W.oursLap, { u: 'https://blog.greencube.app' + (es ? '/blog/es/' : '/blog/') + o[L] }) };
    if (m) return { t: [m[0], m[0]], how: f(W.pub, { n: m[3], tt: m[3] === 1 ? W.test1 : W.testN }) };
    var e = est(mi, di, mem);
    if (e) return { t: [e, e], how: W.est, e: 1 };
    if (P.mods[mi] && P.mods[mi][2] + 1 > mem) return { none: P.devs[di][2] ? W.nofit : W.nofitRam };
    return { none: W.unknown };
  }
  function tpsText(t) { var a = Math.round(t[0]), b = Math.round(t[1]); return a === b ? n(a) : n(a) + '–' + n(b); }
  function mid(t) { return (t[0] + t[1]) / 2; }

  /* ---------- the report ---------- */
  var timer = null;
  function type(el, text, tps) {
    clearInterval(timer);
    var cps = Math.max(2, tps * 4), i = 0, t0 = performance.now();  // a token is about four letters
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) { el.textContent = text; return; }
    el.textContent = '';
    timer = setInterval(function () {
      var want = Math.min(text.length, Math.floor((performance.now() - t0) / 1000 * cps));
      if (want > i) { i = want; el.textContent = text.slice(0, i); }
      if (i >= text.length) clearInterval(timer);
    }, 30);
  }
  function render(e) {
    var s = e.detail || {}, gb = s.gb || 8, di = null, mem, pc;
    if (s.card && P.cards[s.card] !== undefined) {
      di = P.cards[s.card]; mem = P.devs[di][2] || gb * 0.75;
      pc = s.card.replace(/ \(built in\)$/, '').replace(/^(GeForce|Radeon|AMD Radeon|NVIDIA) /, '').replace(/, laptop chip$/, '').replace(/, in a Ryzen chip$/, '');
    } else if (s.vram > 0) { mem = s.vram; pc = W.pcNone; }
    else { di = P.noCard[gb >= 16 ? '16' : '8']; mem = gb * 0.75; pc = W.pcNone; }
    var ram = s.ramUnsure || s.guessed ? W.guessRam : gb + ' GB';

    // the model to show: the biggest of GreenCube's that fits whole and writes faster than you read
    var pick = null;
    if (di !== null) ['e2b', 'e4b', '12b'].forEach(function (k) {
      var sp = speed(k, P.cube[k], di, mem);
      if (sp.t && (mid(sp.t) >= 8 || !pick)) pick = { m: P.cubeName[k], sp: sp };
    });

    var tsvg = document.querySelector('.wyg-turtle svg');
    var turtle = tsvg ? tsvg.outerHTML : '<img src="/img/turtle.svg" alt="" width="104" height="90">';  // pages without the big turtle use the small one
    var h = '<div class="pcr-in"><p class="pcr-k">' + W.kicker + '</p><h2>' + f(W.h, { pc: esc(pc) }) + '</h2><p class="pcr-ram">' + f(W.ram, { ram: ram }) + '</p>';
    if (pick) {
      var t = mid(pick.sp.t), wps = t * 0.75, x = wps / READ_WPS;
      h += '<p class="pcr-ans">' + f(x >= 1.5 ? W.faster : x >= 0.8 ? W.same : W.slower, { m: pick.m, t: tpsText(pick.sp.t), w: n(Math.round(wps)), x: n(Math.round(x)) })
        + ' <small>' + pick.sp.how + '</small></p>'
        + '<div class="pcr-say"><div class="pcr-bub"><p class="pcr-type" id="pcr-type"></p><div class="pcr-ft"><span>' + f(W.live, { m: pick.m }) + '</span>'
        + '<button type="button" class="pcr-again" id="pcr-again">' + W.again + '</button></div></div><div class="pcr-tt" aria-hidden="true">' + turtle + '</div></div>';
    } else h += '<p class="pcr-ans">' + W.none + '</p>';
    h += '<div class="pcr-go"><a class="pcr-btn y" href="' + W.buyUrl + '">' + W.buy + '</a><a class="pcr-btn w" href="/local-ai-index">' + W.index + ' &rarr;</a></div>'
      + '<button type="button" class="pcr-restart" id="pcr-restart">&larr; ' + W.restart + '</button></div>';

    box.innerHTML = h; box.hidden = false; game.style.display = 'none';
    goTo(box.closest('section:not(.pcr)') || box);
    document.getElementById('pcr-restart').addEventListener('click', function () { var a = document.getElementById('again'); if (a) a.click(); });
    if (pick) {
      var el = document.getElementById('pcr-type'), go = function () { type(el, W.demo, mid(pick.sp.t)); };
      document.getElementById('pcr-again').addEventListener('click', go);
      go();
    }
  }
  // the page moves to where the check is, wherever a page puts it (on /what-you-get that is the top; on the homepage,
  // halfway down), never to the top of the page
  function goTo(el) {
    var hd = document.querySelector('header'), y = el.getBoundingClientRect().top + window.pageYOffset - (hd ? hd.offsetHeight : 0) - 24;
    window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
  }
  document.addEventListener('tier:reveal', render);
  document.addEventListener('tier:reset', function () {
    clearInterval(timer); box.hidden = true; box.innerHTML = ''; game.style.display = '';
    goTo(game.closest('section') || game);
  });
})();
