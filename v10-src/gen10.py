# JK Branding v10 home page: B (dark expo hall, moving work) + C (bento tiles, service tabs).
import os, html, re
SRC = r"C:/Nevil/demo/JK-Branding-Redesign/v9-previews/gen9.py"
OUT = r"C:/Nevil/demo/JK-Branding-Redesign/prototype-v10/index.html"
src = open(SRC, encoding="utf-8").read()
ns = {}
exec(src[:src.index("BASE_CSS =")], ns)
W, by, get, img = ns["W"], ns["by"], ns["get"], ns["img"]
E = html.escape

# ---- hero: two moving columns of real work inside the tile grid
col1 = [get(f) for f in ["shyamal-satva-hand.webp","alfa.webp","shyamal-posts.webp","wings-kiosk-2.webp","sunbond-versil.webp","marvel.webp","atithi-news.webp","intoai.webp","keshav.webp"]]
col2 = [get(f) for f in ["shyamal-billboard.webp","shyamal-wrap.webp","livolla.webp","orbit-brochure-2.webp","swastik.webp","navitas-ecamex.webp","shyamal-post.webp","pusti.webp","shyamal-brochures.webp"]]
def column(ws, d):
    li = "".join(f'<li><img src="img/{w[0]}" alt="" width="{w[1]}" height="{w[2]}"></li>' for w in ws)
    return f'<ul class="mv mv--{d}">{li}{li}</ul>'

# ---- services: tabs, each with a viewer
tabs = [("stalls","Exhibition stalls","We design the stall, show it to you in 3D, build it and install it at the venue: 30+ expos in 13 cities, from 18 to 150 m².","Ask for a stall design", ["Stall design","3D views","Fabrication","Installation at the venue","Branding inside the stall"]),
        ("realestate","Real estate launches","Everything a new project needs to sell: hoardings, site kiosks, flyers and launch campaigns.","Plan your launch", ["Project logo","Hoardings","Site kiosks","Flyers","Newspaper ads","Launch campaign"]),
        ("print","Brochures and print","Brochures, stationery and newspaper ads, written and designed in Gujarati and English.","Get a brochure made", ["Brochures","Floor plans","Letterheads","Visiting cards","Newspaper ads"]),
        ("social","Social media","Launch posts, stories and monthly content that match the rest of your brand.","Talk about social media", ["Launch posts","Stories","Monthly content","Festival posts"]),
        ("identity","Logos and identity","A logo, colours and stationery that the rest of your brand can grow from.","Start with a logo", ["Logo","Colours","Stationery","Rebrands"])]
tab_btns = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{n} <small>{len(by(k))}</small></button>' for i,(k,n,_,_,_) in enumerate(tabs))
def pane(i, k, n, d, cta, inc):
    ws = by(k)[:6]
    figs = "".join(f'<figure class="v__f{" is-on" if j==0 else ""}">{img(w, lazy=not (i==0 and j==0))}<figcaption><b>{E(w[3])}</b><span>{E(w[4])}</span></figcaption></figure>' for j,w in enumerate(ws))
    th = "".join(f'<li><button type="button" data-v="{j}" aria-label="Show {E(w[3])}, {E(w[4])}"{" aria-current=true" if j==0 else ""}><img src="img/{w[0]}" alt="" width="{w[1]}" height="{w[2]}" loading="lazy"></button></li>' for j,w in enumerate(ws))
    return f'''<div class="pane" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i==0 else " hidden"}>
  <div class="pane__txt"><h3>{n}</h3><p>{d}</p><ul aria-label="Included">{"".join(f"<li>{x}</li>" for x in inc)}</ul><a class="btn" href="#contact">{cta}</a></div>
  <div class="v"><div class="v__stage">{figs}</div><ul class="v__th" aria-label="{n}: choose a piece">{th}</ul></div>
</div>'''
panes = "".join(pane(i,*t) for i,t in enumerate(tabs))
ticker = "".join(f"<li>{t}</li>" for t in ["Exhibition stalls","Hoardings","Brochures","Logos","Social media","Site kiosks","Newspaper ads","Stationery","3D stall views","Installation"])

CSS = """
@font-face { font-family: 'Mona Sans'; src: url(fonts/mona-sans.woff2) format('woff2'); font-weight: 200 900; font-stretch: 75% 125%; font-display: swap; }
:root { --jk: #E8681A; --hall: #16130F; --tile: #221E19; --paper: #F6F4F0; --ink: #1C1B19; --mute: #57544E; --mute-d: #BDB6AB; --line-d: #2E2923;
  --pad: clamp(1rem, 3.2vw, 3rem); --gap: clamp(.5rem, 1vw, .75rem); --r: clamp(1rem, 1.6vw, 1.5rem); --ease: cubic-bezier(.16,1,.3,1); }
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
body { margin: 0; font: 400 1.0625rem/1.6 'Mona Sans', system-ui, sans-serif; background: var(--hall); color: #F4F1EC; }
img { display: block; max-width: 100%; height: auto; }
a { color: inherit; }
ul, ol { margin: 0; padding: 0; list-style: none; }
h1, h2, h3, p, figure, blockquote, dl, dd { margin: 0; }
:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
.light :focus-visible, .cta :focus-visible { outline-color: var(--ink); }
.wrap { width: 100%; max-width: 94rem; margin-inline: auto; padding-inline: var(--pad); }
.note { font-size: .8125rem; line-height: 1.45; padding: .45rem var(--pad); background: var(--jk); color: var(--ink); text-align: center; }
.btn { display: inline-flex; align-items: center; justify-content: center; min-height: 3.1rem; padding: .75rem 1.5rem; border-radius: 999px; background: var(--jk); color: var(--ink); border: 2px solid var(--jk); font: 700 1rem/1 'Mona Sans', sans-serif; text-decoration: none; white-space: nowrap; cursor: pointer; transition: background-color .2s, color .2s, border-color .2s, transform .2s var(--ease); }
.btn:hover { background: #fff; border-color: #fff; color: var(--ink); }
.btn:active { transform: scale(.97); }
.btn--ink { background: var(--ink); border-color: var(--ink); color: #fff; }
.btn--line { background: transparent; border-color: currentColor; color: inherit; }
.light .btn:hover { background: var(--ink); border-color: var(--ink); color: #fff; }
.h2 { font: 800 clamp(2.1rem, 4.6vw, 4.2rem)/.98 'Mona Sans'; font-stretch: 118%; letter-spacing: -.028em; text-wrap: balance; }
.sec { padding-block: clamp(4rem, 9vw, 7.5rem); }

/* header */
.hdr { position: sticky; top: 0; z-index: 40; background: var(--hall); border-bottom: 1px solid var(--line-d); }
.hdr__in { display: flex; align-items: center; gap: 1rem; min-height: 4.5rem; }
.hdr__logo img { width: 136px; }
.hdr__menu { margin-left: auto; display: inline-flex; align-items: center; gap: .5rem; min-height: 2.75rem; padding: .5rem 1rem; border: 2px solid #4A433A; border-radius: 999px; background: transparent; color: inherit; font: 650 .9375rem/1 'Mona Sans'; cursor: pointer; }
.hdr__menu i, .hdr__menu i::before { display: block; width: 1rem; height: 2px; background: currentColor; transition: transform .25s var(--ease); }
.hdr__menu i { position: relative; }
.hdr__menu i::before { content: ''; position: absolute; top: 5px; }
.hdr__menu[aria-expanded=true] i { transform: translateY(2px) rotate(45deg); }
.hdr__menu[aria-expanded=true] i::before { transform: translateY(-5px) rotate(-90deg); }
.hdr nav { display: none; }
.hdr nav.is-open { display: grid; position: absolute; left: 0; right: 0; top: 100%; padding: .5rem var(--pad) 1.5rem; background: var(--hall); border-bottom: 1px solid var(--line-d); }
.hdr nav a { text-decoration: none; font-weight: 600; padding: .85rem 0; border-bottom: 1px solid var(--line-d); font-size: 1.15rem; }
.hdr .btn--top { display: none; }
@media (min-width: 1024px) {
  .hdr__menu { display: none; }
  .hdr nav, .hdr nav.is-open { display: flex; position: static; padding: 0; border: 0; margin-left: auto; gap: 2rem; background: none; }
  .hdr nav a { border: 0; padding: .5rem 0; font-size: 1rem; }
  .hdr nav a:hover { text-decoration: underline; text-decoration-color: var(--jk); text-decoration-thickness: 2px; text-underline-offset: .4em; }
  .hdr .btn--top { display: inline-flex; min-height: 2.75rem; padding: .5rem 1.1rem; font-size: .9375rem; }
  .hdr__logo img { width: 156px; }
}

/* hero: the expo hall as a tile grid */
.hall { display: grid; gap: var(--gap); padding-block: var(--gap); grid-template-columns: 1fr 1fr; }
.tile { position: relative; overflow: hidden; border-radius: var(--r); background: var(--tile); }
.t-head { grid-column: 1 / -1; background: var(--jk); color: var(--ink); padding: clamp(1.5rem, 3.4vw, 3rem); display: grid; align-content: space-between; gap: 2rem; }
.t-head h1 { font: 850 clamp(2.6rem, 5.6vw, 5.9rem)/.92 'Mona Sans'; font-stretch: 124%; letter-spacing: -.038em; text-wrap: balance; }
.t-head p { max-width: 42ch; font-size: clamp(1.02rem, 1.25vw, 1.2rem); }
.t-head .act { display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.25rem; }
.t-head .btn--ink:hover { background: #fff; border-color: #fff; color: var(--ink); }
.t-head .btn--line:hover { background: var(--ink); border-color: var(--ink); color: #fff; }
.t-head dl { display: flex; flex-wrap: wrap; gap: .35rem 1.75rem; margin-top: 1.5rem; font-size: .9375rem; }
.t-head dl div { display: flex; gap: .35rem; }
.t-head dt { font-weight: 800; }
.t-col { height: 26rem; }
.mv { display: grid; gap: var(--gap); padding: 0; animation: up 55s linear infinite; }
.mv--dn { animation-direction: reverse; animation-duration: 65s; }
.mv img { width: 100%; border-radius: calc(var(--r) * .6); }
@keyframes up { to { transform: translateY(calc(-50% - var(--gap) / 2)); } }
.hall.is-paused .mv, .t-col:hover .mv { animation-play-state: paused; }
.t-col::after { content: ''; position: absolute; inset: 0; pointer-events: none; background: linear-gradient(var(--hall), transparent 14%, transparent 86%, var(--hall)); opacity: .55; }
.t-cols { grid-column: 1 / -1; display: grid; grid-template-columns: 1fr 1fr; gap: var(--gap); position: relative; }
.pause { position: absolute; z-index: 3; right: .6rem; bottom: .6rem; min-height: 2.75rem; padding: .5rem .95rem; border: 0; border-radius: 999px; background: rgba(22,19,15,.86); color: #fff; font: 650 .8125rem/1 'Mona Sans'; cursor: pointer; }
.t-img { grid-column: 1 / -1; aspect-ratio: 16/10; }
.t-img img { width: 100%; height: 100%; object-fit: cover; transition: transform .8s var(--ease); }
.t-img:hover img { transform: scale(1.04); }
.chip { position: absolute; left: .75rem; bottom: .75rem; padding: .35rem .8rem; border-radius: 999px; background: rgba(22,19,15,.86); color: #fff; font-size: .8125rem; font-weight: 650; }
.t-num { background: #F4F1EC; color: var(--ink); padding: 1.25rem; display: grid; align-content: end; gap: .2rem; min-height: 10rem; }
.t-num b { font: 850 clamp(2.2rem, 3.6vw, 3.6rem)/1 'Mona Sans'; font-stretch: 120%; letter-spacing: -.03em; }
.t-num span { font-size: .9375rem; font-weight: 600; color: var(--mute); }
.t-rev { padding: 1.25rem; display: grid; align-content: space-between; gap: 1rem; min-height: 10rem; }
.t-rev b { color: var(--jk); font: 800 1.6rem/1 'Mona Sans'; font-stretch: 115%; }
.t-rev blockquote { font: 650 clamp(1.05rem, 1.3vw, 1.25rem)/1.3 'Mona Sans'; }
.t-rev p { color: var(--mute-d); font-size: .8125rem; }
@media (min-width: 1024px) {
  .hall { grid-template-columns: repeat(12, 1fr); grid-template-rows: repeat(2, minmax(0, 1fr)); height: calc(100svh - 4.5rem - 2.15rem - 4.1rem); min-height: 36rem; max-height: 62rem; }
  .t-head { grid-column: 1 / 6; grid-row: 1 / 3; }
  .t-cols { grid-column: 6 / 10; grid-row: 1 / 3; }
  .t-col { height: auto; }
  .t-img { grid-column: 10 / 13; grid-row: 1; aspect-ratio: auto; }
  .t-side { grid-column: 10 / 13; grid-row: 2; display: grid; grid-template-columns: 1fr 1fr; gap: var(--gap); min-height: 0; }
  .t-side > * { min-height: 0; }
  .t-rev { padding: 1rem; } .t-num { padding: 1rem; }
}
@media (max-width: 1023.98px) { .t-side { display: contents; } }

/* ticker */
.tick { overflow: hidden; background: var(--jk); color: var(--ink); }
.tick ul { display: flex; width: max-content; padding-block: 1rem; animation: side 100s linear infinite reverse; font: 800 clamp(1.1rem, 2vw, 1.55rem)/1.1 'Mona Sans'; font-stretch: 116%; white-space: nowrap; }
.tick li { padding-right: 2.25rem; }
.tick li::after { content: ''; display: inline-block; width: .55rem; height: .55rem; margin-left: 2.25rem; border-radius: 50%; background: var(--ink); vertical-align: middle; }
@keyframes side { to { transform: translateX(-50%); } }
.hall.is-paused ~ * .tick ul, .is-paused-all .tick ul { animation-play-state: paused; }

/* services on paper */
.light { background: var(--paper); color: var(--ink); }
.sec__top { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 1rem 3rem; }
.sec__top p { max-width: 46ch; color: var(--mute-d); }
.light .sec__top p { color: var(--mute); }
.tabs { display: flex; gap: .5rem; overflow-x: auto; margin-top: 2rem; padding: 3px 3px .5rem; scrollbar-width: none; }
.tabs button { flex: none; min-height: 2.9rem; padding: .5rem 1.15rem; border: 2px solid var(--ink); border-radius: 999px; background: transparent; color: var(--ink); font: 650 .9375rem/1 'Mona Sans'; cursor: pointer; transition: background-color .2s, color .2s; }
.tabs button:hover { background: #E9E5DD; }
.tabs button[aria-selected=true] { background: var(--ink); color: #fff; }
.tabs small { font-size: .8rem; opacity: .65; margin-left: .2rem; }
.pane { display: grid; gap: 1.5rem; margin-top: 1.75rem; }
.pane[hidden] { display: none; }
.pane__txt { display: grid; gap: 1rem; justify-items: start; align-content: start; }
.pane__txt h3 { font: 800 clamp(1.7rem, 2.8vw, 2.6rem)/1.02 'Mona Sans'; font-stretch: 116%; letter-spacing: -.02em; }
.pane__txt p { color: var(--mute); max-width: 38ch; }
.pane__txt ul { display: flex; flex-wrap: wrap; gap: .4rem; margin-bottom: .5rem; }
.pane__txt li { padding: .4rem .85rem; border-radius: 999px; background: #E9E5DD; font-size: .875rem; font-weight: 650; }
@media (min-width: 1024px) { .pane__txt { position: sticky; top: 6.5rem; } }
.v { display: grid; gap: var(--gap); }
.v__stage { position: relative; aspect-ratio: 16/10; border-radius: var(--r); overflow: hidden; background: var(--hall); }
.v__f { position: absolute; inset: 0; opacity: 0; transition: opacity .5s var(--ease); }
.v__f.is-on { opacity: 1; z-index: 1; }
.v__f img { width: 100%; height: 100%; object-fit: contain; }
.v__f figcaption { position: absolute; left: .75rem; bottom: .75rem; right: .75rem; display: flex; flex-wrap: wrap; gap: .1rem .5rem; align-items: baseline; width: fit-content; max-width: calc(100% - 1.5rem); padding: .5rem .9rem; border-radius: .8rem; background: rgba(22,19,15,.88); color: #fff; font-size: .875rem; line-height: 1.3; }
.v__f figcaption span { color: var(--mute-d); }
.v__th { display: grid; grid-template-columns: repeat(6, minmax(3.5rem, 1fr)); gap: var(--gap); overflow-x: auto; padding: 3px; scrollbar-width: none; }
.v__th button { display: block; width: 100%; padding: 0; border: 3px solid transparent; border-radius: .8rem; background: #E9E5DD; cursor: pointer; overflow: hidden; transition: border-color .2s, opacity .2s; opacity: .7; }
.v__th button:hover { opacity: 1; }
.v__th button[aria-current] { border-color: var(--jk); opacity: 1; }
.v__th img { width: 100%; aspect-ratio: 4/3; object-fit: cover; }
@media (min-width: 1024px) { .pane { grid-template-columns: 4fr 8fr; gap: 3rem; } .pane__txt { padding-top: 1rem; } }

/* proof: the hall again, as tiles */
.proof { display: grid; gap: var(--gap); margin-top: 2.25rem; grid-template-columns: 1fr 1fr; }
.p-office { grid-column: 1 / -1; display: grid; grid-template-rows: minmax(14rem, 1fr) auto; }
.p-office img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 45%; }
.p-office div { padding: clamp(1.25rem, 2.4vw, 2rem); }
.p-office h3 { font: 800 clamp(1.5rem, 2.6vw, 2.4rem)/1.05 'Mona Sans'; font-stretch: 114%; letter-spacing: -.02em; max-width: 18ch; }
.p-office p { margin-top: .6rem; color: var(--mute-d); max-width: 52ch; font-size: .9375rem; }
.p-big { background: var(--jk); color: var(--ink); padding: 1.25rem; display: grid; align-content: end; min-height: 11rem; }
.p-big b { font: 850 clamp(2.4rem, 4.4vw, 4.4rem)/1 'Mona Sans'; font-stretch: 120%; letter-spacing: -.03em; }
.p-big span { font-weight: 600; }
.p-g { background: #F4F1EC; color: var(--ink); }
@media (max-width: 759.98px) { .p-big { grid-column: 1 / -1; min-height: 9rem; } }
.p-g span { color: var(--mute); }
.p-g a { margin-top: .5rem; font-weight: 700; font-size: .9375rem; text-decoration-color: var(--jk); text-decoration-thickness: 2px; text-underline-offset: .25em; }
.p-q { grid-column: 1 / -1; padding: 1.25rem; display: grid; align-content: space-between; gap: 1.25rem; min-height: 11rem; }
.p-q blockquote { font: 650 clamp(1.1rem, 1.5vw, 1.4rem)/1.3 'Mona Sans'; }
.p-q3 blockquote { font-size: clamp(1.25rem, 2.2vw, 2rem); max-width: 30ch; }
.p-q p { color: var(--mute-d); font-size: .875rem; }
.p-q p b { color: #F4F1EC; }
.p-cities { grid-column: 1 / -1; padding: 1.25rem; display: grid; align-content: space-between; gap: 1rem; }
.p-cities ul { display: flex; flex-wrap: wrap; gap: .5rem; }
.p-cities li { padding: .45rem .9rem; border: 2px solid #4A433A; border-radius: 999px; font-weight: 650; }
.p-cities p { color: var(--mute-d); font-size: .9375rem; }
@media (min-width: 760px) { .p-q { grid-column: auto; } .p-q:last-of-type { grid-column: 1 / -1; } }
@media (min-width: 1024px) {
  .proof { grid-template-columns: repeat(12, 1fr); grid-auto-rows: minmax(12rem, auto); }
  .p-office { grid-column: 1 / 6; grid-row: 1 / 3; }
  .p-big { grid-column: 6 / 9; }
  .p-g { grid-column: 9 / 13; }
  .p-q, .p-q:last-of-type { grid-column: span 4; }
  .p-q1 { grid-column: 6 / 9; } .p-q2 { grid-column: 9 / 13; }
  .p-cities { grid-column: 1 / 5; }
  .p-q3 { grid-column: 5 / 13 !important; }
}

/* contact */
.cta { background: var(--jk); color: var(--ink); }
.cta__in { display: grid; gap: 2rem; padding-block: clamp(3.5rem, 8vw, 6.5rem); }
.cta h2 { font: 850 clamp(2.3rem, 5.4vw, 5.2rem)/.95 'Mona Sans'; font-stretch: 122%; letter-spacing: -.035em; max-width: 16ch; text-wrap: balance; }
.cta ul { display: grid; gap: .5rem; align-content: end; }
.cta ul a { font: 750 clamp(1.25rem, 2.2vw, 1.9rem)/1.2 'Mona Sans'; font-stretch: 110%; text-decoration-thickness: 2px; text-underline-offset: .2em; overflow-wrap: anywhere; }
.cta ul span { display: block; font-size: .875rem; font-weight: 600; opacity: .75; }
@media (min-width: 1024px) { .cta__in { grid-template-columns: 7fr 5fr; align-items: end; } }
.ftr { padding-block: 3rem 2rem; font-size: .9375rem; }
.ftr__offices { display: grid; gap: 1.5rem; }
.ftr__offices strong { display: block; font-size: 1.05rem; }
.ftr__offices span { display: block; color: var(--mute-d); margin-block: .25rem; }
.ftr__offices a { font-weight: 650; }
.ftr__row { display: flex; flex-wrap: wrap; gap: 1rem 2rem; justify-content: space-between; align-items: center; margin-top: 2.5rem; padding-top: 1.5rem; border-top: 1px solid var(--line-d); color: var(--mute-d); }
.ftr__row img { width: 130px; }
.ftr__social { display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; }
.ftr__social a { display: inline-block; padding-block: .5rem; color: #F4F1EC; }
@media (min-width: 760px) { .ftr__offices { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1100px) { .ftr__offices { grid-template-columns: repeat(4, 1fr); } }

@media (prefers-reduced-motion: reduce) {
  /* the slow strip and photo columns keep moving (Pause button stops them); everything else is still */
  *:not(.mv, .tick__l), *::before, *::after { animation: none !important; }
  *, *::before, *::after { transition-duration: 0s !important; scroll-behavior: auto !important; }
  .mv { animation-duration: 80s; } .mv--dn { animation-duration: 95s; }
}
"""

BODY = f'''
<p class="note">Design preview for JK Branding by Wonder Media Solutions. All work shown is real JK work from jkbrandingindia.com.</p>
<header class="hdr"><div class="wrap hdr__in">
  <a class="hdr__logo" href="#top" aria-label="JK Branding, home"><img src="img/logo-white.png" alt="JK Branding (India) Private Limited" width="300" height="70"></a>
  <button class="hdr__menu" type="button" aria-expanded="false" aria-controls="nav"><i></i>Menu</button>
  <nav id="nav" aria-label="Main"><a href="#work">Work</a><a href="#services">Services</a><a href="#about">About</a><a href="#contact">Contact</a></nav>
  <a class="btn btn--top" href="#contact">Start a project</a>
</div></header>
<main>
<section class="wrap" aria-labelledby="h">
  <div class="hall" id="hall">
    <div class="tile t-head">
      <h1 id="h">Brands that stop people in the aisle.</h1>
      <div>
        <p>Logos, brochures, hoardings, social posts and exhibition stalls for builders and manufacturers. One team, with offices in Rajkot, Ahmedabad, Jamnagar and Delhi.</p>
        <p class="act"><a class="btn btn--ink" href="#contact">Start a project</a><a class="btn btn--line" href="#work">See the work</a></p>
        <dl><div><dt>17+ years</dt><dd>in branding</dd></div><div><dt>30+ expos</dt><dd>in 13 cities</dd></div><div><dt>4 offices</dt><dd>across India</dd></div></dl>
      </div>
    </div>
    <div class="t-cols" role="img" aria-label="Moving wall of real JK work: stalls, hoardings, brochures, logos and social posts">
      <div class="tile t-col">{column(col1,"up")}</div>
      <div class="tile t-col">{column(col2,"dn")}</div>
      <button class="pause" type="button" aria-pressed="false">Pause</button>
    </div>
    <figure class="tile t-img">{img(get("senisto-1.webp"), lazy=False)}<figcaption class="chip">Senisto stall, Vibrant Buildcon, 84 m²</figcaption></figure>
    <div class="t-side">
      <div class="tile t-num"><b>289</b><span>Google reviews, rated Excellent</span></div>
      <div class="tile t-rev"><b>&ldquo;</b><blockquote>High-quality stall design and timely installation.</blockquote><p>Hitesh Sagpariya</p></div>
    </div>
  </div>
</section>
<div class="tick" aria-hidden="true"><ul class="tick__l">{ticker*4}</ul></div>

<section class="light" id="work" aria-labelledby="svc-h"><div class="wrap sec" id="services">
  <div class="sec__top"><h2 class="h2" id="svc-h">What we make</h2><p>{len(W)} real projects in five kinds of work. Pick one, then pick a piece to see it large.</p></div>
  <div class="tabs" role="tablist" aria-label="Kinds of work">{tab_btns}</div>
  {panes}
</div></section>

<section class="wrap sec" id="about" aria-labelledby="ab-h">
  <div class="sec__top"><h2 class="h2" id="ab-h">JK Branding, in short.</h2><p>Started in Rajkot by Saral Sakariya and Bhavesh Sakariya with a single service. Today one team designs and delivers it all.</p></div>
  <div class="proof">
    <figure class="tile p-office"><img src="img/office.webp" alt="Reception of the JK Branding office in Rajkot" width="1100" height="1100" loading="lazy"><div><h3>Our goal is simple: to make our customers feel WoW.</h3><p>Our Rajkot office, Wings Business Bay, Mavdi.</p></div></figure>
    <div class="tile p-big"><b>17+</b><span>years in branding</span></div>
    <div class="tile p-big p-g"><b>Excellent</b><span>on Google, from 289 reviews</span><a href="https://www.google.com/search?q=JK+Branding+India+Pvt+Ltd+Rajkot+reviews" rel="noopener">Read the reviews</a></div>
    <div class="tile p-q p-q1"><blockquote>&ldquo;Highly recommended for professional graphic designing.&rdquo;</blockquote><p><b>Manish Ghadiya</b>, graphic design</p></div>
    <div class="tile p-q p-q2"><blockquote>&ldquo;Timely delivery and excellent print quality.&rdquo;</blockquote><p><b>Shivam Investment</b>, print</p></div>
    <div class="tile p-cities"><ul><li>Rajkot</li><li>Ahmedabad</li><li>Jamnagar</li><li>Delhi</li></ul><p>Four offices. Stalls built at expos in 13 cities, from Delhi to Mumbai.</p></div>
    <div class="tile p-q p-q3"><blockquote>&ldquo;High-quality stall design and timely installation.&rdquo;</blockquote><p><b>Hitesh Sagpariya</b>, exhibition stall</p></div>
  </div>
</section>
</main>
<footer>
  <section class="cta" id="contact" aria-labelledby="ct-h"><div class="wrap cta__in">
    <h2 id="ct-h">A visiting card or a 150&nbsp;m&sup2; stall: tell us about it.</h2>
    <ul>
      <li><span>Call</span><a href="tel:+919104963161">+91 91049 63161</a></li>
      <li><span>WhatsApp</span><a href="https://wa.me/919104963161" rel="noopener">Message us on WhatsApp</a></li>
      <li><span>Email</span><a href="mailto:info@jkbrandingindia.com">info@jkbrandingindia.com</a></li>
    </ul>
  </div></section>
  <div class="wrap ftr">
    <ul class="ftr__offices">
      <li><strong>Rajkot</strong><span>Office 1104, Wings Business Bay, near ITC Fortune Hotel, 150 ft Ring Road, Mavdi, Rajkot 360004</span><a href="tel:+919104963161">+91 91049 63161</a></li>
      <li><strong>Ahmedabad</strong><span>Office 1102, Shivam Trade Center, beside One World West, Bopal, Ahmedabad 380058</span><a href="tel:+919586499001">+91 95864 99001</a></li>
      <li><strong>Jamnagar</strong><span>Royal Empire, FF-2, near Avadh Honda Showroom, Ranjit Sagar Road, Jamnagar 361005</span><a href="tel:+919313372525">+91 93133 72525</a></li>
      <li><strong>Delhi</strong><span>Saket, New Delhi 110030</span><a href="tel:+919512316777">+91 95123 16777</a></li>
    </ul>
    <div class="ftr__row">
      <img src="img/logo-white.png" alt="JK Branding" width="300" height="70" loading="lazy">
      <p class="ftr__social"><a href="https://www.instagram.com/jk_branding_india/" rel="noopener">Instagram</a><a href="https://www.facebook.com/jkbrandingindia/" rel="noopener">Facebook</a><a href="https://www.linkedin.com/company/jk-branding-india-pvt-ltd/" rel="noopener">LinkedIn</a><a href="https://www.youtube.com/@JK_Branding_india" rel="noopener">YouTube</a></p>
      <p>&copy; JK Branding (India) Pvt. Ltd.</p>
    </div>
  </div>
</footer>'''

JS = r"""
(function(){
  var mb=document.querySelector('.hdr__menu'), nav=document.getElementById('nav');
  mb.addEventListener('click',function(){ var o=mb.getAttribute('aria-expanded')!=='true'; mb.setAttribute('aria-expanded',String(o)); nav.classList.toggle('is-open',o); });
  nav.addEventListener('click',function(e){ if(e.target.tagName==='A'){ mb.setAttribute('aria-expanded','false'); nav.classList.remove('is-open'); } });
  var hall=document.getElementById('hall'), pb=document.querySelector('.pause');
  pb.addEventListener('click',function(){ var p=pb.getAttribute('aria-pressed')!=='true'; pb.setAttribute('aria-pressed',String(p)); pb.textContent=p?'Play':'Pause'; hall.classList.toggle('is-paused',p); document.body.classList.toggle('is-paused-all',p); });
  var ts=[].slice.call(document.querySelectorAll('[role=tab]'));
  function sel(t){ ts.forEach(function(x){ var on=x===t; x.setAttribute('aria-selected',String(on)); x.tabIndex=on?0:-1; document.getElementById(x.getAttribute('aria-controls')).hidden=!on; }); }
  ts.forEach(function(t,i){ t.addEventListener('click',function(){sel(t);}); t.addEventListener('keydown',function(e){ var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(!d)return; e.preventDefault(); var n=ts[(i+d+ts.length)%ts.length]; sel(n); n.focus(); }); });
  [].slice.call(document.querySelectorAll('.v')).forEach(function(v){
    var fs=[].slice.call(v.querySelectorAll('.v__f')), bs=[].slice.call(v.querySelectorAll('[data-v]'));
    bs.forEach(function(b,i){ b.addEventListener('click',function(){ bs.forEach(function(x){x.removeAttribute('aria-current');}); fs.forEach(function(f){f.classList.remove('is-on');}); b.setAttribute('aria-current','true'); fs[i].classList.add('is-on'); }); });
  });
})();
"""

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'add10.py'),encoding='utf-8').read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'add11.py'),encoding='utf-8').read())
doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>JK Branding: brands that stop people in the aisle</title>
<meta name="description" content="JK Branding designs and delivers logos, brochures, social posts, hoardings and exhibition stalls for builders and manufacturers. Offices in Rajkot, Ahmedabad, Jamnagar and Delhi.">
<link rel="icon" href="img/favicon.png">
<style>{CSS}</style></head>
<body id="top">{BODY}
<script src="js/gsap.min.js"></script>
<script src="js/ScrollTrigger.min.js"></script>
<script>{JS}</script>
</body></html>'''
open(OUT, "w", encoding="utf-8").write(doc)
print("ok", len(doc))
