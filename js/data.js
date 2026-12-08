/* Prototype v3 data. Every project, image, name and figure comes from jkbrandingindia.com
   (project pages, portfolio, exhibition pages and the site's media library), December 2026.
   Format sizes in the lineup (card, post, brochure) are the standard ones; confirm with JK Branding. */
window.JK = {
  /* the homepage lineup, smallest to largest */
  lineup: [
    { img: 'img/line/card.webp', w: 900, h: 634, hgt: .42, size: '9 × 5.5 cm', what: 'Visiting card', who: 'Radhika Industrial Park', href: 'work.html#radhika' },
    { img: 'img/line/post.webp', w: 697, h: 900, hgt: .58, size: '1080 px', what: 'Social post', who: 'Shyamal Satva', href: 'case-shyamal.html' },
    { img: 'img/line/brochure.webp', w: 643, h: 900, hgt: .68, size: 'A4', what: 'Brochure', who: 'Shyamal Satva', href: 'case-shyamal.html' },
    { img: 'img/line/news.webp', w: 600, h: 900, hgt: .78, size: '½ page', what: 'Newspaper ad', who: 'Atithi Heights', href: 'case-atithi.html' },
    { img: 'img/line/hoarding.webp', w: 686, h: 900, hgt: .92, size: '4 storeys', what: 'Building hoarding', who: 'Shyamal Group', href: 'case-shyamal.html' },
    { img: 'img/line/stall.webp', w: 1400, h: 865, hgt: .8, size: '150 m²', what: 'Exhibition stall', who: 'Alfa Foundry', href: 'services.html#stalls' },
  ],

  filters: [
    { id: 'all', label: 'All' },
    { id: 'identity', label: 'Identity' },
    { id: 'print', label: 'Print' },
    { id: 'social', label: 'Social media' },
    { id: 'outdoor', label: 'Outdoor' },
    { id: 'stall', label: 'Exhibition stalls' },
  ],

  /* all work, in the order shown on the work page */
  work: [
    { id: 'shyamal', name: 'Shyamal Group', what: 'Social media, brochures, flyers, hoardings', tags: ['social', 'print', 'outdoor'], img: 'img/work/shyamal-posts.webp', case: true },
    { id: 'marvel', name: 'Marvel Plus', what: 'Logo and identity', tags: ['identity'], img: 'img/work/marvel.webp', imgs: ['img/work/marvel.webp'] },
    { id: 'senisto', name: 'Senisto', what: 'Exhibition stall, Vibrant Buildcon 2025, 84 m²', tags: ['stall'], img: 'img/stalls/senisto.webp', contain: true, case: true },
    { id: 'orbit', name: 'Orbit Seven', what: 'Brochure and hoarding', tags: ['print', 'outdoor'], img: 'img/work/orbit-brochure-2.webp', case: true },
    { id: 'park', name: 'The Park', what: 'Rebrand, brochure, launch posters', tags: ['identity', 'print'], img: 'img/work/park-logo.webp', imgs: ['img/work/park-logo.webp', 'img/work/park-brochure.webp', 'img/projects/park-1.webp'] },
    { id: 'radhika', name: 'Radhika Industrial Park 2', what: 'Visiting cards', tags: ['identity', 'print'], img: 'img/work/radhika.webp', imgs: ['img/work/radhika.webp'] },
    { id: 'alfa', name: 'Alfa Foundry', what: 'Exhibition stall, IFFE Expo 2025, Rajkot, 150 m²', tags: ['stall'], img: 'img/stalls/alfa.webp', contain: true, imgs: ['img/stalls/alfa.webp'] },
    { id: 'atithi', name: 'Atithi Heights', what: 'Identity, stationery, brochure, newspaper ad', tags: ['identity', 'print'], img: 'img/projects/atithi-stationery.webp', case: true },
    { id: 'rakshitam', name: 'Rakshitam Ecofibre', what: 'Logo and identity, exhibition stall', tags: ['identity', 'stall'], img: 'img/work/rakshitam.webp', imgs: ['img/work/rakshitam.webp', 'img/stalls/rakshitam.webp'] },
    { id: 'wings', name: 'Wings Group', what: 'Kiosk and digital screen', tags: ['outdoor'], img: 'img/work/wings-kiosk-2.webp', imgs: ['img/work/wings-kiosk-2.webp', 'img/projects/wings-screen.webp'] },
    { id: 'plasma', name: 'Plasma Induction', what: 'Exhibition stall, IFFE Expo 2025, Rajkot, 110 m²', tags: ['stall'], img: 'img/stalls/plasma.webp', contain: true, imgs: ['img/stalls/plasma.webp'] },
    { id: 'keshav', name: 'Keshav Heights', what: 'Launch flyer', tags: ['print'], img: 'img/work/keshav.webp', imgs: ['img/work/keshav.webp'] },
    { id: 'pusti', name: 'Pusti Hills', what: 'Logo', tags: ['identity'], img: 'img/work/pusti.webp', imgs: ['img/work/pusti.webp'] },
    { id: 'swastik', name: 'Swastik Industrial Park', what: 'Hoarding', tags: ['outdoor'], img: 'img/work/swastik.webp', imgs: ['img/work/swastik.webp'] },
    { id: 'navitas', name: 'Navitas Solar', what: 'Exhibition stall, Ecamex 2026, Mumbai, 45 m²', tags: ['stall'], img: 'img/stalls/navitas-ecamex.webp', contain: true, imgs: ['img/stalls/navitas-ecamex.webp'] },
    { id: 'krishna', name: 'Krishna Bhumi', what: 'Newspaper ad and brochure', tags: ['print'], img: 'img/projects/krishna-ad.webp', imgs: ['img/projects/krishna-ad.webp', 'img/projects/krishna-brochure.webp'] },
    { id: 'gokul', name: 'Gokul Haridwar Hills', what: 'Launch posts for social media', tags: ['social'], img: 'img/projects/gokul-1.webp', imgs: ['img/projects/gokul-1.webp', 'img/projects/gokul-2.webp', 'img/projects/gokul-3.webp'] },
    { id: 'intoai', name: 'Into AI', what: 'Exhibition stall, BVM Expo 2026, Delhi, 60 m²', tags: ['stall'], img: 'img/stalls/intoai.webp', contain: true, imgs: ['img/stalls/intoai.webp'] },
    { id: 'avadh', name: 'Avadh Industrial Park', what: 'Stationery and print', tags: ['print'], img: 'img/work/avadh.webp', imgs: ['img/work/avadh.webp'] },
    { id: 'western-railway', name: 'Western Railway', what: 'Exhibition stall', tags: ['stall'], img: 'img/stalls/western-railway.webp', contain: true, imgs: ['img/stalls/western-railway.webp'] },
  ],

  /* case studies: three brand projects and one stall */
  cases: [
    {
      id: 'shyamal', name: 'Shyamal Group', sector: 'Real estate', made: 'Social media, brochures, flyers, hoardings',
      line: 'One look for four projects, from a phone screen to the side of a building.',
      body: 'Shyamal Group builds homes, industrial plots, and shops and offices. For Shyamal Satva, Shashwat, Infinity and Shyamal Industrial Park we kept one look across every format: plenty of white space, the orange Shyamal mark, and the buildings themselves as the hero. The same idea runs through Instagram posts, brochure covers, the industrial-park flyer and the hoardings.',
      gallery: [
        { img: 'img/work/shyamal-posts.webp', cap: 'Instagram posts for Shyamal Satva and Shashwat.', wide: true },
        { img: 'img/work/shyamal-post.webp', cap: 'Launch post for Shyamal Satva.' },
        { img: 'img/work/shyamal-phones.webp', cap: 'Stories for Industrial Park, Infinity, Shashwat and Satva.' },
        { img: 'img/work/shyamal-satva-hand.webp', cap: 'Brochure cover for Shyamal Satva.' },
        { img: 'img/work/shyamal-brochures.webp', cap: 'Brochure for Shyamal Industrial Park.' },
        { img: 'img/work/shyamal-road.webp', cap: 'Roadside hoarding.', wide: true },
        { img: 'img/work/shyamal-wrap.webp', cap: 'Building hoarding for the shops and offices.' },
        { img: 'img/work/shyamal-shashwat.webp', cap: 'Hoarding for Shyamal Shashwat.' },
        { img: 'img/work/shyamal-flyer.webp', cap: 'Flyer for Shyamal Industrial Park.', wide: true },
      ],
    },
    {
      id: 'orbit', name: 'Orbit Seven', sector: 'Commercial real estate', made: 'Brochure, hoarding',
      line: 'A brochure and a hoarding for a new business address.',
      body: 'Orbit Seven is a commercial complex with flexible office space. The brochure pairs deep teal with a warm peach and lets the building photography and floor plans do the selling. The hoarding carries the same look to the roadside, in Gujarati.',
      gallery: [
        { img: 'img/work/orbit-brochure-2.webp', cap: 'The brochure: cover, spreads and floor plans.', wide: true },
        { img: 'img/projects/orbit-brochure.webp', cap: 'Brochure pages.' },
        { img: 'img/projects/orbit-hoarding.webp', cap: 'Hoarding, “Premium shops & offices”.' },
      ],
    },
    {
      id: 'atithi', name: 'Atithi Heights', sector: 'Residential real estate', made: 'Identity, stationery, brochure, newspaper ad',
      line: 'A friendly brand for families buying their first good home.',
      body: 'Atithi Heights wanted to reach families looking for a home with amenities, on a budget. We gave the project a warm, simple identity and carried it from letterheads and visiting cards to the sales brochure and a newspaper advertisement in Gujarati.',
      gallery: [
        { img: 'img/projects/atithi-stationery.webp', cap: 'Letterhead, envelope and visiting cards.', wide: true },
        { img: 'img/projects/atithi-brochure.webp', cap: 'Sales brochure.' },
        { img: 'img/work/atithi-news.webp', cap: 'Newspaper advertisement.' },
      ],
    },
    {
      id: 'senisto', name: 'Senisto', sector: 'Sanitaryware', made: 'Exhibition stall design, 84 m²',
      line: 'A bathroom showroom, built for three days at Vibrant Buildcon.',
      body: 'Senisto sells washbasins and sanitaryware in many colours and finishes. For Vibrant Buildcon 2025 at Yashobhoomi, New Delhi, the stall works like a small showroom: arched bays in grey, terracotta and green hold the basins at eye level, wall-hung pieces line the back, and a lit counter at the front gives the sales team a place to start conversations.',
      gallery: [
        { img: 'img/stalls/senisto-1.webp', cap: 'Front view from the aisle.', wide: true, contain: true },
        { img: 'img/stalls/senisto-2.webp', cap: 'Basins grouped by colour, with seating for buyers.' },
        { img: 'img/stalls/senisto-3.webp', cap: 'Arched display bays and the reception counter.' },
      ],
    },
  ],

  services: [
    { id: 'identity', title: 'Brand identity', line: 'Logos, stationery, visiting cards, packaging and labels.', proof: ['img/work/marvel.webp', 'img/work/radhika.webp'] },
    { id: 'print', title: 'Print', line: 'Brochures, catalogues, flyers, calendars and envelopes, designed and printed.', proof: ['img/work/shyamal-satva-hand.webp', 'img/work/orbit-brochure-2.webp'] },
    { id: 'digital', title: 'Social media and digital', line: 'Social posts and campaigns, websites, SEO and Google Ads.', proof: ['img/work/shyamal-posts.webp', 'img/projects/gokul-1.webp'] },
    { id: 'outdoor', title: 'Hoardings and kiosks', line: 'Hoardings, building wraps, site kiosks and digital screens.', proof: ['img/work/shyamal-wall.webp', 'img/work/wings-kiosk-2.webp'] },
    { id: 'media', title: 'Ads, photo and video', line: 'Newspaper, magazine, radio, TV and cinema ads, photography and video.', proof: ['img/work/atithi-news.webp', 'img/projects/krishna-ad.webp'] },
    { id: 'stalls', title: 'Exhibition stalls', line: 'Stall design, 3D views, fabrication and on-site build, at expos across India.', proof: ['img/stalls/senisto.webp', 'img/stalls/alfa.webp'] },
  ],

  /* every stall published on the exhibition pages, for the text list on the services page */
  expoList: [
    ['Sunbond & Versil', 'RIE Expo, Greater Noida', 2026, 132], ['D-Light Solar', 'GPBO Business Expo, Ahmedabad', 2026, 108],
    ['Pragati Extrusion', 'Hiplex, Hyderabad', 2026, 63], ['Into AI', 'BVM Expo, Delhi', 2026, 60], ['Shrinathji Furniture', 'GPBO Business Expo, Ahmedabad', 2026, 54],
    ['Navitas Solar', 'Ecamex, Mumbai', 2026, 45], ['Rahi Solar', 'REV Expo, Lucknow', 2026, 36], ['Sanatan', 'Divyabhaskar Mega Property Expo, Rajkot', 2026, 32],
    ['Glowzia', 'Aakar Beauty Salon Expo, Ahmedabad', 2026, 27], ['Alfa Foundry', 'IFFE Expo, Rajkot', 2025, 150], ['Plasma Induction', 'IFFE Expo, Rajkot', 2025, 110],
    ['Sunbond Solar', 'The Smarter India, Gandhinagar', 2025, 108], ['Navitas Solar', 'The Smarter India, Gandhinagar', 2025, 96], ['Senisto', 'Vibrant Buildcon, New Delhi', 2025, 84],
    ['Maharaja Industries', 'Yarn Expo, Surat', 2025, 81], ['Indabrator', 'IFEX, Mumbai', 2025, 60], ['Livolla Granito', 'Vibrant Buildcon, New Delhi', 2025, 42],
    ['Ruhi Ceramica', 'Vibrant Buildcon, New Delhi', 2025, 42], ['Sunbond Solar', 'Maha Solar Expo, Pune', 2025, 30], ['Jay Jalaram Extrusions', 'Jamnagar Tech-Fest, Jamnagar', 2025, 27],
    ['Rakshitam Ecofibre', 'Fibers & Yarns, Mumbai', 2025, 18],
  ],

  clients: ['Western Railway', 'RDSO', 'Container Corporation of India', 'GeM', 'Shyamal Group', 'Wings Group', 'Orbit Seven', 'Marvel Plus', 'The Park', 'Navitas Solar', 'Sunbond Solar', 'Alfa Foundry', 'Rakshitam Ecofibre', 'Senisto', 'Atithi Heights', 'Krishna Bhumi'],

  reviews: [
    { q: 'Highly recommended for professional graphic designing.', who: 'Manish Ghadiya', tag: 'Graphic design' },
    { q: 'Timely delivery and excellent print quality.', who: 'Shivam Investment', tag: 'Print' },
    { q: 'High-quality stall design and timely installation.', who: 'Hitesh Sagpariya', tag: 'Exhibition stall' },
  ],

  serviceOptions: ['Brand identity', 'Print', 'Social media & digital', 'Hoardings & kiosks', 'Ads, photo & video', 'Exhibition stall'],

  offices: [
    { city: 'Rajkot', role: 'Head office', addr: 'Office 1104, Wings Business Bay, near ITC Fortune Hotel, 150 ft Ring Road, Mavdi, Rajkot 360004', tel: '+91 91049 63161' },
    { city: 'Ahmedabad', addr: 'Office 1102, Shivam Trade Center, beside One World West, Bopal, Ahmedabad 380058', tel: '+91 95864 99001' },
    { city: 'Jamnagar', addr: 'Royal Empire, FF-2, near Avadh Honda Showroom, Ranjit Sagar Road, Jamnagar 361005', tel: '+91 93133 72525' },
    { city: 'Delhi', addr: 'Saket, New Delhi 110030', tel: '+91 95123 16777' },
  ],
};
