# "See your brand on it": type a name, see it on four pieces. Exec'd after add10.
COL = [("JK orange","#E8681A"),("Green","#0F6B4F"),("Blue","#1F4FBF"),("Maroon","#8E1F3B"),("Yellow","#F0B323"),("Black","#1C1B19")]
STY = [("wide","Bold"),("slim","Slim"),("classic","Classic")]
sw = "".join(f'<button type="button" class="sw" data-col="{c}" style="--c:{c}" aria-label="{n}" aria-pressed="{"true" if i==2 else "false"}"></button>' for i,(n,c) in enumerate(COL))
sty = "".join(f'<button type="button" class="sty sty--{k}" data-sty="{k}" aria-pressed="{"true" if i==0 else "false"}">{n}</button>' for i,(k,n) in enumerate(STY))
nm = lambda mx: f'<span class="fit" data-max="{mx}"><span data-nm>Your Brand</span></span>'
TRY = f'''
<section class="wrap sec try" id="try" data-style="wide" aria-labelledby="try-h">
  <div class="sec__top"><h2 class="h2" id="try-h">See your brand on it.</h2><p>Type your business name and watch it go up on a hoarding, a stall, a visiting card and a social post.</p></div>
  <div class="try__grid">
    <form class="tile tr-ctl">
      <div><label for="try-n">Your business name</label><input id="try-n" type="text" maxlength="24" placeholder="Your Brand" autocomplete="organization" spellcheck="false"></div>
      <div role="group" aria-labelledby="try-c"><p id="try-c" class="tr-l">Colour</p><div class="tr-row">{sw}</div></div>
      <div role="group" aria-labelledby="try-s"><p id="try-s" class="tr-l">Style</p><div class="tr-row">{sty}</div></div>
      <div class="tr-go"><a class="btn" id="try-wa" href="https://wa.me/919104963161" target="_blank" rel="noopener">Send it to us on WhatsApp</a><p>This is a quick sketch. Our designers make the real one.</p></div>
    </form>
    <div class="tile tr-hoard" style="--dl:0s"><div class="hb" aria-hidden="true"><div class="hb__b br">{nm(150)}<small>Now open</small></div><i></i><i></i></div><p class="chip">Hoarding</p></div>
    <div class="tile tr-stall" style="--dl:.1s"><div class="sb" aria-hidden="true"><div class="sb__f br">{nm(52)}</div><div class="sb__w"><span class="mono br" data-mono>YB</span></div><div class="sb__c br">{nm(22)}</div></div><p class="chip">Exhibition stall</p></div>
    <div class="tile tr-card" style="--dl:.2s"><div class="vc" aria-hidden="true"><div class="vc__b"><span class="mono br" data-mono>YB</span><u></u><u></u><u></u></div><div class="vc__f br">{nm(34)}</div></div><p class="chip">Visiting card</p></div>
    <div class="tile tr-post" style="--dl:.3s"><div class="ph" aria-hidden="true"><div class="ph__h"><span class="mono br" data-mono>YB</span>{nm(14)}</div><div class="ph__p br"><small>Say hello to</small>{nm(44)}</div></div><p class="chip">Social post</p></div>
  </div>
</section>'''
assert '<section class="wrap sec sz"' in BODY
BODY = BODY.replace('<section class="wrap sec sz"', TRY + '\n<section class="wrap sec sz"', 1)
CSS += """
/* see your brand on it */
.try { --b: #1F4FBF; --on: #fff; padding-bottom: 0; }
.try__grid { display: grid; gap: var(--gap); margin-top: 2.25rem; }
.br { background-color: var(--b); color: var(--on); transition: background-color .5s var(--ease) var(--dl, 0s), color .3s var(--dl, 0s); }
.fit { display: block; width: 100%; text-align: center; overflow: hidden; white-space: nowrap; line-height: 1.15; }
.fit > span { display: inline-block; padding-inline: .04em; }
.try [data-nm], .try .mono { font-family: 'Mona Sans', system-ui, sans-serif; font-weight: 850; font-stretch: 122%; letter-spacing: -.03em; }
.try[data-style=slim] [data-nm], .try[data-style=slim] .mono { font-weight: 600; font-stretch: 75%; letter-spacing: .05em; text-transform: uppercase; }
.try[data-style=classic] [data-nm], .try[data-style=classic] .mono { font-family: Georgia, 'Times New Roman', serif; font-weight: 700; letter-spacing: -.01em; }
.mono { display: grid; place-items: center; border-radius: 50%; aspect-ratio: 1; line-height: 1; }
.tr-ctl { background: #F4F1EC; color: var(--ink); padding: clamp(1.25rem, 2.2vw, 2rem); display: grid; gap: 1.35rem; align-content: space-between; }
.tr-ctl :focus-visible { outline-color: var(--ink); }
.tr-ctl label, .tr-l { display: block; font-weight: 700; font-size: .9375rem; margin-bottom: .5rem; }
.tr-ctl input { width: 100%; min-height: 3.5rem; padding: .5rem 1rem; border: 2px solid var(--ink); border-radius: .9rem; background: #fff; color: var(--ink); font: 750 1.35rem/1.2 'Mona Sans', system-ui, sans-serif; }
.tr-ctl input::placeholder { color: #77736B; opacity: 1; }
.tr-row { display: flex; flex-wrap: wrap; gap: .55rem; }
.sw { width: 2.75rem; height: 2.75rem; padding: 0; border: 4px solid #F4F1EC; border-radius: 50%; background: var(--c); box-shadow: 0 0 0 1px rgba(28,27,25,.2); cursor: pointer; }
.sw[aria-pressed=true] { box-shadow: 0 0 0 3px var(--ink); }
.sty { min-height: 2.75rem; padding: .4rem 1.1rem; border: 2px solid var(--ink); border-radius: 999px; background: transparent; color: var(--ink); font: 800 1rem/1 'Mona Sans'; cursor: pointer; }
.sty--wide { font-stretch: 120%; } .sty--slim { font-weight: 600; font-stretch: 75%; letter-spacing: .04em; } .sty--classic { font-family: Georgia, serif; font-weight: 700; }
.sty[aria-pressed=true] { background: var(--ink); color: #fff; }
.tr-go p { margin-top: .6rem; font-size: .875rem; color: var(--mute); }
.tr-go .btn:hover { background: var(--ink); border-color: var(--ink); color: #fff; }
.tr-hoard, .tr-stall, .tr-card, .tr-post { height: 19rem; display: grid; place-items: center; }
.tr-hoard { background: linear-gradient(#23334F, #C9744A 78%, #2A211B 78.2%); }
.hb { width: 84%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); justify-items: center; align-self: end; }
.hb__b { grid-column: 1 / -1; width: 100%; height: 11.5rem; padding: 1rem 5%; display: grid; align-content: center; justify-items: center; border: 6px solid #15110D; box-shadow: 0 24px 50px rgba(0,0,0,.35); }
.hb__b small { font-size: clamp(.9rem, 1.6vw, 1.25rem); font-weight: 600; }
.hb i { width: .8rem; height: 4.5rem; background: #15110D; }
.tr-stall { background: radial-gradient(ellipse 80% 70% at 50% 35%, #4B4034, #221E19 80%); }
.sb { width: 80%; display: grid; grid-template-columns: minmax(0, 1fr); justify-items: center; margin-top: -1.5rem; }
.sb__f { width: 100%; padding: .55rem 5%; border-radius: .3rem .3rem 0 0; position: relative; z-index: 1; box-shadow: 0 8px 18px rgba(0,0,0,.3); }
.sb__w { width: 94%; height: 9rem; background: linear-gradient(#fff, #DDD7CD); display: grid; justify-items: center; padding-top: 1rem; }
.sb__w .mono { width: 4rem; font-size: 1.5rem; }
.sb__c { width: 46%; margin-top: -3.2rem; height: 3.6rem; padding: 0 .75rem; display: grid; align-content: center; border-top: .45rem solid #F4F1EC; box-shadow: 0 10px 20px rgba(0,0,0,.3); }
.tr-card { background: #CFC7BA; }
.vc { position: relative; width: 15rem; height: 12rem; }
.vc__f, .vc__b { position: absolute; width: 13.5rem; height: 7.7rem; border-radius: .4rem; box-shadow: 0 14px 30px rgba(40,30,20,.28); transition: transform .6s var(--ease), background-color .5s var(--ease) var(--dl); }
.vc__f { left: 0; bottom: .6rem; display: grid; align-content: center; padding: 0 1.1rem; transform: rotate(-5deg); }
.vc__b { right: 0; top: 0; background: #fff; padding: 1rem; transform: rotate(7deg); display: grid; gap: .4rem; align-content: start; }
.vc__b .mono { width: 2.2rem; font-size: .85rem; } .vc__b u { height: .28rem; width: 45%; background: #D8D3CA; border-radius: 1rem; } .vc__b u:last-child { width: 30%; }
.tr-card:hover .vc__f { transform: rotate(-9deg) translate(-.6rem, .4rem); } .tr-card:hover .vc__b { transform: rotate(11deg) translate(.6rem, -.4rem); }
.tr-post { background: #E9E5DD; align-items: start; }
.ph { width: 13rem; margin-top: 1.5rem; padding: .6rem; border-radius: 1.5rem 1.5rem 0 0; background: #fff; color: var(--ink); border: .4rem solid #15110D; border-bottom: 0; height: 100%; }
.ph__h { display: grid; grid-template-columns: 1.8rem minmax(0, 1fr); gap: .5rem; align-items: center; padding-bottom: .5rem; } .ph__h .fit { text-align: left; } .ph__h .mono { font-size: .7rem; }
.hb__b, .sb__f, .sb__c, .vc__f, .ph__p { grid-template-columns: minmax(0, 1fr); }
.ph__p { aspect-ratio: 1; display: grid; align-content: center; justify-items: center; padding: .9rem; border-radius: .35rem; } .ph__p small { font-size: .875rem; font-weight: 600; }
@media (min-width: 700px) and (max-width: 1023.98px) { .try__grid { grid-template-columns: 1fr 1fr; } .tr-ctl, .tr-hoard { grid-column: 1 / -1; } .tr-post { grid-column: 1 / -1; } }
@media (min-width: 1024px) {
  .try__grid { grid-template-columns: repeat(12, 1fr); }
  .tr-ctl { grid-column: 1 / 6; } .tr-hoard { grid-column: 6 / 13; height: auto; min-height: 27rem; } .hb__b { height: 16.5rem; } .hb i { height: 6rem; }
  .tr-stall { grid-column: 1 / 6; } .tr-card { grid-column: 6 / 10; } .tr-post { grid-column: 10 / 13; }
}
"""
JS += r"""
(function(){
  var T = document.getElementById('try'), inp = document.getElementById('try-n'), wa = document.getElementById('try-wa');
  var q = function(s){ return [].slice.call(T.querySelectorAll(s)); }, names = q('[data-nm]'), monos = q('[data-mono]'), fits = q('.fit'), cols = q('[data-col]'), stys = q('[data-sty]');
  var seg = window.Intl && Intl.Segmenter ? new Intl.Segmenter() : null;
  function first(w){ return seg ? seg.segment(w)[Symbol.iterator]().next().value.segment : Array.from(w)[0]; }
  function lum(h){ var v = [1,3,5].map(function(i){ var c = parseInt(h.substr(i,2),16)/255; return c <= .03928 ? c/12.92 : Math.pow((c+.055)/1.055, 2.4); }); return .2126*v[0]+.7152*v[1]+.0722*v[2]; }
  function fit(){ fits.forEach(function(f){ var s = f.firstChild, mx = +f.dataset.max; s.style.fontSize = mx + 'px'; var r = f.clientWidth / s.offsetWidth; if (r < 1) s.style.fontSize = Math.floor(mx * r * .98 * 10) / 10 + 'px'; }); }
  function name(){
    var typed = inp.value.trim().replace(/\s+/g, ' '), n = typed || 'Your Brand';
    names.forEach(function(e){ e.textContent = n; });
    var m = n.split(' ').slice(0, 2).map(first).join('').toUpperCase(); monos.forEach(function(e){ e.textContent = m; });
    wa.href = 'https://wa.me/919104963161?text=' + encodeURIComponent(typed ? 'Hello JK Branding, my business is ' + typed + '. I would like to talk about my branding.' : 'Hello JK Branding, I would like to talk about my branding.');
    window.jkBrand = typed; document.dispatchEvent(new Event('jkbrand')); fit();
  }
  inp.addEventListener('input', name);
  T.querySelector('form').addEventListener('submit', function(e){ e.preventDefault(); inp.blur(); });
  function press(list, b){ list.forEach(function(x){ x.setAttribute('aria-pressed', String(x === b)); }); }
  cols.forEach(function(b){ b.addEventListener('click', function(){ press(cols, b); var c = b.dataset.col, l = lum(c); T.style.setProperty('--b', c); T.style.setProperty('--on', 1.05/(l+.05) >= 4.5 ? '#fff' : '#1C1B19'); }); });
  stys.forEach(function(b){ b.addEventListener('click', function(){ press(stys, b); T.dataset.style = b.dataset.sty; fit(); }); });
  addEventListener('resize', fit); if (document.fonts) document.fonts.ready.then(fit); name();
})();
"""
# the 3D stall below carries the visitor's name once they have typed one
a = "nmEl.textContent = ST[i][0];"; assert JS.count(a)==1
JS = JS.replace(a, "nmEl.textContent = window.jkBrand || ST[i][0];")
a = "  bs.forEach(function(b, i){ b.addEventListener('click', function(){ pick(i); }); });"; assert JS.count(a)==1
JS = JS.replace(a, a + "\n  document.addEventListener('jkbrand', function(){ nmEl.textContent = window.jkBrand || ST[cur][0]; });")
CSS += ".wb__fa { padding-inline: 4%; } .wb__fa b { max-width: 100%; overflow: hidden; text-overflow: ellipsis; line-height: 1.2; }\n"
