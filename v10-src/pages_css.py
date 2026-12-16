# CSS for the v10 inner pages. Exec'd by pages.py.
CSS += """
/* ---- shared by the inner pages ---- */
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
  .ph-in > * { animation: rise .9s var(--ease) both; }
  .ph-in > :nth-child(2) { animation-delay: .08s; }
  .ph-in > :nth-child(3) { animation-delay: .16s; }
  @keyframes rise { from { opacity: 0; transform: translateY(36px) scale(.96); } }
}
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.skip { position: absolute; left: 1rem; top: -5rem; z-index: 60; padding: .8rem 1.2rem; border-radius: 999px; background: #fff; color: var(--ink); font-weight: 700; }
.skip:focus { top: .5rem; }
[id] { scroll-margin-top: 6rem; }
.hdr nav a[aria-current] { color: var(--jk); }
.h3 { font: 800 clamp(1.5rem, 2.6vw, 2.2rem)/1.05 'Mona Sans'; font-stretch: 116%; letter-spacing: -.02em; }
.home-cs { margin-top: clamp(3.5rem, 7vw, 6rem); }
.ctiles { display: grid; gap: var(--gap); margin-top: 1.5rem; }
.ctile { display: block; position: relative; height: 100%; min-height: 17rem; border-radius: var(--r); overflow: hidden; background: var(--tile); color: #fff; text-decoration: none; }
.ctile img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: transform .8s var(--ease); }
.ctile:hover img { transform: scale(1.04); }
.ctile span { position: absolute; left: .75rem; right: .75rem; bottom: .75rem; padding: .7rem 1rem; border-radius: .9rem; background: rgba(22,19,15,.9); font-size: .875rem; line-height: 1.35; color: #DAD3C8; }
.ctile b { display: block; color: #fff; font: 800 1.2rem/1.2 'Mona Sans'; font-stretch: 112%; }
.ctile:hover b { text-decoration: underline; text-decoration-color: var(--jk); text-decoration-thickness: 3px; text-underline-offset: .2em; }
@media (min-width: 640px) { .ctiles { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1200px) { .home-cs .ctiles { grid-template-columns: repeat(4, 1fr); } }
.p-q .p-aw { font: 750 clamp(1.25rem, 2.2vw, 2rem)/1.2 'Mona Sans'; color: #F4F1EC; max-width: 24ch; }
.p-q a { color: #F4F1EC; }

/* page head: the hero's tiles again, smaller */
.ph-in { display: grid; gap: var(--gap); padding-block: var(--gap); }
.ph-t { background: var(--jk); color: var(--ink); padding: clamp(1.5rem, 3.4vw, 3rem); display: grid; align-content: space-between; gap: 2.5rem; min-height: 17rem; }
.ph-t h1 { font: 850 clamp(2.5rem, 5.6vw, 5.4rem)/.96 'Mona Sans'; font-stretch: 124%; letter-spacing: -.038em; text-wrap: balance; }
.ph-t p { max-width: 50ch; font-size: clamp(1.02rem, 1.25vw, 1.2rem); }
.ph-t :focus-visible { outline-color: var(--ink); }
.ph-t .crumb { font-size: .9375rem; font-weight: 600; margin-bottom: .75rem; }
.ph-i { min-height: 15rem; }
.ph-i img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
@media (max-width: 1023.98px) { .ph-i + .ph-i { display: none; } }
@media (min-width: 1024px) { .ph-in { grid-template-columns: 7fr 3fr 2fr; } .ph-in--2 { grid-template-columns: 6fr 6fr; } .ph-t { min-height: 25rem; } }

/* work wall */
.tabs .fb[aria-pressed=true] { background: var(--ink); color: #fff; }
.wall { columns: 2 9rem; column-gap: var(--gap); margin-top: 1.5rem; }
.wall li { break-inside: avoid; padding-bottom: 1.5rem; }
.wall li[hidden] { display: none; }
.wcard { display: block; width: 100%; padding: 0; border: 0; background: none; color: var(--ink); text-align: left; text-decoration: none; font: inherit; cursor: pointer; }
.wcard__i { display: block; position: relative; border-radius: var(--r); overflow: hidden; background: #E9E5DD; }
.wcard__i img { width: 100%; transition: transform .8s var(--ease); }
.wcard:hover img { transform: scale(1.035); }
.wcard em { position: absolute; left: .6rem; top: .6rem; padding: .35rem .75rem; border-radius: 999px; background: var(--jk); font-style: normal; font-size: .8125rem; font-weight: 700; line-height: 1.3; }
.wcard b { display: block; margin-top: .7rem; font: 750 1.1rem/1.2 'Mona Sans'; font-stretch: 108%; }
.wcard > span:last-child { display: block; margin-top: .2rem; color: var(--mute); font-size: .9rem; line-height: 1.4; }
@media (min-width: 760px) { .wall { columns: 3; } }
@media (min-width: 1200px) { .wall { columns: 4; } }
.vw { width: min(70rem, calc(100vw - 2rem)); max-width: none; max-height: calc(100dvh - 2rem); padding: 0; border: 0; border-radius: var(--r); background: var(--hall); color: #F4F1EC; }
.vw::backdrop { background: rgba(10,8,6,.8); }
.vw__h { position: sticky; top: 0; z-index: 2; display: flex; justify-content: space-between; gap: 1rem; align-items: center; padding: 1rem 1.25rem; background: var(--hall); }
.vw__h h2 { font: 800 1.35rem/1.2 'Mona Sans'; font-stretch: 114%; }
.vw__h p { color: var(--mute-d); font-size: .9rem; }
.vw__b { display: grid; gap: var(--gap); padding: 0 1.25rem 1.25rem; }
.vw__b img { margin-inline: auto; max-height: 74vh; width: auto; border-radius: .8rem; }
.vw .btn { min-height: 2.75rem; }

/* services */
.svs { display: grid; gap: clamp(3rem, 7vw, 6rem); }
.sv { display: grid; gap: 1.5rem; }
.sv__t { display: grid; gap: 1rem; justify-items: start; align-content: center; }
.sv__t > p { color: var(--mute); max-width: 44ch; }
.sv__t ul { display: flex; flex-wrap: wrap; gap: .4rem; margin-bottom: .5rem; }
.sv__t li { padding: .4rem .85rem; border-radius: 999px; background: #E9E5DD; font-size: .875rem; font-weight: 650; }
.sv__i { display: grid; grid-template-columns: 3fr 2fr; gap: var(--gap); height: clamp(14rem, 34vw, 27rem); }
.sv__i img { width: 100%; height: 100%; min-width: 0; min-height: 0; object-fit: cover; border-radius: var(--r); background: #E9E5DD; }
@media (min-width: 1024px) {
  .sv { grid-template-columns: 4fr 8fr; gap: 3rem; }
  .sv:nth-child(even) { grid-template-columns: 8fr 4fr; }
  .sv:nth-child(even) .sv__i { order: -1; grid-template-columns: 2fr 3fr; }
}
.ex { width: 100%; border-collapse: collapse; margin-top: 2rem; }
.ex th { text-align: left; padding: .6rem .75rem .6rem 0; color: var(--mute-d); font-size: .875rem; font-weight: 600; }
.ex td { padding: .85rem .75rem .85rem 0; border-top: 1px solid #3A342C; vertical-align: baseline; color: var(--mute-d); }
.ex td:first-child { font: 750 clamp(1.05rem, 1.7vw, 1.4rem)/1.25 'Mona Sans'; font-stretch: 110%; color: #F4F1EC; }
.ex th:last-child, .ex td:last-child { text-align: right; padding-right: 0; white-space: nowrap; font-variant-numeric: tabular-nums; }
.ex td:last-child { font-weight: 750; color: var(--jk); }
@media (max-width: 639.98px) {
  .ex, .ex tbody { display: block; }
  .ex thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  .ex tr { display: grid; grid-template-columns: 1fr auto; gap: .1rem 1rem; border-top: 1px solid #3A342C; padding-block: .8rem; }
  .ex td { border: 0; padding: 0; }
  .ex td:nth-child(2) { grid-area: 2 / 1; font-size: .9rem; }
  .ex td:nth-child(3) { grid-area: 2 / 2; text-align: right; font-size: .9rem; }
  .ex td:last-child { grid-area: 1 / 2; }
}

/* about */
.ab { display: grid; gap: 2rem; }
.ab__l { font: 750 clamp(1.7rem, 3.6vw, 3.1rem)/1.1 'Mona Sans'; font-stretch: 112%; letter-spacing: -.025em; text-wrap: balance; }
.ab__r { display: grid; gap: 1.25rem; color: var(--mute); max-width: 52ch; align-content: start; }
.ab__r b { color: var(--ink); }
@media (min-width: 1024px) { .ab { grid-template-columns: 7fr 5fr; gap: 4rem; } }
.cl { display: flex; flex-wrap: wrap; gap: .3rem 1.4rem; margin-top: 2rem; font: 800 clamp(1.5rem, 3.5vw, 3.1rem)/1.2 'Mona Sans'; font-stretch: 116%; letter-spacing: -.025em; }
.cl li:nth-child(3n+1) { color: var(--jk); }
.qs, .ofs { display: grid; gap: var(--gap); margin-top: 2rem; }
@media (min-width: 900px) { .qs { grid-template-columns: repeat(3, 1fr); } .ofs { grid-template-columns: 1fr 1fr; } }
.qs .p-q { grid-column: auto; }
.sec__top p a { color: inherit; font-weight: 700; }
.of { padding: 1.5rem; display: grid; gap: .6rem; align-content: start; }
.of h3 { font: 800 1.5rem/1.1 'Mona Sans'; font-stretch: 114%; }
.of p { color: var(--mute-d); max-width: 44ch; }
.of div { display: flex; flex-wrap: wrap; gap: .25rem 1.5rem; }
.of a { font-weight: 700; padding-block: .4rem; text-decoration-color: var(--jk); text-decoration-thickness: 2px; text-underline-offset: .25em; }

/* contact */
.ct__d { background: var(--jk); color: var(--ink); padding: clamp(1.5rem, 3vw, 2.75rem); display: grid; gap: 2rem; align-content: space-between; }
.ct__d :focus-visible { outline-color: var(--ink); }
.ct__d h1 { text-wrap: balance; font: 850 clamp(2.5rem, 5vw, 4.8rem)/.95 'Mona Sans'; font-stretch: 122%; letter-spacing: -.035em; }
.ct__d ul { display: grid; gap: 1rem; }
.ct__d li span { display: block; font-size: .875rem; font-weight: 600; }
.ct__d li a { display: inline-block; font: 750 clamp(1.1rem, 1.8vw, 1.5rem)/1.3 'Mona Sans'; font-stretch: 108%; text-decoration-thickness: 2px; text-underline-offset: .2em; overflow-wrap: anywhere; }
.fm { background: #F4F1EC; color: var(--ink); padding: clamp(1.25rem, 3vw, 2.75rem); display: grid; gap: 1.35rem; }
.fm :focus-visible { outline-color: var(--ink); }
.fm fieldset { margin: 0; padding: 0; border: 0; min-width: 0; }
.fm legend, .fm .l { display: block; padding: 0; margin-bottom: .5rem; font-weight: 700; font-size: .9375rem; }
.fm small { font-weight: 450; font-size: .875rem; color: var(--mute); }
.seg { display: flex; flex-wrap: wrap; gap: .5rem; }
.seg label { position: relative; }
.seg input { position: absolute; inset: 0; opacity: 0; width: 100%; height: 100%; margin: 0; cursor: pointer; }
.seg span { display: grid; place-items: center; min-height: 2.75rem; padding: .4rem 1.05rem; border: 2px solid var(--ink); border-radius: 999px; font-weight: 650; font-size: .9375rem; line-height: 1.2; }
.seg input:checked + span { background: var(--ink); color: #fff; }
.seg input:focus-visible + span { outline: 3px solid var(--jk); outline-offset: 2px; }
.two { display: grid; gap: 1.25rem; }
@media (min-width: 640px) { .two { grid-template-columns: 1fr 1fr; } }
.fm input.i, .fm textarea { width: 100%; min-height: 3.1rem; padding: .7rem 1rem; border: 2px solid #8B867C; border-radius: .8rem; background: #fff; color: var(--ink); font: 500 1.0625rem/1.4 'Mona Sans', system-ui, sans-serif; }
.fm textarea { min-height: 7rem; resize: vertical; }
.fm ::placeholder { color: #6F6B62; opacity: 1; }
.fm [aria-invalid=true] { border-color: #B3261E; }
.er { color: #B3261E; font-size: .9rem; font-weight: 600; margin-top: .35rem; }
.er:empty { display: none; }
.fm__a { display: flex; flex-wrap: wrap; gap: .75rem; }
.fm .btn:hover { background: var(--ink); border-color: var(--ink); color: #fff; }
.fm__n { color: var(--mute); font-size: .9rem; margin-top: .75rem; }
@media (min-width: 1024px) { .ph-in.ct { grid-template-columns: 5fr 7fr; } }

/* case study */
.cs-i { display: grid; gap: 2rem; }
.cs-i > p { font: 550 clamp(1.15rem, 1.9vw, 1.6rem)/1.45 'Mona Sans'; max-width: 46ch; }
.cs-i dl { display: grid; gap: 1.1rem; align-content: start; }
.cs-i dt { font-size: .875rem; color: var(--mute); }
.cs-i dd { font-weight: 700; }
@media (min-width: 900px) { .cs-i { grid-template-columns: 8fr 4fr; gap: 4rem; } }
.gal { display: grid; gap: 1.5rem var(--gap); margin-top: clamp(2.5rem, 5vw, 4rem); }
.gal img { width: 100%; border-radius: var(--r); background: #E9E5DD; }
.gal figcaption { margin-top: .6rem; color: var(--mute); font-size: .9375rem; }
@media (min-width: 760px) {
  .gal { grid-template-columns: repeat(12, 1fr); }
  .gal figure { grid-column: span var(--s); }
  .gal .g-s img { height: clamp(18rem, 42vw, 38rem); object-fit: cover; }
  .gal .g-t img { height: auto; }
}
.more { padding-block: clamp(3rem, 7vw, 5.5rem); }
@media (min-width: 860px) { .more .ctiles { grid-template-columns: repeat(3, 1fr); } }
"""
