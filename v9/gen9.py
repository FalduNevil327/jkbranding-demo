# Generates three "rich and full" home-page previews for JK Branding into v9-previews/.
import os, html
OUT = r"C:/Nevil/demo/JK-Branding-Redesign/v9-previews"

# Real JK work only: (file, w, h, title, detail, category)
W = [
 ("stalls/alfa.webp",1400,865,"Alfa Foundry","Exhibition stall, IFFE Expo 2025, Rajkot, 150 m²","stalls"),
 ("work/shyamal-billboard.webp",1400,889,"Shyamal Group","Highway hoarding","realestate"),
 ("stalls/senisto-1.webp",1600,816,"Senisto","Exhibition stall, Vibrant Buildcon 2025, 84 m²","stalls"),
 ("work/shyamal-posts.webp",1400,1062,"Shyamal Group","Instagram posts for Satva and Shashwat","social"),
 ("stalls/sunbond-versil.webp",1400,834,"Sunbond & Versil","Exhibition stall, RIE Expo 2026, Greater Noida, 132 m²","stalls"),
 ("work/shyamal-satva-hand.webp",933,1400,"Shyamal Satva","Brochure cover","print"),
 ("stalls/plasma.webp",1400,528,"Plasma Induction","Exhibition stall, IFFE Expo 2025, Rajkot, 110 m²","stalls"),
 ("work/shyamal-wrap.webp",933,1400,"Shyamal Group","Building hoarding for shops and offices","realestate"),
 ("work/pusti.webp",1400,1050,"Pusti Hills","Logo","identity"),
 ("stalls/intoai.webp",1400,757,"Into AI","Exhibition stall, BVM Expo 2026, Delhi, 60 m²","stalls"),
 ("projects/atithi-stationery.webp",1100,703,"Atithi Heights","Letterhead, envelope and visiting cards","print"),
 ("work/shyamal-phones.webp",1400,791,"Shyamal Group","Stories for four projects","social"),
 ("projects/orbit-hoarding.webp",1100,703,"Orbit Seven","Hoarding, premium shops and offices","realestate"),
 ("work/atithi-news.webp",934,1400,"Atithi Heights","Newspaper advertisement","print"),
 ("stalls/navitas-ecamex.webp",1400,802,"Navitas Solar","Exhibition stall, Ecamex 2026, Mumbai, 45 m²","stalls"),
 ("work/marvel.webp",1400,1400,"Marvel Plus","Logo and identity","identity"),
 ("work/wings-kiosk-2.webp",934,1400,"Wings Group","Kiosk and digital screen","realestate"),
 ("work/orbit-brochure-2.webp",1400,851,"Orbit Seven","Brochure: cover, spreads and floor plans","print"),
 ("stalls/western-railway.webp",1600,659,"Western Railway","Exhibition stall","stalls"),
 ("work/shyamal-post.webp",845,1091,"Shyamal Satva","Launch post","social"),
 ("work/swastik.webp",934,1400,"Swastik Industrial Park","Hoarding","realestate"),
 ("stalls/livolla.webp",1400,863,"Livolla Granito","Exhibition stall, Vibrant Buildcon 2025, 42 m²","stalls"),
 ("work/avadh.webp",1400,895,"Avadh Industrial Park","Stationery and print","print"),
 ("work/rakshitam.webp",1080,1080,"Rakshitam Ecofibre","Logo and identity","identity"),
 ("work/shyamal-shashwat.webp",1400,970,"Shyamal Shashwat","Hoarding","realestate"),
 ("projects/gokul-1.webp",1100,1100,"Gokul Haridwar Hills","Launch post for social media","social"),
 ("work/shyamal-brochures.webp",933,1400,"Shyamal Industrial Park","Brochure","print"),
 ("stalls/rakshitam.webp",1400,839,"Rakshitam Ecofibre","Exhibition stall, Fibers & Yarns 2025, Mumbai, 18 m²","stalls"),
 ("work/keshav.webp",1082,1400,"Keshav Heights","Launch flyer","realestate"),
 ("work/radhika.webp",1400,1050,"Radhika Industrial Park","Visiting cards","identity"),
 ("projects/krishna-ad.webp",1100,703,"Krishna Bhumi","Newspaper ad and brochure","print"),
 ("work/shyamal-road.webp",1400,934,"Shyamal Group","Roadside hoarding","realestate"),
 ("work/park-logo.webp",1400,1050,"The Park","Rebrand, brochure, launch posters","identity"),
 ("projects/atithi-brochure.webp",1100,703,"Atithi Heights","Sales brochure","print"),
]
CATS = [("all","All work"),("stalls","Exhibition stalls"),("realestate","Hoardings and launches"),("print","Brochures and print"),("social","Social media"),("identity","Logos and identity")]
def by(cat): return [w for w in W if w[5]==cat]
def get(f): return next(w for w in W if w[0].endswith(f))
E = html.escape

def img(w, cls="", lazy=True, sizes=None):
    f,wd,ht,t,d,c = w
    return f'<img{" class=%s" % chr(34)+cls+chr(34) if cls else ""} src="img/{f}" alt="{E(t)}: {E(d)}" width="{wd}" height="{ht}"{" loading=lazy" if lazy else ""}>'

BASE_CSS = """
@font-face { font-family: 'Mona Sans'; src: url(fonts/mona-sans.woff2) format('woff2'); font-weight: 200 900; font-stretch: 75% 125%; font-display: swap; }
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; font: 400 1.0625rem/1.6 'Mona Sans', system-ui, sans-serif; background: var(--bg); color: var(--fg); }
img { display: block; max-width: 100%; height: auto; }
a { color: inherit; }
ul, ol { margin: 0; padding: 0; list-style: none; }
h1, h2, h3, p, figure, blockquote { margin: 0; }
:focus-visible { outline: 3px solid var(--focus, #E8681A); outline-offset: 3px; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.wrap { width: 100%; max-width: 92rem; margin-inline: auto; padding-inline: var(--pad); }
:root { --jk: #E8681A; --pad: clamp(1.25rem, 4vw, 3.5rem); --ease: cubic-bezier(.16,1,.3,1); }
.note { font-size: .8125rem; line-height: 1.45; padding: .5rem var(--pad); background: var(--note-bg); color: var(--note-fg); text-align: center; }
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 3.1rem; padding: .75rem 1.5rem; border-radius: 999px; background: var(--jk); color: #1C1B19; border: 2px solid var(--jk); font: 700 1rem/1 'Mona Sans', sans-serif; text-decoration: none; white-space: nowrap; transition: background-color .2s, color .2s, border-color .2s, transform .2s var(--ease); }
.btn:hover { background: #fff; border-color: #fff; color: #1C1B19; }
.btn:active { transform: scale(.97); }
.btn--line { background: transparent; border-color: currentColor; color: inherit; }
.hdr { position: sticky; top: 0; z-index: 40; background: var(--hdr-bg); color: var(--hdr-fg); border-bottom: 1px solid var(--hdr-line); }
.hdr__in { display: flex; align-items: center; gap: 2rem; min-height: 4.5rem; }
.hdr__logo img { width: 140px; }
.hdr nav { display: none; margin-left: auto; gap: 2rem; }
.hdr nav a { text-decoration: none; font-weight: 550; padding-block: .5rem; }
.hdr nav a:hover { text-decoration: underline; text-decoration-color: var(--jk); text-decoration-thickness: 2px; text-underline-offset: .4em; }
.hdr .btn { margin-left: auto; min-height: 2.75rem; padding: .5rem 1.1rem; font-size: .9375rem; }
@media (min-width: 1024px) { .hdr nav { display: flex; } .hdr .btn { margin-left: 0; } .hdr__logo img { width: 156px; } }
.tag { font-size: .875rem; font-weight: 600; opacity: .8; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition-duration: 0s !important; scroll-behavior: auto !important; } }
"""

def page(name, title, css, body, js, logo="logo-ink.png"):
    hdr = f'''<header class="hdr"><div class="wrap hdr__in">
  <a class="hdr__logo" href="#top" aria-label="JK Branding, home"><img src="img/{logo}" alt="JK Branding (India) Private Limited" width="300" height="70"></a>
  <nav aria-label="Main"><a href="#work">Work</a><a href="#services">Services</a><a href="#about">About</a><a href="#contact">Contact</a></nav>
  <a class="btn" href="#contact">Start a project</a>
</div></header>'''
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><link rel="icon" href="img/favicon.png">
<style>{BASE_CSS}{css}</style></head>
<body id="top">
<p class="note">Design preview {name} of 3 for JK Branding by Wonder Media Solutions. All work shown is real JK work from jkbrandingindia.com.</p>
{hdr}
<main>{body}</main>
<script>{js}</script>
</body></html>'''
    open(os.path.join(OUT, f"{name.lower()}.html"), "w", encoding="utf-8").write(doc)

PROOF = [("17+ years","in branding"),("Excellent","on Google, 289 reviews"),("30+ expos","in 13 cities"),("4 offices","Rajkot, Ahmedabad, Jamnagar, Delhi")]

# ---------------------------------------------------------------- A: Showroom
slides = [get("alfa.webp"), get("shyamal-billboard.webp"), get("senisto-1.webp"), get("western-railway.webp"), get("shyamal-shashwat.webp")]
a_slides = "".join(f'<figure class="sl{" is-on" if i==0 else ""}" data-i="{i}">{img(s, lazy=i>0)}</figure>' for i,s in enumerate(slides))
a_thumbs = "".join(f'<li><button type="button" data-go="{i}" aria-label="Show {E(s[3])}"{" aria-current=true" if i==0 else ""}><img src="img/{s[0]}" alt="" width="{s[1]}" height="{s[2]}"><span>{E(s[3])}</span><i></i></button></li>' for i,s in enumerate(slides))
a_filters = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v} <small>{len(W) if k=="all" else len(by(k))}</small></button>' for k,v in CATS)
a_wall = "".join(f'<li data-c="{w[5]}"><figure>{img(w)}<figcaption><b>{E(w[3])}</b><span>{E(w[4])}</span></figcaption></figure></li>' for w in W)
a_proof = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in PROOF)
a_svc = [("Exhibition stalls","Design, 3D views, fabrication and installation, 18 to 150 m².",get("sunbond-versil.webp")),
         ("Real estate launches","Logo, brochure, hoardings, site kiosks and ads for a new project.",get("shyamal-wrap.webp")),
         ("Brochures and print","Brochures, stationery, newspaper ads and flyers, in Gujarati and English.",get("orbit-brochure-2.webp")),
         ("Social media","Launch posts, stories and monthly content.",get("shyamal-posts.webp"))]
a_svc_html = "".join(f'<li><a href="#work">{img(s[2])}<h3>{s[0]}</h3><p>{s[1]}</p></a></li>' for s in a_svc)
A_CSS = """
:root { --bg: #FFFFFF; --fg: #1C1B19; --note-bg: #1C1B19; --note-fg: #E9E6DF; --hdr-bg: #fff; --hdr-fg: #1C1B19; --hdr-line: #E4E2DD; }
.hero { position: relative; height: calc(100svh - 6.5rem); min-height: 36rem; background: #1C1B19; color: #fff; overflow: hidden; }
.sl { position: absolute; inset: 0; opacity: 0; transition: opacity 1.2s var(--ease); }
.sl.is-on { opacity: 1; }
.sl img { width: 100%; height: 100%; object-fit: cover; transform: scale(1.06); }
.sl.is-on img { animation: kb 7s linear forwards; }
@keyframes kb { from { transform: scale(1.06); } to { transform: scale(1); } }
.hero::after { content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(20,18,16,.9) 0%, rgba(20,18,16,.72) 40%, rgba(20,18,16,0) 72%), linear-gradient(180deg, rgba(20,18,16,0) 55%, rgba(20,18,16,.8) 100%); pointer-events: none; z-index: 1; }
.hero__copy { position: absolute; z-index: 2; left: 0; right: 0; bottom: 0; padding-bottom: clamp(7.5rem, 16vh, 10rem); }
.hero h1 { font: 850 clamp(2.6rem, 7vw, 6.5rem)/.95 'Mona Sans'; font-stretch: 120%; letter-spacing: -.035em; max-width: 13ch; text-wrap: balance; }
.hero p { margin-top: 1rem; max-width: 46ch; font-size: clamp(1.05rem, 1.4vw, 1.25rem); }
.hero__act { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.5rem; }
.thumbs { position: absolute; z-index: 3; left: 0; right: 0; bottom: 1.25rem; }
.thumbs ul { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(7rem, 1fr); gap: .75rem; overflow-x: auto; scrollbar-width: none; }
.thumbs button { display: grid; grid-template-columns: 3.4rem 1fr; align-items: center; gap: .7rem; width: 100%; padding: .4rem; border: 0; border-radius: .9rem; background: rgba(28,27,25,.55); color: #fff; font: 600 .875rem/1.2 'Mona Sans'; text-align: left; cursor: pointer; position: relative; overflow: hidden; backdrop-filter: blur(6px); }
.thumbs img { width: 3.4rem; height: 2.4rem; object-fit: cover; border-radius: .5rem; }
.thumbs i { position: absolute; left: 0; bottom: 0; height: 3px; width: 0; background: var(--jk); }
.thumbs button[aria-current] i { animation: bar 6s linear forwards; }
.thumbs button[aria-current] { background: rgba(28,27,25,.85); }
@keyframes bar { to { width: 100%; } }
.proof { background: var(--jk); color: #1C1B19; }
.proof ul { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.25rem; padding-block: 1.6rem; }
.proof b { display: block; font: 800 clamp(1.35rem, 2.4vw, 2rem)/1.1 'Mona Sans'; font-stretch: 112%; }
.proof span { font-size: .9375rem; }
.sec { padding-block: clamp(4rem, 9vw, 7rem); }
.h2 { font: 800 clamp(2rem, 4.4vw, 3.8rem)/1 'Mona Sans'; font-stretch: 116%; letter-spacing: -.025em; }
.sec__top { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 1rem 2rem; }
.sec__top p { max-width: 44ch; color: #57544E; }
.filters { display: flex; gap: .5rem; overflow-x: auto; margin-top: 2rem; padding-bottom: .25rem; scrollbar-width: none; }
.filters button { flex: none; min-height: 2.75rem; padding: .5rem 1.1rem; border: 2px solid #1C1B19; border-radius: 999px; background: #fff; color: #1C1B19; font: 650 .9375rem/1 'Mona Sans'; cursor: pointer; }
.filters button[aria-pressed=true] { background: #1C1B19; color: #fff; }
.filters small { font-size: .8rem; opacity: .7; margin-left: .25rem; }
.wall { columns: 2 10rem; column-gap: .75rem; margin-top: 1.75rem; }
.wall li { break-inside: avoid; margin-bottom: .75rem; }
.wall li[hidden] { display: none; }
.wall figure { position: relative; }
.wall figure > img { border-radius: 1rem; background: #EEECE8; }
.wall img { width: 100%; transition: transform .6s var(--ease); }
.wall figcaption { padding: .6rem .2rem .2rem; font-size: .875rem; line-height: 1.35; }
.wall figcaption b { display: block; font-weight: 700; }
.wall figcaption span { color: #57544E; }
.svc { display: grid; gap: 1.25rem; margin-top: 2.5rem; }
.svc a { display: block; text-decoration: none; }
.svc img { width: 100%; aspect-ratio: 4/3; object-fit: cover; border-radius: 1.25rem; transition: transform .5s var(--ease); }
.svc h3 { margin-top: 1rem; font: 750 1.35rem/1.15 'Mona Sans'; font-stretch: 110%; }
.svc p { margin-top: .35rem; color: #57544E; }
.svc a:hover img { transform: scale(1.02); }
@media (min-width: 700px) { .proof ul { grid-template-columns: repeat(4, 1fr); } .wall { columns: 3; } .svc { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1100px) {
  .wall { columns: 4; column-gap: 1rem; } .wall li { margin-bottom: 1rem; }
  .svc { grid-template-columns: repeat(4, 1fr); }
}
"""
A_BODY = f'''
<section class="hero" aria-labelledby="h">
  <div class="slides">{a_slides}</div>
  <div class="hero__copy"><div class="wrap">
    <h1 id="h">From a visiting card to a 150&nbsp;m&sup2; stall.</h1>
    <p>JK Branding designs and delivers the whole brand: logos, brochures, hoardings, social posts and exhibition stalls, for builders and manufacturers across India.</p>
    <p class="hero__act"><a class="btn" href="#contact">Start a project</a><a class="btn btn--line" href="#work">See all work</a></p>
  </div></div>
  <div class="thumbs"><div class="wrap"><ul aria-label="Projects in the slideshow">{a_thumbs}</ul></div></div>
</section>
<section class="proof" aria-label="JK Branding in numbers"><ul class="wrap">{a_proof}</ul></section>
<section class="sec wrap" id="work" aria-labelledby="work-h">
  <div class="sec__top"><h2 class="h2" id="work-h">Our work</h2><p>{len(W)} pieces from real projects. Pick a kind of work to see only that.</p></div>
  <div class="filters" role="group" aria-label="Filter work">{a_filters}</div>
  <ul class="wall">{a_wall}</ul>
</section>
<section class="sec wrap" id="services" aria-labelledby="svc-h" style="padding-top:0">
  <h2 class="h2" id="svc-h">What we make</h2>
  <ul class="svc">{a_svc_html}</ul>
</section>'''
A_JS = r"""
(function(){
  var sl=[].slice.call(document.querySelectorAll('.sl')), bt=[].slice.call(document.querySelectorAll('[data-go]')), cur=0, t;
  var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function go(i){ sl[cur].classList.remove('is-on'); bt[cur].removeAttribute('aria-current'); cur=(i+sl.length)%sl.length; sl[cur].classList.add('is-on'); bt[cur].setAttribute('aria-current','true'); var im=sl[cur].querySelector('img'); im.style.animation='none'; im.offsetWidth; im.style.animation=''; var b=bt[cur].querySelector('i'); b.style.animation='none'; b.offsetWidth; b.style.animation=''; if(!rm){clearTimeout(t); t=setTimeout(function(){go(cur+1)},6000);} }
  bt.forEach(function(b,i){ b.addEventListener('click',function(){ go(i); }); });
  if(!rm) t=setTimeout(function(){go(1)},6000);
  var fs=[].slice.call(document.querySelectorAll('[data-f]')), items=[].slice.call(document.querySelectorAll('.wall li'));
  fs.forEach(function(f){ f.addEventListener('click',function(){ fs.forEach(function(x){x.setAttribute('aria-pressed', String(x===f));}); var k=f.dataset.f; items.forEach(function(li){ li.hidden = !(k==='all' || li.dataset.c===k); }); }); });
})();
"""
page("A", "JK Branding: preview A, Showroom", A_CSS, A_BODY, A_JS)

# ---------------------------------------------------------------- B: Expo hall (dark)
rows = [W[0:12], W[12:23], W[23:34]]
def row(ws, d, dur):
    items = "".join(f'<li><img src="img/{w[0]}" alt="" width="{w[1]}" height="{w[2]}"></li>' for w in ws)
    return f'<ul class="row row--{d}" style="--dur:{dur}s" aria-hidden="true">{items}{items}</ul>'
b_rows = row(rows[0],"l",70) + row(rows[1],"r",85) + row(rows[2],"l",60)
stalls = by("stalls")
b_feat = "".join(f'<figure class="feat{" is-on" if i==0 else ""}" id="st{i}">{img(s, lazy=i>0)}<figcaption><b>{E(s[3])}</b><span>{E(s[4])}</span></figcaption></figure>' for i,s in enumerate(stalls))
b_strip = "".join(f'<li><button type="button" data-st="{i}"{" aria-current=true" if i==0 else ""}><img src="img/{s[0]}" alt="" width="{s[1]}" height="{s[2]}" loading="lazy"><span>{E(s[3])}</span><small>{E(s[4].split(", ")[-1] if "m²" in s[4] else "Stall")}</small></button></li>' for i,s in enumerate(stalls))
b_re = [get("shyamal-wrap.webp"), get("shyamal-satva-hand.webp"), get("wings-kiosk-2.webp"), get("shyamal-post.webp"), get("swastik.webp"), get("atithi-news.webp")]
b_re_html = "".join(f'<li><figure>{img(w)}<figcaption><b>{E(w[3])}</b> {E(w[4])}</figcaption></figure></li>' for w in b_re)
b_proof = "".join(f'<li><b>{a}</b> {b}</li>' for a,b in PROOF[:3])
B_CSS = """
:root { --bg: #16130F; --fg: #F4F1EC; --note-bg: #E8681A; --note-fg: #1C1B19; --hdr-bg: #16130F; --hdr-fg: #F4F1EC; --hdr-line: #2E2923; --focus: #fff; }
.hero { position: relative; height: calc(100svh - 6.5rem); min-height: 38rem; overflow: hidden; display: grid; place-items: center; }
.rows { position: absolute; inset: 0; display: grid; grid-template-rows: repeat(3, minmax(0, 1fr)); gap: .75rem; padding-block: .75rem; }
.row { display: flex; gap: .75rem; width: max-content; height: 100%; min-height: 0; animation: mv var(--dur) linear infinite; }
.row--r { animation-direction: reverse; }
.row li { height: 100%; flex: none; }
.row img { height: 100%; width: auto; max-width: none; border-radius: 1rem; }
@keyframes mv { to { transform: translateX(-50%); } }
.hero:hover .row { animation-play-state: paused; }
.card { position: relative; z-index: 2; width: min(46rem, calc(100% - 2 * var(--pad))); padding: clamp(1.75rem, 4vw, 3rem); border-radius: 2rem; background: var(--jk); color: #1C1B19; box-shadow: 0 30px 80px rgba(0,0,0,.45); }
.card h1 { font: 850 clamp(2.3rem, 5.6vw, 4.8rem)/.95 'Mona Sans'; font-stretch: 122%; letter-spacing: -.035em; text-wrap: balance; }
.card p { margin-top: 1rem; max-width: 42ch; font-size: clamp(1.02rem, 1.3vw, 1.2rem); }
.card .act { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.5rem; }
.card .btn { background: #1C1B19; border-color: #1C1B19; color: #fff; }
.card .btn:hover { background: #fff; border-color: #fff; color: #1C1B19; }
.card .btn--line { background: transparent; color: #1C1B19; border-color: #1C1B19; }
.card ul { display: flex; flex-wrap: wrap; gap: .3rem 1.5rem; margin-top: 1.5rem; font-size: .9375rem; }
.card ul b { font-weight: 800; }
.sec { padding-block: clamp(4rem, 9vw, 7rem); }
.h2 { font: 800 clamp(2rem, 4.6vw, 4rem)/1 'Mona Sans'; font-stretch: 118%; letter-spacing: -.025em; }
.lede { margin-top: 1rem; max-width: 50ch; color: #BDB6AB; }
.stage { margin-top: 2.25rem; display: grid; gap: 1rem; }
.feats { position: relative; aspect-ratio: 16/9; border-radius: 1.5rem; overflow: hidden; background: #221E19; }
.feat { position: absolute; inset: 0; opacity: 0; transition: opacity .6s var(--ease); }
.feat.is-on { opacity: 1; z-index: 1; }
.feat img { width: 100%; height: 100%; object-fit: cover; }
.feat figcaption { position: absolute; left: 0; right: 0; bottom: 0; padding: 3rem 1.5rem 1.25rem; background: linear-gradient(transparent, rgba(16,13,10,.88)); }
.feat b { display: block; font: 800 clamp(1.4rem, 2.6vw, 2.2rem)/1.1 'Mona Sans'; font-stretch: 115%; }
.feat span { color: #E2DCD2; }
.strip { display: grid; grid-auto-flow: column; grid-auto-columns: 11rem; gap: .75rem; overflow-x: auto; padding-bottom: .5rem; scrollbar-width: thin; }
.strip button { display: grid; gap: .35rem; width: 100%; padding: .4rem .4rem .7rem; border: 2px solid transparent; border-radius: 1rem; background: #221E19; color: #F4F1EC; font: 600 .875rem/1.25 'Mona Sans'; text-align: left; cursor: pointer; }
.strip button[aria-current] { border-color: var(--jk); }
.strip img { width: 100%; aspect-ratio: 16/10; object-fit: cover; border-radius: .7rem; }
.strip small { color: #BDB6AB; font-size: .8125rem; }
.re { display: grid; grid-template-columns: repeat(2, 1fr); gap: .75rem; margin-top: 2.25rem; }
.re img { width: 100%; aspect-ratio: 3/4; object-fit: cover; border-radius: 1rem; }
.re figcaption { margin-top: .5rem; font-size: .875rem; color: #BDB6AB; }
.re b { color: #F4F1EC; }
@media (min-width: 1024px) { .stage { grid-template-columns: 1fr 15rem; } .strip { grid-auto-flow: row; grid-auto-columns: auto; max-height: calc((min(92rem, 100vw) - 2 * var(--pad) - 16rem) * 9 / 16); overflow-y: auto; } .re { grid-template-columns: repeat(6, 1fr); } }
@media (prefers-reduced-motion: reduce) { .rows { overflow-x: auto; } }
"""
B_BODY = f'''
<section class="hero" aria-labelledby="h">
  <div class="rows">{b_rows}</div>
  <div class="card">
    <h1 id="h">Brands that stop people in the aisle.</h1>
    <p>Stalls, hoardings, brochures and launch campaigns, designed and delivered by one team in Rajkot, Ahmedabad, Jamnagar and Delhi.</p>
    <p class="act"><a class="btn" href="#contact">Start a project</a><a class="btn btn--line" href="#work">See the stalls</a></p>
    <ul>{b_proof}</ul>
  </div>
</section>
<section class="sec wrap" id="work" aria-labelledby="st-h">
  <h2 class="h2" id="st-h">Stalls we have built</h2>
  <p class="lede">From an 18&nbsp;m&sup2; booth to a 150&nbsp;m&sup2; island stand: we design it, show it to you in 3D, build it and install it at the venue.</p>
  <div class="stage"><div class="feats">{b_feat}</div><ul class="strip" aria-label="Choose a stall">{b_strip}</ul></div>
</section>
<section class="sec wrap" id="services" aria-labelledby="re-h" style="padding-top:0">
  <h2 class="h2" id="re-h">Project launches</h2>
  <p class="lede">Hoardings, brochures, kiosks, newspaper ads and social posts for real estate projects.</p>
  <ul class="re">{b_re_html}</ul>
</section>'''
B_JS = r"""
(function(){
  var bs=[].slice.call(document.querySelectorAll('[data-st]')), fs=[].slice.call(document.querySelectorAll('.feat'));
  bs.forEach(function(b,i){ b.addEventListener('click',function(){ bs.forEach(function(x){x.removeAttribute('aria-current');}); fs.forEach(function(f){f.classList.remove('is-on');}); b.setAttribute('aria-current','true'); fs[i].classList.add('is-on'); }); });
})();
"""
page("B", "JK Branding: preview B, Expo hall", B_CSS, B_BODY, B_JS, logo="logo-white.png")

# ---------------------------------------------------------------- C: Magazine bento
tabs = [("stalls","Exhibition stalls","We design the stall, show it to you in 3D, build it and install it at the venue. 30+ expos in 13 cities, from 18 to 150 m².","Ask for a stall design"),
        ("realestate","Real estate launches","Everything a new project needs to sell: hoardings, site kiosks, flyers and launch campaigns.","Plan your launch"),
        ("print","Brochures and print","Brochures, stationery and newspaper ads, written and designed in Gujarati and English.","Get a brochure made"),
        ("social","Social media","Launch posts, stories and monthly content that match the rest of your brand.","Talk about social media"),
        ("identity","Logos and identity","A logo, colours and stationery that the rest of your brand can grow from.","Start with a logo")]
c_tabs = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{n}</button>' for i,(k,n,_,_) in enumerate(tabs))
def panel(i,k,n,d,cta):
    ws = by(k)[:6]
    g = "".join(f'<li><figure>{img(w)}<figcaption><b>{E(w[3])}</b> {E(w[4])}</figcaption></figure></li>' for w in ws)
    return f'<div class="pane" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}><div class="pane__txt"><h3>{n}</h3><p>{d}</p><a class="btn" href="#contact">{cta}</a></div><ul class="pane__grid">{g}</ul></div>'
c_panels = "".join(panel(i,*t) for i,t in enumerate(tabs))
C_CSS = """
:root { --bg: #F6F4F0; --fg: #1C1B19; --note-bg: #1C1B19; --note-fg: #E9E6DF; --hdr-bg: #F6F4F0; --hdr-fg: #1C1B19; --hdr-line: #E2DED6; }
.bento { display: grid; gap: .75rem; padding-block: .75rem 0; grid-template-columns: repeat(2, 1fr); }
.tile { position: relative; overflow: hidden; border-radius: 1.5rem; background: #fff; }
.tile > img { width: 100%; height: 100%; object-fit: cover; transition: transform .8s var(--ease); }
.tile:hover > img { transform: scale(1.04); }
.tile figcaption { position: absolute; left: .75rem; bottom: .75rem; padding: .35rem .75rem; border-radius: 999px; background: rgba(255,255,255,.92); font-size: .8125rem; font-weight: 650; }
.t-head { grid-column: 1 / -1; padding: clamp(1.5rem, 3.5vw, 2.75rem); display: grid; align-content: space-between; gap: 1.5rem; background: #fff; }
.t-head h1 { font: 850 clamp(2.5rem, 5.4vw, 5.4rem)/.94 'Mona Sans'; font-stretch: 122%; letter-spacing: -.035em; text-wrap: balance; }
.t-head p { max-width: 44ch; color: #57544E; font-size: clamp(1.02rem, 1.25vw, 1.15rem); }
.t-head .act { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.25rem; }
.t-head .btn:hover { background: #1C1B19; border-color: #1C1B19; color: #fff; }
.t-head .btn--line { color: #1C1B19; border-color: #1C1B19; }
.t-big { grid-column: 1 / -1; aspect-ratio: 16/10; }
.t-rev { grid-column: 1 / -1; padding: 1.5rem; background: #1C1B19; color: #F4F1EC; display: grid; align-content: space-between; gap: 1rem; }
.t-rev blockquote { font: 650 clamp(1.15rem, 1.6vw, 1.45rem)/1.3 'Mona Sans'; }
.t-rev p { color: #BDB6AB; font-size: .875rem; }
.t-rev b { display: block; color: var(--jk); font: 800 2.2rem/1 'Mona Sans'; font-stretch: 115%; }
.t-num { padding: 1.25rem; background: var(--jk); display: grid; align-content: end; }
.t-num b { font: 850 clamp(2rem, 3.6vw, 3.4rem)/1 'Mona Sans'; font-stretch: 118%; }
.t-num span { font-size: .9375rem; font-weight: 600; }
.t-sq { aspect-ratio: 1; }
.marq { margin-top: .75rem; overflow: hidden; border-block: 2px solid #1C1B19; }
.marq ul { display: flex; gap: 2.5rem; width: max-content; padding-block: 1rem; animation: mv 40s linear infinite; font: 800 clamp(1.1rem, 2vw, 1.6rem)/1 'Mona Sans'; font-stretch: 115%; white-space: nowrap; }
.marq li::after { content: ''; display: inline-block; width: .6rem; height: .6rem; margin-left: 2.5rem; border-radius: 50%; background: var(--jk); vertical-align: middle; }
@keyframes mv { to { transform: translateX(-50%); } }
.sec { padding-block: clamp(4rem, 9vw, 7rem); }
.h2 { font: 800 clamp(2rem, 4.4vw, 3.8rem)/1 'Mona Sans'; font-stretch: 116%; letter-spacing: -.025em; }
.tabs { display: flex; gap: .5rem; overflow-x: auto; margin-top: 2rem; padding-bottom: .25rem; scrollbar-width: none; }
.tabs button { flex: none; min-height: 2.9rem; padding: .5rem 1.2rem; border: 2px solid #1C1B19; border-radius: 999px; background: transparent; color: #1C1B19; font: 650 .9375rem/1 'Mona Sans'; cursor: pointer; }
.tabs button[aria-selected=true] { background: #1C1B19; color: #fff; }
.pane { display: grid; gap: 1.5rem; margin-top: 2rem; }
.pane[hidden] { display: none; }
.pane__txt { display: grid; gap: 1rem; justify-items: start; align-content: start; }
.pane__txt h3 { font: 800 clamp(1.6rem, 2.6vw, 2.3rem)/1.05 'Mona Sans'; font-stretch: 114%; }
.pane__txt p { color: #57544E; max-width: 40ch; }
.pane__grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: .75rem; }
.pane__grid img { width: 100%; aspect-ratio: 4/3; object-fit: cover; border-radius: 1rem; }
.pane__grid figcaption { margin-top: .45rem; font-size: .875rem; color: #57544E; line-height: 1.35; }
.pane__grid b { color: #1C1B19; }
@media (min-width: 1024px) {
  .bento { grid-template-columns: repeat(12, 1fr); grid-template-rows: repeat(2, calc((100svh - 6.5rem - 4.6rem - 2.25rem) / 2)); min-height: 34rem; }
  .t-head { grid-column: 1 / 6; grid-row: 1 / 3; }
  .t-big { grid-column: 6 / 10; grid-row: 1; aspect-ratio: auto; }
  .t-a { grid-column: 10 / 13; grid-row: 1; aspect-ratio: auto; }
  .t-b { grid-column: 6 / 8; grid-row: 2; aspect-ratio: auto; }
  .t-num { grid-column: 8 / 10; grid-row: 2; }
  .t-rev { grid-column: 10 / 13; grid-row: 2; }
  .pane { grid-template-columns: 4fr 8fr; gap: 3rem; }
  .pane__grid { grid-template-columns: repeat(3, 1fr); }
}
"""
mq = "".join(f"<li>{t}</li>" for t in ["Exhibition stalls","Hoardings","Brochures","Logos","Social media","Site kiosks","Newspaper ads","Stationery"])
C_BODY = f'''
<section class="wrap" aria-labelledby="h">
  <div class="bento">
    <div class="tile t-head">
      <h1 id="h">Everything your brand needs, made by one team.</h1>
      <div><p>Logos, brochures, hoardings, social posts and exhibition stalls for builders and manufacturers, from our offices in Rajkot, Ahmedabad, Jamnagar and Delhi.</p>
      <p class="act"><a class="btn" href="#contact">Start a project</a><a class="btn btn--line" href="#work">See the work</a></p></div>
    </div>
    <figure class="tile t-big">{img(get("alfa.webp"), lazy=False)}<figcaption>Alfa Foundry stall, 150 m²</figcaption></figure>
    <figure class="tile t-a t-sq">{img(get("shyamal-wrap.webp"), lazy=False)}<figcaption>Shyamal Group hoarding</figcaption></figure>
    <figure class="tile t-b t-sq">{img(get("shyamal-posts.webp"), lazy=False)}<figcaption>Social posts</figcaption></figure>
    <div class="tile t-num"><b>30+</b><span>expos in 13 cities</span></div>
    <div class="tile t-rev"><b>Excellent</b><blockquote>&ldquo;High-quality stall design and timely installation.&rdquo;</blockquote><p>Hitesh Sagpariya, on Google. Rated Excellent from 289 reviews.</p></div>
  </div>
  <div class="marq" aria-hidden="true"><ul>{mq}{mq}</ul></div>
</section>
<section class="sec wrap" id="services" aria-labelledby="svc-h">
  <h2 class="h2" id="svc-h">What we make</h2>
  <div class="tabs" role="tablist" aria-label="Services">{c_tabs}</div>
  {c_panels}
</section>'''
C_JS = r"""
(function(){
  var ts=[].slice.call(document.querySelectorAll('[role=tab]'));
  function sel(t){ ts.forEach(function(x){ var on=x===t; x.setAttribute('aria-selected',String(on)); x.tabIndex=on?0:-1; document.getElementById(x.getAttribute('aria-controls')).hidden=!on; }); }
  ts.forEach(function(t,i){ t.addEventListener('click',function(){sel(t);}); t.addEventListener('keydown',function(e){ var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!d)return; var n=ts[(i+d+ts.length)%ts.length]; sel(n); n.focus(); }); });
})();
"""
page("C", "JK Branding: preview C, Magazine", C_CSS, C_BODY, C_JS)
print("ok")
