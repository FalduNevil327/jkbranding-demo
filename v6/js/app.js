/* JK Branding prototype v3: small, plain behaviour. No animation libraries. */
(function () {
  'use strict';
  var D = window.JK || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  /* fade in on scroll */
  var fades = $$('.fade');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    fades.forEach(function (el) { io.observe(el); });
  } else fades.forEach(function (el) { el.classList.add('is-in'); });

  /* work filters */
  var filters = $('[data-filters]');
  if (filters) filters.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (!b) return;
    $$('button', filters).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
    var f = b.dataset.f;
    $$('.wc').forEach(function (c) { c.hidden = !(f === 'all' || c.dataset.tags.split(' ').indexOf(f) > -1); });
  });

  /* viewer for work without a case study */
  var viewer = $('[data-viewer]');
  function openWork(id) {
    var w = (D.work || []).filter(function (x) { return x.id === id; })[0];
    if (!w || !viewer) return;
    $('[data-viewer-title]').textContent = w.name;
    $('[data-viewer-what]').textContent = w.what;
    $('[data-viewer-imgs]').innerHTML = (w.imgs || [w.img]).map(function (src) { return '<img src="' + esc(src) + '" alt="' + esc(w.name) + '">'; }).join('');
    viewer.showModal();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-view]');
    if (!a) return;
    e.preventDefault();
    openWork(a.dataset.view);
  });
  if (viewer) viewer.addEventListener('click', function (e) { if (e.target === viewer || e.target.closest('[data-viewer-close]')) viewer.close(); });
  if (location.hash && $('[data-view="' + location.hash.slice(1) + '"]')) openWork(location.hash.slice(1));

  /* forms */
  $$('[data-form]').forEach(function (form) {
    var seg = $('[data-service]', form);
    var pre = new URLSearchParams(location.search).get('s');
    seg.innerHTML = D.serviceOptions.map(function (o, i) {
      var on = pre ? o === pre : i === 0;
      return '<label><input type="radio" name="service" value="' + esc(o) + '"' + (on ? ' checked' : '') + '><span>' + esc(o) + '</span></label>';
    }).join('');
    var msgField = $('[data-msg]', form);
    var hint = function () {
      var v = ($('input[name=service]:checked', form) || {}).value;
      msgField.placeholder = v === 'Exhibition stall' ? 'Which expo, your stall size and open sides' : 'What you need, and by when';
    };
    seg.addEventListener('change', hint); hint();
    var msg = $('[data-form-msg]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = null;
      $$('[required]', form).forEach(function (f) {
        var empty = !f.value.trim();
        f.closest('.field').classList.toggle('is-invalid', empty);
        if (empty && !bad) bad = f;
      });
      if (bad) { msg.className = 'form__msg'; msg.textContent = 'Please add your name and phone number.'; bad.focus(); return; }
      msg.className = 'form__msg ok';
      msg.textContent = 'Prototype: the form is not connected yet. On the live site it goes to the team by email and WhatsApp.';
    });
    form.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('is-invalid'); });
  });

  /* copy email */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var label = $('[data-copy-label]', b);
      var done = function () { label.textContent = 'Copied'; setTimeout(function () { label.textContent = 'Copy'; }, 1800); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(b.dataset.copy).then(done, function () { location.href = 'mailto:' + b.dataset.copy; });
      else location.href = 'mailto:' + b.dataset.copy;
    });
  });

  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
