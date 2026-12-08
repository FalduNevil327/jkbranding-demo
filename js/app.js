/* JK Branding prototype v2: shared behaviour for every page */
(function () {
  'use strict';
  var D = window.JK || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FINE = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var HAS_GSAP = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';
  var page = document.body.dataset.page;

  if (HAS_GSAP) gsap.registerPlugin(ScrollTrigger);
  if (HAS_GSAP && window.SplitText) gsap.registerPlugin(SplitText);

  /* ---------- smooth scroll ---------- */
  var lenis = null;
  if (!RM && window.Lenis && HAS_GSAP) {
    lenis = new Lenis({ lerp: 0.11, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }
  function scrollToEl(el) {
    if (lenis) lenis.scrollTo(el, { offset: -80 });
    else el.scrollIntoView({ behavior: RM ? 'auto' : 'smooth' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a || a.getAttribute('href') === '#') return;
    var t = document.getElementById(a.getAttribute('href').slice(1));
    if (t) { e.preventDefault(); scrollToEl(t); }
  });
  if (location.hash) {
    var target = document.getElementById(location.hash.slice(1));
    if (target) setTimeout(function () { scrollToEl(target); }, 300);
  }

  /* ---------- page wipe between pages ---------- */
  var wipe = $('.wipe');
  if (wipe && HAS_GSAP && !RM) {
    if (sessionStorage.getItem('jk-wipe')) {
      sessionStorage.removeItem('jk-wipe');
      gsap.set(wipe, { scaleY: 1, transformOrigin: 'top' });
      gsap.to(wipe, { scaleY: 0, duration: .7, ease: 'power3.inOut', delay: .05 });
    }
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[href]');
      if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
      var href = a.getAttribute('href');
      if (!/^[\w-]+\.html(#.*)?$/.test(href)) return;
      if (href.split('#')[0] === location.pathname.split('/').pop() && href.indexOf('#') > -1) return;
      e.preventDefault();
      try { sessionStorage.setItem('jk-wipe', '1'); } catch (err) { /* ignore */ }
      gsap.set(wipe, { transformOrigin: 'bottom' });
      gsap.to(wipe, { scaleY: 1, duration: .55, ease: 'power3.inOut', onComplete: function () { location.href = href; } });
    });
    window.addEventListener('pageshow', function (e) { if (e.persisted) gsap.set(wipe, { scaleY: 0 }); });
  }

  /* ---------- header ---------- */
  var hdr = $('[data-header]'), lastY = 0;
  function onScroll() {
    var y = window.scrollY;
    hdr.classList.toggle('is-scrolled', y > 8);
    hdr.classList.toggle('is-hidden', y > 300 && y > lastY && !document.body.classList.contains('menu-open'));
    lastY = y;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var menuBtn = $('[data-menu-btn]'), menu = $('[data-menu]');
  if (menuBtn) menuBtn.addEventListener('click', function () {
    var open = menuBtn.getAttribute('aria-expanded') !== 'true';
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.textContent = open ? 'Close' : 'Menu';
    menu.style.paddingTop = (hdr.getBoundingClientRect().bottom + 24) + 'px';
    menu.hidden = !open;
    document.body.classList.toggle('menu-open', open);
    if (lenis) open ? lenis.stop() : lenis.start();
    if (open && HAS_GSAP && !RM) gsap.from($$('nav a', menu), { yPercent: 60, opacity: 0, duration: .5, stagger: .04, ease: 'power3.out' });
  });

  /* ---------- headline and paragraph reveals ---------- */
  if (HAS_GSAP && window.SplitText && !RM) {
    document.fonts.ready.then(function () {
      $$('[data-split]').forEach(function (el) {
        var s = SplitText.create(el, { type: 'lines', mask: 'lines', linesClass: 'ln' });
        gsap.from(s.lines, { yPercent: 105, duration: 1, ease: 'power4.out', stagger: .08, scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
      });
      $$('[data-lines]').forEach(function (el) {
        var s = SplitText.create(el, { type: 'lines', linesClass: 'ln' });
        gsap.from(s.lines, { opacity: .12, duration: .9, ease: 'power2.out', stagger: .07, scrollTrigger: { trigger: el, start: 'top 80%', once: true } });
      });
    });
  }

  /* image reveals */
  var reveals = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !RM) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else reveals.forEach(function (el) { el.classList.add('is-in'); });

  /* ---------- home: reel ---------- */
  var reel = $('[data-reel]');
  if (reel) {
    var data = JSON.parse(reel.dataset.reel), slides = $$('[data-slide]', reel), cur = 0, timer;
    var nEl = $('[data-reel-n]'), nameEl = $('[data-reel-name]'), metaEl = $('[data-reel-meta]'), linkEl = $('[data-reel-link]');
    function show(i) {
      cur = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('is-on', k === cur); });
      nEl.textContent = String(cur + 1).padStart(2, '0');
      nameEl.textContent = data[cur].name;
      metaEl.textContent = data[cur].meta;
      linkEl.href = 'case-' + data[cur].id + '.html';
    }
    function auto() { clearInterval(timer); if (!RM) timer = setInterval(function () { show(cur + 1); }, 5200); }
    $('[data-reel-next]').addEventListener('click', function () { show(cur + 1); auto(); });
    $('[data-reel-prev]').addEventListener('click', function () { show(cur - 1); auto(); });
    document.addEventListener('visibilitychange', function () { if (document.hidden) clearInterval(timer); else auto(); });
    auto();
  }

  /* ---------- expo index: cursor-follow preview ---------- */
  var lists = $$('[data-index]');
  if (lists.length && FINE && HAS_GSAP) {
    var pv = document.createElement('div');
    pv.className = 'ix-preview';
    pv.setAttribute('aria-hidden', 'true');
    pv.innerHTML = '<img alt="">';
    document.body.appendChild(pv);
    var pvImg = pv.firstChild;
    var xTo = gsap.quickTo(pv, 'x', { duration: .55, ease: 'power3' });
    var yTo = gsap.quickTo(pv, 'y', { duration: .55, ease: 'power3' });
    var on = false;
    window.addEventListener('mousemove', function (e) {
      xTo(Math.min(e.clientX + 28, window.innerWidth - 360));
      yTo(Math.min(e.clientY - 120, window.innerHeight - 270));
    }, { passive: true });
    lists.forEach(function (list) {
      list.addEventListener('mouseover', function (e) {
        var row = e.target.closest('.ix__row');
        if (!row) return;
        if (pvImg.getAttribute('src') !== row.dataset.img) pvImg.src = row.dataset.img;
        if (!on) { on = true; gsap.to(pv, { opacity: 1, scale: 1, duration: .35, ease: 'power3.out' }); }
      });
      list.addEventListener('mouseleave', function () { on = false; gsap.to(pv, { opacity: 0, scale: .85, duration: .3, ease: 'power2.in' }); });
    });
  }

  /* ---------- viewer for stalls without a case study ---------- */
  var viewer = $('[data-viewer]');
  function stallById(id) {
    if (id.indexOf('earlier-') === 0) { var e = D.earlier[+id.slice(8)]; return e && { client: e.client, img: e.img, meta: 'Earlier stall design' }; }
    var s = (D.stalls || []).filter(function (x) { return x.id === id; })[0];
    if (!s) return null;
    return { client: s.client, img: s.img.replace('-sm.webp', '.webp'), meta: s.expo + ', ' + s.city + ' · ' + s.year + ' · ' + s.sqm + ' m²' };
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-view]');
    if (!a || !viewer) return;
    e.preventDefault();
    var s = stallById(a.dataset.view);
    if (!s) return;
    $('[data-viewer-img]').src = s.img;
    $('[data-viewer-img]').alt = '3D design of the ' + s.client + ' stall';
    $('[data-viewer-title]').textContent = s.client;
    $('[data-viewer-meta]').textContent = s.meta;
    viewer.showModal();
    if (lenis) lenis.stop();
  });
  if (viewer) {
    viewer.addEventListener('close', function () { if (lenis) lenis.start(); });
    viewer.addEventListener('click', function (e) { if (e.target === viewer || e.target.closest('[data-viewer-close]')) viewer.close(); });
  }

  /* ---------- work: filters and view toggle ---------- */
  var filters = $('[data-filters]');
  if (filters) {
    var items = $$('.wg__item', $('[data-grid]')), rows = $$('[data-index-view] li'), count = $('[data-count]');
    var setCount = function (n) { count.textContent = n + (n === 1 ? ' stall' : ' stalls'); };
    setCount(items.length);
    filters.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      $$('button', filters).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      var f = b.dataset.f, n = 0;
      items.forEach(function (it) { var ok = f === 'all' || it.dataset.cat === f; it.hidden = !ok; if (ok) n++; });
      rows.forEach(function (li) { var r = li.firstElementChild; li.hidden = !(f === 'all' || r.dataset.cat === f); });
      setCount(n);
      if (HAS_GSAP && !RM) gsap.fromTo(items.filter(function (i) { return !i.hidden; }), { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .55, stagger: .03, ease: 'power3.out', clearProps: 'transform' });
      if (HAS_GSAP) ScrollTrigger.refresh();
    });
    var views = $('[data-views]'), grid = $('[data-grid]'), ixv = $('[data-index-view]');
    views.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      $$('button', views).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      var isIx = b.dataset.v === 'index';
      grid.hidden = isIx; ixv.hidden = !isIx;
      if (HAS_GSAP) ScrollTrigger.refresh();
    });
  }

  /* ---------- case study: sticky views ---------- */
  var seq = $('[data-views-seq]');
  if (seq) {
    var caps = $$('.views__cap', seq), imgs = $$('.views__img', seq);
    var setView = function (k) {
      caps.forEach(function (c) { c.classList.toggle('is-on', +c.dataset.k === k); });
      imgs.forEach(function (im) { im.classList.toggle('is-on', +im.dataset.k === k); });
    };
    if (HAS_GSAP) caps.forEach(function (c) {
      ScrollTrigger.create({ trigger: c, start: 'top 55%', end: 'bottom 55%', onToggle: function (st) { if (st.isActive) setView(+c.dataset.k); } });
    });
  }

  /* ---------- stalls: size scale ---------- */
  var sizeScale = $('[data-size-scale]');
  if (sizeScale) {
    var marks = $$('.size__mark', sizeScale);
    var sImg = $('[data-size-img]'), sSqm = $('[data-size-sqm]'), sName = $('[data-size-name]'), sMeta = $('[data-size-meta]'), sLink = $('[data-size-link]');
    var pick = function (id, focus) {
      var s = D.stalls.filter(function (x) { return x.id === id; })[0];
      if (!s) return;
      marks.forEach(function (m) { m.setAttribute('aria-selected', String(m.dataset.id === id)); m.tabIndex = m.dataset.id === id ? 0 : -1; });
      var big = s.case ? (D.cases.filter(function (c) { return c.id === s.case; })[0].views[0].img) : s.img.replace('-sm.webp', '.webp');
      var apply = function () {
        sImg.src = big; sImg.alt = '3D design of the ' + s.client + ' stall';
        sImg.classList.toggle('is-fill', /cases\/(senisto-[234]|alfa-|navitas-|plasma-[234])/.test(big));
        sSqm.innerHTML = s.sqm + '&nbsp;m&sup2;';
        sName.textContent = s.client;
        sMeta.textContent = s.expo + ', ' + s.city + ' · ' + s.year;
        sLink.innerHTML = s.case ? '<a class="link" href="case-' + s.case + '.html">Read the case study <span class="arr" aria-hidden="true">&rarr;</span></a>' : '<a class="link" href="#brief">Plan a stall this size <span class="arr" aria-hidden="true">&rarr;</span></a>';
      };
      if (HAS_GSAP && !RM) gsap.to([sImg, sSqm], { opacity: 0, duration: .15, onComplete: function () { apply(); gsap.to([sImg, sSqm], { opacity: 1, duration: .35 }); } });
      else apply();
      if (focus) marks.filter(function (m) { return m.dataset.id === id; })[0].focus();
    };
    sizeScale.addEventListener('click', function (e) { var m = e.target.closest('.size__mark'); if (m) pick(m.dataset.id); });
    if (FINE) sizeScale.addEventListener('mouseover', function (e) { var m = e.target.closest('.size__mark'); if (m && m.getAttribute('aria-selected') !== 'true') pick(m.dataset.id); });
    sizeScale.addEventListener('keydown', function (e) {
      var i = marks.findIndex(function (m) { return m.getAttribute('aria-selected') === 'true'; });
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
        e.preventDefault();
        var n = Math.max(0, Math.min(marks.length - 1, i + (e.key === 'ArrowRight' ? 1 : -1)));
        pick(marks[n].dataset.id, true);
      }
    });
    marks.forEach(function (m) { m.setAttribute('aria-selected', 'false'); m.tabIndex = -1; });
    var first = marks.filter(function (m) { return m.dataset.id === 'senisto'; })[0];
    first.setAttribute('aria-selected', 'true'); first.tabIndex = 0;
    if (HAS_GSAP && !RM) gsap.from(marks, { scaleY: 0, transformOrigin: 'bottom', duration: .6, stagger: .025, ease: 'power3.out', scrollTrigger: { trigger: sizeScale, start: 'top 85%', once: true } });
  }

  /* ---------- stalls: dot-matrix map ---------- */
  var svg = $('[data-map]');
  if (svg && D.outline) {
    var K = Math.cos(22 * Math.PI / 180), S = 20.5, PX = 64, PY = 24;
    var proj = function (lon, lat) { return [PX + (lon - 68) * K * S, PY + (37.4 - lat) * S]; };
    var poly = D.outline.map(function (p) { return proj(p[0], p[1]); });
    var inside = function (x, y) {
      var c = false;
      for (var i = 0, j = poly.length - 1; i < poly.length; j = i++) {
        var xi = poly[i][0], yi = poly[i][1], xj = poly[j][0], yj = poly[j][1];
        if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
      }
      return c;
    };
    var dots = '';
    for (var y = 6; y < 680; y += 11) for (var x = 6; x < 650; x += 11) if (inside(x, y)) dots += '<circle class="d" cx="' + x + '" cy="' + y + '" r="2.6"/>';
    var pins = D.cities.map(function (c, i) {
      var p = proj(c.lon, c.lat), n = c.expos.length, r = 4 + n * 1.6;
      var left = ['Rajkot', 'Jamnagar', 'Surat', 'Mumbai'].indexOf(c.name) > -1;
      var dy = c.name === 'Gandhinagar' ? -10 : c.name === 'Rajkot' ? 24 : 4;
      return '<g class="pin' + (n >= 2 ? '' : ' pin--minor') + '" data-i="' + i + '">' +
        '<circle class="halo" cx="' + p[0] + '" cy="' + p[1] + '" r="' + (r + 9) + '"/>' +
        '<circle class="core" cx="' + p[0] + '" cy="' + p[1] + '" r="' + Math.min(r, 9) + '"/>' +
        '<text x="' + (left ? p[0] - r - 12 : p[0] + r + 12) + '" y="' + (p[1] + dy) + '" text-anchor="' + (left ? 'end' : 'start') + '">' + esc(c.name) + '</text></g>';
    }).join('');
    svg.innerHTML = '<g>' + dots + '</g>' + pins;
    var mlist = $('[data-map-list]');
    mlist.innerHTML = D.cities.map(function (c, i) {
      return '<button type="button" class="map__city" data-i="' + i + '"><strong>' + esc(c.name) + '</strong><em>' + c.expos.length + (c.expos.length > 1 ? ' expos' : ' expo') + '</em><span>' + c.expos.map(esc).join(' · ') + '</span></button>';
    }).join('');
    var setCity = function (i) {
      $$('.pin', svg).forEach(function (g) { g.classList.toggle('is-on', g.dataset.i == i); });
      $$('.map__city', mlist).forEach(function (b) { b.classList.toggle('is-on', b.dataset.i == i); });
    };
    ['mouseover', 'focusin', 'click'].forEach(function (ev) {
      mlist.addEventListener(ev, function (e) { var b = e.target.closest('.map__city'); if (b) setCity(b.dataset.i); });
    });
    ['mouseover', 'click'].forEach(function (ev) {
      svg.addEventListener(ev, function (e) { var g = e.target.closest('.pin'); if (g) setCity(g.dataset.i); });
    });
    setCity(0);
  }

  /* ---------- drag to scroll (real-estate rail) ---------- */
  $$('[data-drag]').forEach(function (rail) {
    if (!FINE) return;
    var down = false, sx = 0, sl = 0, moved = false;
    rail.addEventListener('pointerdown', function (e) { down = true; moved = false; sx = e.clientX; sl = rail.scrollLeft; });
    window.addEventListener('pointermove', function (e) {
      if (!down) return;
      var dx = e.clientX - sx;
      if (Math.abs(dx) > 4) { moved = true; rail.classList.add('is-drag'); }
      rail.scrollLeft = sl - dx;
    });
    window.addEventListener('pointerup', function () { down = false; rail.classList.remove('is-drag'); });
    rail.addEventListener('click', function (e) { if (moved) e.preventDefault(); }, true);
  });

  /* ---------- forms ---------- */
  $$('[data-form]').forEach(function (form) {
    var seg = $('[data-service]', form);
    seg.innerHTML = D.serviceOptions.map(function (o, i) {
      return '<label><input type="radio" name="service" value="' + esc(o) + '"' + (i === 0 ? ' checked' : '') + '><span>' + esc(o) + '</span></label>';
    }).join('');
    var sel = $('[data-expo-select]', form);
    sel.innerHTML = '<option value="" disabled selected>Choose an expo</option>' + D.expoOptions.map(function (u) { return '<option>' + esc(u) + '</option>'; }).join('');
    var stallOnly = $$('[data-stall-only]', form);
    var setService = function (v) { stallOnly.forEach(function (f) { f.hidden = v !== D.serviceOptions[0]; }); };
    seg.addEventListener('change', function (e) { setService(e.target.value); });
    setService(D.serviceOptions[0]);
    var msg = $('[data-form-msg]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = null;
      $$('[required]', form).filter(function (f) { return !f.closest('[hidden]'); }).forEach(function (f) {
        var empty = !String(f.value || '').trim();
        f.closest('.field').classList.toggle('is-invalid', empty);
        if (empty && !bad) bad = f;
      });
      if (bad) { msg.className = 'form__msg'; msg.textContent = 'Please fill in the highlighted fields.'; bad.focus(); return; }
      msg.className = 'form__msg ok';
      msg.textContent = 'Prototype: the form is not connected yet. On the live site it goes to the team by email and WhatsApp.';
    });
    form.addEventListener('input', function (e) { var f = e.target.closest('.field'); if (f) f.classList.remove('is-invalid'); });
  });

  /* ---------- copy email ---------- */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var label = $('[data-copy-label]', b);
      var done = function () { label.textContent = 'Copied'; setTimeout(function () { label.textContent = 'Copy'; }, 1800); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(b.dataset.copy).then(done, function () { location.href = 'mailto:' + b.dataset.copy; });
      else location.href = 'mailto:' + b.dataset.copy;
    });
  });

  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* refresh positions once images have loaded */
  window.addEventListener('load', function () { if (HAS_GSAP) ScrollTrigger.refresh(); });
})();
