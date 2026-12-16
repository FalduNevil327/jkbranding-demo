/* Shared by every v10 page: phone menu, work filter and viewer, contact form. */
(function () {
  var all = function (s) { return [].slice.call(document.querySelectorAll(s)); };

  var mb = document.querySelector('.hdr__menu'), nav = document.getElementById('nav');
  function menu(o) { mb.setAttribute('aria-expanded', String(o)); nav.classList.toggle('is-open', o); }
  mb.addEventListener('click', function () { menu(mb.getAttribute('aria-expanded') !== 'true'); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { menu(false); mb.focus(); } });

  /* work filter; the choice is kept in the address, e.g. work.html#stall */
  var fl = all('[data-f]'), items = all('.wall li'), st = document.querySelector('[data-count-msg]');
  function filter(k) {
    var n = 0;
    fl.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.f === k)); });
    items.forEach(function (li) { var on = k === 'all' || li.dataset.t.split(' ').indexOf(k) > -1; li.hidden = !on; if (on) n++; });
    st.textContent = n + ' projects';
  }
  fl.forEach(function (b) { b.addEventListener('click', function () { filter(b.dataset.f); history.replaceState(null, '', b.dataset.f === 'all' ? location.pathname : '#' + b.dataset.f); }); });
  var h = location.hash.slice(1);
  if (fl.some(function (b) { return b.dataset.f === h; })) filter(h);

  /* viewer for work without a case study */
  var vw = document.querySelector('.vw');
  if (vw) {
    all('[data-imgs]').forEach(function (b) {
      b.addEventListener('click', function () {
        var n = b.querySelector('b').textContent, d = b.lastElementChild.textContent, box = vw.querySelector('.vw__b');
        vw.querySelector('h2').textContent = n; vw.querySelector('.vw__h p').textContent = d; box.textContent = '';
        b.dataset.imgs.split(',').forEach(function (s) { var i = new Image(); i.src = 'img/' + s; i.alt = n + ': ' + d; box.appendChild(i); });
        vw.showModal(); vw.scrollTop = 0;
      });
    });
    vw.addEventListener('click', function (e) { if (e.target === vw || e.target.closest('[data-x]')) vw.close(); });
  }

  /* contact form: writes the message, then opens WhatsApp or email with it */
  var fm = document.querySelector('.fm');
  if (fm) {
    var f = fm.elements, q = new URLSearchParams(location.search), rs = [].slice.call(f.service), size = q.get('size'), er = document.getElementById('er-name');
    rs.forEach(function (r) { if (r.value === q.get('s')) r.checked = true; });
    var kind = function () { return rs.filter(function (r) { return r.checked; })[0].value; };
    var hint = function () { f.message.placeholder = kind() === 'Exhibition stall' ? 'Which expo, your stall size and how many open sides' : 'What you need, and by when'; };
    rs.forEach(function (r) { r.addEventListener('change', hint); }); hint();
    if (/^\d{1,4}$/.test(size || '')) f.message.value = 'I need a stall of about ' + size + ' m².';
    var val = function (n) { return f[n].value.trim(); };
    var text = function () { return ['Hello JK Branding,', 'I need: ' + kind(), 'Name: ' + val('name'), val('company') && 'Company: ' + val('company'), val('message')].filter(Boolean).join('\n'); };
    var ok = function () { var good = !!val('name'); if (!good) { f.name.setAttribute('aria-invalid', 'true'); er.textContent = 'Please add your name.'; f.name.focus(); } return good; };
    f.name.addEventListener('input', function () { if (val('name')) { f.name.removeAttribute('aria-invalid'); er.textContent = ''; } });
    fm.addEventListener('submit', function (e) { e.preventDefault(); if (ok()) window.open('https://wa.me/919104963161?text=' + encodeURIComponent(text()), '_blank', 'noopener'); });
    fm.querySelector('[data-mail]').addEventListener('click', function () { if (ok()) location.href = 'mailto:info@jkbrandingindia.com?subject=' + encodeURIComponent('New project: ' + kind()) + '&body=' + encodeURIComponent(text()); });
  }
})();
