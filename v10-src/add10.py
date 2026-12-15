# Added to gen10.py: 3D stall sizer + GSAP motion. Exec'd inside gen10 before the document is assembled.
ST = [("stalls/rakshitam.webp","Rakshitam",18), ("livolla.webp","Livolla",42), ("navitas-ecamex.webp","Navitas Solar",45),
      ("intoai.webp","Into AI",60), ("senisto-1.webp","Senisto",84), ("plasma.webp","Plasma",110),
      ("sunbond-versil.webp","Sunbond & Versil",132), ("alfa.webp","Alfa Foundry",150)]
DEF = 4
sz_btns = "".join(f'<button type="button" data-sz="{i}" aria-pressed="{"true" if i==DEF else "false"}">{a}&nbsp;m&sup2;</button>' for i,(f,n,a) in enumerate(ST))
sz_figs = "".join(f'<figure class="sz__f{" is-on" if i==DEF else ""}">{img(get(f), lazy=i!=DEF)}<figcaption><b>{E(get(f)[3])}</b><span>{E(get(f)[4])}</span></figcaption></figure>' for i,(f,n,a) in enumerate(ST))
person = '<svg viewBox="0 0 50 175" aria-hidden="true"><circle cx="25" cy="13" r="11"/><path d="M9 34q0-8 8-8h16q8 0 8 8v62h-7v79h-8V110h-2v65h-8V96H9z"/></svg>'
SIZER = f'''
<section class="wrap sec sz" id="stall-size" aria-labelledby="sz-h">
  <div class="sec__top"><h2 class="h2" id="sz-h">How big is your stall?</h2><p>Pick a size. The model shows the floor to scale, with a person for height. Next to it is the stall we built at that size.</p></div>
  <div class="sz__btns" role="group" aria-label="Stall size">{sz_btns}</div>
  <div class="sz__grid">
    <div class="tile sz__scene" tabindex="0" role="img" aria-label="3D model of a stall. Drag, or use the arrow keys, to turn it." aria-describedby="sz-dim">
      <div class="rig">
        <div class="fl"></div>
        <div class="wb"><span class="wb__fa"><b class="sz__name">Senisto</b></span></div>
        <div class="wl"></div>
        <div class="ct"><i class="ct__t"></i><i class="ct__f"></i><i class="ct__b"></i><i class="ct__l"></i><i class="ct__r"></i></div>
        <div class="pp">{person}</div>
      </div>
      <p class="sz__hint" aria-hidden="true">Drag to turn</p>
    </div>
    <div class="sz__side">
      <div class="sz__photo">{sz_figs}</div>
      <div class="sz__meta">
        <p class="sz__area"><b class="sz__n">84</b><span>m&sup2;</span></p>
        <p id="sz-dim" class="sz__dim" aria-live="polite">About <span class="sz__wd">11.2 m by 7.5 m</span> of floor.</p>
        <a class="btn" href="#contact">Ask for a stall this size</a>
      </div>
    </div>
  </div>
</section>'''
BODY = BODY.replace('<section class="wrap sec" id="about"', SIZER + '\n<section class="wrap sec" id="about"', 1)

CSS += """
/* stall sizer */
.sz { padding-bottom: 0; }
.sz__btns { display: flex; gap: .5rem; overflow-x: auto; margin-top: 2rem; padding: 3px 3px .5rem; scrollbar-width: none; }
.sz__btns button { flex: none; min-height: 2.9rem; padding: .5rem 1.1rem; border: 2px solid #4A433A; border-radius: 999px; background: transparent; color: #F4F1EC; font: 700 .9375rem/1 'Mona Sans'; cursor: pointer; transition: background-color .2s, border-color .2s, color .2s; }
.sz__btns button:hover { border-color: #F4F1EC; }
.sz__btns button[aria-pressed=true] { background: var(--jk); border-color: var(--jk); color: var(--ink); }
.sz__grid { display: grid; gap: var(--gap); margin-top: 1.25rem; }
.sz__scene { --m: 20px; --w: 224px; --d: 150px; --h: calc(var(--m) * 3); --rx: 60deg; --rz: -32deg;
  aspect-ratio: 1; perspective: 1800px; cursor: grab; touch-action: pan-y; user-select: none;
  background: radial-gradient(ellipse 70% 55% at 50% 62%, #3A3128, var(--tile) 72%); }
.sz__scene:active { cursor: grabbing; }
.rig { position: absolute; left: 54%; top: 52%; width: var(--w); height: var(--d); margin: calc(var(--d) / -2) 0 0 calc(var(--w) / -2); transform-style: preserve-3d; transform: rotateX(var(--rx)) rotateZ(var(--rz)); }
.rig > * { position: absolute; }
.fl { inset: 0; background-color: #4A3F35; background-image: linear-gradient(rgba(255,255,255,.14) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.14) 1px, transparent 1px); background-size: var(--m) var(--m); box-shadow: 0 0 0 2px var(--jk), 0 0 60px rgba(232,104,26,.25); }
.wb { left: 0; top: calc(var(--h) * -1); width: var(--w); height: var(--h); transform-origin: bottom; transform: rotateX(-90deg); background: linear-gradient(#F4F1EC, #DCD6CC); display: grid; align-content: start; }
.wb__fa { display: grid; place-items: center; height: calc(var(--m) * .9); background: var(--jk); color: var(--ink); overflow: hidden; }
.wb__fa b { font: 850 calc(var(--m) * .5)/1 'Mona Sans'; font-stretch: 118%; letter-spacing: -.02em; white-space: nowrap; }
.wl { left: calc(var(--h) * -1); top: 0; width: var(--h); height: var(--d); transform-origin: right; transform: rotateY(90deg); background: linear-gradient(90deg, #B9500F, #D25C14); }
.ct { left: calc(var(--w) - var(--m) * 2.6); top: calc(var(--d) - var(--m) * 1.7); width: calc(var(--m) * 1.8); height: calc(var(--m) * .7); transform-style: preserve-3d; }
.ct i { position: absolute; display: block; }
.ct__t { inset: 0; transform: translateZ(calc(var(--m) * 1.05)); background: #F4F1EC; }
.ct__f, .ct__b { left: 0; width: 100%; height: calc(var(--m) * 1.05); transform-origin: bottom; background: var(--jk); }
.ct__f { top: calc(100% - var(--m) * 1.05); transform: rotateX(-90deg); }
.ct__b { top: calc(var(--m) * -1.05); transform: rotateX(-90deg); background: #B9500F; }
.ct__l, .ct__r { top: 0; height: 100%; width: calc(var(--m) * 1.05); background: #D25C14; }
.ct__l { left: calc(var(--m) * -1.05); transform-origin: right; transform: rotateY(90deg); }
.ct__r { left: 100%; transform-origin: left; transform: rotateY(-90deg); }
.pp { left: calc(var(--m) * 1.4); top: calc(var(--d) - var(--m) * 2.95); width: calc(var(--m) * .5); height: calc(var(--m) * 1.75); transform-origin: bottom; transform: rotateX(-90deg); }
.pp svg { width: 100%; height: 100%; fill: #F4F1EC; }
.sz__hint { position: absolute; left: 1rem; bottom: .9rem; color: var(--mute-d); font-size: .8125rem; font-weight: 600; }
.sz__side { display: grid; gap: var(--gap); }
.sz__photo { position: relative; aspect-ratio: 16/10; border-radius: var(--r); overflow: hidden; background: var(--tile); }
.sz__f { position: absolute; inset: 0; opacity: 0; transition: opacity .5s var(--ease); }
.sz__f.is-on { opacity: 1; z-index: 1; }
.sz__f img { width: 100%; height: 100%; object-fit: cover; }
.sz__f figcaption { position: absolute; left: .75rem; bottom: .75rem; right: .75rem; width: fit-content; padding: .5rem .9rem; border-radius: .8rem; background: rgba(22,19,15,.88); font-size: .875rem; line-height: 1.3; }
.sz__f figcaption b { display: block; }
.sz__f figcaption span { color: var(--mute-d); }
.sz__meta { border-radius: var(--r); background: #F4F1EC; color: var(--ink); padding: clamp(1.25rem, 2.4vw, 2rem); display: grid; gap: .75rem; justify-items: start; align-content: end; }
.sz__area { display: flex; align-items: baseline; gap: .4rem; }
.sz__area b { font: 850 clamp(3.4rem, 7vw, 6.5rem)/.9 'Mona Sans'; font-stretch: 122%; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }
.sz__area span { font: 800 clamp(1.4rem, 2.4vw, 2.2rem)/1 'Mona Sans'; }
.sz__dim { color: var(--mute); }
.sz__meta .btn:hover { background: var(--ink); border-color: var(--ink); color: #fff; }
@media (min-width: 1024px) { .sz__grid { grid-template-columns: 7fr 5fr; } .sz__scene { aspect-ratio: auto; min-height: 34rem; } .sz__side { grid-template-rows: auto 1fr; } }
.tilt { transform-style: preserve-3d; will-change: transform; }
.h1w { display: inline-block; overflow: hidden; vertical-align: top; padding-bottom: .06em; margin-bottom: -.06em; }
.h1w > span { display: inline-block; }
"""

JS += r"""
(function(){
  var rm = matchMedia('(prefers-reduced-motion: reduce)').matches, G = window.gsap;
  var ST = """ + __import__('json').dumps([[n, a] for f,n,a in ST]) + r""";
  // ---- 3D stall sizer
  var sc = document.querySelector('.sz__scene'), rig = sc.querySelector('.rig');
  var st = { w: 0, d: 0, rx: 60, rz: -32 }, cur = """ + str(DEF) + r""", m = 20;
  function dims(a){ var w = Math.sqrt(a * 1.5); return { w: w, d: a / w }; }
  function apply(){ sc.style.setProperty('--m', m + 'px'); sc.style.setProperty('--w', (st.w * m) + 'px'); sc.style.setProperty('--d', (st.d * m) + 'px'); sc.style.setProperty('--rx', st.rx + 'deg'); sc.style.setProperty('--rz', st.rz + 'deg'); }
  function fit(){ m = Math.max(12, Math.min(sc.clientWidth / 21, sc.clientHeight / 15)); apply(); }
  var d0 = dims(ST[cur][1]); st.w = d0.w; st.d = d0.d; fit(); addEventListener('resize', fit);
  var bs = [].slice.call(document.querySelectorAll('[data-sz]')), fs = [].slice.call(document.querySelectorAll('.sz__f'));
  var nEl = document.querySelector('.sz__n'), wdEl = document.querySelector('.sz__wd'), nmEl = document.querySelector('.sz__name'), num = { v: ST[cur][1] };
  function pick(i){
    cur = i; var t = dims(ST[i][1]);
    bs.forEach(function(b, j){ b.setAttribute('aria-pressed', String(j === i)); });
    fs.forEach(function(f, j){ f.classList.toggle('is-on', j === i); });
    nmEl.textContent = ST[i][0]; wdEl.textContent = t.w.toFixed(1) + ' m by ' + t.d.toFixed(1) + ' m';
    if (G && !rm) { G.to(st, { w: t.w, d: t.d, duration: .9, ease: 'power3.inOut', onUpdate: apply }); G.to(num, { v: ST[i][1], duration: .9, ease: 'power3.inOut', onUpdate: function(){ nEl.textContent = Math.round(num.v); } }); }
    else { st.w = t.w; st.d = t.d; apply(); nEl.textContent = ST[i][1]; }
  }
  bs.forEach(function(b, i){ b.addEventListener('click', function(){ pick(i); }); });
  var sway = (G && !rm) ? G.to(st, { rz: -18, duration: 4, ease: 'sine.inOut', yoyo: true, repeat: -1, onUpdate: apply }) : null;
  function stop(){ if (sway) { sway.kill(); sway = null; } }
  var drag = null;
  sc.addEventListener('pointerdown', function(e){ stop(); drag = { x: e.clientX, y: e.clientY, rz: st.rz, rx: st.rx }; sc.setPointerCapture(e.pointerId); });
  sc.addEventListener('pointermove', function(e){ if (!drag) return; st.rz = drag.rz + (e.clientX - drag.x) * .35; st.rx = Math.max(40, Math.min(75, drag.rx - (e.clientY - drag.y) * .2)); apply(); });
  ['pointerup', 'pointercancel'].forEach(function(n){ sc.addEventListener(n, function(){ drag = null; }); });
  sc.addEventListener('keydown', function(e){ var k = e.key; if (!/^Arrow/.test(k)) return; e.preventDefault(); stop();
    if (k === 'ArrowLeft') st.rz -= 10; if (k === 'ArrowRight') st.rz += 10;
    if (k === 'ArrowUp') st.rx = Math.min(75, st.rx + 5); if (k === 'ArrowDown') st.rx = Math.max(40, st.rx - 5); apply(); });

  if (!G || rm) return;
  G.registerPlugin(ScrollTrigger);
  // ---- hero entrance: one orchestrated moment
  var h1 = document.getElementById('h');
  h1.innerHTML = h1.textContent.trim().split(/\s+/).map(function(w){ return '<span class="h1w"><span>' + w + '</span></span>'; }).join(' ');
  var tl = G.timeline({ defaults: { ease: 'expo.out' } });
  tl.from('.hall > .tile, .t-cols > .tile, .t-side > .tile', { opacity: 0, y: 40, scale: .94, duration: 1.1, stagger: .08 })
    .from('.h1w > span', { yPercent: 110, duration: 1, stagger: .06 }, .15)
    .from('.t-head p, .t-head dl', { opacity: 0, y: 16, duration: .8, stagger: .08 }, .55);
  // ---- count-ups
  [].slice.call(document.querySelectorAll('[data-count]')).forEach(function(el){
    var to = +el.dataset.count, o = { v: 0 };
    G.to(o, { v: to, duration: 1.6, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true }, onUpdate: function(){ el.textContent = Math.round(o.v) + (el.dataset.suffix || ''); } });
  });
  // ---- stall model rises when scrolled to
  G.from(st, { rx: 85, duration: 1.4, ease: 'power3.out', onUpdate: apply, scrollTrigger: { trigger: sc, start: 'top 75%', once: true } });
  // ---- 3D tilt on tiles under a mouse
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    [].slice.call(document.querySelectorAll('.t-img, .t-num, .t-rev, .proof > .tile, .sz__photo, .sz__meta')).forEach(function(el){
      el.classList.add('tilt');
      var qx = G.quickTo(el, 'rotationY', { duration: .6, ease: 'power3' }), qy = G.quickTo(el, 'rotationX', { duration: .6, ease: 'power3' });
      G.set(el, { transformPerspective: 900 });
      el.addEventListener('pointermove', function(e){ var r = el.getBoundingClientRect(); qx(((e.clientX - r.left) / r.width - .5) * 8); qy(-((e.clientY - r.top) / r.height - .5) * 8); });
      el.addEventListener('pointerleave', function(){ qx(0); qy(0); });
    });
  }
})();
"""
BODY = BODY.replace('<b>289</b><span>Google reviews', '<b data-count="289">289</b><span>Google reviews', 1)
BODY = BODY.replace('<b>17+</b><span>years in branding', '<b data-count="17" data-suffix="+">17+</b><span>years in branding', 1)
