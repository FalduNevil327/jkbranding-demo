# v10 inner pages + final home page wiring. Exec'd by gen10 after add10/add11; leaves the home page in `doc`.
from urllib.parse import quote
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(OUT)
BASE_URL = "https://faldunevil327.github.io/jkbranding-demo/v10/"
REVIEWS = "https://www.google.com/search?q=JK+Branding+India+Pvt+Ltd+Rajkot+reviews"  # TODO: JK's real Google profile link
def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
def pic(f, alt, eager=False):
    w, h = Image.open(os.path.join(ROOT, "img", f)).size
    return f'<img src="img/{f}" alt="{E(alt)}" width="{w}" height="{h}"{"" if eager else " loading=lazy"}>'
def ask(s): return "contact.html?s=" + quote(s)
exec(open(os.path.join(HERE, "pages_css.py"), encoding="utf-8").read())

# ---------- shared header and footer
def header(cur):
    items = [("work.html","Work"),("services.html","Services"),("about.html","About"),("contact.html","Contact")]
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in items)
    return f'''<a class="skip" href="#main">Skip to content</a>
<p class="note">Design preview for JK Branding by Wonder Media Solutions. All work shown is real JK work from jkbrandingindia.com.</p>
<header class="hdr"><div class="wrap hdr__in">
  <a class="hdr__logo" href="index.html" aria-label="JK Branding, home"><img src="img/logo-white.png" alt="JK Branding (India) Private Limited" width="300" height="70"></a>
  <button class="hdr__menu" type="button" aria-expanded="false" aria-controls="nav"><i></i>Menu</button>
  <nav id="nav" aria-label="Main">{nav}</nav>
  <a class="btn btn--top" href="contact.html">Start a project</a>
</div></header>'''
BODY = BODY[:BODY.index('<p class="note">')] + header("index.html") + BODY[BODY.index('</header>') + len('</header>'):]
BODY = once(BODY, "<main>", '<main id="main">')
BODY = once(BODY, '<img src="img/logo-white.png" alt="JK Branding" width="300" height="70" loading="lazy">\n',
  '<a href="index.html" aria-label="JK Branding, home"><img src="img/logo-white.png" alt="JK Branding" width="300" height="70" loading="lazy"></a>\n'
  '      <p class="ftr__social"><a href="work.html">Work</a><a href="services.html">Services</a><a href="about.html">About</a><a href="contact.html">Contact</a></p>\n')
FOOT = BODY[BODY.index("<footer>"):]

# ---------- home page: real links, accurate words
BODY = once(BODY, '<a class="btn btn--ink" href="#contact">Start a project</a><a class="btn btn--line" href="#work">', '<a class="btn btn--ink" href="contact.html">Start a project</a><a class="btn btn--line" href="work.html">')
for k, s in [("stalls","Exhibition stall"),("realestate","Hoardings & kiosks"),("print","Print"),("social","Social media & digital"),("identity","Brand identity")]:
    cta = next(t[3] for t in tabs if t[0] == k)
    BODY = once(BODY, f'<a class="btn" href="#contact">{cta}</a>', f'<a class="btn" href="{ask(s)}">{cta}</a>')
BODY = once(BODY, '<a class="btn" href="#contact">Ask for a stall this size</a>', f'<a class="btn" id="sz-ask" href="{ask("Exhibition stall")}&amp;size=84">Ask for a stall this size</a>')
BODY = once(BODY, f"{len(W)} real projects in five kinds of work. Pick one, then pick a piece to see it large.", f"{len(W)} real pieces in five kinds of work. Pick a kind, then pick a piece to see it large.")
BODY = once(BODY, "Next to it is the stall we built at that size.", "Next to it is a stall we designed at that size.")
BODY = once(BODY, "Four offices. Stalls built at expos in 13 cities, from Delhi to Mumbai.", "Four offices, and stalls at 30+ expos in 13 cities.")
BODY = once(BODY, "<li>Branding inside the stall</li>", "<li>Graphics</li>")
BODY = once(BODY, "<li>Launch posts</li><li>Stories</li><li>Monthly content</li><li>Festival posts</li>", "<li>Launch posts</li><li>Stories</li><li>Campaigns</li><li>Websites</li><li>SEO</li><li>Google Ads</li>")
BODY = once(BODY, "Launch posts, stories and monthly content that match the rest of your brand.", "Launch posts, stories and campaigns that match the rest of your brand.")
BODY = once(BODY, "<li>Floor plans</li>", "<li>Catalogues</li>")
# one quote was on the page twice: its second place now carries the award
a = BODY.index('<div class="tile p-q p-q3">'); b = BODY.index("</div>", a) + 6
BODY = BODY[:a] + '<div class="tile p-q p-q3"><p class="p-aw">Awarded Best Creative &amp; Innovative Branding Agency of the Year</p><p><a href="about.html">More about us</a></p></div>' + BODY[b:]
JS = once(JS, "nmEl.textContent = window.jkBrand || ST[i][0]; wdEl", "document.getElementById('sz-ask').href = 'contact.html?s=Exhibition%20stall&size=' + ST[i][1]; nmEl.textContent = window.jkBrand || ST[i][0]; wdEl")
# the menu code now lives in site.js
JS = JS[:JS.index("  var mb=document.querySelector('.hdr__menu')")] + JS[JS.index("  var hall=document.getElementById('hall')"):]

CASES = [
 dict(id="shyamal", file="case-shyamal.html", name="Shyamal Group", cover="work/shyamal-road.webp", sector="Real estate", made="Social media, brochures, flyers, hoardings",
  line="One look for four projects, from a phone screen to the side of a building.",
  text="Shyamal Group builds homes, industrial plots, and shops and offices. For Shyamal Satva, Shashwat, Infinity and Shyamal Industrial Park we kept one look across every format: plenty of white space, the orange Shyamal mark, and the buildings themselves as the hero. The same idea runs through Instagram posts, brochure covers, the industrial-park flyer and the hoardings.",
  imgs=[("work/shyamal-posts.webp","Instagram posts for Shyamal Satva and Shashwat",8),("work/shyamal-satva-hand.webp","Brochure cover for Shyamal Satva",4),
        ("work/shyamal-post.webp","Launch post for Shyamal Satva",4),("work/shyamal-phones.webp","Stories for Industrial Park, Infinity, Shashwat and Satva",8),
        ("work/shyamal-billboard.webp","Highway hoarding",12),
        ("work/shyamal-wrap.webp","Building hoarding for the shops and offices",4),("work/shyamal-shashwat.webp","Hoarding for Shyamal Shashwat",8),
        ("work/shyamal-flyer.webp","Flyer for Shyamal Industrial Park",8),("work/shyamal-brochures.webp","Brochure for Shyamal Industrial Park",4)]),
 dict(id="orbit", file="case-orbit.html", name="Orbit Seven", cover="projects/orbit-hoarding.webp", sector="Commercial real estate", made="Brochure, hoarding",
  line="A brochure and a hoarding for a new business address.",
  text="Orbit Seven is a commercial complex with flexible office space. The brochure pairs deep teal with a warm peach and lets the building photography and floor plans do the selling. The hoarding carries the same look to the roadside, in Gujarati.",
  imgs=[("work/orbit-brochure-2.webp","The brochure: cover, spreads and floor plans",12),("projects/orbit-brochure.webp","Brochure pages",4),("projects/orbit-hoarding.webp","Hoarding for premium shops and offices",8)]),
 dict(id="atithi", file="case-atithi.html", name="Atithi Heights", cover="projects/atithi-brochure.webp", sector="Residential real estate", made="Identity, stationery, brochure, newspaper ad",
  line="A friendly brand for families buying their first good home.",
  text="Atithi Heights wanted to reach families looking for a home with amenities, on a budget. We gave the project a warm, simple identity and carried it from letterheads and visiting cards to the sales brochure and a newspaper advertisement in Gujarati.",
  imgs=[("projects/atithi-stationery.webp","Letterhead, envelope and visiting cards",12),("projects/atithi-brochure.webp","Sales brochure",8),("work/atithi-news.webp","Newspaper advertisement",4)]),
 dict(id="senisto", file="case-senisto.html", name="Senisto", cover="stalls/senisto-1.webp", sector="Sanitaryware", made="Exhibition stall design, 84 m²",
  line="A bathroom showroom in the middle of an expo.",
  text="Senisto sells washbasins and sanitaryware in many colours and finishes. For Vibrant Buildcon 2025 at Yashobhoomi, New Delhi, the stall works like a small showroom: arched bays in grey, terracotta and green hold the basins at eye level, wall-hung pieces line the back, and a lit counter at the front gives the sales team a place to start conversations.",
  imgs=[("stalls/senisto-1.webp","Front view from the aisle, 3D design",12),("stalls/senisto-2.webp","Basins grouped by colour, with seating for buyers",4),("stalls/senisto-3.webp","Arched display bays and the reception counter",4),("stalls/senisto-4.webp","Another view of the stall",4)]),
]
def case_tiles(cs):
    return "".join(f'<li><a class="ctile" href="{c["file"]}">{pic(c["cover"], "")}<span><b>{c["name"]}</b>{E(c["made"])}</span></a></li>' for c in cs)
x = BODY.index('</div></section>', BODY.index('id="services"'))
BODY = BODY[:x] + f'<div class="home-cs"><div class="sec__top"><h3 class="h3">Four projects in detail</h3><a class="btn btn--line" href="work.html">See all work</a></div><ul class="ctiles">{case_tiles(CASES)}</ul></div>\n' + BODY[x:]

# ---------- writing pages
def doc_html(file, title, desc, body, scripts):
    url = BASE_URL + ("" if file == "index.html" else file)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#16130F">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.png">
<link rel="preload" href="fonts/mona-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/v10.css"></head>
<body id="top">
{body}
{scripts}
</body></html>'''
def write(p, s):
    p = os.path.join(ROOT, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)
def inner(file, title, desc, main, foot=None):
    cur = "work.html" if file.startswith("case-") else file
    write(file, doc_html(file, title, desc, f'{header(cur)}\n<main id="main">{main}</main>\n{foot or FOOT}', '<script src="js/site.js"></script>'))
def head(t, p, i1, i2=None, crumb=""):
    im = "".join(f'<div class="tile ph-i">{pic(i, "", True)}</div>' for i in (i1, i2) if i)
    return f'<section class="wrap"><div class="ph-in{"" if i2 else " ph-in--2"}"><div class="tile ph-t"><div>{crumb}<h1>{t}</h1></div><p>{p}</p></div>{im}</div></section>'

# ---------- Work
P = [("shyamal","social print outdoor","Shyamal Group","Social media, brochures, flyers, hoardings",["work/shyamal-posts.webp"]),
 ("alfa","stall","Alfa Foundry","Exhibition stall, IFFE Expo 2025, Rajkot, 150 m²",["stalls/alfa.webp"]),
 ("marvel","identity","Marvel Plus","Logo and identity",["work/marvel.webp"]),
 ("orbit","print outdoor","Orbit Seven","Brochure and hoarding",["work/orbit-brochure-2.webp"]),
 ("wings","outdoor","Wings Group","Kiosk and digital screen",["work/wings-kiosk-2.webp","projects/wings-kiosk.webp","projects/wings-screen.webp"]),
 ("senisto","stall","Senisto","Exhibition stall, Vibrant Buildcon 2025, 84 m²",["stalls/senisto-1.webp"]),
 ("park","identity print","The Park","Rebrand, brochure, launch posters",["work/park-logo.webp","work/park-brochure.webp","projects/park-1.webp","projects/park-2.webp"]),
 ("gokul","social","Gokul Haridwar Hills","Launch posts for social media",["projects/gokul-1.webp","projects/gokul-2.webp","projects/gokul-3.webp"]),
 ("sunbond","stall","Sunbond & Versil","Exhibition stall, RIE Expo 2026, Greater Noida, 132 m²",["stalls/sunbond-versil.webp"]),
 ("atithi","identity print","Atithi Heights","Identity, stationery, brochure, newspaper ad",["projects/atithi-stationery.webp"]),
 ("swastik","outdoor","Swastik Industrial Park","Hoarding",["work/swastik.webp"]),
 ("intoai","stall","Into AI","Exhibition stall, BVM Expo 2026, Delhi, 60 m²",["stalls/intoai.webp"]),
 ("radhika","identity print","Radhika Industrial Park 2","Visiting cards",["work/radhika.webp"]),
 ("keshav","print","Keshav Heights","Launch flyer",["work/keshav.webp"]),
 ("plasma","stall","Plasma Induction","Exhibition stall, IFFE Expo 2025, Rajkot, 110 m²",["stalls/plasma.webp"]),
 ("rakshitam","identity stall","Rakshitam Ecofibre","Logo and identity, exhibition stall, 18 m²",["work/rakshitam.webp","stalls/rakshitam.webp"]),
 ("navitas","stall","Navitas Solar","Exhibition stall, Ecamex 2026, Mumbai, 45 m²",["stalls/navitas-ecamex.webp"]),
 ("krishna","print","Krishna Bhumi","Newspaper ad and brochure",["projects/krishna-ad.webp","projects/krishna-brochure.webp"]),
 ("pusti","identity","Pusti Hills","Logo",["work/pusti.webp"]),
 ("livolla","stall","Livolla Granito","Exhibition stall, Vibrant Buildcon 2025, 42 m²",["stalls/livolla.webp"]),
 ("avadh","print","Avadh Industrial Park","Stationery and print",["work/avadh.webp"]),
 ("western","stall","Western Railway","Exhibition stall",["stalls/western-railway.webp"])]
cid = {c["id"]: c["file"] for c in CASES}
def card(p):
    i, t, n, d, im = p
    c = f'<span class="wcard__i">{pic(im[0], "")}{"<em>Case study</em>" if i in cid else ""}</span><b>{E(n)}</b><span>{E(d)}</span>'
    c = f'<a class="wcard" href="{cid[i]}">{c}</a>' if i in cid else f'<button class="wcard" type="button" data-imgs="{",".join(im)}">{c}</button>'
    return f'<li data-t="{t}">{c}</li>'
fb = "".join(f'<button type="button" class="fb" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n} <small>{len(P) if k=="all" else sum(k in p[1].split() for p in P)}</small></button>'
  for k,n in [("all","All"),("stall","Exhibition stalls"),("outdoor","Outdoor"),("print","Print"),("social","Social media"),("identity","Identity")])
inner("work.html","Work: JK Branding","Exhibition stalls, hoardings, brochures, social media and logos by JK Branding for developers and manufacturers across India.",
 head("Work","Identity, print, social media, outdoor and exhibition stalls, for developers, manufacturers and public bodies across India.","work/shyamal-billboard.webp","work/shyamal-satva-desk.webp") +
 f'''<section class="light" aria-label="All projects"><div class="wrap sec"><div class="tabs" style="margin-top:0" role="group" aria-label="Filter work">{fb}</div><p class="vh" role="status" data-count-msg></p><ul class="wall">{"".join(card(p) for p in P)}</ul></div></section>
<dialog class="vw" aria-labelledby="vw-h"><div class="vw__h"><div><h2 id="vw-h"></h2><p></p></div><button class="btn" type="button" data-x>Close</button></div><div class="vw__b"></div></dialog>''')

# ---------- Services
SV = [("stalls","Exhibition stalls","Stall design, 3D views, fabrication and on-site build, at expos across India. Stalls from 18 to 150 m².",["Design and 3D views","Working drawings","Fabrication","Graphics","Installation at the venue"],"Exhibition stall","Ask about a stall","stalls/sunbond-versil.webp","stalls/navitas-ecamex.webp"),
 ("outdoor","Hoardings and kiosks","Outdoor work that carries a project from the highway to the site gate.",["Hoardings","Building wraps","Site kiosks","Digital screens"],"Hoardings & kiosks","Ask about hoardings","work/shyamal-wall.webp","work/wings-kiosk-2.webp"),
 ("identity","Brand identity","The logo, and everything that has to carry it every day.",["Logos","Stationery","Visiting cards","Packaging","Labels"],"Brand identity","Ask about identity","work/radhika.webp","work/marvel.webp"),
 ("print","Print","Designed and printed, in Gujarati and English.",["Brochures","Catalogues","Flyers","Calendars","Envelopes"],"Print","Ask about print","work/orbit-brochure-2.webp","work/shyamal-satva-hand.webp"),
 ("digital","Social media and digital","Social posts and campaigns, and the website and search work behind them.",["Social posts","Campaigns","Websites","SEO","Google Ads"],"Social media & digital","Ask about digital","work/shyamal-posts.webp","work/shyamal-post.webp"),
 ("media","Ads, photo and video","Newspaper, magazine, radio, TV and cinema ads, with the photography and video to go in them.",["Newspaper and magazine","Radio","TV and cinema","Photography","Video"],"Ads, photo & video","Ask about ads","projects/krishna-ad.webp","work/atithi-news.webp")]
def svc(k, s):
    i, n, d, l, opt, cta, a, b = s
    ims = (a, b) if k % 2 == 0 else (b, a)
    return f'<section class="sv" id="{i}" aria-labelledby="sv-{i}"><div class="sv__t"><h2 class="h3" id="sv-{i}">{n}</h2><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul><a class="btn" href="{ask(opt)}">{cta}</a></div><div class="sv__i">{"".join(pic(x, "") for x in ims)}</div></section>'
old = open(os.path.join(ROOT, "..", "prototype-v8", "services.html"), encoding="utf-8").read()
rows = re.search(r"<tbody>(.*?)</tbody>", old, re.S).group(1); assert rows.count("<tr>") == 21
inner("services.html","Services: JK Branding","Exhibition stalls, hoardings and kiosks, brand identity, print, social media, ads, photo and video from one team.",
 head("Six services, one team.","When the same people make the card, the brochure, the hoarding and the stall, they all look like they belong to one brand.","stalls/intoai.webp","work/shyamal-wrap.webp") +
 f'''<div class="light"><div class="wrap sec svs">{"".join(svc(k, s) for k, s in enumerate(SV))}</div></div>
<section class="wrap sec" id="expos" aria-labelledby="ex-h"><div class="sec__top"><h2 class="h2" id="ex-h">21 stalls, 2025 to 2026</h2><a class="btn" href="index.html#stall-size">See your stall size in 3D</a></div>
<table class="ex"><thead><tr><th scope="col">Client</th><th scope="col">Expo and city</th><th scope="col">Year</th><th scope="col">Size</th></tr></thead><tbody>{rows}</tbody></table></section>''')

# ---------- About
OFF = [("Rajkot","Office 1104, Wings Business Bay, near ITC Fortune Hotel, 150 ft Ring Road, Mavdi, Rajkot 360004","+91 91049 63161"),
 ("Ahmedabad","Office 1102, Shivam Trade Center, beside One World West, Bopal, Ahmedabad 380058","+91 95864 99001"),
 ("Jamnagar","Royal Empire, FF-2, near Avadh Honda Showroom, Ranjit Sagar Road, Jamnagar 361005","+91 93133 72525"),
 ("Delhi","Saket, New Delhi 110030","+91 95123 16777")]
ofs = "".join(f'<li class="tile of"><h3>{c}</h3><p>{a}</p><div><a href="tel:{t.replace(" ","")}">{t}</a><a href="https://www.google.com/maps/search/?api=1&amp;query={quote("JK Branding "+a)}" target="_blank" rel="noopener">Open in Maps</a></div></li>' for c,a,t in OFF)
OFFICES = f'<section class="wrap sec" aria-labelledby="of-h"><h2 class="h2" id="of-h">Four offices</h2><ul class="ofs">{ofs}</ul></section>'
# pages that list the offices do not repeat them in the footer
FOOT_S = FOOT[:FOOT.index('<ul class="ftr__offices">')] + FOOT[FOOT.index('<div class="ftr__row">'):]
FOOT_S = FOOT_S.replace('<div class="ftr__row">', '<div class="ftr__row" style="margin-top:0;border:0;padding-top:0">')
CL = ["Western Railway","RDSO","Container Corporation of India","Shyamal Group","Wings Group","Orbit Seven","Marvel Plus","The Park","Navitas Solar","Sunbond Solar","Alfa Foundry","Rakshitam Ecofibre","Senisto","Atithi Heights","Krishna Bhumi"]
QS = [("Highly recommended for professional graphic designing.","Manish Ghadiya","graphic design"),("Timely delivery and excellent print quality.","Shivam Investment","print"),("High-quality stall design and timely installation.","Hitesh Sagpariya","exhibition stall")]
inner("about.html","About: JK Branding","JK Branding was started in Rajkot by Saral and Bhavesh Sakariya. 17+ years in branding, with offices in Rajkot, Ahmedabad, Jamnagar and Delhi.",
 head("Two brothers, one service. Then all the rest.","We started with one service. Now we cover design, print, digital, outdoor and exhibition stalls, from four offices.","office.webp") +
 f'''<section class="light" aria-label="Our story"><div class="wrap sec ab"><p class="ab__l">Our goal is simple: to make our customers feel WoW.</p><div class="ab__r"><p>JK Branding (India) Pvt. Ltd. was started by two brothers, Saral Sakariya and Bhavesh Sakariya, with a single service.</p><p>Over 17+ years it has grown into one team for graphic design, printing, digital marketing, hoardings and exhibition stalls. Real-estate developers such as Shyamal Group and Wings Group come to us for launches; manufacturers and public bodies such as Western Railway and RDSO come to us for expos.</p><p><b>Awarded Best Creative &amp; Innovative Branding Agency of the Year.</b></p></div></div></section>
<section class="wrap sec" aria-labelledby="cl-h"><h2 class="h3" id="cl-h">Clients include</h2><ul class="cl">{"".join(f"<li>{c}</li>" for c in CL)}</ul></section>
<section class="wrap" aria-labelledby="rv-h"><div class="sec__top"><h2 class="h2" id="rv-h">Rated Excellent on Google</h2><p>From 289 reviews. <a href="{REVIEWS}" target="_blank" rel="noopener">Read the reviews</a></p></div><ul class="qs">{"".join(f'<li class="tile p-q"><blockquote>&ldquo;{q}&rdquo;</blockquote><p><b>{n}</b>, {w}</p></li>' for q,n,w in QS)}</ul></section>
{OFFICES}''', FOOT_S)

# ---------- Contact
SO = ["Exhibition stall","Hoardings & kiosks","Brand identity","Print","Social media & digital","Ads, photo & video"]
seg = "".join(f'<label><input type="radio" name="service" value="{E(s)}"{" checked" if k==0 else ""}><span>{E(s)}</span></label>' for k,s in enumerate(SO))
FOOT_C = "<footer>\n  " + FOOT_S[FOOT_S.index('<div class="wrap ftr">'):]
inner("contact.html","Contact: JK Branding","Call, WhatsApp or email JK Branding. Offices in Rajkot, Ahmedabad, Jamnagar and Delhi.",
 f'''<section class="wrap"><div class="ph-in ct">
<div class="tile ct__d"><h1>Tell us about it.</h1><ul><li><span>Call</span><a href="tel:+919104963161">+91 91049 63161</a></li><li><span>WhatsApp</span><a href="https://wa.me/919104963161" target="_blank" rel="noopener">Message us on WhatsApp</a></li><li><span>Email</span><a href="mailto:info@jkbrandingindia.com">info@jkbrandingindia.com</a></li></ul></div>
<form class="tile fm" novalidate><h2 class="h3">Start a project</h2>
<fieldset><legend>What do you need?</legend><div class="seg">{seg}</div></fieldset>
<div class="two"><div><label class="l" for="c-n">Your name</label><input class="i" id="c-n" name="name" autocomplete="name" required aria-describedby="er-name"><p class="er" id="er-name" role="alert"></p></div><div><label class="l" for="c-c">Company <small>(optional)</small></label><input class="i" id="c-c" name="company" autocomplete="organization"></div></div>
<div><label class="l" for="c-m">A little about it <small>(optional)</small></label><textarea id="c-m" name="message" rows="4"></textarea></div>
<div><div class="fm__a"><button class="btn" type="submit">Send on WhatsApp</button><button class="btn btn--line" type="button" data-mail>Send by email</button></div><p class="fm__n">This opens WhatsApp or your email app with your message ready to send.</p></div></form>
</div></section>
{OFFICES}''', FOOT_C)

# ---------- Case studies
for k, c in enumerate(CASES):
    row = {12: "g-w", 8: "g-s", 4: "g-s"}
    gal = "".join(f'<figure class="{"g-t" if c["id"]=="senisto" else row[s]}" style="--s:{s}">{pic(f, t)}<figcaption>{E(t)}</figcaption></figure>' for f,t,s in c["imgs"])
    inner(c["file"], f'{c["name"]}: JK Branding', c["line"], head(c["name"], c["line"], c["cover"], crumb='<p class="crumb"><a href="work.html">All work</a></p>') +
     f'''<section class="light" aria-label="About the project"><div class="wrap sec"><div class="cs-i"><p>{E(c["text"])}</p><dl><div><dt>Client</dt><dd>{c["name"]}</dd></div><div><dt>Sector</dt><dd>{c["sector"]}</dd></div><div><dt>What we made</dt><dd>{E(c["made"])}</dd></div></dl></div><div class="gal">{gal}</div></div></section>
<section class="wrap more" aria-labelledby="m-h"><h2 class="h3" id="m-h">More case studies</h2><ul class="ctiles">{case_tiles(CASES[k+1:]+CASES[:k])}</ul></section>''')

write("js/site.js", open(os.path.join(HERE, "site.js"), encoding="utf-8").read())
write("css/v10.css", CSS.replace("url(fonts/", "url(../fonts/").strip() + "\n")
doc = doc_html("index.html", "JK Branding: brands that stop people in the aisle", "Logos, brochures, social posts, hoardings and exhibition stalls for builders and manufacturers. Offices in Rajkot, Ahmedabad, Jamnagar and Delhi.", BODY,
  f'<script src="js/site.js"></script>\n<script src="js/gsap.min.js"></script>\n<script src="js/ScrollTrigger.min.js"></script>\n<script>{JS}</script>')
