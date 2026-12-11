/* JK Branding prototype v7. One orchestrated moment (the sizes section) plus a short headline load.
   Everything renders in its final, readable state without JS or with reduced motion. */
(function () {
  'use strict';

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // phone menu
  var menuBtn = document.querySelector('[data-menu]');
  var nav = document.getElementById('nav');
  if (menuBtn && nav) {
    var setMenu = function (open) {
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.textContent = open ? 'Close' : 'Menu';
      nav.classList.toggle('is-open', open);
    };
    menuBtn.addEventListener('click', function () { setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); } });
  }

  // footer: copy email (only shown where the clipboard API exists)
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    if (!navigator.clipboard) return;
    btn.hidden = false;
    var label = btn.querySelector('[data-copy-label]');
    btn.addEventListener('click', function () {
      navigator.clipboard.writeText(btn.dataset.copy).then(function () { label.textContent = 'Copied'; }, function () { label.textContent = 'Copy failed, use the link'; });
      setTimeout(function () { label.textContent = 'Copy'; }, 2500);
    });
  });

  // services: swap the preview image on hover or focus (desktop)
  var prev = document.querySelector('[data-svc-img]');
  document.querySelectorAll('[data-svc] a').forEach(function (a) {
    var show = function () {
      if (!prev) return;
      prev.src = a.dataset.img;
      document.querySelectorAll('[data-svc] a.is-on').forEach(function (x) { x.classList.remove('is-on'); });
      a.classList.add('is-on');
    };
    a.addEventListener('mouseenter', show);
    a.addEventListener('focus', show);
  });
  var first = document.querySelector('[data-svc] a');
  if (first) first.classList.add('is-on');

  if (!window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  var mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', function () {
    // headline load: the type stretches from narrow to wide, as the work grows from card to stall
    gsap.from('.hero__h', { fontStretch: '75%', opacity: 0, duration: 1.1, ease: 'power3.out' });
    gsap.from('.hero__fig', { opacity: 0, y: 24, duration: 0.9, delay: 0.25, ease: 'power3.out' });
  });

  mm.add('(min-width: 960px) and (min-height: 600px) and (prefers-reduced-motion: no-preference)', function () {
    var sec = document.querySelector('[data-sz]');
    if (!sec) return;
    var items = gsap.utils.toArray('.sz__item', sec);
    var pics = items.map(function (li) { return li.querySelector('a'); });
    var imgs = items.map(function (li) { return li.querySelector('img'); });
    var caps = items.map(function (li) { return li.querySelector('.sz__cap'); });
    var vals = items.map(function (li) { return li.querySelector('.dim__val').innerHTML; });
    var widths = items.map(function (li) { return li.style.getPropertyValue('--w').trim(); });
    var bar = sec.querySelector('[data-ruler]');
    var out = sec.querySelector('[data-ruler-val]');
    var head = sec.querySelector('[data-sz-h]');
    var n = items.length;
    var hdr = document.querySelector('.hdr');
    var hdrH = function () { return hdr ? hdr.offsetHeight : 0; };
    sec.style.setProperty('--hdr', hdrH() + 'px');
    sec.classList.add('is-pinned');

    // Scale each piece so its drawn AREA grows step by step (card smallest, stall largest),
    // whatever the image's shape. Measured on the stage at scale 1.
    var stage = sec.querySelector('[data-sz-list]');
    var sc = (function () {
      var H = pics[0].clientHeight || stage.clientHeight * 0.85;
      var W = stage.clientWidth;
      var base = imgs.map(function (im) {
        var r = (+im.getAttribute('width')) / (+im.getAttribute('height'));
        var w = Math.min(H * r, W);
        return w * (w / r);
      });
      var max = base[n - 1];
      return base.map(function (a, i) {
        var f = 0.3 + 0.7 * i / (n - 1);          // linear in size, so the area grows as f squared
        return Math.min(1, Math.sqrt(max * f * f / a));
      });
    })();

    var shown = -1;
    var setCurrent = function (i) {
      if (i === shown) return;
      shown = i;
      out.innerHTML = vals[i];
      items.forEach(function (li, j) { li.style.pointerEvents = j === i ? 'auto' : 'none'; });
    };

    // opacity only (never visibility), so every link stays reachable by keyboard and screen reader
    gsap.set(pics.concat(caps), { opacity: 0 });
    gsap.set([pics[0], caps[0]], { opacity: 1 });
    pics.forEach(function (a, i) { gsap.set(a, { scale: sc[i], transformOrigin: '50% 100%' }); });
    gsap.set(bar, { width: widths[0] });
    gsap.set(head, { fontStretch: '75%' });
    setCurrent(0);

    // step i changes between t = i-0.8 and i-0.2, so every piece holds still for a moment
    var tl = gsap.timeline({
      defaults: { ease: 'power1.inOut', duration: 0.6 },
      scrollTrigger: {
        trigger: sec,
        pin: '.sz__pin',
        start: function () { return 'top ' + hdrH(); },
        end: function () { return '+=' + Math.round(innerHeight * 0.6 * (n - 1)); },
        invalidateOnRefresh: true,
        scrub: 0.5,
        onUpdate: function (st) {
          setCurrent(Math.max(0, Math.min(n - 1, Math.floor(st.progress * tl.duration() + 0.5))));
        }
      }
    });
    for (var i = 1; i < n; i++) {
      var t = i - 0.8;
      tl.to(pics[i - 1], { opacity: 0, scale: sc[i - 1] * 1.12 }, t)
        .fromTo(pics[i], { opacity: 0, scale: sc[i] * 0.82 }, { opacity: 1, scale: sc[i] }, t)
        .to(caps[i - 1], { opacity: 0, duration: 0.3 }, t)
        .to(caps[i], { opacity: 1, duration: 0.3 }, t + 0.3)
        .to(bar, { width: widths[i] }, t)
        .to(head, { fontStretch: (75 + 50 * i / (n - 1)) + '%' }, t);
    }
    tl.to({}, { duration: 0.4 });

    // keyboard: tabbing to a piece scrolls the section to that piece's resting point
    var st = tl.scrollTrigger;
    var onFocus = function (e) {
      var i = items.indexOf(e.target.closest('.sz__item'));
      if (i < 0) return;
      var y = st.start + (st.end - st.start) * (Math.max(0, i - 0.1) / tl.duration());
      window.scrollTo(0, Math.round(y));
    };
    sec.addEventListener('focusin', onFocus);

    return function () {
      sec.removeEventListener('focusin', onFocus);
      sec.classList.remove('is-pinned');
      gsap.set(pics.concat(caps, [bar, head]), { clearProps: 'all' });
      items.forEach(function (li) { li.style.pointerEvents = ''; });
      out.innerHTML = vals[0];
    };
  });
})();
