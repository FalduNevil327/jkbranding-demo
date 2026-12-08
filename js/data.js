/* Prototype data. Every client, expo, size, venue, image and quote below comes from
   jkbrandingindia.com (December 2026). Case-study descriptions describe what the 3D designs show.
   Figures are to be confirmed with JK Branding before launch. */
window.JK = {
  /* five stalls with full case-study pages */
  cases: [
    {
      id: 'senisto', client: 'Senisto', sector: 'Sanitaryware', expo: 'Vibrant Buildcon', year: 2025, sqm: 84,
      venue: 'Yashobhoomi Convention Centre', city: 'New Delhi',
      line: 'A bathroom showroom, built for three days at Yashobhoomi.',
      body: 'Senisto sells washbasins and sanitaryware in many colours and finishes. The stall works like a small showroom: arched bays in grey, terracotta and green hold the basins at eye level, wall-hung pieces line the back, and a lit counter at the front gives the sales team a place to start conversations.',
      views: [
        { img: 'img/cases/senisto-1.webp', cap: 'Front view from the aisle. The arched entrance carries the Senisto name.' },
        { img: 'img/cases/senisto-2.webp', cap: 'Inside: basins grouped by colour, with seating for buyers.' },
        { img: 'img/cases/senisto-3.webp', cap: 'Arched display bays and the reception counter.' },
        { img: 'img/cases/senisto-4.webp', cap: 'Slatted partitions separate the display from the meeting area.' },
      ],
    },
    {
      id: 'alfa', client: 'Alfa Foundry Technologies', short: 'Alfa Foundry', sector: 'Foundry equipment', expo: 'IFFE Expo', year: 2025, sqm: 150,
      venue: 'NSIC Ground', city: 'Rajkot',
      line: 'Our largest stall on record: 150 m² on home ground in Rajkot.',
      body: 'Alfa Foundry Technologies shared the stall with Induction Solution Pvt. Ltd. A curved white canopy carries both names around the stall, over an open floor with lounge seating for buyer meetings, screens at the corners and a reception desk at the front.',
      views: [
        { img: 'img/stalls/alfa.webp', cap: 'The full stall from above, with the canopy and seating areas.' },
        { img: 'img/cases/alfa-1.webp', cap: 'Canopy with the Alfa and Induction Solution names.' },
        { img: 'img/cases/alfa-2.webp', cap: 'Reception desk and the meeting lounge.' },
        { img: 'img/cases/alfa-3.webp', cap: 'Plan view of the open floor.' },
      ],
    },
    {
      id: 'navitas', client: 'Navitas Solar', sector: 'Solar energy', expo: 'The Smarter India', year: 2025, sqm: 96,
      venue: 'Helipad Exhibition Centre', city: 'Gandhinagar',
      line: 'Solar modules up front, a quiet meeting room behind.',
      body: 'For The Smarter India, Navitas Solar needed to show its modules and also hold serious sales meetings. Modules stand on round plinths along the front of the stall. Behind them, a timber-slatted cabin holds a bar counter, a staircase and a closed meeting room with the Navitas mark on the wall.',
      views: [
        { img: 'img/cases/navitas-2.webp', cap: 'The stall from above: modules on plinths, timber cabin behind.' },
        { img: 'img/cases/navitas-1.webp', cap: 'Bar counter and staircase inside the cabin.' },
        { img: 'img/cases/navitas-3.webp', cap: 'The closed meeting room.' },
      ],
    },
    {
      id: 'plasma', client: 'Plasma Induction (India)', short: 'Plasma Induction', sector: 'Induction furnaces', expo: 'IFFE Expo', year: 2025, sqm: 110,
      venue: 'NSIC Ground', city: 'Rajkot',
      line: 'The machines are the display.',
      body: 'Plasma Induction makes induction furnaces, so the stall gives the equipment room to be seen. A white frame and an orange floor in the brand colour mark out 110 sq.m. The machines sit on the open floor, with a meeting room and a graphics wall telling buyers about exports to 15+ countries.',
      views: [
        { img: 'img/cases/plasma-1.webp', cap: 'Front elevation with the furnace equipment on show.' },
        { img: 'img/cases/plasma-2.webp', cap: 'Entrance and reception in the brand orange.' },
        { img: 'img/cases/plasma-3.webp', cap: 'The open floor from above.' },
        { img: 'img/cases/plasma-4.webp', cap: 'Side view with the graphics wall.' },
      ],
    },
    {
      id: 'glowzia', client: 'Glowzia', sector: 'Salon & beauty', expo: 'Aakar Beauty Salon Expo', year: 2026, sqm: 27,
      venue: 'Gujarat University Exhibition Centre', city: 'Ahmedabad',
      line: 'A small stall that still feels like the brand.',
      body: 'At 27 sq.m, every wall has to work. Deep green and blush pink panels follow the Glowzia packaging, lit shelves carry the full product range, and a counter at the front brings salon owners close enough to try the products.',
      views: [
        { img: 'img/cases/glowzia-1.webp', cap: 'Front view with the product counter.' },
        { img: 'img/cases/glowzia-2.webp', cap: 'Elevation: green and pink panels with lit shelves.' },
        { img: 'img/cases/glowzia-3.webp', cap: 'Corner view of the shelving.' },
        { img: 'img/cases/glowzia-4.webp', cap: 'The stall from above.' },
      ],
    },
  ],

  /* every stall listed on the exhibition pages with expo, year, size and city */
  stalls: [
    { id: 'senisto', client: 'Senisto', expo: 'Vibrant Buildcon', year: 2025, sqm: 84, city: 'New Delhi', cat: 'building', img: 'img/stalls/senisto-sm.webp', case: 'senisto' },
    { id: 'alfa', client: 'Alfa Foundry', expo: 'IFFE Expo', year: 2025, sqm: 150, city: 'Rajkot', cat: 'engineering', img: 'img/stalls/alfa-sm.webp', case: 'alfa' },
    { id: 'navitas-smarter', client: 'Navitas Solar', expo: 'The Smarter India', year: 2025, sqm: 96, city: 'Gandhinagar', cat: 'solar', img: 'img/cases/navitas-2.webp', case: 'navitas' },
    { id: 'plasma', client: 'Plasma Induction', expo: 'IFFE Expo', year: 2025, sqm: 110, city: 'Rajkot', cat: 'engineering', img: 'img/stalls/plasma-sm.webp', case: 'plasma' },
    { id: 'glowzia', client: 'Glowzia', expo: 'Aakar Beauty Salon Expo', year: 2026, sqm: 27, city: 'Ahmedabad', cat: 'consumer', img: 'img/cases/glowzia-2.webp', case: 'glowzia' },
    { id: 'sunbond-versil', client: 'Sunbond & Versil', expo: 'RIE Expo', year: 2026, sqm: 132, city: 'Greater Noida', cat: 'solar', img: 'img/stalls/sunbond-versil-sm.webp' },
    { id: 'sunbond-smarter', client: 'Sunbond Solar', expo: 'The Smarter India', year: 2025, sqm: 108, city: 'Gandhinagar', cat: 'solar', img: 'img/stalls/sunbond-smarter-sm.webp' },
    { id: 'dlight', client: 'D-Light Solar', expo: 'GPBO Business Expo', year: 2026, sqm: 108, city: 'Ahmedabad', cat: 'solar', img: 'img/stalls/dlight-sm.webp' },
    { id: 'maharaja', client: 'Maharaja Industries', expo: 'Yarn Expo', year: 2025, sqm: 81, city: 'Surat', cat: 'textiles', img: 'img/stalls/maharaja-sm.webp' },
    { id: 'pragati', client: 'Pragati Extrusion', expo: 'Hiplex', year: 2026, sqm: 63, city: 'Hyderabad', cat: 'engineering', img: 'img/stalls/pragati-sm.webp' },
    { id: 'intoai', client: 'Into AI', expo: 'BVM Expo', year: 2026, sqm: 60, city: 'Delhi', cat: 'tech', img: 'img/stalls/intoai-sm.webp' },
    { id: 'indabrator', client: 'Indabrator', expo: 'IFEX', year: 2025, sqm: 60, city: 'Mumbai', cat: 'engineering', img: 'img/stalls/indabrator-sm.webp' },
    { id: 'shrinathji', client: 'Shrinathji Furniture', expo: 'GPBO Business Expo', year: 2026, sqm: 54, city: 'Ahmedabad', cat: 'building', img: 'img/stalls/shrinathji-sm.webp' },
    { id: 'navitas-ecamex', client: 'Navitas Solar', expo: 'Ecamex', year: 2026, sqm: 45, city: 'Mumbai', cat: 'solar', img: 'img/stalls/navitas-ecamex-sm.webp' },
    { id: 'livolla', client: 'Livolla Granito', expo: 'Vibrant Buildcon', year: 2025, sqm: 42, city: 'New Delhi', cat: 'building', img: 'img/stalls/livolla-sm.webp' },
    { id: 'ruhi', client: 'Ruhi Ceramica', expo: 'Vibrant Buildcon', year: 2025, sqm: 42, city: 'New Delhi', cat: 'building', img: 'img/stalls/ruhi-sm.webp' },
    { id: 'rahi', client: 'Rahi Solar', expo: 'REV Expo', year: 2026, sqm: 36, city: 'Lucknow', cat: 'solar', img: 'img/stalls/rahi-sm.webp' },
    { id: 'sanatan', client: 'Sanatan', expo: 'Divyabhaskar Mega Property Expo', year: 2026, sqm: 32, city: 'Rajkot', cat: 'realestate', img: 'img/stalls/sanatan-sm.webp' },
    { id: 'sunbond-maha', client: 'Sunbond Solar', expo: 'Maha Solar Expo', year: 2025, sqm: 30, city: 'Pune', cat: 'solar', img: 'img/stalls/sunbond-maha-sm.webp' },
    { id: 'jayjalaram', client: 'Jay Jalaram Extrusions', expo: 'Jamnagar Tech-Fest', year: 2025, sqm: 27, city: 'Jamnagar', cat: 'engineering', img: 'img/stalls/jayjalaram-sm.webp' },
    { id: 'rakshitam', client: 'Rakshitam Ecofibre', expo: 'Fibers & Yarns', year: 2025, sqm: 18, city: 'Mumbai', cat: 'textiles', img: 'img/stalls/rakshitam-sm.webp' },
  ],

  /* earlier stall designs from the "Our Exhibition Stall Design" page (no expo details published) */
  earlier: [
    { client: 'Western Railway', cat: 'government', img: 'img/earlier/western-railway.webp' },
    { client: 'GeM, Government e Marketplace', cat: 'government', img: 'img/earlier/gem.webp' },
    { client: 'Kich', cat: 'building', img: 'img/earlier/kich.webp' },
    { client: 'Infinity Solutions', cat: 'tech', img: 'img/earlier/infinity.webp' },
    { client: 'Passero', cat: 'building', img: 'img/earlier/passero.webp' },
    { client: 'Ruhi & Sentica', cat: 'building', img: 'img/earlier/ruhi.webp' },
    { client: 'Bitinng Special', cat: 'consumer', img: 'img/earlier/bitinng.webp' },
    { client: 'TruptYum Foods', cat: 'consumer', img: 'img/earlier/truptyum.webp' },
  ],

  categories: [
    { id: 'all', label: 'All' },
    { id: 'solar', label: 'Solar & energy' },
    { id: 'engineering', label: 'Engineering' },
    { id: 'building', label: 'Building & interiors' },
    { id: 'textiles', label: 'Textiles' },
    { id: 'tech', label: 'Technology' },
    { id: 'consumer', label: 'Food & consumer' },
    { id: 'government', label: 'Government' },
    { id: 'realestate', label: 'Real estate' },
  ],

  /* brand, print and outdoor work for real-estate developers (project pages on jkbrandingindia.com) */
  projects: [
    { id: 'orbit', name: 'Orbit Seven', what: 'Hoarding, brochure', kind: 'Commercial complex', imgs: ['orbit-hoarding', 'orbit-brochure'],
      body: 'A commercial complex with flexible office space. Launch hoardings and the sales brochure.' },
    { id: 'gokul', name: 'Gokul Haridwar Hills', what: 'Launch social campaign', kind: 'Residential', imgs: ['gokul-1', 'gokul-2', 'gokul-3'],
      body: 'Apartments in Haridwar. A social media series for the launch.' },
    { id: 'park', name: 'The Park', what: 'Rebrand, launch posters', kind: 'Residential', imgs: ['park-1', 'park-2'],
      body: 'A rebrand to move the project upmarket, with posters for the launch.' },
    { id: 'krishna', name: 'Krishna Bhumi', what: 'Newspaper ad, brochure', kind: 'Residential', imgs: ['krishna-ad', 'krishna-brochure'],
      body: 'Newspaper advertising, brochures and digital campaigns for a residential project.' },
    { id: 'wings', name: 'Wings Group', what: 'Digital screen, kiosk', kind: 'Developer, Rajkot', imgs: ['wings-screen', 'wings-kiosk'],
      body: 'A Rajkot developer with 20 years of residential and commercial projects. Site screens, kiosks, video and social media.' },
    { id: 'atithi', name: 'Atithi Heights', what: 'Stationery, brochure', kind: 'Residential', imgs: ['atithi-stationery', 'atithi-brochure'],
      body: 'A full campaign for homes with amenities on a budget: stationery, brochure, digital and print.' },
  ],

  /* service lines, condensed from the service pages on jkbrandingindia.com */
  services: [
    { id: 'stalls', title: 'Exhibition stalls', line: 'Design, 3D, fabrication and on-site build.',
      items: ['Stall design and 3D views', 'Working drawings', 'Fabrication and graphics', 'Installation and dismantling', 'Stalls from 18 to 150 m²'],
      proof: ['senisto', 'alfa', 'navitas'], href: 'stalls.html' },
    { id: 'brand', title: 'Brand identity & graphic design', line: 'The look your customers remember.',
      items: ['Logos and brand identity', 'Stationery and visiting cards', 'Packaging and labels', 'Social media creatives'],
      proofP: ['atithi/atithi-stationery', 'park/park-1'] },
    { id: 'print', title: 'Print', line: 'Brochures and catalogues, printed and delivered.',
      items: ['Brochures and catalogues', 'Pamphlets and flyers', 'Calendars, envelopes, bags', 'Print production'],
      proofP: ['orbit/orbit-brochure', 'krishna/krishna-brochure'] },
    { id: 'outdoor', title: 'Hoardings & kiosks', line: 'Your launch, seen from the road.',
      items: ['Outdoor hoardings', 'Site kiosks and branding', 'Digital screens', 'Banners and standees'],
      proofP: ['orbit/orbit-hoarding', 'wings/wings-kiosk'] },
    { id: 'digital', title: 'Websites & digital marketing', line: 'Found on Google, followed on social.',
      items: ['Website design and development', 'Search engine optimisation', 'Google Ads', 'Social media marketing'],
      proofP: ['gokul'] },
    { id: 'media', title: 'Ads, photo & video', line: 'Paper, magazine, radio, TV and cinema.',
      items: ['Newspaper and magazine ads', 'Radio, TV and cinema ads', 'Product and event photography', 'Videography'],
      proofP: ['krishna/krishna-ad', 'wings/wings-screen'] },
  ],

  clients: ['Western Railway', 'RDSO', 'Container Corporation of India', 'GeM', 'Laghu Udyog Bharati', 'Navitas Solar', 'Sunbond Solar', 'Alfa Foundry', 'Plasma Induction', 'Senisto', 'Livolla Granito', 'Ruhi Ceramica', 'Maharaja Industries', 'Rakshitam Ecofibre', 'Pragati Extrusion', 'Indabrator', 'D-Light Solar', 'Into AI', 'Kich', 'TruptYum Foods', 'Wings Group', 'Orbit Seven'],

  /* expos per city, counted from the exhibition pages */
  cities: [
    { name: 'Delhi NCR', lon: 77.2, lat: 28.6, expos: ['Vibrant Buildcon', 'Bharat Buildcon', 'BVM Expo', 'Annual Education Summit', 'IHE Expo', 'RIE Expo', 'Bauma CONEXPO India'] },
    { name: 'Rajkot', lon: 70.8, lat: 22.3, expos: ['IFFE Expo', 'Engitech Expo', 'IENX Expo', 'Plast Show', 'Divyabhaskar Property Expo', 'Khadhy Khorak'] },
    { name: 'Mumbai', lon: 72.88, lat: 19.08, expos: ['IFEX', 'Ecamex', 'Fibers & Yarns', 'FSIE'] },
    { name: 'Ahmedabad', lon: 72.57, lat: 23.02, expos: ['GPBO Business Expo', 'World of Hospitality Expo', 'Aakar Beauty Salon Expo'] },
    { name: 'Hyderabad', lon: 78.49, lat: 17.39, expos: ['Hiplex', 'Himtex'] },
    { name: 'Gandhinagar', lon: 72.64, lat: 23.25, expos: ['The Smarter India'] },
    { name: 'Surat', lon: 72.83, lat: 21.17, expos: ['Yarn Expo'] },
    { name: 'Jamnagar', lon: 70.06, lat: 22.47, expos: ['Jamnagar Tech-Fest'] },
    { name: 'Pune', lon: 73.86, lat: 18.52, expos: ['Maha Solar Expo'] },
    { name: 'Jaipur', lon: 75.79, lat: 26.91, expos: ['Engi-Expo'] },
    { name: 'Lucknow', lon: 80.95, lat: 26.85, expos: ['REV Expo'] },
    { name: 'Raipur', lon: 81.63, lat: 21.25, expos: ['EQ C2Z Expo'] },
    { name: 'Coimbatore', lon: 76.96, lat: 11, expos: ['Inter Foundry Exhibition'] },
  ],

  /* simplified outline of India (lon, lat), hand-traced for a dot-matrix map */
  outline: [[74,37], [77.8,35.5], [78.9,33.3], [79.5,32.5], [78.8,31], [80.2,30.2], [81.1,30], [83.3,28.4], [84.8,27.4], [86.9,27], [88.1,26.5], [88.1,27.9], [88.9,27.3], [89.8,26.8], [92,26.9], [93.8,27.8], [95.3,29], [96.6,28.6], [97.3,28.2], [96,27.2], [95.2,26.6], [94.6,25.2], [94.6,24.2], [93.4,23.6], [93.3,22.3], [92.6,21.9], [92.3,23.3], [91.8,24.1], [91.3,25.1], [90.2,25.2], [89.8,25.9], [88.6,26.2], [88.3,25.3], [88.8,24.3], [88.7,23.2], [89,22], [88.2,21.6], [87,21.2], [86.6,20.4], [85.2,19.5], [84,18.3], [82.4,17], [81.3,16.2], [80.2,15.4], [80.3,13.4], [79.9,11.9], [79.8,10.3], [79,9.4], [78.2,8.9], [77.5,8.1], [76.6,8.9], [76.2,10], [75.6,11.6], [74.8,12.9], [74.3,14.4], [73.7,15.8], [73.3,17.2], [72.9,18.9], [72.8,20.4], [72.6,21.4], [72.3,22.2], [72,21.6], [71.3,20.9], [70.4,20.8], [69.6,21.6], [69,22.4], [69.9,22.8], [69,22.8], [68.3,23.5], [68.8,24.3], [70.2,24.4], [71.1,24.6], [70.6,25.7], [70,26.5], [70.3,27.8], [71.9,28], [72.9,29.7], [73.9,30.3], [74.6,31.1], [75.3,32.3], [74.6,32.8], [74.1,33.8], [73.8,34.6]],

  /* Google reviews shown on their homepage widget ("Excellent, based on 289 reviews") */
  reviews: [
    { q: 'High-quality stall design and timely installation.', who: 'Hitesh Sagpariya', tag: 'Exhibition stall' },
    { q: 'Very experienced team for exhibition stall design.', who: 'CA Hiren Bhagiya', tag: 'Exhibition stall' },
    { q: 'Timely delivery and excellent print quality.', who: 'Shivam Investment', tag: 'Print' },
    { q: 'Highly recommended for professional graphic designing.', who: 'Manish Ghadiya', tag: 'Graphic design' },
    { q: 'Clean and professional WordPress website delivered.', who: 'Hiten Gondaliya', tag: 'Website' },
    { q: 'SEO work done properly and systematically.', who: 'Maruti Label', tag: 'SEO' },
  ],

  serviceOptions: ['Exhibition stall', 'Branding & print', 'Hoardings & kiosks', 'Website & digital', 'Ads, photo & video'],
  expoOptions: ['Vibrant Buildcon', 'IFEX', 'Ecamex', 'Maha Solar Expo', 'The Smarter India', 'IFFE Expo', 'Yarn Expo', 'RIE Expo', 'Plast Show', 'Hiplex', 'Other / not listed'],

  offices: [
    { city: 'Rajkot', role: 'Head office', addr: 'Office 1104, Wings Business Bay, near ITC Fortune Hotel, 150 ft Ring Road, Mavdi, Rajkot 360004', tel: '+91 91049 63161' },
    { city: 'Ahmedabad', addr: 'Office 1102, Shivam Trade Center, beside One World West, Bopal, Ahmedabad 380058', tel: '+91 95864 99001' },
    { city: 'Jamnagar', addr: 'Royal Empire, FF-2, near Avadh Honda Showroom, Ranjit Sagar Road, Jamnagar 361005', tel: '+91 93133 72525' },
    { city: 'Delhi', addr: 'Saket, New Delhi 110030', tel: '+91 95123 16777' },
  ],
};
