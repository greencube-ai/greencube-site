/* The four pages under the Local AI Index: the searchable list, tabs, "show all" buttons, the small box on hover, copy */
document.querySelectorAll('.glb').forEach(g => {
  const rows = [...g.querySelectorAll('.gl')], list = rows[0].parentNode, q = g.querySelector('input'), kind = g.querySelector('select'), more = g.querySelector('.more'), none = g.querySelector('.none'), seg = [...g.querySelectorAll('.seg button')];
  let m = 0, all = false;
  const paint = () => {
    const t = q.value.trim().toLowerCase(), k = kind.value, L = rows.filter(r => (k === 'all' || r.dataset.k.split(' ').includes(k)) && (!t || r.dataset.n.includes(t))).sort((a, b) => b.dataset['v' + m] - a.dataset['v' + m]), top = +g.dataset.max || Math.max(1, ...L.map(r => +r.dataset['v' + m]));
    rows.forEach(r => r.hidden = true);
    L.forEach((r, i) => {
      list.appendChild(r); r.hidden = !all && !t && i >= 15;
      r.querySelector('.rn').textContent = r.dataset.rk || i + 1;
      r.querySelector('.b i').style.width = `calc((100% - var(--tail))*${(r.dataset['v' + m] / top).toFixed(4)})`;
      r.querySelector('.b b').textContent = r.dataset['t' + m];
    });
    none.hidden = L.length > 0; more.hidden = all || !!t || L.length <= 15; more.textContent = `Show all ${L.length} ${more.dataset.what}`;
  };
  seg.forEach((b, i) => b.onclick = () => { m = i; seg.forEach(x => x.setAttribute('aria-pressed', x === b)); paint(); });
  kind.onchange = q.oninput = paint; more.onclick = () => { all = true; paint(); };
});
document.querySelectorAll('.tabs').forEach(t => {
  const B = [...t.querySelectorAll(':scope>.kinds button')], P = t.querySelectorAll(':scope>.pane');
  B.forEach((b, i) => b.onclick = () => { B.forEach(x => x.setAttribute('aria-pressed', x === b)); P.forEach((p, j) => p.hidden = i !== j); });
});
document.querySelectorAll('[data-rest]').forEach(b => b.onclick = () => { b.previousElementSibling.querySelector('.rest').hidden = false; b.remove(); });
(() => {
  const tip = document.body.appendChild(Object.assign(document.createElement('div'), { id: 'hov', hidden: true }));
  const show = (el, x, y) => { tip.innerHTML = el.dataset.tip; tip.hidden = false; const r = tip.getBoundingClientRect(); tip.style.left = Math.max(8, x + 14 + r.width > innerWidth - 8 ? x - r.width - 14 : x + 14) + 'px'; tip.style.top = Math.max(8, y + 14 + r.height > innerHeight - 8 ? y - r.height - 14 : y + 14) + 'px'; };
  const of = e => e.target.closest?.('[data-tip]');
  addEventListener('pointermove', e => { const el = of(e); el && e.pointerType === 'mouse' ? show(el, e.clientX, e.clientY) : e.pointerType === 'mouse' && (tip.hidden = true); });
  addEventListener('focusin', e => { const el = of(e); if (!el || !el.matches(':focus-visible')) return; const r = el.getBoundingClientRect(); show(el, r.left + 240, r.top + r.height / 2); });
  addEventListener('click', e => { const el = of(e); el ? show(el, e.clientX, e.clientY) : tip.hidden = true; });
  addEventListener('focusout', () => tip.hidden = true); addEventListener('scroll', () => tip.hidden = true, { passive: true });
  const b = document.getElementById('cite-copy');
  if (b) b.onclick = async () => { try { await navigator.clipboard.writeText(document.getElementById('cite-text').textContent); b.textContent = 'Copied'; } catch { b.textContent = 'Select the text to copy it'; } setTimeout(() => b.textContent = 'Copy the citation', 1800); };
})();
