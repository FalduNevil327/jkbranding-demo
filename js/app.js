/* JK Branding homepage prototype. Plain script so it runs from file:// with a double-click. */
(function () {
  'use strict';
  var D = window.JK;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HAS_GSAP = typeof window.gsap !== 'undefined';
  var byId = {};
  D.stalls.forEach(function (s) { byId[s.id] = s; });

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(n) { return n.toLocaleString('en-IN'); }
  function img(id, sm) { return 'img/stalls/' + id + (sm ? '-sm' : '') + '.webp'; }
  function specLine(s) {
    return '<b>' + esc(s.client) + '</b><span>' + esc(s.expo) + ' ' + s.year + '</span><span>' + s.sqm + ' sq.m</span><span>' + esc(s.venue) + ', ' + esc(s.city) + '</span>';
  }

  if (HAS_GSAP) {
    gsap.registerPlugin(ScrollTrigger);
    if (window.SplitText) gsap.registerPlugin(SplitText);
    if (window.Flip) gsap.registerPlugin(Flip);
  }

  /* ---------- smooth scroll ---------- */
  var lenis = null;
  if (!RM && window.Lenis && HAS_GSAP) {
    lenis = new Lenis({ lerp: 0.12 });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }
  function scrollToEl(el) {
    var off = -($('[data-header]').offsetHeight + 8);
    if (lenis) lenis.scrollTo(el, { offset: off });
    else window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY + off, behavior: RM ? 'auto' : 'smooth' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    var el = id === '#top' ? document.body : $(id);
    if (!el) return;
    e.preventDefault();
    if (id === '#top') { lenis ? lenis.scrollTo(0) : window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
    scrollToEl(el);
    if (id === '#quote') setTimeout(function () { $('#f-expo').focus({ preventScroll: true }); }, 900);
  });

  /* ---------- header: border once scrolled, hide on scroll down ---------- */
  var header = $('[data-header]');
  var lastY = 0;
  function onScroll() {
    var y = window.scrollY;
    header.classList.toggle('is-scrolled', y > 10);
    header.classList.toggle('is-hidden', y > 600 && y > lastY + 4);
    if (y < lastY - 4 || y < 600) header.classList.remove('is-hidden');
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ---------- hero: one real project per service line ---------- */
  var frame = $('[data-hero-slides]'), heroSpec = $('[data-hero-spec]'), pager = $('[data-hero-pager]');
  var heroIdx = 0, heroTimer = null;
  D.heroSlides.forEach(function (sl, i) {
    var im = document.createElement('img');
    im.src = sl.img; im.alt = sl.kind + ': ' + sl.title;
    im.className = 'fit-' + sl.fit + (i === 0 ? ' is-on' : '');
    if (i) im.loading = 'lazy';
    frame.appendChild(im);
    var b = document.createElement('button');
    b.type = 'button'; b.setAttribute('aria-label', 'Show ' + sl.title);
    b.addEventListener('click', function () { showHero(i); });
    pager.appendChild(b);
  });
  function showHero(i) {
    var imgs = $$('img', frame), btns = $$('button', pager), prev = imgs[heroIdx], next = imgs[i], sl = D.heroSlides[i];
    heroIdx = i;
    imgs.forEach(function (im) { im.classList.toggle('is-on', im === next); });
    if (HAS_GSAP && !RM && prev !== next) {
      gsap.fromTo(next, { opacity: 0, scale: 1.03 }, { opacity: 1, scale: 1, duration: 1, ease: 'power2.out' });
      gsap.to(prev, { opacity: 0, duration: .6, ease: 'power1.in' });
    } else {
      imgs.forEach(function (im) { im.style.opacity = im === next ? 1 : 0; });
    }
    heroSpec.innerHTML = '<b>' + esc(sl.title) + '</b>, ' + esc(sl.kind.toLowerCase()) + '. ' + esc(sl.meta.replace(/ · /g, ', ')) + '.';
    btns.forEach(function (b, k) {
      b.classList.remove('is-on'); void b.offsetWidth;
      b.classList.toggle('is-on', k === i);
      b.setAttribute('aria-pressed', k === i);
    });
    if (!RM) { clearTimeout(heroTimer); heroTimer = setTimeout(function () { showHero((heroIdx + 1) % imgs.length); }, 6000); }
  }
  showHero(0);

  var title = $('[data-split]');
  if (HAS_GSAP && !RM && window.SplitText) {
    var split = new SplitText(title, { type: 'words', mask: 'words', wordsClass: 'word' });
    gsap.from(split.words, { yPercent: 110, duration: 1, ease: 'power3.out', stagger: .06, delay: .1 });
    gsap.from('.hero__lede, .hero__actions, .hero__copy .eyebrow', { opacity: 0, y: 14, duration: .8, ease: 'power2.out', stagger: .08, delay: .4 });
    gsap.from('.hero__stage', { opacity: 0, y: 24, duration: 1.1, ease: 'power2.out', delay: .25 });
  }

  /* ---------- client marquee ---------- */
  var mq = $('[data-marquee]');
  var names = D.clients.map(function (c) { return '<span>' + esc(c) + '</span>'; }).join('');
  mq.innerHTML = names + names.replace(/<span>/g, '<span aria-hidden="true">');

  /* ---------- work grid + filters ---------- */
  var grid = $('[data-grid]');
  grid.innerHTML = D.stalls.map(function (s) {
    return '<li class="card" data-cat="' + s.cat + '"><button type="button" data-open="' + s.id + '" aria-label="View ' + esc(s.client) + ' stall">' +
      '<div class="card__img"><img src="' + img(s.id, true) + '" alt="' + esc(s.client) + ' stall at ' + esc(s.expo) + ' ' + s.year + '" loading="lazy" width="720" height="450"></div>' +
      '<div class="card__meta"><span class="card__title">' + esc(s.client) + '</span><span class="card__sqm">' + s.sqm + ' sq.m</span></div>' +
      '<p class="card__where">' + esc(s.expo) + ' ' + s.year + ' &middot; ' + esc(s.city) + '</p></button></li>';
  }).join('');
  grid.classList.add('is-all');

  var filters = $('[data-filters]');
  D.categories.forEach(function (c) {
    var count = c.id === 'all' ? D.stalls.length : D.stalls.filter(function (s) { return s.cat === c.id; }).length;
    if (!count) return;
    var b = document.createElement('button');
    b.type = 'button'; b.dataset.cat = c.id;
    b.setAttribute('aria-pressed', c.id === 'all');
    b.textContent = c.id === 'all' ? 'All' : c.label;
    filters.appendChild(b);
  });
  filters.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (!b) return;
    var cat = b.dataset.cat;
    $$('button', filters).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    var cards = $$('.card', grid);
    var state = HAS_GSAP && window.Flip && !RM ? Flip.getState(cards) : null;
    cards.forEach(function (c) { c.classList.toggle('is-hidden', cat !== 'all' && c.dataset.cat !== cat); });
    grid.classList.toggle('is-all', cat === 'all');
    if (state) {
      Flip.from(state, {
        duration: .6, ease: 'power3.inOut', scale: true, absolute: true,
        onEnter: function (els) { return gsap.fromTo(els, { opacity: 0, scale: .92 }, { opacity: 1, scale: 1, duration: .5 }); },
        onLeave: function (els) { return gsap.to(els, { opacity: 0, scale: .92, duration: .3 }); },
      });
    }
  });

  /* ---------- project viewer ---------- */
  var viewer = $('[data-viewer]');
  var viewerStall = null;
  function openViewer(id) {
    var s = byId[id];
    viewerStall = s;
    $('[data-viewer-img]').src = img(id);
    $('[data-viewer-img]').alt = s.client + ' stall, 3D render';
    $('[data-viewer-spec]').innerHTML = esc(s.expo) + ' ' + s.year + ' &middot; <b>' + s.sqm + ' sq.m</b><br>' + esc(s.venue) + ', ' + esc(s.city);
    $('[data-viewer-title]').textContent = s.client;
    if (viewer.showModal) viewer.showModal(); else viewer.setAttribute('open', '');
    if (lenis) lenis.stop();
  }
  function closeViewer() { if (viewer.open) viewer.close(); }
  viewer.addEventListener('close', function () { if (lenis) lenis.start(); });
  grid.addEventListener('click', function (e) { var b = e.target.closest('[data-open]'); if (b) openViewer(b.dataset.open); });
  $('[data-viewer-close]').addEventListener('click', closeViewer);
  viewer.addEventListener('click', function (e) { if (e.target === viewer) closeViewer(); });
  $('[data-viewer-quote]').addEventListener('click', function () {
    if (viewerStall) prefill(viewerStall.sqm, viewerStall.expo);
    closeViewer();
  });

  /* ---------- process ---------- */
  $('[data-process]').innerHTML = D.process.map(function (p) {
    return '<li><span class="process__n">Step ' + (+p.n) + '</span><h3>' + esc(p.title) + '</h3><p>' + esc(p.body) + '</p></li>';
  }).join('');
  if (HAS_GSAP && !RM) {
    gsap.matchMedia().add('(min-width: 1000px)', function () {
      var track = $('[data-process]');
      var dist = function () { return Math.max(0, track.scrollWidth - (window.innerWidth - track.getBoundingClientRect().left) + 40); };
      gsap.to(track, {
        x: function () { return -dist(); }, ease: 'none',
        scrollTrigger: { trigger: '.process__pin', start: 'top top', end: function () { return '+=' + dist(); }, pin: true, scrub: .6, invalidateOnRefresh: true },
      });
    });
  }

  /* ---------- dot-matrix map ---------- */
  var svg = $('[data-map]'), NS = 'http://www.w3.org/2000/svg';
  var K = Math.cos(22 * Math.PI / 180), S = 20.5, PX = 20, PY = 24;
  function proj(lon, lat) { return [PX + (lon - 68) * K * S, PY + (37.4 - lat) * S]; }
  var poly = D.outline.map(function (p) { return proj(p[0], p[1]); });
  function inside(x, y) {
    var c = false;
    for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      var xi = poly[i][0], yi = poly[i][1], xj = poly[j][0], yj = poly[j][1];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
    }
    return c;
  }
  var dots = '';
  for (var y = 6; y < 680; y += 11) for (var x = 6; x < 600; x += 11) if (inside(x, y)) dots += '<circle class="d" cx="' + x + '" cy="' + y + '" r="2.6"/>';
  var pins = D.cities.map(function (c, i) {
    var p = proj(c.lon, c.lat), r = 4 + c.expos.length * 1.6, n = c.expos.length;
    var left = ['Rajkot', 'Jamnagar', 'Surat', 'Mumbai'].indexOf(c.name) > -1;
    var dy = c.name === 'Gandhinagar' ? -10 : c.name === 'Rajkot' ? 24 : 4;
    return '<g class="pin' + (n >= 2 ? '' : ' pin--minor') + '" data-i="' + i + '" tabindex="-1">' +
      '<circle class="halo" cx="' + p[0] + '" cy="' + p[1] + '" r="' + (r + 9) + '"/>' +
      '<circle class="core" cx="' + p[0] + '" cy="' + p[1] + '" r="' + Math.min(r, 9) + '"/>' +
      '<text x="' + (left ? p[0] - r - 12 : p[0] + r + 12) + '" y="' + (p[1] + dy) + '" text-anchor="' + (left ? 'end' : 'start') + '">' + esc(c.name) + '</text></g>';
  }).join('');
  svg.innerHTML = '<g>' + dots + '</g>' + pins;

  var list = $('[data-map-list]');
  list.innerHTML = D.cities.map(function (c, i) {
    return '<button type="button" class="map__city" data-i="' + i + '"><strong>' + esc(c.name) + '</strong><em>' + c.expos.length + (c.expos.length > 1 ? ' expos' : ' expo') + '</em><span>' + c.expos.map(esc).join(' &middot; ') + '</span></button>';
  }).join('');
  function setCity(i) {
    $$('.pin', svg).forEach(function (g) { g.classList.toggle('is-on', g.dataset.i == i); });
    $$('.map__city', list).forEach(function (b) { b.classList.toggle('is-on', b.dataset.i == i); });
  }
  list.addEventListener('mouseover', function (e) { var b = e.target.closest('.map__city'); if (b) setCity(b.dataset.i); });
  list.addEventListener('focusin', function (e) { var b = e.target.closest('.map__city'); if (b) setCity(b.dataset.i); });
  list.addEventListener('click', function (e) { var b = e.target.closest('.map__city'); if (b) setCity(b.dataset.i); });
  svg.addEventListener('mouseover', function (e) { var g = e.target.closest('.pin'); if (g) setCity(g.dataset.i); });
  svg.addEventListener('click', function (e) { var g = e.target.closest('.pin'); if (g) setCity(g.dataset.i); });
  setCity(0);
  if (HAS_GSAP && !RM) {
    gsap.from($$('.pin', svg), { scale: 0, transformOrigin: 'center', svgOrigin: undefined, opacity: 0, duration: .6, ease: 'back.out(2)', stagger: .06, scrollTrigger: { trigger: svg, start: 'top 75%', once: true } });
  }

  /* ---------- real estate ---------- */
  $('[data-re]').innerHTML = D.realEstate.map(function (p) {
    return '<article class="re__item"><div class="re__imgs">' + p.imgs.slice(0, 2).map(function (f, k) {
      return '<img src="img/projects/' + f + '.webp" alt="' + esc(p.name) + ', ' + esc(p.what) + (k ? ' (2)' : '') + '" loading="lazy">';
    }).join('') + '</div><h3>' + esc(p.name) + '</h3><p>' + esc(p.what) + '</p></article>';
  }).join('');

  /* ---------- reviews ---------- */
  $('[data-reviews]').innerHTML = D.reviews.map(function (r) {
    return '<li><blockquote>' + esc(r.q) + '</blockquote><cite><b>' + esc(r.who) + '</b>' + esc(r.tag) + '</cite></li>';
  }).join('');

  /* ---------- services ---------- */
  $('[data-services]').innerHTML = D.services.map(function (v, i) {
    return '<li><a href="' + v.href + '"><div><h3>' + esc(v.title) + '</h3><p>' + esc(v.body) + '</p></div>' +
      '<div class="svc__img' + (v.contain ? ' svc__img--contain' : '') + '"><img src="' + v.img + '" alt="" loading="lazy"></div></a></li>';
  }).join('');

  /* ---------- quote form ---------- */
  var svcSeg = $('[data-service]');
  svcSeg.innerHTML = D.serviceOptions.map(function (o, i) {
    return '<label><input type="radio" name="service" value="' + esc(o) + '"' + (i === 0 ? ' checked' : '') + '><span>' + esc(o) + '</span></label>';
  }).join('');
  function setService(v) {
    var stall = v === D.serviceOptions[0];
    $$('[data-stall-only]').forEach(function (f) { f.hidden = !stall; });
    $('[data-file-label]').textContent = stall ? 'Floor plan (optional)' : 'Reference or brief (optional)';
    $$('input[name=service]', svcSeg).forEach(function (r) { r.checked = r.value === v; });
  }
  svcSeg.addEventListener('change', function (e) { setService(e.target.value); });
  var sel = $('[data-expo-select]');
  sel.innerHTML = '<option value="" disabled selected>Choose an expo</option>' + D.upcoming.map(function (u) { return '<option>' + esc(u) + '</option>'; }).join('');
  function prefill(size, expo) {
    setService(D.serviceOptions[0]);
    if (size) $('[data-size-field]').value = size;
    if (expo) { var o = $$('option', sel).filter(function (x) { return x.value === expo; })[0]; if (o) sel.value = expo; }
  }
  var form = $('[data-form]'), msg = $('[data-form-msg]');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = null;
    $$('[required]', form).filter(function (f) { return !f.closest('[hidden]'); }).forEach(function (f) {
      var ok = f.value.trim() !== '';
      f.closest('.field').classList.toggle('is-invalid', !ok);
      if (!ok && !bad) bad = f;
    });
    if (bad) { msg.className = 'form__msg'; msg.textContent = 'Please fill in the highlighted fields.'; bad.focus(); return; }
    msg.className = 'form__msg ok';
    msg.textContent = 'Prototype: the form is not connected. On the live site this goes straight to the team on WhatsApp and email.';
  });
  form.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('is-invalid'); });

  /* ---------- footer ---------- */
  $('[data-offices]').innerHTML = D.offices.map(function (o) { return '<li><strong>' + esc(o.city) + '</strong><span>' + esc(o.addr) + '</span></li>'; }).join('');
  $('[data-year]').textContent = new Date().getFullYear();

  /* ---------- section reveals (headings only, not everything) ---------- */
  if (HAS_GSAP && !RM) {
    $$('.section__head .h2, .process__intro .h2, .re__head .h2, .quote__intro .h2, .about .h2').forEach(function (h) {
      gsap.from(h, { y: 40, opacity: 0, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: h, start: 'top 85%', once: true } });
    });
    window.addEventListener('load', function () { ScrollTrigger.refresh(); });
  }
})();
