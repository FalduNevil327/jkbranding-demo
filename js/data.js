/* Prototype data. Every stall, expo, size and venue below is taken from jkbrandingindia.com
   (exhibition and stall pages, December 2026). Figures are to be confirmed with JK Branding. */
window.JK = {
  stats: [
    { n: 17, suffix: '+', label: 'years in design, print and branding' },
    { n: 30, suffix: '+', label: 'expos across India' },
    { n: 50, suffix: '+', label: 'exhibition stall designs' },
    { n: 13, suffix: '', label: 'cities across India' },
    { n: 289, suffix: '', label: 'Google reviews' },
  ],

  categories: [
    { id: 'all', label: 'All work' },
    { id: 'solar', label: 'Solar & energy' },
    { id: 'engineering', label: 'Engineering & foundry' },
    { id: 'building', label: 'Building & interiors' },
    { id: 'textiles', label: 'Textiles' },
    { id: 'tech', label: 'Tech & AI' },
    { id: 'realestate', label: 'Real estate' },
  ],

  stalls: [
    { id: 'senisto', client: 'Senisto', expo: 'Vibrant Buildcon', year: 2025, sqm: 84, venue: 'Yashobhoomi', city: 'New Delhi', cat: 'building' },
    { id: 'alfa', client: 'Alfa Foundry', expo: 'IFFE Expo', year: 2025, sqm: 150, venue: 'NSIC Ground', city: 'Rajkot', cat: 'engineering' },
    { id: 'navitas-ecamex', client: 'Navitas Solar', expo: 'Ecamex', year: 2026, sqm: 45, venue: 'Bombay Exhibition Centre', city: 'Mumbai', cat: 'solar' },
    { id: 'maharaja', client: 'Maharaja Industries', expo: 'Yarn Expo', year: 2025, sqm: 81, venue: 'Surat International Exhibition Centre', city: 'Surat', cat: 'textiles' },
    { id: 'sunbond-versil', client: 'Sunbond & Versil', expo: 'RIE Expo', year: 2026, sqm: 132, venue: 'India Expo Mart', city: 'Greater Noida', cat: 'solar' },
    { id: 'livolla', client: 'Livolla Granito', expo: 'Vibrant Buildcon', year: 2025, sqm: 42, venue: 'Yashobhoomi', city: 'New Delhi', cat: 'building' },
    { id: 'intoai', client: 'Into AI', expo: 'BVM Expo', year: 2026, sqm: 60, venue: 'BVM Expo', city: 'Delhi', cat: 'tech' },
    { id: 'plasma', client: 'Plasma Induction', expo: 'IFFE Expo', year: 2025, sqm: 110, venue: 'NSIC Ground', city: 'Rajkot', cat: 'engineering' },
    { id: 'rakshitam', client: 'Rakshitam Ecofibre', expo: 'Fibers & Yarns', year: 2025, sqm: 18, venue: 'Jio World Convention Centre', city: 'Mumbai', cat: 'textiles' },
    { id: 'sunbond-smarter', client: 'Sunbond Solar', expo: 'The Smarter India', year: 2025, sqm: 108, venue: 'Helipad Exhibition Centre', city: 'Gandhinagar', cat: 'solar' },
    { id: 'sanatan', client: 'Sanatan', expo: 'Divyabhaskar Mega Property Expo', year: 2026, sqm: 32, venue: 'Racecourse Ground', city: 'Rajkot', cat: 'realestate' },
    { id: 'pragati', client: 'Pragati Extrusion', expo: 'Hiplex', year: 2026, sqm: 63, venue: 'Hiplex', city: 'Hyderabad', cat: 'engineering' },
    { id: 'salesbot', client: 'Sales Bot', expo: 'Annual Education Summit', year: 2026, sqm: 49, venue: 'Yashobhoomi', city: 'New Delhi', cat: 'tech' },
    { id: 'ruhi', client: 'Ruhi Ceramica', expo: 'Vibrant Buildcon', year: 2025, sqm: 42, venue: 'Yashobhoomi', city: 'New Delhi', cat: 'building' },
    { id: 'navitas-smarter', client: 'Navitas Solar', expo: 'The Smarter India', year: 2025, sqm: 96, venue: 'Helipad Exhibition Centre', city: 'Gandhinagar', cat: 'solar' },
    { id: 'indabrator', client: 'Indabrator', expo: 'IFEX', year: 2025, sqm: 60, venue: 'NESCO, Goregaon', city: 'Mumbai', cat: 'engineering' },
    { id: 'shrinathji', client: 'Shrinathji Furniture', expo: 'GPBO Business Expo', year: 2026, sqm: 54, venue: 'Eka Club', city: 'Ahmedabad', cat: 'building' },
    { id: 'dlight', client: 'D-Light Solar', expo: 'GPBO Business Expo', year: 2026, sqm: 108, venue: 'Eka Club', city: 'Ahmedabad', cat: 'solar' },
    { id: 'jayjalaram', client: 'Jay Jalaram Extrusions', expo: 'Jamnagar Tech-Fest', year: 2025, sqm: 27, venue: 'GIDC', city: 'Jamnagar', cat: 'engineering' },
    { id: 'rahi', client: 'Rahi Solar', expo: 'REV Expo', year: 2026, sqm: 36, venue: 'REV Expo', city: 'Lucknow', cat: 'solar' },
    { id: 'sunbond-maha', client: 'Sunbond Solar', expo: 'Maha Solar Expo', year: 2025, sqm: 30, venue: 'Mahalunge', city: 'Pune', cat: 'solar' },
  ],

  heroStalls: ['senisto', 'alfa', 'sunbond-versil'],

  /* hero: one real piece of work per service line */
  heroSlides: [
    { img: 'img/stalls/senisto.webp', kind: 'Exhibition stall', title: 'Senisto', meta: 'Vibrant Buildcon 2025 · 84 sq.m · New Delhi', fit: 'contain' },
    { img: 'img/projects/orbit-hoarding.webp', kind: 'Hoarding', title: 'Orbit Seven', meta: 'Real-estate launch campaign', fit: 'cover' },
    { img: 'img/stalls/alfa.webp', kind: 'Exhibition stall', title: 'Alfa Foundry', meta: 'IFFE Expo 2025 · 150 sq.m · Rajkot', fit: 'contain' },
    { img: 'img/projects/atithi-brochure.webp', kind: 'Brochure', title: 'Atithi Heights', meta: 'Real-estate launch campaign', fit: 'cover' },
  ],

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
    { name: 'Coimbatore', lon: 76.96, lat: 11.0, expos: ['Inter Foundry Exhibition'] },
  ],

  /* simplified outline of India (lon, lat), hand-traced for a dot-matrix map */
  outline: [
    [74.0, 37.0], [77.8, 35.5], [78.9, 33.3], [79.5, 32.5], [78.8, 31.0], [80.2, 30.2], [81.1, 30.0], [83.3, 28.4], [84.8, 27.4], [86.9, 27.0],
    [88.1, 26.5], [88.1, 27.9], [88.9, 27.3], [89.8, 26.8], [92.0, 26.9], [93.8, 27.8], [95.3, 29.0], [96.6, 28.6], [97.3, 28.2], [96.0, 27.2],
    [95.2, 26.6], [94.6, 25.2], [94.6, 24.2], [93.4, 23.6], [93.3, 22.3], [92.6, 21.9], [92.3, 23.3], [91.8, 24.1], [91.3, 25.1], [90.2, 25.2],
    [89.8, 25.9], [88.6, 26.2], [88.3, 25.3], [88.8, 24.3], [88.7, 23.2], [89.0, 22.0], [88.2, 21.6], [87.0, 21.2], [86.6, 20.4], [85.2, 19.5],
    [84.0, 18.3], [82.4, 17.0], [81.3, 16.2], [80.2, 15.4], [80.3, 13.4], [79.9, 11.9], [79.8, 10.3], [79.0, 9.4], [78.2, 8.9], [77.5, 8.1],
    [76.6, 8.9], [76.2, 10.0], [75.6, 11.6], [74.8, 12.9], [74.3, 14.4], [73.7, 15.8], [73.3, 17.2], [72.9, 18.9], [72.8, 20.4], [72.6, 21.4],
    [72.3, 22.2], [72.0, 21.6], [71.3, 20.9], [70.4, 20.8], [69.6, 21.6], [69.0, 22.4], [69.9, 22.8], [69.0, 22.8], [68.3, 23.5], [68.8, 24.3],
    [70.2, 24.4], [71.1, 24.6], [70.6, 25.7], [70.0, 26.5], [70.3, 27.8], [71.9, 28.0], [72.9, 29.7], [73.9, 30.3], [74.6, 31.1], [75.3, 32.3],
    [74.6, 32.8], [74.1, 33.8], [73.8, 34.6],
  ],

  process: [
    { n: '01', title: 'Brief & floor plan', body: 'Your expo, stall number, size, open sides and the organiser’s layout. One form, no back-and-forth.' },
    { n: '02', title: '3D concept', body: 'A render of your stall from the aisle, with your products, graphics and lighting in place.' },
    { n: '03', title: 'Detailing', body: 'Working drawings, materials and graphics signed off before anything is cut.' },
    { n: '04', title: 'Fabrication', body: 'Built and checked, then packed for the venue.' },
    { n: '05', title: 'On-site build', body: 'Installed before the show opens, and dismantled when it closes.' },
  ],

  realEstate: [
    { name: 'Gokul Haridwar Hills', what: 'Launch social campaign', imgs: ['gokul-1', 'gokul-2', 'gokul-3'] },
    { name: 'The Park', what: 'Launch posters', imgs: ['park-1', 'park-2'] },
    { name: 'Orbit Seven', what: 'Hoarding & brochure', imgs: ['orbit-hoarding', 'orbit-brochure'] },
    { name: 'Krishna Bhumi', what: 'Newspaper ad & brochure', imgs: ['krishna-ad', 'krishna-brochure'] },
    { name: 'Wings', what: 'Digital screen & kiosk', imgs: ['wings-screen', 'wings-kiosk'] },
    { name: 'Atithi Heights', what: 'Stationery & brochure', imgs: ['atithi-stationery', 'atithi-brochure'] },
  ],

  /* Google reviews shown on their homepage widget ("Excellent, based on 289 reviews") */
  reviews: [
    { q: 'High-quality stall design and timely installation.', who: 'Hitesh Sagpariya', tag: 'Exhibition stall' },
    { q: 'Highly recommended for professional graphic designing.', who: 'Manish Ghadiya', tag: 'Graphic design' },
    { q: 'Clean and professional WordPress website delivered.', who: 'Hiten Gondaliya', tag: 'Website' },
    { q: 'Timely delivery and excellent print quality.', who: 'Shivam Investment', tag: 'Print' },
    { q: 'Very experienced team for exhibition stall design.', who: 'CA Hiren Bhagiya', tag: 'Exhibition stall' },
    { q: 'SEO work done properly and systematically.', who: 'Maruti Label', tag: 'SEO' },
  ],

  /* services, from the footer list and homepage copy on jkbrandingindia.com */
  services: [
    { title: 'Exhibition stalls', body: 'Stall design, 3D concepts, fabrication and on-site build at expos across India.', img: 'img/stalls/alfa-sm.webp', contain: true, href: '#work' },
    { title: 'Hoardings & kiosks', body: 'Outdoor hoardings, site kiosks and digital screens for launches.', img: 'img/projects/orbit-hoarding.webp', href: '#realestate' },
    { title: 'Brand identity & print', body: 'Logos, stationery, brochures, visiting cards, calendars and envelopes.', img: 'img/projects/atithi-stationery.webp', href: '#realestate' },
    { title: 'Websites, SEO & digital marketing', body: 'Website development, search engine optimisation and social media campaigns.', img: 'img/projects/gokul-1.webp', href: '#quote' },
    { title: 'Media, photo & video', body: 'Magazine, radio and cinema ads, photography and videography.', img: 'img/projects/krishna-ad.webp', href: '#quote' },
  ],

  serviceOptions: ['Exhibition stall', 'Branding & print', 'Hoardings & kiosks', 'Website & digital', 'Photo, video & ads'],

  clients: ['Navitas Solar', 'Sunbond', 'Alfa Foundry', 'Plasma Induction', 'Senisto', 'Livolla Granito', 'Maharaja Industries', 'Rakshitam Ecofibre', 'Into AI', 'Pragati Extrusion', 'Western Railway', 'RDSO', 'Indabrator', 'D-Light Solar'],

  upcoming: ['Vibrant Buildcon', 'IFEX', 'Ecamex', 'Maha Solar Expo', 'The Smarter India', 'IFFE Expo', 'Yarn Expo', 'RIE Expo', 'Plast Show', 'Hiplex', 'Other / not listed'],

  offices: [
    { city: 'Rajkot (head office)', addr: 'Office 1104, Wings Business Bay, near ITC Fortune Hotel, 150 ft Ring Road, Rajkot 360004' },
    { city: 'Ahmedabad', addr: 'Office 1102, Shivam Trade Center, beside One World West, Bopal, Ahmedabad 380058' },
    { city: 'Jamnagar', addr: 'Royal Empire, FF-2, near Avadh Honda Showroom, Ranjit Sagar Road, Jamnagar 361005' },
    { city: 'Delhi', addr: 'Saket, New Delhi 110030' },
  ],
};
