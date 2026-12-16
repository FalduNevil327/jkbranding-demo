---
name: JK Branding
description: The expo hall. A dark hall of tiles filled with real JK work, one JK-orange headline tile, and calm paper sections in between.
colors:
  jk-orange: "#E8681A"
  hall: "#16130F"
  tile: "#221E19"
  paper: "#F6F4F0"
  bone: "#F4F1EC"
  chip-paper: "#E9E5DD"
  ink: "#1C1B19"
  mute: "#57544E"
  mute-dark: "#BDB6AB"
  line-dark: "#2E2923"
  outline-dark: "#4A433A"
  error: "#B3261E"
typography:
  display:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 5.6vw, 5.9rem)"
    fontWeight: 850
    lineHeight: 0.92
    letterSpacing: "-0.038em"
    fontVariation: "\"wdth\" 124"
  headline:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(2.1rem, 4.6vw, 4.2rem)"
    fontWeight: 800
    lineHeight: 0.98
    letterSpacing: "-0.028em"
    fontVariation: "\"wdth\" 118"
  title:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(1.5rem, 2.6vw, 2.2rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
    fontVariation: "\"wdth\" 116"
  lead:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(1.02rem, 1.25vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 650
    lineHeight: 1
  caption:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.4
  button:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    lineHeight: 1
rounded:
  tile: "clamp(1rem, 1.6vw, 1.5rem)"
  inner: "0.8rem"
  pill: "999px"
spacing:
  pad: "clamp(1rem, 3.2vw, 3rem)"
  gap: "clamp(0.5rem, 1vw, 0.75rem)"
  section: "clamp(4rem, 9vw, 7.5rem)"
  wrap-max: "94rem"
components:
  button-primary:
    backgroundColor: "{colors.jk-orange}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "0.75rem 1.5rem"
    height: "3.1rem"
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "#FFFFFF"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "0.75rem 1.5rem"
    height: "3.1rem"
  tile:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.bone}"
    rounded: "{rounded.tile}"
  tile-headline:
    backgroundColor: "{colors.jk-orange}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.tile}"
    padding: "clamp(1.5rem, 3.4vw, 3rem)"
  tile-light:
    backgroundColor: "{colors.bone}"
    textColor: "{colors.ink}"
    rounded: "{rounded.tile}"
    padding: "1.25rem"
  tab-selected:
    backgroundColor: "{colors.ink}"
    textColor: "#FFFFFF"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0.5rem 1.15rem"
  stall-size-selected:
    backgroundColor: "{colors.jk-orange}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.5rem 1.1rem"
  service-chip:
    backgroundColor: "{colors.chip-paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.4rem 0.85rem"
  form-field:
    backgroundColor: "#FFFFFF"
    textColor: "{colors.ink}"
    rounded: "{rounded.inner}"
    padding: "0.7rem 1rem"
    height: "3.1rem"
---

# Design System: JK Branding (v10)

This describes `prototype-v10/`, the final prototype. The earlier "shade card" system is kept in `prototype-v8/DESIGN-v8.md`.

## Overview

**Creative North Star: "The Expo Hall"**

The site feels like walking into an exhibition hall full of JK's own work. The page is a dark hall, built from tiles that sit close together like stalls. One large JK-orange tile carries the headline, and real hoardings, brochures, posts and stall designs fill the rest. Columns of work move slowly, so the hall is never empty or still.

Where a visitor needs to read and compare, the page turns to warm paper: the service tabs, the work wall, the services list, the story and the case studies. Dark is for showing; paper is for reading.

It combines the two v9 previews that were picked: B (expo hall: dark, moving real work) and C (magazine: tiles and service tabs).

**Key characteristics:**
- Rich and full: every screen shows real work. Empty, minimal layouts are wrong for this client.
- Tiles with one small gap and one corner size, on every page.
- JK orange in large, solid areas, always with ink text.
- One wide, heavy typeface for everything.
- Visitors can play with it: a 3D stall they can turn, and their own brand name on JK's products.

## Colors

### Primary
- **JK Orange** (#E8681A), the logo colour: the headline tile, moving strip, primary buttons, selected stall size, stall areas in the expo table and the closing contact section.

### Neutral
- **Hall** (#16130F): page background, header and footer.
- **Tile** (#221E19): dark tiles on the hall.
- **Bone** (#F4F1EC): text on dark, and the light tiles (numbers, controls, contact form).
- **Paper** (#F6F4F0): light sections.
- **Chip Paper** (#E9E5DD): chips and image placeholders on paper.
- **Ink** (#1C1B19): text on paper and on orange; selected tabs.
- **Mute** (#57544E) on light and **Mute Dark** (#BDB6AB) on dark: secondary text.
- **Line Dark** (#2E2923) and **Outline Dark** (#4A433A): rules and button outlines on dark.
- **Error** (#B3261E): form errors only.

### Contrast (measured)

| Pair | Ratio | Use |
|---|---|---|
| Ink on JK Orange | 5.3 | Yes, all sizes |
| White on JK Orange | 3.3 | Never for site text |
| JK Orange on Hall / Tile | 5.7 / 5.1 | Yes |
| JK Orange on Paper | 3.0 | Never for text; underlines only |
| Mute on Paper | 6.9 | Yes |
| Mute Dark on Hall / Tile | 9.2 / 8.2 | Yes |

### Named Rules
**The Ink on Orange Rule.** Text on JK orange is always ink, never white.

**The Work Brings the Colour Rule.** The site itself uses only orange, darks and papers. Every other colour comes from client work, or from the colours a visitor picks in "See your brand on it".

## Typography

**One family:** Mona Sans, self-hosted variable font (weight 200 to 900, width 75% to 125%), falling back to system-ui.

- **Display** (850, width 124%): page headlines, one per page. Inner pages use clamp(2.5rem, 5.6vw, 5.4rem) at line height 0.96.
- **Headline** (800, width 118%): section headings.
- **Title** (800, width 114 to 116%): tile, service and office headings.
- **Numbers** (850, width 120 to 122%): 17+, 289, stall areas. Changing numbers use tabular figures.
- **Lead**: one short paragraph under a headline, 42 to 50 characters wide.
- **Body** 1.0625rem; **Label** 0.9375rem at 650 for buttons, tabs and form labels; **Caption** 0.875rem. Small notes go no lower than 0.8rem.

**The Wide Voice Rule.** Headings are stretched (112% or more) and tightly tracked. Running text stays at normal width.

Sentence case everywhere. The only exceptions are sample brand names in the Slim and Classic lettering styles (Slim is uppercase; Classic uses Georgia).

## Layout

- Content sits in a centred wrap, max 94rem, with the fluid side padding above.
- **Tile grid:** the same gap everywhere (0.5 to 0.75rem). Two columns on phones, 12 columns from 1024px.
- **Home first screen, desktop:** headline tile (5 columns), two moving columns of work (4), stall image with a number and review tile (3). It fits one screen height (36 to 62rem). On phones the headline comes first, then the moving columns.
- **Inner page head:** the same tiles, smaller: headline tile plus one or two images, 7/3/2. Case studies and Contact use two tiles.
- **Breakpoints:** 1024px is the main switch (full menu, 12 columns). 640, 760, 900 and 1200px add columns where content needs them.
- Rows of buttons scroll sideways on phones; the page itself never does.

### Page map

| Page | Order |
|---|---|
| Home | Hall, moving strip, service tabs, case studies, See your brand on it, stall size picker, JK in short, contact |
| Work | Head, filters and work wall with viewer, contact |
| Services | Head, six services, table of 21 stalls, contact |
| About | Head, story, clients, reviews, offices, contact |
| Contact | Contact details and form, offices |
| Case study (4) | Head, summary and facts, gallery, more case studies, contact |

## Elevation & Depth

Depth comes from dark tiles on a darker hall, not from shadows. Site tiles, cards and buttons have no drop shadow. Shadows and gradients belong only to drawn physical objects: the 3D stall and the mock hoarding, stall, cards and phone in "See your brand on it". The moving columns also fade softly at the top and bottom.

## Shapes

- **Tile corner**: clamp(1rem, 1.6vw, 1.5rem), on tiles and all large images.
- **Inner corner**: 0.8 to 0.9rem, on captions, thumbnails and form fields.
- **Pill**: buttons, tabs, chips and image labels.

## Motion

House ease: `cubic-bezier(.16, 1, .3, 1)`.

| Movement | Setting | With Windows or phone animations off |
|---|---|---|
| Work columns | 55s up, 65s down, loop | Still move, slower (80s / 95s) |
| Orange strip | 100s, one line, left to right | Still moves |
| Home entrance | Tiles rise, headline words slide up, once | Off |
| Inner page head | Tiles rise over 0.9s; pages cross-fade | Off |
| Counting numbers | 1.6s, once | Off, final number shown |
| Tile tilt | Up to 4 degrees each way, mouse only | Off |
| 3D stall | Gentle sway until touched; resizes in 0.9s | No sway; resizes at once; drag still works |

**The Always Moving Rule.** The strip and the work columns keep moving even when reduced motion is on. This is a decision from client feedback: standing still, they showed scroll bars and wrapped to two lines. The Pause button must therefore always stay, and stop both. Nothing else may ignore reduced motion.

GSAP and ScrollTrigger load on the home page only. The 3D stall is plain CSS 3D, with no 3D library.

## Components

- **Buttons:** pill, at least 3.1rem high. Orange is the main action; ink is the main action on orange; a line button is second choice. They press to 97%.
- **Header:** sticky on the hall colour. Full menu and "Start a project" from 1024px; a pill "Menu" button below that. Escape closes it. The current page is orange.
- **Moving columns:** real work, pausing under the mouse and with the Pause button.
- **Service tabs:** six pills, the selected one ink. Each shows a short text, chips and a viewer with thumbnails; the current thumbnail has an orange border.
- **See your brand on it (signature):** the visitor types a name (up to 24 letters), then picks one of six colours and one of three letterings. A hoarding, stall, visiting card and social post change one after another. Text turns white or ink to stay readable, and long names shrink to fit.
- **Stall size picker (signature):** eight real sizes, 18 to 150 m². A 3D stall with a one-metre floor grid and a person for height, next to JK's own design at that size. Turn it by dragging or with the arrow keys. Floor dimensions are worked out from the area at 3:2 and worded "About".
- **Work wall:** columns of cards with filters. An orange "Case study" label marks those that open a page; the rest open in a viewer.
- **Expo table:** client, expo, city and area. On phones each row becomes two lines.
- **Contact form:** pill choices for the service, then name, company and message. Only the name is required, with the error under the field. It writes the message and opens WhatsApp or email; the site stores and sends nothing. `contact.html?s=<service>&size=<m²>` fills it in.
- **Focus:** 3px outline, offset 3px; white on dark, ink on light and orange.

## Content rules

- Only real JK work and JK's own figures. No stock or AI images.
- Stall pictures are 3D designs. Write "designed", not "built", until JK sends photos of finished stalls.
- List only services JK states on its own website.
- Plain, short English. Say what JK does; avoid slogans.

## Do's and Don'ts

### Do:
- **Do** fill screens with real work.
- **Do** keep one gap and one tile corner across all pages.
- **Do** use JK orange in large solid areas with ink text.
- **Do** check every change at 1440, 820 and 390px.
- **Do** change `v10-src/` and rebuild.

### Don't:
- **Don't** go back to plain white, minimal pages: v7 and v8 were turned down for that.
- **Don't** put white text on orange, or orange text on paper.
- **Don't** show scroll bars in the hall, or let the strip wrap to two lines.
- **Don't** add drop shadows, glow or gradients to site tiles and buttons.
- **Don't** add a second typeface to the site itself.
- **Don't** edit the generated HTML or CSS by hand; the next build overwrites it.
