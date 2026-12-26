/* محرك مشترك لأدلة ADHD Wiki: ترقيم المراجع بنمط فانكوفر بحسب أول ظهور، والتنقل، وحفظ ما جُرّب. */
(function () {
  var REFS = window.GUIDE_REFS || {};
  var order = [], num = {};
  document.querySelectorAll('sup.c').forEach(function (s) {
    var keys = s.getAttribute('data-r').split(/\s+/).filter(Boolean);
    keys.forEach(function (k) {
      if (!REFS[k]) { console.log('missing ref', k); return; }
      if (!(k in num)) { order.push(k); num[k] = order.length; }
    });
    var ns = keys.filter(function (k) { return k in num; }).map(function (k) { return num[k]; }).sort(function (a, b) { return a - b; });
    var out = '[';
    ns.forEach(function (n, i) { out += (i ? ',' : '') + '<a href="#ref-' + n + '" data-ref="' + n + '">' + n + '</a>'; });
    s.innerHTML = out + ']';
  });
  var ol = document.getElementById('reflist');
  if (ol) order.forEach(function (k, i) {
    var r = REFS[k], li = document.createElement('li'); li.id = 'ref-' + (i + 1);
    li.appendChild(document.createTextNode(r.t + (r.u ? ' Available from: ' : '')));
    if (r.u) { var a = document.createElement('a'); a.href = r.u; a.textContent = r.u; a.rel = 'noopener'; li.appendChild(a); }
    ol.appendChild(li);
  });
  function go(id) { var el = document.getElementById(id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); return el; }
  window.guideGo = go;
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-go]');
    if (a) { e.preventDefault(); go(a.getAttribute('href').slice(1)); return; }
    var c = e.target.closest('a[data-ref]');
    if (c) { e.preventDefault(); var el = go('ref-' + c.getAttribute('data-ref')); if (el) { el.classList.add('flash'); setTimeout(function () { el.classList.remove('flash'); }, 2200); } }
  });

  /* ما جرّبتِه: حفظ محلي اختياري */
  var KEY = (document.body.getAttribute('data-key') || 'guide') + '-tried', saved = [];
  try { saved = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { saved = []; }
  var steps = [].slice.call(document.querySelectorAll('.step'));
  function upd() {
    var n = steps.filter(function (s) { return s.querySelector('input.try-box').checked; }).length;
    var t = document.getElementById('mtxt'), b = document.getElementById('mbar');
    if (t) t.textContent = ({ m: 'جرّبتَ ', p: 'جرّبتم ' }[document.body.getAttribute('data-g')] || 'جرّبتِ ') + n + ' من ' + steps.length;
    if (b) b.style.width = (steps.length ? n / steps.length * 100 : 0) + '%';
    try { localStorage.setItem(KEY, JSON.stringify(steps.map(function (s) { return s.querySelector('input.try-box').checked; }))); } catch (e) { }
  }
  steps.forEach(function (s, i) {
    var inp = s.querySelector('input.try-box'); if (!inp) return;
    if (saved[i]) { inp.checked = true; s.classList.add('done'); }
    inp.addEventListener('change', function () { s.classList.toggle('done', inp.checked); upd(); });
  });
  upd();
  document.querySelectorAll('[data-print]').forEach(function (b) { b.addEventListener('click', function () { try { window.print(); } catch (e) { } }); });
})();
