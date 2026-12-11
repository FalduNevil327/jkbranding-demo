/* JK Branding prototype v8: the shade card.
   Without JS or with reduced motion, every part renders in its final readable state:
   the fan open, the client panels stacked as blades. */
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

  // footer: copy email, only where the clipboard API exists
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    if (!navigator.clipboard) return;
    btn.hidden = false;
    var label = btn.querySelector('[data-copy-label]');
    btn.addEventListener('click', function () {
      navigator.clipboard.writeText(btn.dataset.copy).then(function () { label.textContent = 'Copied'; }, function () { label.textContent = 'Copy failed, use the link'; });
      setTimeout(function () { label.textContent = 'Copy'; }, 2500);
    });
  });

  if (!window.gsap || !window.ScrollTrigger) return;
  gsap.registerPlugin(ScrollTrigger);
  var mm = gsap.matchMedia();

  // The one load moment: the deck fans open from behind the JK blade.
  mm.add('(prefers-reduced-motion: no-preference)', function () {
    var lis = gsap.utils.toArray('.fan__deck > li');
    var jkAngle = '68deg';
    var n = lis.length;
    lis.forEach(function (li, i) {
      var end = li.style.getPropertyValue('--a').trim();
      gsap.fromTo(li, { '--a': jkAngle }, { '--a': end, duration: 1.4, ease: 'expo.out', delay: 0.15 + (n - 1 - i) * 0.05 });
    });
    gsap.from('.open__copy > *', { opacity: 0, y: 18, duration: 0.9, ease: 'expo.out', stagger: 0.06, delay: 0.35 });
  });

  // Desktop: the cases pin, and each client swings in over the last, pivoting on a rivet off the bottom-left,
  // like the next blade of a shade card. The index on the left is the closed deck.
  mm.add('(min-width: 1024px) and (min-height: 640px) and (prefers-reduced-motion: no-preference)', function () {
    var sec = document.querySelector('[data-cases]');
    if (!sec) return;
    var cases = gsap.utils.toArray('.case', sec);
    var links = gsap.utils.toArray('.cases__index a', sec);
    var n = cases.length;
    var hdr = document.querySelector('.hdr');
    var hdrH = function () { return hdr ? hdr.offsetHeight : 0; };
    sec.style.setProperty('--hdr', hdrH() + 'px');
    sec.classList.add('is-pinned');

    cases.forEach(function (c, i) { c.style.zIndex = i + 1; });
    gsap.set(cases.slice(1), { rotation: -95 });

    var shown = -1;
    var setCurrent = function (i) {
      if (i === shown) return;
      shown = i;
      links.forEach(function (a, j) { a.classList.toggle('is-on', j === i); if (j === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      cases.forEach(function (c, j) { c.inert = j !== i; });
    };
    setCurrent(0);

    // each swing takes 0.7 of a step; the rest is a hold so every client can be read
    var tl = gsap.timeline({
      defaults: { ease: 'power2.inOut', duration: 0.7 },
      scrollTrigger: {
        trigger: sec,
        pin: true,
        start: function () { return 'top ' + hdrH(); },
        end: function () { return '+=' + Math.round(innerHeight * 0.7 * (n - 1)); },
        invalidateOnRefresh: true,
        scrub: 0.6,
        onUpdate: function (st) { setCurrent(Math.max(0, Math.min(n - 1, Math.floor(st.progress * tl.duration() + 0.35)))); }
      }
    });
    for (var i = 1; i < n; i++) {
      tl.to(cases[i], { rotation: 0 }, i - 0.85);
    }
    tl.to({}, { duration: 0.3 });

    // index and in-page links jump to a client's resting point
    var st = tl.scrollTrigger;
    var jump = function (i) {
      var y = st.start + (st.end - st.start) * (Math.max(0, i - 0.1) / tl.duration());
      window.scrollTo({ top: Math.round(y), behavior: 'smooth' });
    };
    var onClick = function (e) {
      var a = e.target.closest('a[href^="#c-"]');
      if (!a) return;
      var i = cases.findIndex(function (c) { return '#' + c.id === a.getAttribute('href'); });
      if (i < 0) return;
      e.preventDefault();
      jump(i);
      history.replaceState(null, '', a.getAttribute('href'));
    };
    document.addEventListener('click', onClick);

    return function () {
      document.removeEventListener('click', onClick);
      sec.classList.remove('is-pinned');
      cases.forEach(function (c) { c.style.zIndex = ''; c.inert = false; });
      links.forEach(function (a) { a.classList.remove('is-on'); a.removeAttribute('aria-current'); });
      gsap.set(cases, { clearProps: 'transform' });
    };
  });
})();
