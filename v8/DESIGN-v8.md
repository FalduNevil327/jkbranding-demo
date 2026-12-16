---
name: JK Branding
description: The shade card. Every client is a blade in its own brand colour, pinned to one JK-orange rivet.
colors:
  ink: "#1C1B19"
  ink-soft: "#4E4C47"
  board-white: "#FFFFFF"
  hairline: "#DEDDD9"
  jk-orange: "#E8681A"
  ink-rule: "#47453F"
  ink-muted: "#BDBAB2"
typography:
  display:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 11.5vw, 5.75rem)"
    fontWeight: 850
    lineHeight: 0.95
    letterSpacing: "-0.035em"
    fontVariation: "\"wdth\" 122"
  case-title:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(2.4rem, 9vw, 6rem)"
    fontWeight: 850
    lineHeight: 0.95
    letterSpacing: "-0.035em"
    fontVariation: "\"wdth\" 125"
  headline:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(2rem, 4.4vw, 3.6rem)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.025em"
    fontVariation: "\"wdth\" 118"
  title:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(1.6rem, 3vw, 2.4rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
    fontVariation: "\"wdth\" 115"
  lead:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(1.0625rem, 1.5vw, 1.25rem)"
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
    lineHeight: 1.45
  blade-name:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "clamp(0.8rem, 1.05vw, 0.95rem)"
    fontWeight: 700
    lineHeight: 1
    fontVariation: "\"wdth\" 108"
  button:
    fontFamily: "Mona Sans, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    lineHeight: 1
    fontVariation: "\"wdth\" 105"
rounded:
  chip-window: "0.3rem"
  focus: "4px"
  kit: "1.25rem"
  work-frame: "1.5rem"
  index: "1.75rem"
  panel: "2.25rem"
  pill: "999px"
spacing:
  pad: "clamp(1.25rem, 4vw, 3.5rem)"
  gap: "clamp(4rem, 10vw, 8rem)"
  wrap-max: "90rem"
components:
  button-primary:
    backgroundColor: "{colors.jk-orange}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "0.75rem 1.5rem"
    height: "3.1rem"
  button-primary-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.board-white}"
  button-line:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.75rem 1.5rem"
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.board-white}"
    rounded: "{rounded.pill}"
    padding: "0.75rem 1.5rem"
  button-ink-hover:
    backgroundColor: "{colors.board-white}"
    textColor: "{colors.ink}"
  blade:
    textColor: "{colors.board-white}"
    typography: "{typography.blade-name}"
    rounded: "{rounded.pill}"
    width: "clamp(3.6rem, 5vw, 5rem)"
  case-panel:
    rounded: "{rounded.panel}"
    padding: "clamp(2.5rem, 8vw, 4rem) clamp(1.25rem, 4vw, 3.5rem)"
  door-launch:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.board-white}"
    rounded: "{rounded.panel}"
    padding: "clamp(3.25rem, 6vw, 4rem) clamp(1.25rem, 4vw, 3.5rem) clamp(2rem, 4vw, 3rem)"
  door-expo:
    backgroundColor: "{colors.board-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.panel}"
    padding: "clamp(3.25rem, 6vw, 4rem) clamp(1.25rem, 4vw, 3.5rem) clamp(2rem, 4vw, 3rem)"
  spec-side:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.board-white}"
    rounded: "{rounded.panel}"
  contact-bar:
    backgroundColor: "{colors.board-white}"
    textColor: "{colors.ink}"
    height: "3.5rem"
---

# Design System: JK Branding

## Overview
**Creative North Star: "The Shade Card"**

JK's work is a paint shade card. Every client is a blade in its own brand colour, sampled flat from their real work and pinned to one JK-orange rivet. The page refuses the agency default of a dark showreel hero over a work grid: real client colour carries the page, and JK's own chrome stays quiet in three inks so that the colour stays the clients'.

The board is bright white. Blades are pill-ended strips with the client's name running along their length, read from the rivet outward, and a small square window showing real work. Further down, each client's blade becomes a full-width panel in that client's colour, and on desktop each swings in over the last from a pivot off the bottom-left, the way the next blade of a card turns out. The two buyer doors, the proof (the printed back of the card), the studio and the footer are more blades on the same rivet: the same pill ends, the same 2.25rem shoulders, the same orange rivet dot.

Rejected outright: the v7 "drawing office" look (plain, template-like, not premium), dark showreel heroes, stock or AI imagery, gradients and glow.

**Key Characteristics:**
- Three chrome inks only: ink, white, JK orange. Client colour lives on blades and case panels.
- Flat fills everywhere; depth comes from overlap and rotation, never from drop shadows.
- Pill ends and 2.25rem shoulders on every surface that is a "blade".
- One wide, heavy, stretched grotesque (Mona Sans) does all the talking.
- Real work in every window, at real scale.

## Colors
Three chrome inks on a white board, with client brand colours carried as content, never as chrome.

### Primary
- **JK Orange** (#E8681A): the rivet, the primary button, link underlines, the footer call-to-action blade, the JK blade and the phone bar's "Start a project". Always with ink text on it, never white.

### Neutral
- **Ink** (#1C1B19): all type on white, the launch door, the proof side, the footer base, outlines on line buttons and the expo door, focus rings.
- **Ink Soft** (#4E4C47): secondary text on white (8:1).
- **Board White** (#FFFFFF): the board, the expo door, the frames around work images.
- **Hairline** (#DEDDD9): header and table rules, phone-bar dividers.
- **Ink Rule** (#47453F): row rules on ink (the spec side).
- **Ink Muted** (#BDBAB2): secondary text on ink (spec terms, review credits, footer addresses).

### Client blades (content, not chrome)
Each blade and case panel sets its own `--c` (fill), `--t` (text) and `--t2` (secondary text) inline, sampled from the client's real work, for example Shyamal Group #F2A47E with ink text, Alfa Foundry #26337F, Atithi Heights #2F7A33, Senisto #157A73, Orbit Seven #1C6FB0, Radhika Industrial Park #A81E24. Light fills take ink text; dark fills take white.

### Named Rules
**The Three Inks Rule.** Chrome (header, buttons, links, rules, footer, focus) uses only ink, white and JK orange plus their two tints on ink. Any other colour on the page must belong to a client.

**The Flat Fill Rule.** Client colours are solid fills. No gradients, tints, glows or overlays on a blade or case panel.

## Typography
**Display / Body / Label Font:** Mona Sans (variable, weight 200 to 900, width 75% to 125%), falling back to system-ui. One family, pushed wide and heavy for display (width 115% to 125%, weight 800 to 850, tight negative tracking) and left at normal width for reading.

### Hierarchy
- **Display** (850, clamp(2.6rem, 11.5vw, 5.75rem), 0.95, -0.035em, width 122%): the first-viewport headline only, max 11ch.
- **Case Title** (850, clamp(2.4rem, 9vw, 6rem), 0.95, -0.035em, width 125%): the client name on its panel; the widest setting in the system.
- **Headline** (800, clamp(2rem, 4.4vw, 3.6rem), 1.02, -0.025em, width 118%): section heads, max 18ch. The proof and footer heads run the same role at 850 and width 122%.
- **Title** (800, clamp(1.6rem, 3vw, 2.4rem), 1.05, -0.02em, width 115%): door heads.
- **Lead** (400, clamp(1.0625rem, 1.5vw, 1.25rem), 1.6): the offer line and case descriptions, 38 to 40ch.
- **Body** (400, 1.0625rem, 1.6): running text.
- **Label** (600 to 650, 0.875 to 0.9375rem): work captions, table heads, spec terms, case "who" lines.
- **Blade Name** (700, clamp(0.8rem, 1.05vw, 0.95rem), width 108%): set vertically along a blade, reading from the rivet outward.

**The Wide Voice Rule.** Display sizes are always stretched (width 115% or more) and tightly tracked; body text never is.

## Layout
- Content sits in a centred wrap (max 90rem) with fluid side padding (clamp(1.25rem, 4vw, 3.5rem)). Sections are separated by one fluid gap (clamp(4rem, 10vw, 8rem)).
- Case panels, the proof side and the footer call-to-action run full-bleed; each overlaps the one above by its 2.25rem shoulder on phones.
- Breakpoints: 640px (wider fan, two-column offices) and 1024px (desktop nav, two-column first viewport with the fan left at 52%, door and proof grids at 4fr / 8fr, studio at 6fr / 5fr, pinned cases with a 17rem index column).
- Phone order in the first viewport: headline, offer, actions, the fan, then the proof row. A fixed three-cell contact bar (Call, WhatsApp, Start a project) sits at the bottom below 1024px.
- Rows of work (case chips, launch kit) scroll sideways with snap on phones and never wrap; on desktop the kit becomes a four-column grid.

## Elevation & Depth
No drop shadows. Depth is overlap (panels with rounded shoulders stacking on each other), rotation (the fan, the swinging cases) and z-order. The only `box-shadow` values are solid rings that act as outlines.

**Shadow Vocabulary:**
- Rivet ring (`0 0 0 4px #1C1B19`): the fan's JK-orange rivet.
- Door rivet ring (`0 0 0 3px currentColor`): the small rivet dot on every door.
- Outline blade (`inset 0 0 0 2px #1C1B19`): the white expo door and the active case-index entry.

**The No Lift Rule.** Nothing floats. A blade moves (lifts 0.9rem along its own length, swings, fans) but never casts a shadow.

## Shapes
- **Pill** (999px): blades, buttons, the menu button, the copy button, the studio photo window, case-index entries and the colour swatches in the stall table.
- **Panel shoulder** (2.25rem): the top corners of case panels, the proof side and the footer blade; all four corners on doors. Pinned desktop cases round only the top-right (3rem), the edge that swings.
- **Work frame** (1.5rem with a 6px white border): work images on case panels. Kit images use 1.25rem.
- **Chip window** (square, 0.3rem, 3px white border): the work sample on each fan blade.
- **Rivet**: a circle in JK orange with an ink ring, always at the base of a blade.

## Components
**Buttons.** Pill-ended like a blade. Minimum height 3.1rem (2.6rem for the small header variant), padding 0.75rem 1.5rem, 2px border, 700 weight at width 105%. Primary is JK orange with ink text and turns ink on hover; Line is transparent with an ink outline; Ink is ink with white text and turns white on hover (used on orange and white doors). Press scales to 0.97. Transitions 0.2s on the house ease.

**Text links.** Underlined 2px in JK orange, offset 0.32em, 650 weight; hover thickens the underline to 4px. Padded to 0.6rem block for tap size.

**Blade (signature).** A pill-ended strip in the client's colour, a square chip window of real work near the tip, the client's name set vertically and read from the rivet outward. Ten fan out from one rivet low on the left, JK's own blade in front. Hover and focus lift the blade 0.9rem along its length; focus adds a 3px ink outline.

**Case panel.** Full-width in the client's colour, text in the client's `--t`/`--t2`, case title, a "who" line, a lead description, an underlined link, then a row of framed work images. On desktop with motion the section pins and each panel swings in from -95 degrees; a white index card on the left lists the clients with a small pill swatch, the current one outlined in ink.

**Doors.** Two blades for the two buyers, each with a JK-orange rivet dot ringed in currentColor at the top-left: the launch door in ink with a scrolling launch kit, and the expo door in white outlined in ink with a stall table (pill swatch, client, expo, year, size in tabular numerals).

**Spec side (proof).** The back of the card, on ink: a sticky head on the left and a definition list on the right, 2px white rule on top, Ink Rule between rows, terms in Ink Muted, values with the key figure in bold at width 112%. Reviews sit inside as short quotes.

**Studio window.** The office photo cropped in a pill-shaped window (5:3 on phones, 5:2 on desktop).

**Footer.** A JK-orange blade with the closing question, the ink button and the phone, WhatsApp and email links, then an ink base with four offices and social links.

**Navigation.** A sticky white header with a hairline rule; on phones a pill "Menu" button opens a full-width list in 750 weight at width 115%; on desktop the links sit inline and underline in orange on hover.

**Focus.** 3px solid ink outline, offset 3px, 4px radius; switches to white on ink surfaces and to the client's text colour on case panels.

## Do's and Don'ts
### Do:
- **Do** keep chrome to ink (#1C1B19), white (#FFFFFF) and JK orange (#E8681A).
- **Do** give every client its own flat fill sampled from its real work, with ink text on light fills and white on dark.
- **Do** end blades, buttons and windows in pills (999px) and give panels 2.25rem shoulders.
- **Do** set display type in Mona Sans at width 115% to 125%, weight 800 to 850, tracking -0.02em to -0.035em.
- **Do** put a JK-orange rivet at the base of any new blade-like surface.
- **Do** show real JK work in every image window.
- **Do** honour reduced motion: the fan renders open and the cases render stacked without animation.

### Don't:
- **Don't** use drop shadows, glow or gradients on blades or panels; rings (`0 0 0 Npx`) are the only shadows.
- **Don't** open with a dark showreel hero over a work grid.
- **Don't** put white text on JK orange.
- **Don't** introduce a chrome colour that is not ink, white or JK orange.
- **Don't** use stock or AI imagery.
- **Don't** wrap the fan or the work rows; they scroll sideways.
