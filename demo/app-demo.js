/* The clickable GreenCube window (/get and the home page, every language). No AI runs here: it replays example answers
   so a visitor can feel how the app works. Words come from demo/i18n/<lang>.json. Slides are the app's own drawings:
   every box, font and colour exported from the app's slide renderer in all 15 styles (demo/slides-<lang>.json).
   The pictures and the diagram are real GreenCube outputs. */
(() => {
  const root = document.getElementById('gd');
  if (!root) return;
  const RTL = document.documentElement.dir === 'rtl';  // Arabic pages: arrows turn round
  const LANGS = ['es', 'pt', 'fr', 'de', 'it', 'nl', 'pl', 'tr', 'ru', 'uk', 'ar', 'hi', 'id', 'vi', 'th', 'ja', 'ko', 'zh', 'zh-tw'];
  // on blog.greencube.app (a post's 'try it' box) the language is after /blog/ and the files load from greencube.app
  const parts = location.pathname.split('/'), seg = (parts[1] === 'blog' ? parts[2] : parts[1]) || '', lang = LANGS.includes(seg) ? seg : 'en';
  const B = /^blog\./.test(location.hostname) ? 'https://greencube.app' : '';
  const box = root.closest('.gd-home, .gd') || document;
  const SIDE = !!root.closest('[data-side-list]');  // /buy: the jobs are listed beside the window, so its front page just points there
  const $ = (s) => root.querySelector(s);
  const chat = $('.gd-chat'), input = $('.gd-input'), send = $('.gd-send'), chips = $('.gd-chips'), panel = $('.gd-panel');
  const pTitle = $('.gd-ph b'), pKind = $('.gd-ph small'), body = $('.gd-pb'), styleBtn = $('.gd-style'), styles = $('.gd-styles'), recents = $('.gd-recents');
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // the window's X starts over: it bumps the epoch, and every pause of the story that was playing then ends it (STOP)
  let epoch = 0;
  const STOP = { stop: true };
  const wait = (ms) => { const e = epoch; return new Promise((r, no) => setTimeout(() => (e === epoch ? r() : no(STOP)), ms)); };
  addEventListener('unhandledrejection', (ev) => { if (ev.reason === STOP) ev.preventDefault(); });
  const FONTS = { Georgia: 'Georgia,"Times New Roman",serif', Arial: 'Arial,Helvetica,sans-serif', 'Arial Black': '"Arial Black","Arial Bold",Arial,sans-serif',
    'Palatino Linotype': '"Palatino Linotype",Palatino,Georgia,serif', 'Trebuchet MS': '"Trebuchet MS","Segoe UI",sans-serif', Bahnschrift: 'Bahnschrift,"DIN Alternate","Segoe UI",sans-serif',
    'Segoe UI': '"Segoe UI",-apple-system,Arial,sans-serif', Consolas: 'Consolas,"SF Mono",Menlo,monospace', 'Ink Free': '"Ink Free","Segoe Print","Bradley Hand","Comic Sans MS",cursive',
    'Segoe Print': '"Segoe Print","Bradley Hand","Comic Sans MS",cursive', Impact: 'Impact,"Arial Black",sans-serif', 'Bahnschrift Condensed': '"Bahnschrift Condensed","Arial Narrow",sans-serif' };
  const PW = 10, PH = 5.625, pt = (n) => `calc(${n} * 100cqw / 720)`, X = (n) => (n / PW * 100) + '%', Y = (n) => (n / PH * 100) + '%';

  // one slide, drawn from the app's exported scene exactly like the app's own slide view
  function scene(sc, cls) {
    let h = '<div class="scn' + (cls ? ' ' + cls : '') + '" style="background:#' + sc.bg + '">';
    for (const i of sc.it) {
      const b = 'left:' + X(i.x) + ';top:' + Y(i.y) + ';width:' + X(i.w) + ';height:' + Y(i.h) + ';' + (i.rotate ? 'transform:rotate(' + i.rotate + 'deg);' : '');
      if (i.k !== 't') {
        h += '<span style="' + b + 'background:' + (i.fill ? '#' + i.fill : 'transparent') + ';opacity:' + (i.opacity ?? 1) + ';border-radius:' +
          (i.k === 'e' ? '50%' : i.radius ? pt(i.radius * 72) : '0') + ';' + (i.ol ? 'box-shadow:inset 0 0 0 ' + pt(i.ol[0]) + ' #' + i.ol[1] + ';' : '') + '"></span>';
        continue;
      }
      const lines = (i.l || []).filter((x) => x.trim());
      h += '<div style="' + b + 'display:flex;flex-direction:column;justify-content:' + (i.valign === 'middle' ? 'center' : i.valign === 'bottom' ? 'flex-end' : 'flex-start') +
        ';font-family:' + (FONTS[i.font] || i.font).replace(/"/g, "'") + ';font-size:' + pt(i.size) + ';font-weight:' + (i.bold ? 700 : 400) + ';font-style:' + (i.italic ? 'italic' : 'normal') +
        ';color:#' + i.color + ';text-align:' + (i.align || 'left') + ';' + (i.spacing ? 'letter-spacing:' + pt(i.spacing) + ';' : '') + 'line-height:' + 1.2 * (i.lineSpacing || 1) + ';overflow-wrap:break-word">';
      lines.forEach((ln, n) => {
        h += '<div style="' + (n < lines.length - 1 && i.gap ? 'margin-bottom:' + pt(i.gap) + ';' : '') + (i.bullet ? 'padding-left:' + pt(i.size * 1.4) + ';text-indent:calc(-1 * ' + pt(i.size * 1.4) + ');' : '') + '">' +
          (i.bullet ? '<span style="display:inline-block;width:' + pt(i.size * 1.4) + ';text-indent:0">' + esc(i.bullet) + '</span>' : '') + esc(ln) + '</div>';
      });
      h += '</div>';
    }
    return h + '</div>';
  }

  let T = null, U = null, JOBS = null;
  // The app version on the download page. A story marked from/until a version shows only when it is true for the
  // app people get today, so the demo never shows a feature before it ships. Set it the day a new version goes out.
  // ?ships=0.1.57 on the page previews the next version's stories
  const SHIPS = (/[?&]ships=([\d.]+)/.exec(location.search) || [])[1] || '0.1.56';
  const atLeast = (v, w) => { const a = v.split('.').map(Number), b = w.split('.').map(Number); for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] > b[i]; return true; };
  const ICON = { slides: '🖼️', quiz: '❓', cards: '🃏' }, AGENT = ['tidy', 'mail', 'subs'], IMG_FILES = ['09', '01', '02', '03', '05', '08', '10', '12'];
  let picked = false, busy = false, job = 'slides', style = 'notebook', deckName = 'full', deckCard = null, theme = 'wisteria', started = false, typer = null, data = null, ready = null;
  const paraDecks = (d) => { for (const k of Object.keys(d.decks)) if (k.startsWith('full|')) d.decks['para' + k.slice(4)] = d.decks[k].map((sc) => Object.assign({}, sc, { it: sc.it.map((i) => {
    if (i.k !== 't' || !i.bullet || !i.l || i.l.length < 2) return i; const c = Object.assign({}, i, { l: [i.l.join(' ')] }); delete c.bullet; return c; }) })); return d; };
  const loadData = () => data || (data = fetch(B + '/demo/slides-' + lang + '.json').then((r) => r.json()).then(paraDecks));
  const deck = async () => (await loadData()).decks[deckName + '|' + theme + '|' + style] || [];

  function typeInto(text) {
    clearInterval(typer); let i = 0; input.classList.remove('ph');
    typer = setInterval(() => { i++; input.innerHTML = esc(text.slice(0, i)) + '<span class="cur"></span>'; if (i >= text.length) clearInterval(typer); }, 24);
  }
  function choose(k) { job = k; chips.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.job === k))); typeInto(T.jobs[k].prompt); }
  function bubble(cls, html) { const d = document.createElement('div'); d.className = 'gd-msg ' + cls; d.innerHTML = html; chat.appendChild(d); chat.scrollTop = chat.scrollHeight; return d; }
  // answers type out like the app streaming them: text word by word (CJK two characters at a time), cards and pictures
  // pop in when the text reaches them. Quick on purpose (~45 words a second); off for people who ask for less motion.
  const STILL = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const BLOCKS = '.gd-card, .gd-note, .gd-plan, .gd-fig, .gd-draft, .gd-inbox, .gd-ag';
  async function stream(el) {
    const steps = [];
    (function walk(n) { for (const c of [...n.childNodes]) {
      if (c.nodeType === 3) { if (c.textContent.trim()) steps.push(c); } else if (c.nodeType === 1) { if (c.matches(BLOCKS)) steps.push(c); else walk(c); }
    } })(el);
    const text = new Map();
    steps.forEach((s) => { if (s.nodeType === 3) { text.set(s, s.textContent); s.textContent = ''; } else s.classList.add('gd-wait'); });
    for (const s of steps) {
      if (s.nodeType === 3) {
        const t = text.get(s), bits = /\s/.test(t.trim()) ? t.match(/\S+\s*|\s+/g) : t.match(/[\s\S]{1,2}/gu);
        let out = '';
        for (const b of bits) { out += b; s.textContent = out; chat.scrollTop = chat.scrollHeight; await wait(22); }
      } else { s.classList.remove('gd-wait'); s.classList.add('gd-popin'); chat.scrollTop = chat.scrollHeight; await wait(180); }
    }
  }
  async function reply(html, ms) {
    const d = bubble('a', '<span class="gd-dots"><i></i><i></i><i></i></span>');
    await wait(Math.min(ms || 1100, 750)); d.innerHTML = html;
    if (!STILL) await stream(d);
    chat.scrollTop = chat.scrollHeight; return d;
  }
  // the agent jobs, drawn: files that fly into folders, an inbox with faces
  // line icons like the app (no emoji, no colours): the kinds of file, a folder, an open folder, undo
  const FT = ['<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/></svg>', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/></svg>', '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M7 4v16M17 4v16M2 9h5M2 15h5M17 9h5M17 15h5"/></svg>', '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="3" width="20" height="5" rx="1"/><path d="M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"/><path d="M10 12h4"/></svg>'], FOLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>', FOPEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 14 1.5-2.9A2 2 0 0 1 9.24 10H20a2 2 0 0 1 1.94 2.5l-1.54 6a2 2 0 0 1-1.95 1.5H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.69.9l.81 1.2a2 2 0 0 0 1.67.9H18a2 2 0 0 1 2 2v2"/></svg>', UNDO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></svg>', PILE = [0, 1, 0, 2, 0, 1, 3, 0, 4, 1, 0, 2, 4, 0, 1, 0];
  const AV = ['#C9D8B4', '#C3D3F2', '#FBC3A6'];
  const planHtml = (J, head, counts) => '<div class="gd-plan"><div class="gp-h">' + FOPEN + ' ' + esc(head || J.head) + '</div>' +
    '<div class="gp-pile" aria-hidden="true">' + PILE.map((f) => '<span class="gp-file" data-f="' + f + '">' + FT[f] + '</span>').join('') + '</div>' +
    '<div class="gp-folders">' + J.rows.map(([a, n], i) => '<div class="gp-f"><span class="gp-fi" aria-hidden="true">' + FOLD + '</span><b>' + esc(a) + '</b><i>' + (counts ? counts[i] : n) + '</i></div>').join('') + '</div>' +
    '<div class="gp-acts"><button type="button" class="gp-go" data-agent="tidy-go">' + FOPEN + esc(J.go) + '</button><button type="button" class="gp-no" data-agent="tidy-no">' + esc(J.cancel) + '</button></div></div>';
  const initials = (a) => { const w = a.split(/[\s,，、（(]+/).filter(Boolean); return /^[A-Za-zÀ-ÿ]/.test(w[0]) ? w.slice(0, 2).map((x) => x[0]).join('').toUpperCase() : [...w[0]][0]; };
  const inboxHtml = (J) => '<div class="gd-inbox">' + J.items.map(([a, b], i) => '<div class="gx-row"><span class="gx-av" style="--c:' + AV[i % 3] + '">' + esc(initials(a)) + '</span><div><b>' + esc(a) + '</b><p>' + esc(b) + '</p></div></div>').join('') + '</div>';
  async function fly(plan, back) {
    const files = [...plan.querySelectorAll('.gp-file')], folders = [...plan.querySelectorAll('.gp-f')];
    files.forEach((el, i) => {
      el.style.transitionDelay = (STILL ? 0 : i * 45) + 'ms';
      if (back) { el.style.transform = ''; el.style.opacity = ''; return; }
      const t = folders[+el.dataset.f].getBoundingClientRect(), s = el.getBoundingClientRect();
      el.style.transform = 'translate(' + (t.left + t.width / 2 - s.left - s.width / 2) + 'px,' + (t.top + t.height / 2 - s.top - s.height / 2) + 'px) scale(.35)';
      el.style.opacity = '0';
    });
    folders.forEach((f) => f.classList.remove('got'));
    await wait(STILL ? 50 : files.length * 45 + 700);
    if (!back) folders.forEach((f, i) => setTimeout(() => f.classList.add('got'), i * 60));
  }
  const FOLLOW_IDS = ['short', 'night', 'chalkboard'];
  function followChips() {
    const used = root.dataset.used || '', list = FOLLOW_IDS.map((v, i) => [T.jobs.slides.follow[i], v]).filter(([, v]) => !used.includes(v));
    if (!list.length) return;
    const f = document.createElement('div'); f.className = 'gd-follow';
    f.innerHTML = list.map(([t, v]) => '<button type="button" data-follow="' + v + '">' + esc(t) + '</button>').join('');
    chat.appendChild(f); chat.scrollTop = chat.scrollHeight;
  }
  const cardHtml = (k) => '<button class="gd-card" type="button" data-open="' + k + '"' + (k === 'slides' ? ' data-deck="' + deckName + '|' + theme + '|' + style + '"' : '') + '><span class="ic" aria-hidden="true">' + ICON[k] + '</span><span><small>' + esc(U.kinds[k]) + '</small><b>' + esc(T.jobs[k].title) +
    '</b><em>' + esc(U.metas[k]) + '</em></span><span class="open">' + esc(U.open) + '</span></button><div class="gd-note">' + esc(U.ai_note) + '</div>';

  async function run(k) {
    if (busy) return; busy = true; send.disabled = true; picked = false;
    if (panel.classList.contains('on')) { panel.classList.remove('on'); styles.classList.remove('on'); await wait(STILL ? 0 : 360); }  // close the open card first, then the next job
    chat.querySelectorAll('.gd-follow').forEach((f) => f.remove());  // the last job's next steps go: one job at a time
    root.querySelector('.gd-click')?.remove();
    if (!started) { started = true; const h = $('.gd-hello'); if (h) h.remove(); }
    const J = T.jobs[k];
    bubble('u', '<span>' + esc(J.prompt) + '</span>');
    input.innerHTML = esc(U.placeholder); input.classList.add('ph'); clearInterval(typer);
    const r = document.createElement('div'); r.className = 'gd-r on'; r.textContent = J.recent; r.dataset.done = k;
    recents.querySelectorAll('.gd-r').forEach((x) => x.classList.remove('on')); recents.prepend(r);
    showView('chat'); if (!AGENT.includes(k)) addArt(k); else panel.classList.remove('on');
    if (k === 'slides') { deckName = 'full'; theme = 'wisteria'; style = 'notebook'; delete root.dataset.used; await loadData(); }
    if (k === 'tidy') {
      // the agent tidies a folder: a plan first, nothing moves until the click, Undo puts it all back (like the app)
      await reply('<div>' + esc(J.say) + '</div>' + planHtml(J), 1300);
    } else if (k === 'subs') {
      await reply('<div>' + esc(J.say) + '</div>' + subsHtml(J), 1300);
      stepChips([['subs-stop', J.more]]);
    } else if (k === 'mail') {
      // the agent reads the inbox and sums it up; a reply is only a draft until Send
      await reply('<div>' + esc(J.say) + '</div>' + inboxHtml(J), 1400);
      stepChips([['mail-reply', J.follow]]);
    } else if (k === 'diagram') {
      await reply('<div>' + esc(J.intro) + '</div><ul class="gd-ul">' + J.parts.map(([a, b]) => '<li><b>' + esc(a) + ':</b> ' + esc(b) + '</li>').join('') + '</ul>' +
        '<figure class="gd-fig"><img src="' + B + '/demo/plant-cell.webp" width="782" height="478" alt="' + esc(J.alt) + '" loading="lazy"/><figcaption>' + esc(J.caption) + '</figcaption></figure>', 1300);
      if (J.more) stepChips([['diagram-more', J.more]]);
    } else {
      await reply('<div>' + esc(J.say) + '</div>' + cardHtml(k));  // the card waits in the chat: the visitor opens it (Hector 21 Nov: no auto-open)
    }
    if (k === 'slides') followChips();
    if (!AGENT.includes(k)) offerNext(k);
    busy = false; send.disabled = false;
    // linear (Hector 21 Nov): stay on this job; its own next steps sit under the answer, other jobs only by the buttons or the list
    renderChips();
  }
  // tours: agent / make / images, each with its own buttons
  const TRACKS = { agent: ['tidy', 'mail', 'subs'], make: ['slides', 'quiz', 'cards', 'diagram'], images: [] };
  const CHIP_IC = { subs: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/></svg>', slides: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/></svg>', quiz: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M9.3 9.2a2.8 2.8 0 0 1 5.4 1c0 1.9-2.7 2.4-2.7 4"/><path d="M12 17.4h.01"/></svg>', cards: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="14" height="14" rx="2"/><path d="M7 6V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-2"/></svg>', diagram: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><path d="M6.5 10v4a2 2 0 0 0 2 2H14"/></svg>', tidy: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="m9 13 2 2 4-4"/></svg>', mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>' };
  let track = null;
  function renderChips() {
    const left = (l) => l.filter((k) => T.jobs[k] && !root.querySelector('.gd-r[data-done="' + k + '"]'));
    const mine = left(TRACKS[track] || JOBS);
    chips.innerHTML = (mine.length ? mine : left(JOBS)).map((k) => '<button type="button" data-job="' + k + '">' + CHIP_IC[k] + '<span>' + esc(U.chips[k]) + '</span></button>').join('');
  }
  function showTour() { const t = root.querySelector('.gd-tour'); if (!t) return; t.classList.add('on'); root.classList.add('touring'); panel.classList.remove('on'); }
  function leaveTour(k) { const t = root.querySelector('.gd-tour'); if (t) t.classList.remove('on'); root.classList.remove('touring'); track = k; renderChips(); }
  function pickTour(k) {
    leaveTour(k);
    if (k === 'images') { showView('images'); return; }
    showView('chat'); picked = false;
    const pool = TRACKS[k], nx = pool.find((x) => !root.querySelector('.gd-r[data-done="' + x + '"]')) || pool[0];
    choose(nx);
  }
  // one path through every section (Hector 22 Nov): each job ends by offering the next one, in this order
  const ORDER = ['tidy', 'mail', 'subs', 'images', 'slides', 'diagram', 'cards'];
  const isDone = (n) => n === 'images' ? !!root.dataset.drew : !!root.querySelector('.gd-r[data-done="' + n + '"]');
  const has = (n) => n === 'images' ? !!(T.images && T.images.length) : !!T.jobs[n];
  function nextOf(k) { const i = ORDER.indexOf(ORDER.includes(k) ? k : 'cards'); return ORDER.slice(i + 1).find((n) => has(n) && !isDone(n)) || null; }
  const nextLabel = (n) => n === 'images' ? (U.next_images || T.images[0][1]) : T.jobs[n].prompt;
  function offerNext(k) { if (P) { personaNext(); return; } const n = nextOf(k); if (n) stepChips([['next-' + n, nextLabel(n)]]); }
  // personas (home, Hector 22 Nov): three short stories, one straight line of steps each, one button at a time.
  // Emails show in full. Real jobs only; texts are example answers (pictures and the diagram are real GreenCube outputs).
  let P = null, BACKUP = null;
  const mailHtml = (m) => '<div class="gd-mail"><div class="gm-h"><span class="gx-av" style="--c:' + (m.c || '#C3D3F2') + '">' + esc(initials(m.from)) + '</span><div><b>' + esc(m.from) + '</b><small>' + esc(m.when || '') + '</small></div></div>' +
    '<div class="gm-s">' + esc(m.subject) + '</div><p>' + esc(m.body) + '</p></div>';
  function blockHtml(b) {
    if (!b) return '';
    if (b.type === 'list') return '<div class="gd-inbox">' + b.items.map((m, i) => '<div class="gx-row"><span class="gx-av" style="--c:' + AV[i % 3] + '">' + esc(initials(m[0])) + '</span><div><b>' + esc(m[0]) + '</b><p>' + esc(m[1]) + '</p></div></div>').join('') + '</div>';
    if (b.type === 'mail') return mailHtml(b);
    if (b.type === 'deck') return cardHtml('slides');
    if (b.type === 'cards' || b.type === 'quiz') return cardHtml(b.type);
    if (b.type === 'diagram') { const J = T.jobs.diagram; return '<figure class="gd-fig"><img src="' + B + '/demo/plant-cell.webp" width="782" height="478" alt="' + esc(J.alt) + '" loading="lazy"/><figcaption>' + esc(J.caption) + '</figcaption></figure>'; }
    if (b.type === 'draft') return '<div class="gd-draft"><div class="gm-to">' + esc(b.to) + '</div><div class="gm-sub">' + esc(b.subject) + '</div><p>' + esc(b.body) + '</p><div class="gp-acts"><button type="button" class="gp-go" data-agent="mail-send">' + esc(T.jobs.mail.send) + ' ↑</button></div></div>';
    if (b.type === 'plan') return planHtml(T.jobs.tidy);
    if (b.type === 'found') return '<div class="gd-inbox gd-found">' + b.files.map(([n, where]) => '<div class="gx-row"><span class="gf-ic"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z\"/><path d=\"M14 2v6h6\"/></svg></span><div><b>' + esc(n) + '</b><p>' + esc(where) + '</p></div><button type="button" class="gf-show" data-agent="show-folder" data-where="' + esc(where) + '">' + esc(U.show_folder || 'Show in folder') + '</button></div>').join('') + (b.more ? '<div class="gf-more">' + esc(b.more) + '</div>' : '') + '</div>';
    if (b.type === 'subs') return subsHtml(T.jobs.subs);
    if (b.type === 'term') return '<div class="gd-term" dir="ltr"><div class="gtm-bar"><i></i><i></i><i></i><span>' + esc(b.title || 'Terminal') + '</span></div><div class="gtm-body">' + b.lines.map(([k, t]) => '<div class="gtm-' + k + '">' + esc(t) + '</div>').join('') + '</div></div>';
    if (b.type === 'image') return '<figure class="gd-fig gd-pic"><img src="' + B + '/demo/' + b.src + '" width="512" height="512" alt="' + esc(b.alt || '') + '" loading="lazy"/></figure>';
    return '';
  }
  // the coder's Code screen, as in the app: pick an agent, GreenCube sets it up, and the agent runs full size in the
  // terminal. The terminal plays back real screens of OpenCode 2.5.1 and Pi 1.10.0 (demo/agents/<id>.json) working on a
  // small real project: the files really change, the tests and git really run. In this recording the model's words come
  // from a script, like the rest of this demo; long waits are shortened, and say so.
  let C = null;  // filled by dress() once the page's words are in
  const C_EN = { title: 'Use your favourite coding agent with your model.', sub: 'Which one is yours? GreenCube sets it up in the terminal and runs {model} for it, on this PC.',
    installed: 'Installed', folder: 'Project folder', change: 'Change', setting: 'Setting you up in the terminal with {model}\u2026', connecting: 'Loading the model and connecting {agent} to it.',
    change_agent: 'Change agent', change_folder: 'Change folder', fun: 'Have fun coding.', runs: '{agent} runs on {model}, on this PC.', back: 'Back',
    byo_text: 'Point any app that talks to an OpenAI-style server at GreenCube. It runs {model} on this PC, and only apps on this PC can reach it.',
    open_terminal: 'Open a terminal', sped: 'Sped up 2.5\u00d7', nav: 'Code',
    // the recorded session is one working morning in three tasks; the replay stops before each, and its button carries on
    tasks: { fix: 'The tests fail. Find the bug and fix it', feature: 'Add coupon codes, with a test', commit: 'Commit the work' } };
  const MODEL = 'Cube 4B', FOLDER = 'shop';
  const fill = (t, v) => t.replace(/\{(\w+)\}/g, (m, k) => (k in v ? v[k] : m));
  const TOOLS = () => ((U.personas || []).find((p) => p.id === 'coder')?.steps.find((x) => x.pick)?.pick) || [];
  const TERM_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="m7.5 9.5 3 2.5-3 2.5M12.5 15h4"/></svg>';
  const PLUG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 2v5M15 2v5M6 7h12v4a6 6 0 0 1-12 0zM12 17v5"/></svg>';
  let codeEl = null, codeStep = -1;
  async function typeText(el, text, ms = 55) { if (STILL) { el.textContent = text; return; } for (let i = el.textContent.length + 1; i <= text.length; i++) { el.textContent = text.slice(0, i); await wait(ms); } }
  function codeView() {
    if (codeEl) return codeEl;
    codeEl = document.createElement('div'); codeEl.className = 'gd-view gd-code'; codeEl.hidden = true;
    root.querySelector('.gd-main').appendChild(codeEl);
    codeEl.addEventListener('click', (e) => {
      const card = e.target.closest('[data-code]'); if (card) { codeRun(card.dataset.code); return; }
      if (e.target.closest('.gc-again')) { codePick(); return; }
      if (e.target.closest('.gc-open')) { codeTerminal(TOOLS().find((t) => t.id === 'byo')); return; }
      if (e.target.closest('[data-agent]')) showView('chat');  // the window's own handler then runs the step, in the chat
    });
    return codeEl;
  }
  function codePick(n) {
    if (n !== undefined) codeStep = n;
    const v = codeView(); epoch++; busy = false;
    v.innerHTML = '<div class="gc-pick"><h3>' + esc(C.title) + '</h3><p>' + esc(fill(C.sub, { model: MODEL })) + '</p><div class="gc-cards">' +
      TOOLS().map((t) => t.id === 'byo'
        ? '<button type="button" class="gc-card gc-byo" data-code="byo"><b>' + PLUG_SVG + esc(t.name) + '</b><span>' + esc(t.blurb || '') + '</span></button>'
        : '<button type="button" class="gc-card" data-code="' + esc(t.id) + '"><span class="gc-top"><b>' + esc(t.name) + '</b><small>' + esc(C.installed) + '</small></span><span>' + esc(t.blurb || '') + '</span></button>').join('') +
      '</div><p class="gc-folder">' + esc(C.folder) + ': <b>~\\' + FOLDER + '</b> <span class="gc-link">' + esc(C.change) + '</span></p></div>';
    showView('code');
  }
  async function codeRun(id) {
    const tool = TOOLS().find((t) => t.id === id); if (!tool || busy) return;
    busy = true; if (P) P.tool = tool;
    const v = codeView();
    if (id === 'byo') {
      v.innerHTML = '<div class="gc-pick gc-byo-pg"><button type="button" class="gc-again gc-back">\u2190 ' + esc(C.back) + '</button><h3>' + esc(tool.name) + '</h3><p>' + esc(fill(C.byo_text, { model: MODEL })) + '</p>' +
        '<div class="gc-rows">' + (tool.byo || []).map(([k, val]) => '<div><span>' + esc(k) + '</span><code>' + esc(val) + '</code></div>').join('') + '</div>' +
        '<button type="button" class="gc-open">' + TERM_SVG + esc(C.open_terminal) + '</button></div>';
      busy = false; return;
    }
    v.innerHTML = '<div class="gc-setup"><span class="gc-spin" aria-hidden="true"></span><h3>' + esc(fill(C.setting, { model: MODEL })) + '</h3><p>' + esc(fill(C.connecting, { agent: tool.name })) + '</p></div>';
    const data = fetch(B + '/demo/agents/' + id + '.json').then((r) => (r.ok ? r.json() : null)).catch(() => null);  // no recording: plain terminal, never a hang
    await wait(STILL ? 0 : 2200);
    await codeTerminal(tool, await data);
  }
  async function codeTerminal(tool, R) {
    const v = codeView(); busy = true;
    v.innerHTML = '<div class="gc-term"><div class="gc-bar">' + TERM_SVG + '<b>' + esc(tool.id === 'byo' ? (U.terminal || 'Terminal') : tool.name) + '</b><span>\u00b7 ' + MODEL + ' \u00b7 ' + FOLDER + '</span>' +
      '<button type="button" class="gc-again">' + esc(C.change_agent) + '</button><button type="button" aria-disabled="true">' + esc(C.change_folder) + '</button></div>' +
      (tool.id === 'byo' ? '' : '<div class="gc-fun"><b>' + esc(C.fun) + '</b> ' + esc(fill(C.runs, { agent: tool.name, model: MODEL })) + '</div>') +
      '<div class="gc-screen"><div class="gc-tty" dir="ltr"></div><span class="gc-fast" hidden>\u25b8\u25b8 ' + esc(C.sped) + '</span></div><div class="gc-next"></div></div>';
    const tty = v.querySelector('.gc-tty'), fast = v.querySelector('.gc-fast');
    const ps = 'PS C:\\Users\\you\\' + FOLDER + '> ';
    tty.innerHTML = '<div><span class="gc-ps"></span><i class="ag-cur"></i></div>';
    const line = tty.querySelector('.gc-ps');
    line.textContent = ps;
    if (!R) { busy = false; return; }
    await wait(STILL ? 0 : 500);
    await typeText(line, ps + tool.cmd, 37); await wait(STILL ? 0 : 450);
    // the recorded screens: a style table, then frames that each change a few rows
    if (!document.getElementById('gc-css-' + tool.id)) {
      const st = document.createElement('style'); st.id = 'gc-css-' + tool.id;
      st.textContent = Object.entries(R.css).map(([k, c]) => '.gc-tty-' + tool.id + ' i.' + k + '{' + c + '}').join('');
      document.head.appendChild(st);
    }
    tty.className = 'gc-tty gc-tty-' + tool.id; tty.style.setProperty('--cols', R.cols);
    tty.innerHTML = '<div></div>'.repeat(R.rows);
    fitTty(tty, R);
    const rows = tty.children, next = v.querySelector('.gc-next'), my = epoch, PLAY = 2.5;  // the recording runs 2.5x faster than it happened, and the typed messages 50% faster again
    for (const f of R.frames) {
      const task = f.m && C.tasks && C.tasks[f.m];
      if (task) {  // the next task waits for a click (or Enter), like the other stories' next steps
        fast.hidden = true; busy = false;
        next.innerHTML = '<div class="gd-follow"><button type="button" class="gc-task">' + esc(task) + '</button></div>';
        await new Promise((go) => next.querySelector('.gc-task').addEventListener('click', go, { once: true }));
        if (epoch !== my) return;
        next.innerHTML = ''; busy = true;
      }
      if (!STILL) { fast.hidden = false; await wait(f.d / (f.k ? PLAY * 1.5 : PLAY)); }
      for (const i in f.l) rows[i].innerHTML = f.l[i];
    }
    fast.hidden = true; busy = false;
    if (P && codeStep >= 0) { P.n = codeStep; personaNext(); }
  }
  // the recorded screen fills the terminal: the font is sized so all its columns and rows fit, whatever the window,
  // and the space around it takes the agent's own background
  function fitTty(tty, R) {
    const scr = tty.parentElement;
    const bgs = {}; Object.values(R.css).forEach((c) => { const m = /background:(#[0-9a-f]{6})/i.exec(c); if (m) bgs[m[1]] = (bgs[m[1]] || 0) + 1; });
    const top = Object.entries(bgs).sort((a, b) => b[1] - a[1])[0]; scr.style.background = top && top[1] >= 3 ? top[0] : '';
    const fit = () => {
      if (!tty.isConnected) return;
      const p = document.createElement('span'); p.textContent = 'M'.repeat(40); p.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;font-size:100px';
      tty.appendChild(p); const cw = p.getBoundingClientRect().width / 4000; p.remove();
      const w = scr.clientWidth - 20, h = scr.clientHeight - 14;
      if (w > 0 && h > 0 && cw > 0) tty.style.fontSize = Math.max(6, Math.min(w / (R.cols * cw), h / (R.rows * 1.2))) + 'px';
    };
    fit();
    if (window.ResizeObserver) { const ro = new ResizeObserver(() => { if (!tty.isConnected) ro.disconnect(); else fit(); }); ro.observe(scr); }
  }
  async function pStep(n) {
    const s0 = P && P.steps[n]; if (!s0 || busy) return;
    busy = true; P.n = n;
    // the coder's story: after the tool is picked, {tool} and {cmd} fill in everywhere
    const s = P.tool ? JSON.parse(JSON.stringify(s0).split('{tool}').join(P.tool.name).split('{cmd}').join(P.tool.cmd)) : s0;
    const b = s.block || {};
    // the deck: paragraphs first, bullet points when asked for less text; flashcards and quiz with this story's content
    if (b.type === 'deck') { deckName = b.deck || 'para'; if (b.fresh) { theme = 'wisteria'; style = 'notebook'; delete root.dataset.used; } await loadData(); addArt('slides'); }
    if (b.type === 'cards') { T.cards = b.cards; T.jobs.cards = Object.assign({}, T.jobs.cards, { title: b.title }); addArt('cards'); }
    if (b.type === 'quiz') { T.quiz = b.quiz; T.jobs.quiz = Object.assign({}, T.jobs.quiz, { title: b.title }); addArt('quiz'); }
    const open = panel.classList.contains('on');
    if (open && b.type !== 'deck') { panel.classList.remove('on'); styles.classList.remove('on'); await wait(STILL ? 0 : 360); }
    chat.querySelectorAll('.gd-follow').forEach((f) => f.remove());
    bubble('u', '<span>' + esc(s.u) + '</span>');
    const d = await reply('<div>' + esc(s.say) + '</div>' + blockHtml(b) + (s.after ? '<div class="gd-after">' + esc(s.after) + '</div>' : ''), 1100);
    if (b.type === 'deck') { deckCard = [...chat.querySelectorAll('[data-deck]')].pop() || null; if (open) await openCard('slides'); }
    if (b.type === 'subs') stepChips([['subs-stop', T.jobs.subs.more]]);
    busy = false;
    if (!s.wait) personaNext();
  }
  function personaNext() {
    if (!P) return;
    const n = P.n + 1;
    const s = P.steps[n];
    if (s && s.pick) { const my = P; wait(STILL ? 0 : 4000).then(() => { if (P === my) codePick(n); }).catch(() => {}); }  // picked on the Code screen, as in the app, once the reply above it has been read
    else if (s) stepChips([['ps-' + n, s.u]]);
    else { P = null; if (U.personas_again) stepChips([['ps-again', U.personas_again]]); }
  }
  async function pickPersona(id) {
    const p = (U.personas || []).find((x) => x.id === id); if (!p || busy) return;
    if (!BACKUP) BACKUP = { cards: T.cards, quiz: T.quiz, jc: T.jobs.cards, jq: T.jobs.quiz };
    Object.assign(T, { cards: BACKUP.cards, quiz: BACKUP.quiz }); T.jobs.cards = BACKUP.jc; T.jobs.quiz = BACKUP.jq;
    epoch++; clearInterval(typer); clearInterval(imgTyper); drawing = false;  // whatever the last story was still doing stops
    leaveTour(null); showView('chat'); AG_DONE.clear(); P = { id, steps: p.steps, n: -1 };
    clearPanel(); chat.innerHTML = ''; started = true;  // a new story: blank chat, and no deck left over from the last one
    const r = document.createElement('div'); r.className = 'gd-r on'; r.textContent = p.recent; recents.querySelectorAll('.gd-r').forEach((x) => x.classList.remove('on')); recents.prepend(r);
    pStep(0);
  }
  // agent: the next step inside the same job, offered as buttons under the answer
  const AG_DONE = new Set();
  function stepChips(list) {
    list = list.filter(([a]) => !AG_DONE.has(a)); if (!list.length) return;
    const f = document.createElement('div'); f.className = 'gd-follow';
    f.innerHTML = list.map(([a, t]) => '<button type="button" data-agent="' + a + '">' + esc(t) + '</button>').join('');
    const onCode = codeEl && !codeEl.hidden && codeEl.querySelector('.gc-next');
    if (onCode) { onCode.innerHTML = ''; onCode.appendChild(f); return; }
    chat.appendChild(f); chat.scrollTop = chat.scrollHeight;
  }
  const SUBS_C = ['#FBC3A6', '#C3D3F2', '#F9DD5E', '#C9D8B4'];
  const subsHtml = (J) => '<div class="gd-inbox gd-subs">' + J.rows.map(([n, price, via], i) => '<div class="gx-row"><span class="gx-av" style="--c:' + SUBS_C[i % 4] + '">' + esc(n[0]) + '</span><div><b>' + esc(n) + '</b><p>' + esc(via) + '</p></div><span class="gs-p">' + esc(price) + '</span></div>').join('') +
    '<div class="gs-tot"><span>' + esc(J.total_label) + '</span><b>' + esc(J.total) + '</b></div><p class="gs-note">' + esc(J.note) + '</p></div>';
  const NEWS = [['DealFinder Weekly', 12, '#FBC3A6'], ['GameZone News', 8, '#C3D3F2'], ['StyleBox Picks', 7, '#F9DD5E'], ['AppTips Daily', 4, '#C9D8B4']];
  const newsHtml = (M) => '<div class="gd-inbox gd-news">' + NEWS.map(([n, c, col]) => '<div class="gx-row"><span class="gx-av" style="--c:' + col + '">' + n[0] + '</span><div><b>' + n + '</b><p>✉ ' + c + '</p></div></div>').join('') +
    '<div class="gp-acts"><button type="button" class="gp-go" data-agent="unsub-go">' + esc(M.unsub_go) + '</button></div></div>';
  async function agentAct(a, btn) {
    if (a === 'show-folder') { btn.textContent = (U.shown_folder || 'Opened {where} in File Explorer').replace('{where}', btn.dataset.where.split(' › ').pop()); btn.disabled = true; btn.classList.add('done'); return; }
    if (a === 'ps-again') { AG_DONE.delete(a); (btn.closest('.gd-follow') || btn).remove(); showTour(); return; }
    if (a.startsWith('ps-')) { const n = +a.slice(3); AG_DONE.add(a); (btn.closest('.gd-follow') || btn).remove(); pStep(n); return; }
    if (a.startsWith('next-')) {
      // the next section: on /buy and /get the list beside the window marks it too
      const k = a.slice(5); if (busy) return; AG_DONE.add(a); (btn.closest('.gd-follow') || btn).remove();
      const row = document.querySelector('[data-side-list] [data-demo="' + k + '"]'); if (row) row.click(); else fromCard(k);
      return;
    }
    if (a === 'subs-cancel') {
      const S = T.jobs.subs, box = btn.closest('.gp-acts');
      box.innerHTML = '<span class="gp-ok">✓ ' + esc(S.cancelled) + '</span>';
      offerNext('subs'); chat.scrollTop = chat.scrollHeight; return;
    }
    if (a === 'diagram-more') {
      const D = T.jobs.diagram; if (busy) return; busy = true; AG_DONE.add(a); btn.parentElement.remove();
      bubble('u', '<span>' + esc(D.more) + '</span>');
      await reply('<div>' + esc(D.more_say) + '</div><figure class="gd-fig"><img src="' + B + '/demo/volcano.webp" width="780" height="396" alt="' + esc(D.more_alt) + '" loading="lazy"/><figcaption>' + esc(D.caption) + '</figcaption></figure>', 1300);
      busy = false; return;
    }
    const J = T.jobs.tidy, M = T.jobs.mail, acts = btn.closest('.gp-acts'), plan = btn.closest('.gd-plan');
    if (a === 'tidy-go') {
      acts.innerHTML = '<span class="gp-busy">' + esc(J.moving) + '</span><span class="gp-bar"><i></i></span>';
      await fly(plan, false);
      acts.innerHTML = '<span class="gp-ok">✓ ' + esc(J.done) + '</span><button type="button" class="gp-no" data-agent="tidy-undo">' + UNDO + esc(J.undo) + '</button>';
      offerNext('tidy');
    } else if (a === 'go-mail') {
      // the next section, in the chat: on /buy the list marks 'Handle your email' too
      if (busy) return; AG_DONE.add(a); btn.parentElement.remove();
      const row = document.querySelector('[data-side-list] [data-demo="mail"]'); if (row) row.click(); else run('mail');
      return;
    } else if (a === 'mail-unsub') {
      if (busy) return; busy = true; AG_DONE.add(a); btn.parentElement.remove();
      bubble('u', '<span>' + esc(M.more) + '</span>');
      await reply('<div>' + esc(M.unsub_say) + '</div>' + newsHtml(M), 1200);
      busy = false;
    } else if (a === 'unsub-go') {
      btn.closest('.gd-news').querySelectorAll('.gx-row').forEach((r, i) => setTimeout(() => r.classList.add('gone'), i * 160));
      await wait(700); acts.innerHTML = '<span class="gp-ok">✓ ' + esc(M.unsub_done) + '</span>';
      offerNext('mail');
    } else if (a === 'go-subs') {
      if (busy) return; AG_DONE.add(a); btn.parentElement.remove();
      const row = document.querySelector('[data-side-list] [data-demo="subs"]'); if (row) row.click(); else run('subs');
      return;
    } else if (a === 'subs-stop') {
      const S = T.jobs.subs; if (busy) return; busy = true; AG_DONE.add(a); btn.parentElement.remove();
      bubble('u', '<span>' + esc(S.more) + '</span>');
      await reply('<div>' + esc(S.stop_say) + '</div><div class="gd-draft gd-page"><div class="gm-to">🔒 ' + esc(S.page_url) + '</div><div class="gm-sub">' + esc(S.page_title) + '</div><p>' + esc(S.page_text) + '</p><div class="gp-acts"><button type="button" class="gs-btn" data-agent="subs-cancel">' + esc(S.page_btn) + '</button><small class="gs-hint">' + esc(S.page_hint) + '</small></div></div>', 1200);
      busy = false;
    } else if (a === 'tidy-undo') {
      acts.innerHTML = '<span class="gp-busy">↺</span>';
      await fly(plan, true);
      acts.innerHTML = '<span class="gp-ok">↺ ' + esc(J.undone) + '</span>';
    }
    else if (a === 'tidy-no') { acts.innerHTML = '<span class="gp-busy">' + esc(J.cancelled) + '</span>'; offerNext('tidy'); }
    else if (a === 'mail-send') acts.innerHTML = '<span class="gp-busy">' + esc(M.sent_note) + '</span>';
    else if (a === 'mail-reply') {
      if (busy) return; busy = true; AG_DONE.add(a); btn.parentElement.remove();
      bubble('u', '<span>' + esc(M.follow) + '</span>');
      await reply('<div>' + esc(M.draft_say) + '</div><div class="gd-draft"><div class="gm-to">' + esc(M.to) + '</div><div class="gm-sub">' + esc(M.subject) + '</div><p>' + esc(M.body) +
        '</p><div class="gp-acts"><button type="button" class="gp-go" data-agent="mail-send">' + esc(M.send) + ' ↑</button></div></div>');
      busy = false; if (M.more) stepChips([['mail-unsub', M.more]]);
    }
    chat.scrollTop = chat.scrollHeight;
  }
  async function follow(v, btn) {
    if (busy) return; busy = true; btn.parentElement.remove();
    bubble('u', '<span>' + esc(btn.textContent) + '</span>');
    const S = T.jobs.slides;
    // one <div> per answer: the message is a column, so loose text and <b> would each take a line
    if (v === 'short') { deckName = 'short'; await reply('<div>' + esc(S.reply_short) + '</div>'); }
    else if (v === 'night') { theme = 'night'; await reply('<div>' + esc(S.reply_night) + '</div>'); }
    else { style = v; await reply('<div>' + S.reply_chalk.split(/(<b>|<\/b>)/).map((x) => (x === '<b>' || x === '</b>') ? x : esc(x)).join('') + '</div>'); }
    // a deck already open on the side updates in place; otherwise the new version waits as a card to open
    if (panel.classList.contains('on')) { if (deckCard) deckCard.dataset.deck = [deckName, theme, style].join('|'); await open('slides'); } else { const c = document.createElement('div'); c.innerHTML = cardHtml('slides'); chat.lastElementChild.append(...c.childNodes); chat.scrollTop = chat.scrollHeight; }
    root.dataset.used = (root.dataset.used || '') + ' ' + v;
    followChips();
    busy = false;
  }
  async function stylePicker() {
    const d = await loadData(), moods = ['Clean', 'Bold', 'Fun', 'School', 'Dark'];
    styles.innerHTML = moods.map((m) => '<div class="gd-mood"><small>' + esc(U.moods[m]) + '</small><div class="gd-looks">' + d.styles.filter((s) => s[2] === m).map(([id]) =>
      '<button type="button" data-style="' + id + '" class="gd-look' + (id === style ? ' on' : '') + '">' + scene((d.decks[deckName + '|' + theme + '|' + id] || [])[0] || { bg: 'fff', it: [] }) + '<span>' + esc(U.style_names[id] || id) + '</span></button>').join('') + '</div></div>').join('');
  }
  const openCard = (k) => open(k);
  async function open(k) {
    panel.classList.add('on'); styles.classList.remove('on');
    styleBtn.hidden = k !== 'slides'; $('.gd-save').hidden = k !== 'slides';
    pKind.textContent = U.kinds[k]; pTitle.textContent = T.jobs[k].title;
    if (k === 'slides') body.innerHTML = (await deck()).map((sc) => scene(sc)).join('');
    else if (k === 'quiz') body.innerHTML = '<div class="qz-score">' + esc(U.quiz_start) + '</div>' + T.quiz.map((q, i) => '<div class="qz" data-q="' + i + '"><p>' + (i + 1) + '. ' + esc(q.q) + '</p>' +
      q.o.map((o, j) => '<button type="button" data-a="' + j + '"><i>' + 'ABCD'[j] + '</i>' + esc(o) + '</button>').join('') + '</div>').join('');
    else if (k === 'cards') { fc = { at: 0, flip: false, order: T.cards.map((_, i) => i) }; fcRender(); }
    body.scrollTop = 0;
  }

  // flashcards: one card at a time, question on the page colour, answer on the cover colour, like the app
  let fc = { at: 0, flip: false, order: [0, 1, 2, 3, 4] };
  function fcRender() {
    const n = T.cards.length, [f, b] = T.cards[fc.order[fc.at]], size = (t) => t.length <= 40 ? 'xl' : t.length <= 90 ? 'l' : 'm';
    body.innerHTML = '<div class="fd"><div class="fd-card' + (fc.flip ? ' fd-flipped' : '') + '" role="button" tabindex="0" aria-label="' + esc(U.fc_flip) + '"><div class="fd-in">' +
      '<div class="fd-f"><i></i><div class="fd-top"><span>' + esc(U.fc_question) + '</span><span>' + (fc.at + 1) + ' / ' + n + '</span></div><div class="fd-txt ' + size(f) + '">' + esc(f) + '</div><div class="fd-hint">' + esc(U.fc_hint) + '</div></div>' +
      '<div class="fd-b"><div class="fd-top"><span>' + esc(U.fc_answer) + '</span><span>' + (fc.at + 1) + ' / ' + n + '</span></div><div class="fd-rule"></div><div class="fd-txt ' + size(b) + '">' + esc(b) + '</div></div></div></div>' +
      '<div class="fd-prog"><i style="width:' + ((fc.at + 1) / n * 100) + '%"></i></div>' +
      '<div class="fd-ctl"><button type="button" class="fd-r" data-fc="shuffle" title="' + esc(U.fc_shuffle) + '" aria-label="' + esc(U.fc_shuffle) + '">⇄</button><button type="button" class="fd-r" data-fc="prev" aria-label="' + esc(U.fc_prev) + '"' + (fc.at ? '' : ' disabled') + '>' + (RTL ? '→' : '←') + '</button>' +
      '<button type="button" class="fd-show" data-fc="flip">' + esc(fc.flip ? U.fc_show_question : U.fc_show_answer) + '</button><button type="button" class="fd-r" data-fc="next" aria-label="' + esc(U.fc_next) + '"' + (fc.at < n - 1 ? '' : ' disabled') + '>' + (RTL ? '←' : '→') + '</button>' +
      '<button type="button" class="fd-r" data-fc="first" aria-label="' + esc(U.fc_first) + '"' + (fc.at ? '' : ' disabled') + '>↺</button></div></div>';
  }
  function fcAct(a) {
    const n = T.cards.length;
    if (a === 'flip') { fc.flip = !fc.flip; root.querySelector('.fd-card').classList.toggle('fd-flipped', fc.flip); root.querySelector('.fd-show').textContent = fc.flip ? U.fc_show_question : U.fc_show_answer; return; }
    if (a === 'shuffle') { for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [fc.order[i], fc.order[j]] = [fc.order[j], fc.order[i]]; } fc.at = 0; }
    if (a === 'prev') fc.at = Math.max(0, fc.at - 1);
    if (a === 'next') fc.at = Math.min(n - 1, fc.at + 1);
    if (a === 'first') fc.at = 0;
    fc.flip = false; fcRender();
  }
  // Artifacts: everything made in this demo stays, like the app's Artifacts screen
  const ARTS = [];
  function addArt(k) { if (ARTS.includes(k)) return; ARTS.unshift(k); root.querySelector('.gd-count').textContent = ARTS.length; }
  async function artThumb(k) {
    if (k === 'slides') { const d = await loadData(); return scene(d.decks['full|wisteria|notebook'][0]); }
    if (k.startsWith('img')) return '<img src="' + B + '/demo/img-' + IMG_FILES[+k.slice(4)] + '.webp" alt="" loading="lazy"/>';
    if (k === 'diagram') return '<img src="' + B + '/demo/plant-cell.webp" alt="" loading="lazy"/>';
    return '<span class="gd-big">' + ICON[k] + '</span>';
  }
  const artInfo = (k) => k.startsWith('img') ? [U.kinds.image, T.images[+k.slice(4)][0]] : [U.kinds[k], T.jobs[k].title];
  async function renderArts() {
    const v = root.querySelector('.gd-arts');
    let h = '<div class="gd-vh"><h3>' + esc(U.arts_title) + '</h3><p>' + esc(U.arts_sub) + '</p></div>';
    if (!ARTS.length) h += '<div class="gd-empty">' + esc(U.arts_empty) + '</div>';
    else { h += '<div class="gd-agrid">'; for (const k of ARTS) h += '<button type="button" class="gd-art" data-art="' + k + '"><span class="th">' + await artThumb(k) + '</span><small>' + esc(artInfo(k)[0]) + '</small><b>' + esc(artInfo(k)[1]) + '</b></button>'; h += '</div>'; }
    v.innerHTML = h;
  }
  // Images tab, like the app's: describe a picture, GreenCube draws it on the PC, every picture stays in the library.
  // All 8 were made by GreenCube's picture engine on a 16 GB laptop (about 2 minutes each).
  const made = []; let imgPick = 0, drawing = false, imgTyper = null;
  function renderImages() {
    const v = root.querySelector('.gd-imgs'), I = T.images;
    v.innerHTML = '<div class="gi-top"><div class="gd-vh"><h3>' + esc(U.imgs_title) + '</h3><p>' + esc(U.imgs_sub) + '</p></div>' +
      '<div class="gi-lib">' + (made.length ? made.map((i) => '<button type="button" class="gi-th" data-big="' + i + '"><img src="' + B + '/demo/img-' + IMG_FILES[i] + '.webp" alt="' + esc(I[i][0]) + '"/></button>').join('')
        : '<div class="gd-empty">' + esc(U.imgs_empty) + '</div>') + '</div></div>' +
      '<div class="gi-bottom"><div class="gi-opts gi-one" role="group" aria-label="' + esc(U.imgs_options) + '">' + (() => { const i = I.findIndex((x, j) => !made.includes(j) && j !== imgPick || (!made.includes(j) && j === imgPick && !drawing)); return i < 0 ? '' : '<button type="button" data-ipick="' + i + '">' + esc(I[i][0]) + '</button>'; })() + '</div>' +
      '<div class="gd-compose gi-compose"><div class="gd-input gi-in" role="button" tabindex="0" aria-label="' + esc(U.draw) + '"></div><div class="gd-bar"><span class="gd-plus" title="' + esc(U.start_from) + '" aria-hidden="true">+</span><span class="gd-eng">□ ' + esc(U.square) + '</span><button class="gd-send gi-go" type="button" aria-label="' + esc(U.draw) + '">↑</button></div></div>' +
      '<div class="gd-foot">' + esc(U.imgs_foot) + '</div></div>';
    pickImage(made.length < I.length ? I.findIndex((_, i) => !made.includes(i)) : 0);
  }
  function pickImage(i) {
    imgPick = i; clearInterval(imgTyper); const b = root.querySelector('.gi-in'); if (!b) return;
    const text = T.images[i][1]; let n = 0; b.classList.remove('ph');
    imgTyper = setInterval(() => { n++; b.innerHTML = esc(text.slice(0, n)) + '<span class="cur"></span>'; if (n >= text.length) clearInterval(imgTyper); }, 18);
  }
  async function drawImage() {
    if (drawing) return; drawing = true; clearInterval(imgTyper);
    const i = imgPick, lib = root.querySelector('.gi-lib');
    lib.querySelector('.gd-empty')?.remove();
    const slot = document.createElement('div'); slot.className = 'gi-th gi-drawing';
    slot.innerHTML = '<span class="gd-turtle" aria-hidden="true">🐢</span><b>' + esc(U.drawing) + '</b><div class="gd-bar2"><i></i></div>';
    lib.prepend(slot); const b = root.querySelector('.gi-in'); b.textContent = U.describe; b.classList.add('ph');
    await wait(3100);
    if (!made.includes(i)) made.unshift(i);
    addArt('img:' + i); drawing = false; renderImages(); bigImage(i);
    if (!root.dataset.drew) { root.dataset.drew = '1'; const n = nextOf('images'), meta = root.querySelector('.gi-big .gi-meta');
      if (n && meta) meta.insertAdjacentHTML('beforeend', '<button type="button" class="gd-nextbtn" data-agent="next-' + n + '">' + esc(nextLabel(n)) + (RTL ? ' ←' : ' →') + '</button>'); }
  }
  function bigImage(i) {
    const v = root.querySelector('.gd-imgs'); if (!v) return;
    let o = v.querySelector('.gi-big'); if (!o) { o = document.createElement('div'); o.className = 'gi-big'; v.appendChild(o); }
    o.innerHTML = '<button type="button" class="gi-x">' + esc(U.back) + '</button><img src="' + B + '/demo/img-' + IMG_FILES[i] + '.webp" width="512" height="512" alt="' + esc(T.images[i][0] + ', ' + U.made_by) + '"/>' +
      '<div class="gi-meta"><b>' + esc(T.images[i][0]) + '</b><p>“' + esc(T.images[i][1]) + '”</p></div>';
  }
  // leaving the Code screen stops a recording that is still playing
  function epochCode() { if (codeEl && codeEl.querySelector('.gc-tty') && busy && !P) { epoch++; busy = false; } }
  function showView(name) {
    const chatOn = name === 'chat';
    ['.gd-chat', '.gd-chips', '.gd-compose', '.gd-foot'].forEach((q) => { root.querySelector(q).hidden = !chatOn; });
    root.querySelector('.gd-arts').hidden = name !== 'artifacts';
    root.querySelector('.gd-imgs').hidden = name !== 'images';
    if (codeEl) codeEl.hidden = name !== 'code';
    root.classList.toggle('gd-on-code', name === 'code');  // nothing from another story (a deck still opening) shows behind the Code screen
    if (name !== 'code') epochCode();
    root.querySelectorAll('.gd-nav[data-tab]').forEach((b) => b.classList.toggle('on', b.dataset.tab === name));
    if (!chatOn) panel.classList.remove('on');
    if (name === 'artifacts') renderArts();
    if (name === 'images') renderImages();
  }

  // the title bar's square: the window fills the screen (a dimmed page behind it); again, Esc, a click outside or a
  // double click on the bar puts it back
  const MAX_SVG = '<svg viewBox="0 0 10 10" aria-hidden="true"><rect x="1.5" y="1.5" width="7" height="7" rx="1"/></svg>';
  const RESTORE_SVG = '<svg viewBox="0 0 10 10" aria-hidden="true"><rect x="1.5" y="3" width="5.5" height="5.5" rx="1"/><path d="M3.2 3V2.2a.7.7 0 0 1 .7-.7h4a.7.7 0 0 1 .7.7v4a.7.7 0 0 1-.7.7H7"/></svg>';
  let dim = null;
  function bigWindow(on) {
    const big = on === undefined ? !root.classList.contains('gd-max') : on;
    if (big === root.classList.contains('gd-max')) return;
    if (big && !dim) { dim = document.createElement('div'); dim.className = 'gd-dim'; dim.addEventListener('click', () => bigWindow(false)); root.before(dim); }
    root.classList.toggle('gd-max', big); document.documentElement.classList.toggle('gd-maxed', big);
    const b = root.querySelector('.gt-max');
    if (b) { b.innerHTML = big ? RESTORE_SVG : MAX_SVG; b.setAttribute('aria-label', big ? (U.win_small || 'Make the window smaller') : (U.win_big || 'Make the window bigger')); }
    chat.scrollTop = chat.scrollHeight;
  }
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && root.classList.contains('gd-max')) bigWindow(false); });
  // the X: whatever is playing stops, the chat is empty again and the three stories are back to pick from
  let HELLO = '';
  // the side panel closes and forgets what it showed, so a deck from one story never shows up in the next
  function clearPanel() { panel.classList.remove('on'); styles.classList.remove('on'); body.innerHTML = ''; pTitle.textContent = ''; pKind.textContent = ''; }
  function restart() {
    epoch++; busy = false; P = null; clearInterval(typer); clearInterval(imgTyper); drawing = false;
    root.querySelector('.gi-big')?.remove();
    clearPanel();
    showView('chat'); chat.innerHTML = HELLO; started = false;
    input.classList.add('ph'); input.textContent = U.placeholder;
    showTour();
  }

  // the words of the window itself, in the page's language
  function dress() {
    const set = (q, t, scope) => { const e = (scope || root).querySelector(q); if (e) e.textContent = t; };
    // a Windows title bar, so the window reads as the real app
    if (!root.querySelector('.gd-title')) root.insertAdjacentHTML('afterbegin', '<div class="gd-title"><span class="gt-name" aria-hidden="true"><i></i>GreenCube</span>' +
      '<span class="gt-ctl"><span aria-hidden="true"><svg viewBox="0 0 10 10"><path d="M1 5.5h8"/></svg></span>' +
      '<button type="button" class="gt-max" aria-label="' + esc(U.win_big || 'Make the window bigger') + '">' + MAX_SVG + '</button>' +
      '<button type="button" class="x gt-x" aria-label="' + esc(U.win_restart || 'Back to the start') + '"><svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 1.5l7 7M8.5 1.5l-7 7"/></svg></button></span></div>');
    const h = new Date().getHours();
    set('.gd-hello h3', U.greet[h < 5 ? 0 : h < 12 ? 1 : h < 19 ? 2 : 3] + '.');  // no name: it is the visitor's window, not ours
    set('.gd-hello p', U.hello_sub); set('.gd-foot', U.foot); set('.gd-new', U.new_chat); set('.gd-rec', U.recents);
    set('.gd-nav:not([data-tab])', U.search); set('.gd-style', U.style); set('.gd-save', U.save);
    root.querySelector('[data-tab=images]').textContent = U.images;
    C = Object.assign({}, C_EN, U.code || {});
    if (!root.querySelector('[data-tab=code]')) {
      root.querySelector('[data-tab=artifacts]').insertAdjacentHTML('afterend', '<button type="button" class="gd-nav" data-tab="code"></button>');
    }
    root.querySelector('[data-tab=code]').textContent = C.nav;
    root.querySelector('[data-tab=artifacts]').innerHTML = esc(U.artifacts) + ' <span class="gd-count">' + ARTS.length + '</span>';
    const navs = root.querySelectorAll('.gd-side .gd-nav'); navs[navs.length - 1].textContent = U.settings;
    root.querySelectorAll('.gd-recents .gd-r').forEach((r, i) => { if (U.recent_seed[i]) r.textContent = U.recent_seed[i]; });
    if (input.classList.contains('ph')) input.textContent = U.placeholder;
    send.setAttribute('aria-label', U.send); root.querySelector('.gd-ph .x').setAttribute('aria-label', U.close);
    set('.gd-hint span', U.hint, box); set('.gd-label', U.label, box);
    renderChips();
    if (!HELLO) HELLO = chat.innerHTML;
    // the screen before anything runs: what this is, that it is private and offline, and three tours to pick from
    if (U.tour && !root.querySelector('.gd-tour')) {
      const SV = (d) => '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>';
      const TC = { agent: ['#C9D8B4', SV('<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="m9 13 2 2 4-4"/>')],
        make: ['#F9DD5E', SV('<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>')],
        images: ['#FBC3A6', SV('<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/>')] };
      // persona icons: a student cap, a briefcase, a house
      const PC = [['#C9D8B4', SV('<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>')], ['#C3D3F2', SV('<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 13h20"/>')], ['#FBC3A6', SV('<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>')]];
      // by story, so a language that still has the old three keeps its icons; the coder gets a terminal prompt
      const PCI = { student: PC[0], work: PC[1], home: PC[2], coder: ['#C3D3F2', SV('<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>')] };
      root.insertAdjacentHTML('beforeend', '<div class="gd-tour on" role="dialog" aria-label="' + esc(U.tour.title) + '"><div class="gt-in"><img class="gt-pw" src="' + B + '/img/turtle.svg" alt="" width="64" height="56"/><h3>' + esc(U.tour.title) + '</h3>' +
        '<p class="gt-sub">' + esc(U.tour.sub) + '</p>' + (SIDE ? '<p class="gt-side">' + esc(U.tour.side || U.tour.ask) + '</p></div></div>' : (U.personas ? '<p class="gt-ask">' + esc(U.personas_ask) + '</p><div class="gt-opts">' + U.personas.map((p, i) => '<button type="button" data-persona="' + p.id + '"><span class="gt-ic" style="--c:' + (PCI[p.id] || PC[i % 3])[0] + '" aria-hidden="true">' + (PCI[p.id] || PC[i % 3])[1] + '</span><span class="gt-t"><b>' + esc(p.title) + '</b><small>' + esc(p.sub) + '</small></span></button>').join('') + '</div></div></div>' :
        '<p class="gt-ask">' + esc(U.tour.ask) + '</p><div class="gt-opts">' +
        ['agent', 'make', 'images'].map((k) => '<button type="button" data-tour="' + k + '"><span class="gt-ic" style="--c:' + TC[k][0] + '" aria-hidden="true">' + TC[k][1] + '</span><span class="gt-t"><b>' +
          esc(U.tour[k][0]) + '</b><small>' + esc(U.tour[k][1]) + '</small></span></button>').join('') + '</div></div></div>')));
      root.classList.add('touring');
    }
  }
  ready = fetch(B + '/demo/i18n/' + lang + '.json').then((r) => r.json()).catch(() => fetch(B + '/demo/i18n/en.json').then((r) => r.json())).then((t) => {
    T = t; U = t.ui; if (U.personas) U.personas = U.personas.filter((p) => (!p.from || atLeast(SHIPS, p.from)) && (!p.until || !atLeast(SHIPS, p.until))); JOBS = ['slides', 'tidy', 'mail', 'subs', 'quiz', 'cards', 'diagram'].filter((k) => t.jobs[k]); dress();
  });

  chips.addEventListener('click', (e) => { const b = e.target.closest('button[data-job]'); if (b && !busy) { picked = true; choose(b.dataset.job); } });
  // Enter and the send arrow: inside a story they take the story's next step (its button under the last answer);
  // only outside a story do they start the job typed in the box. Before, Enter mid-story started the plain slides
  // demo, which kept asking about deck styles and then stopped.
  function advance() {
    if (!T || busy) return;
    const next = chat.querySelector('.gd-follow button[data-agent^="ps-"]:not([data-agent="ps-again"])') || (codeEl && !codeEl.hidden && codeEl.querySelector('.gc-next button:not([data-agent="ps-again"])'));
    if (next) { next.click(); return; }
    // a story that has ended waits for "see another day"; Enter must not start the free demo on top of it
    if (!P && !root.querySelector('.gd-follow [data-agent="ps-again"]')) run(job);
  }
  send.addEventListener('click', advance);
  input.addEventListener('click', () => { if (T && !busy) run(job); });
  input.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); advance(); } });
  root.addEventListener('click', async (e) => {
    if (!T) return;
    if (e.target.closest('.gt-max')) { bigWindow(); return; }
    if (e.target.closest('.gt-x')) { restart(); return; }
    const pe = e.target.closest('[data-persona]'); if (pe) { pickPersona(pe.dataset.persona); return; }
    const to = e.target.closest('[data-tour]'); if (to) { pickTour(to.dataset.tour); return; }
    if (e.target.closest('[data-tours]')) { showTour(); return; }
    if (e.target.closest('.gt-side')) { const r1 = document.querySelector('[data-side-list] [data-demo]'); if (r1) r1.click(); return; }
    const tb = e.target.closest('[data-tab]'); if (tb) { if (tb.dataset.tab === 'code' && !(codeEl && codeEl.innerHTML)) codePick(); else showView(tb.dataset.tab); return; }
    const ip = e.target.closest('[data-ipick]'); if (ip) { if (!drawing) { pickImage(+ip.dataset.ipick); setTimeout(() => { if (!drawing) drawImage(); }, 700); } return; }
    if (e.target.closest('.gi-go, .gi-in')) { drawImage(); return; }
    const bg = e.target.closest('[data-big]'); if (bg) { bigImage(+bg.dataset.big); return; }
    if (e.target.closest('.gi-x')) { root.querySelector('.gi-big')?.remove(); return; }
    const ar = e.target.closest('[data-art]'); if (ar) { const k = ar.dataset.art; if (k.startsWith('img')) { showView('images'); bigImage(+k.slice(4)); return; } showView('chat'); if (k === 'diagram') { const f = root.querySelector('.gd-fig'); if (f) f.scrollIntoView({ block: 'nearest' }); return; } open(k); return; }
    const ag = e.target.closest('[data-agent]'); if (ag) { agentAct(ag.dataset.agent, ag); return; }
    const fb = e.target.closest('[data-fc]'); if (fb) { fcAct(fb.dataset.fc); return; }
    if (e.target.closest('.fd-card')) { fcAct('flip'); return; }
    const c = e.target.closest('[data-open]'); if (c) { if (c.dataset.deck) { [deckName, theme, style] = c.dataset.deck.split('|'); deckCard = c; } open(c.dataset.open); return; }
    const f = e.target.closest('[data-follow]'); if (f) { follow(f.dataset.follow, f); return; }
    const s = e.target.closest('[data-style]'); if (s) { style = s.dataset.style; if (deckCard) deckCard.dataset.deck = [deckName, theme, style].join('|'); await open('slides'); await stylePicker(); styles.classList.add('on'); return; }
    if (e.target.closest('.gd-style')) { if (!styles.classList.contains('on')) await stylePicker(); styles.classList.toggle('on'); return; }
    if (e.target.closest('.gd-ph .x')) { panel.classList.remove('on'); return; }
    if (e.target.closest('.gd-save')) { const b = e.target.closest('.gd-save'), o = b.textContent; b.textContent = U.save_msg; setTimeout(() => (b.textContent = o), 2200); return; }
    const a = e.target.closest('.qz button');
    if (a) {
      const q0 = a.closest('.qz'); if (q0.dataset.done) return; q0.dataset.done = 1;
      const q = T.quiz[+q0.dataset.q], pick = +a.dataset.a;
      q0.querySelectorAll('button').forEach((b, j) => { if (j === q.a) b.classList.add('ok'); else if (j === pick) b.classList.add('no'); });
      const done = body.querySelectorAll('.qz[data-done]'), right = [...done].filter((x) => !x.querySelector('.no')).length;
      body.querySelector('.qz-score').textContent = U.quiz_score.replace('{n}', done.length).replace('{r}', right);
    }
  });
  root.addEventListener('dblclick', (e) => { if (e.target.closest('.gd-title') && !e.target.closest('button')) bigWindow(); });
  root.addEventListener('keydown', (e) => { if (!e.target.closest('.fd-card')) return; if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fcAct('flip'); } else if (e.key === 'ArrowRight') fcAct('next'); else if (e.key === 'ArrowLeft') fcAct('prev'); });
  // "What you get" cards with a demo (data-demo): a click shows that job in this window. On /buy the window sits in a
  // pop-up (<dialog id="gd-pop">); on /get the page scrolls to it.
  const pop = root.closest('dialog');
  async function fromCard(k) {
    // scroll only when the window is not already on screen (the /buy tour list sits right beside it)
    const r = root.getBoundingClientRect();
    if (pop) { if (!pop.open) pop.showModal(); } else if (r.top < 0 || r.bottom > innerHeight) root.scrollIntoView({ behavior: 'smooth', block: 'center' });
    await ready; loadData();
    leaveTour(k === 'images' ? 'images' : AGENT.includes(k) ? 'agent' : 'make');
    if (k === 'images') { showView('images'); if (!drawing) drawImage(); return; }
    picked = true; showView('chat'); run(k);
  }
  document.addEventListener('click', (e) => { const c = e.target.closest('[data-demo]'); if (c && !root.contains(c)) fromCard(c.dataset.demo); });
  document.addEventListener('keydown', (e) => { const c = e.target.closest && e.target.closest('[data-demo]'); if (c && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); fromCard(c.dataset.demo); } });
  if (pop) pop.addEventListener('click', (e) => { if (e.target === pop || e.target.closest('.gd-pop-x')) pop.close(); });
  const start = () => ready.then(() => { loadData(); if (!started && !U.tour) choose('slides'); });
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { io.disconnect(); start(); } }, { threshold: 0.35 });
    io.observe(root);
  } else start();
})();
