---
name: Températures des cours d'eau · Roya
description: A daily and hourly thermal bulletin for the Roya, Bévéra and Menton coastal river network over the year 2023, issued like a public-service vigilance map.
colors:
  bulletin-blue: "#0b2e59"
  bulletin-blue-hover: "#14406f"
  band-ink: "#ffffff"
  band-ink-muted: "#c3d1e4"
  slate-ground: "#eef1f5"
  card-white: "#ffffff"
  map-ground: "#e9ebe8"
  seam: "#d6dce4"
  seam-strong: "#b8c2ce"
  grid-hairline: "#e6eaef"
  axis-rule: "#8d99a6"
  range-band: "#dde3ea"
  ink: "#0c1b2e"
  ink-secondary: "#3f4d5c"
  ink-muted: "#5c6876"
  frost-wash: "#e4eefb"
  frost-ink: "#123f7a"
  frost-line: "#9fc0ea"
  heat-wash: "#fbebe3"
  heat-ink: "#8f2a12"
  heat-line: "#ebb59e"
  heat-glow: "#e4572e"
  heat-tint: "#d9480f"
  signal-blue: "#2a78d6"
  row-hover: "#f4f7fb"
  row-selected: "#e9f0f9"
  temp-0: "#17356d"
  temp-2-5: "#2156a2"
  temp-5: "#4683c5"
  temp-7-5: "#86b0d5"
  temp-10: "#d3d1cb"
  temp-12-5: "#d89c67"
  temp-15: "#ca602a"
  temp-17-5: "#a42d15"
  temp-20: "#6c1515"
typography:
  display:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "30px"
    fontWeight: 600
    lineHeight: "40px"
    letterSpacing: "-0.016em"
    fontFeature: "tnum"
  figure-xl:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "52px"
    fontWeight: 600
    lineHeight: 0.9
    letterSpacing: "-0.03em"
    fontFeature: "tnum"
  headline:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "26px"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  figure:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 600
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  figure-stat:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 600
    fontFeature: "tnum"
  timeline-time:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    letterSpacing: "-0.005em"
    fontFeature: "tnum"
  title:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.003em"
  body:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.4
  body-small:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  label-strong:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 600
  label:
    fontFamily: "Source Sans 3, Source Sans Pro, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.3
    fontFeature: "tnum"
  map-area-label:
    fontFamily: "Source Sans Pro Bold"
    fontSize: "9.5px"
    fontWeight: 700
    letterSpacing: "0.1em"
rounded:
  hairline: "1px"
  swatch: "2px"
  inner: "3px"
  card: "4px"
  pill: "999px"
spacing:
  seam: "1px"
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  gutter: "24px"
components:
  band:
    backgroundColor: "{colors.bulletin-blue}"
    textColor: "{colors.band-ink}"
    height: "64px"
    padding: "0 20px"
  validity-stamp:
    textColor: "{colors.band-ink}"
    typography: "{typography.display}"
    height: "40px"
  tag-modelled:
    textColor: "{colors.band-ink}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.pill}"
    height: "28px"
    padding: "0 12px"
  button-band:
    textColor: "{colors.band-ink}"
    rounded: "{rounded.card}"
    height: "32px"
    padding: "0 12px"
  button-band-hover:
    backgroundColor: "{colors.bulletin-blue-hover}"
  button-play:
    backgroundColor: "{colors.bulletin-blue}"
    textColor: "{colors.band-ink}"
    size: "44px"
  button-play-hover:
    backgroundColor: "{colors.bulletin-blue-hover}"
  button-icon:
    backgroundColor: "{colors.card-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    size: "36px"
  button-icon-hover:
    backgroundColor: "{colors.row-hover}"
  card:
    backgroundColor: "{colors.card-white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
  basin-card:
    backgroundColor: "{colors.card-white}"
    textColor: "{colors.ink}"
    padding: "9px 10px 2px"
  state-pill:
    backgroundColor: "{colors.card-white}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.pill}"
    height: "22px"
    padding: "0 8px 0 6px"
  state-pill-cold:
    backgroundColor: "{colors.frost-wash}"
    textColor: "{colors.frost-ink}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.pill}"
    height: "22px"
  state-pill-hot:
    backgroundColor: "{colors.heat-wash}"
    textColor: "{colors.heat-ink}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.pill}"
    height: "22px"
  data-row:
    textColor: "{colors.ink}"
    typography: "{typography.body-small}"
    height: "27px"
  data-row-hover:
    backgroundColor: "{colors.row-hover}"
  data-row-selected:
    backgroundColor: "{colors.row-selected}"
  segmented-track:
    backgroundColor: "{colors.slate-ground}"
    rounded: "{rounded.card}"
    padding: "3px"
  segment:
    textColor: "{colors.ink-secondary}"
    typography: "{typography.label-strong}"
    rounded: "{rounded.inner}"
    height: "30px"
  switch:
    backgroundColor: "{colors.seam-strong}"
    rounded: "{rounded.pill}"
    width: "34px"
    height: "20px"
  switch-on:
    backgroundColor: "{colors.bulletin-blue}"
  year-strip:
    rounded: "{rounded.swatch}"
    height: "24px"
  hour-cell:
    rounded: "{rounded.inner}"
    height: "28px"
  model-notice:
    backgroundColor: "{colors.frost-wash}"
    textColor: "{colors.frost-ink}"
    typography: "{typography.body-small}"
    rounded: "{rounded.card}"
    padding: "10px 12px"
---

# Design System: Températures des cours d'eau · Roya

## Overview

**Creative North Star: "The Issued Bulletin"**

Every day of 2023, and every hour of it, is a bulletin issued by a public hydrological service: dated, valid, and legible the way an IGN map or a Météo-France vigilance product is legible. A deep public-service blue band carries the shell and a large validity stamp ("Situation du jeudi 24 août 2023", followed by "à 14 h" once an hour is chosen). Below it sits a cool blue-grey working ground holding white bulletin cards joined by one-pixel seams, with small 4px corners and no ornament. Authority comes from the date, the figures and the map, never from decoration.

The system is dense and numeric. It is a working instrument for river managers and a method showcase for portfolio reviewers. Every figure is set in tabular numerals, right-aligned in its column, and readable without hovering. Colour carries data and almost nothing else. Temperature is a diverging scale from 0 to 20 °C: a blue arm for cold water, a neutral stone grey at 10 °C, a red arm for warm water. Two symmetric thresholds organise the whole screen: 1 °C, water near freezing, and 19 °C, thermal stress for brown trout. Crossing either is always stated twice, by colour and by a pictogram, a pattern, a halo, a dashed rule or a word. The confirmed anti-reference is the category default, the dark dashboard with neon lines and floating glass cards. The chrome is light, opaque and seamed.

Motion is reserved for the re-issue. When the day or the hour changes, the stamp rolls vertically to the new validity time, map colours tween to the new reading, and any catchment whose threshold state flips pulses once. Everything else is limited to short state transitions (switch knobs, tooltip fades, the year-strip marker slide) and map camera moves the reader asks for. The layout never moves under the reader.

**Key Characteristics:**
- Deep bulletin-blue band with a display-size validity stamp that re-issues itself on every day or hour step.
- Cool slate ground, white cards, 1px seams, 4px corners; shadows only on things floating over the map.
- One workhorse sans (Source Sans 3 in the UI, Source Sans Pro glyphs on the map), tabular figures everywhere.
- A diverging blue / stone / red ramp from 0 to 20 °C centred on 10 °C, interpolated in CIELAB; the 1 °C and 19 °C thresholds sit symmetrically on its arms, are marked on every scale and are never encoded by colour alone.
- A whole year on one strip: 365 day cells over a histogram of out-of-threshold sensors, plus 24 hour cells to read any hour of the chosen day.
- French typographic conventions: real minus sign, decimal comma, dates as "jeudi 24 août 2023", hours as "14 h", spaced units ("1 °C", "j < 1").

**Provenance.** The shipping rasters are the review captures in `.impeccable/review/` (`desktop.png` and `desktop-gel.png` at 1440×900, `user-1280.png` at 1280×800, `mobile.png` at 390 wide and DPR 2, full page), recaptured from the current `index.html`. The build contains no generated images: every pictogram is an inline SVG symbol, and the map is drawn live by MapLibre GL JS 4.7.1 over IGN Géoplateforme tiles. All sensor temperatures are modelled from hourly air temperature (a logistic air-to-water model calibrated on 16 Hub'Eau stations), and the UI says so in the "Données modélisées" band pill, the method popover, the legend keys and the chart keys. The two Hub'Eau stations inside the zone are the only measured values and are drawn and named as such.

## Colors

A cold, institutional blue-grey shell around a data layer that runs from deep blue through stone grey to deep red, separated by lightness and by role.

### Primary
- **Bulletin Blue** (#0b2e59): the band, the play button, switch-on state, the active base-map segment, the study-zone and catchment outlines and the area labels on the map. It is the voice of the issuing service. It sits close to the coldest ramp stop; on the map they are kept apart by the reaches' ink casing, and Bulletin Blue never fills a data mark.
- **Bulletin Blue, pressed** (#14406f): hover state for blue-filled controls (band button, play).

### Secondary
- **Signal Blue** (#2a78d6): focus rings (2px outline, 2px offset), the re-issue pulse ring, the method-notice flash, the fill tint of catchments with reaches below 1 °C, and the measured curve of a Hub'Eau station (named "Mesure" in the chart keys).

### Tertiary
- **Frost Wash / Frost Ink / Frost Line** (#e4eefb / #123f7a / #9fc0ea): the below-threshold state in the chrome. Wash fills the "< 1 °C · n/m" and "Proche du gel" pills, the below-threshold blocks of the charts and the modelled-data notice. Ink colours sub-threshold figures (row values, catchment means, "j < 1" counts while currently below, the network "Sous 1 °C" count), the "1" legend tick, the dashed 1 °C chart rule and its label, and chart block labels. Line draws pill borders and chart block edges.
- **Heat Wash / Heat Ink / Heat Line** (#fbebe3 / #8f2a12 / #ebb59e): the above-threshold state, mirroring Frost: the "> 19 °C · n/m" and "Stress thermique" pills, the warm blocks of the charts, the "19" legend tick and the dashed 19 °C chart rule, and "j > 19" counts and the network "Au-dessus de 19 °C" count while non-zero.
- **Heat Glow** (#e4572e): the blurred halo under a reach above 19 °C on the map. **Heat Tint** (#d9480f): the fill tint of catchments with reaches above 19 °C. Neither appears in the chrome.

### Neutral
- **Slate Ground** (#eef1f5): page ground, the catchment column, segmented-control tracks, inline code. It is also the map mask outside the study area (0.58 opacity).
- **Card White** (#ffffff): every bulletin card, the timeline, the followed-river panel, map overlays.
- **Map Ground** (#e9ebe8): the warm grey behind the map canvas, visible while tiles load or when the IGN service is unreachable; it matches the grey Plan IGN style.
- **Seam** (#d6dce4): the 1px join between cards and the column dividers. **Seam Strong** (#b8c2ce): switch-off track, hover outline on a catchment card, scrollbars, minor axis ticks. **Grid Hairline** (#e6eaef): row rules inside cards, chart gridlines. **Axis Rule** (#8d99a6): the charts' 0 baseline, month ticks and hover line.
- **Range Band** (#dde3ea): the envelope of the 18 sensors behind the followed curve, and its chart key.
- **Ink** (#0c1b2e): text, river casings on the plan basemap, station rings, the year-strip marker, the followed curve (the estimate) and its cursor. **Ink Secondary** (#3f4d5c): secondary values and segment labels. **Ink Muted** (#5c6876): labels, units, axes, column heads.
- **Band Ink** (#ffffff) and **Band Ink Muted** (#c3d1e4): text on the band.
- **Row Hover** (#f4f7fb) and **Row Selected** (#e9f0f9): interactive row and control states.

### Data ramp
A diverging scale, interpolated in CIELAB (`interpolate-lab`), from 0 to 20 °C with stops every 2.5 °C: **Abyss** (#17356d) at 0, #2156a2 at 2.5, #4683c5 at 5, **Glacier Light** (#86b0d5) at 7.5, **Stone** (#d3d1cb) at 10, **Sand** (#d89c67) at 12.5, #ca602a at 15, #a42d15 at 17.5, **Ember** (#6c1515) at 20. Values outside the domain clamp. The two arms have symmetric lightness and were checked with the palette validator in ordinal mode: each arm steps monotonically in lightness and the blue and red arms stay apart under protan, deutan and tritan simulation. The stone midpoint is light on the grey basemap, so every reach keeps its Ink casing. The ramp colours reaches, sensors, the core of a station (its measured value), row swatches, the followed swatch, chart dots and the 365 cells of the year strip (network mean per day); `tcol()` reproduces the same CIELAB interpolation for canvas and SVG. The legend bar marks both thresholds with a 2px ink tick at 5% and 95% and labels its ticks 1, 5, 10, 15, 19, the thresholds in Frost Ink and Heat Ink.

### Named Rules
**The Two Arms Rule.** Blue means colder than 10 °C, red warmer, stone tempered, and nothing else in the data layer carries hue. No ramp step is used as a chrome fill, so a blue, stone or red mark on the map, in a swatch or in the strip always means a temperature. The thresholds sit symmetrically on the arms (10 − 9 and 10 + 9), so cold and heat read with the same weight.

**The Never Colour Alone Rule.** Below 1 °C is always stated a second way: white dotted dashes on the reach, a snowflake pill reading "< 1 °C · n/m" or "Proche du gel", blue bars in the year histogram, Frost Wash blocks in the charts, a catchment tint that deepens with the share of reaches below the threshold (opacity 0.07 + 0.11 × share) and Frost Ink figures. Above 19 °C mirrors it: a Heat Glow halo under the reach, a sun pill reading "> 19 °C · n/m" or "Stress thermique", red bars in the histogram, Heat Wash blocks, a Heat Tint on the catchment (0.06 + 0.1 × share) and Heat Ink figures.

**The Daily Extremes Rule.** On a day view, cold is judged on the daily minimum and heat on the daily maximum, so a reach can be marked cold or hot while its daily mean sits inside the range. On an hour view, both use that hour.

## Typography

**Display Font:** Source Sans 3 (with Source Sans Pro, system-ui, Segoe UI, sans-serif)
**Body Font:** Source Sans 3, same stack
**Map Font:** Source Sans Pro (Regular, Semibold, Bold glyph stacks served by the Géoplateforme)

**Character:** One humanist workhorse sans in the register of French public cartography. Weight and size create the hierarchy, and tabular figures keep every column of numbers aligned.

### Hierarchy
- **Display** (600, 30px, 40px line, −0.016em, tabular): the validity stamp only. Responsive steps: 27px/36px at ≤1439, 24px/34px at ≤1280, 21px/28px at ≤860.
- **Figure XL** (600, 52px, 0.9 line, −0.03em): the followed river's current value, with a 20px/500 Ink Secondary unit. 44px at ≤1280.
- **Headline** (700, 26px, 1.1 line, −0.015em): the followed river's name. 23px at ≤1280.
- **Figure** (600, 19px, −0.01em, tabular; 18px at ≤1280): the network summary values, with a 12px muted unit.
- **Figure stat** (600, 18px, tabular): the followed river's 2×2 statistics, each with a 12px muted line below ("3 épisodes, le plus long 9 j (…)").
- **Timeline time** (600, 17px, −0.005em, tabular): the current day (and hour) beside the play controls; 18px at ≤860, where it takes the full row.
- **Title** (700, 15–19px): the band title (18px; 16px at ≤860), the method popover title (19px), section heads "Réseau" and "Bassins versants" (16px), the "Bilan 2023" head of the followed panel, catchment names (15px). Catchment means ("moy. 0,4 °C") sit beside the name at 15px/600 with a 12px muted "moy.".
- **Body** (400, 15px, 1.4): default. **Body small** (14px; 1.5 in the method popover): data rows, method text, switches, band button.
- **Label strong** (600, 13px): pills, segment buttons, legend title, figure captions.
- **Label** (400, 12px): column heads, units, axis ticks, dt labels, notes, legend ticks and keys. Always Ink Muted or Ink Secondary.
- **Map area label** (Source Sans Pro Bold, uppercase, 0.1em tracking, 9.5–13.5px by zoom, Bulletin Blue at 0.78 opacity, white halo): catchment names on the map, following IGN cartographic convention. **Map value label** (Source Sans Pro Semibold, 11.5–14px, Ink with a 1.8px white halo): sensor values. Sensor names join them at zoom ≥ 11.5 in Regular at 0.82 scale.

### Named Rules
**The Tabular Figures Rule.** Every number that can change with the day or the hour is set with `font-variant-numeric: tabular-nums` and right-aligned in its column, so values never jitter during playback.

**The French Typesetting Rule.** UI copy is French and typeset in French: true minus sign, decimal comma (0,2), dates as "jeudi 24 août 2023", hours as "14 h", spaced units ("1 °C", "j < 1"), « guillemets ».

**The Map Uppercase Rule.** Uppercase tracked lettering is a cartographic device for area names on the map. The UI chrome uses sentence case throughout.

## Layout

A fixed operating grid that fits the viewport on desktop and never reflows during playback.

- **Desktop (≥1440):** a 64px band, then a three-column grid: catchments 360px | map (fluid) | followed river 344px. A timeline row (controls, year strip, hours) runs under the map column only. The page itself does not scroll (`overflow:hidden` above 860px); columns scroll internally.
- **≤1439:** the stamp steps down to 27px.
- **≤1280:** columns become 316px | map | 300px with tighter column padding; the stamp is 24px; the followed headline (23px) and value (44px) shrink; the band's centre column stops being symmetrical.
- **≤1100:** a two-column grid (316px | map). The followed-river panel becomes a 300px card floating over the map's top-left (12px margin, max height = map height − 78px), its year and day charts shorten to 124px and 100px, and a sticky white fade marks more content below. The legend narrows to 250px, drops the range bracket and keeps only the near-freezing, thermal-stress and station keys. Map framing (`fitPad`) is computed from the panel's measured right edge + 24px and the legend's height + 24px, so the network never sits under an overlay.
- **≤1040:** the band drops the "Situation du" prefix; the stamp and the pill stay whole.
- **≤860:** a stacked, scrolling page: the band wraps (title and actions on one row, the subtitle drops its last clause, stamp below at 21px, the method button becomes icon-only), then the map (54svh, min 340px), the legend as a flat seamed strip under the map, the timeline (speed control on its own full-width row, network mean hidden, hour cells on two rows of 12), the followed river, the network summary and catchments.
- **Timeline container queries:** at ≤700px of timeline width the network mean hides; at ≤540px the speed control wraps to a full-width row and the caption drops its explanation. Month labels shorten to initials when a month is narrower than 40px.
- **Rhythm:** a tight 4px-based rhythm with 1px seams (4 / 8 / 12 / 16 / 20 / 24). Cards pad 9–12px, columns 16–18px, sections separate by 18–20px. The year strip is a 22px histogram over a 24px band of 365 day cells, followed by the month axis; the hour cells are 28px tall (30px on phones).

**The Layout Never Moves Rule.** Playback changes values, colours and the stamp, never positions. Columns, rows and number widths stay fixed across all 365 days and 8,760 hours.

## Elevation & Depth

The system is flat and seamed: in-flow surfaces (catchment cards, network summary, statistics grid, timeline, columns) sit flush, separated by 1px Seam lines and tonal contrast between Slate Ground and Card White. Shadows appear only on elements floating over the map or the page.

### Shadow Vocabulary
- **Map overlay** (`box-shadow: 0 1px 2px rgba(0,0,0,.06), 0 4px 14px -6px rgba(0,0,0,.16)`): legend, layers menu, zoom column, tooltips, error notice.
- **Overlay panel** (`box-shadow: 0 4px 14px -6px rgba(0,0,0,.2)`): the followed-river panel when it floats over the map (≤1100).
- **Popover** (`box-shadow: 0 12px 40px -12px rgba(0,0,0,.35)`): the "Méthode et sources" popover.
- **Switch knob** (`box-shadow: 0 1px 2px rgba(0,0,0,.2)`): the white knob of layer switches.
- **Re-issue pulse** (`box-shadow: 0 0 0 3px rgba(42,120,214,.55)` fading to 0 over 1100ms): a transient state ring on a catchment card, never at rest.

### Named Rules
**The Float-Only Shadow Rule.** Shadows mean "this floats over the map or page." Cards in the flow are joined by seams and never carry a shadow.

## Shapes

Small, square-shouldered corners and seamed stacks. Containers use a 4px radius. Stacked cards (catchments, zoom buttons) share their seams: only the first and last corners round, and inner joins stay square, so the stack reads as one bulletin cut into sections. Pills (state chips, "Données modélisées", switches) are fully round at 999px, and so is the play button, the one circular control. Data swatches, the legend bar and the year strip round at 2px; hour cells use the 3px inner radius. Segments inside a 4px track use a 3px inner radius. Map strokes use round caps and joins.

## Components

### Band and validity stamp (signature)
Bulletin Blue, 64px tall, a three-column grid: title block left (18px/700 title, 13px Band Ink Muted subtitle), stamp centred, actions right. The stamp reads "Situation du" (14px, muted) + the display-size validity time.
- **Re-issue motion:** on each day or hour change the old text rolls up and out (translateY 0 → −70%, opacity 1 → 0) while the new text rolls in from below (70% → 0) over min(340ms, 0.7 × the playback step), easing `cubic-bezier(.16,1,.3,1)`, using WAAPI. The stamp is `aria-live="polite"`. Reduced motion replaces it instantly.
- **Band actions:** the "Données modélisées" pill (white at 16% opacity, 26% on hover, flask icon) and the outlined "Méthode et sources" button (1px rgba(255,255,255,.22) border, hover fills with Bulletin Blue, pressed). Both open the method popover; the pill also flashes the modelled-data notice inside it with a Signal Blue outline that fades over 1.2s. Focus rings turn white on the band.

### Buttons
- **Shape:** 4px radius, 36px square for icon buttons and 32px tall for band buttons; the play button is a 44px circle.
- **Primary (play):** Bulletin Blue fill, white 20px filled glyph, hover to the pressed blue. It is the main action, and it toggles between play and pause through `aria-pressed`.
- **Icon / step:** white with a 1px Seam border and an Ink glyph; hover goes to Row Hover; disabled drops to 40% opacity.
- **Focus:** 2px Signal Blue outline, 2px offset, on every interactive element.

### Chips (state pills)
- **Style:** 22px tall full pill with a 14px stroke icon and a 12px/600 label.
- **State:** "1 à 19 °C" (catchments) or "Entre 1 et 19 °C" (followed river): white fill, Seam border, Ink Secondary, thermometer icon. "< 1 °C · n/m" or "Proche du gel": Frost Wash fill, Frost Line border, Frost Ink, snowflake icon. "> 19 °C · n/m" or "Stress thermique": Heat Wash fill, Heat Line border, Heat Ink, sun icon. A catchment with reaches on both sides shows both pills.

### Cards / Containers
- **Corner Style:** 4px; stacked cards share seams.
- **Background:** Card White on Slate Ground.
- **Shadow Strategy:** none in flow; see Elevation & Depth for overlays.
- **Border:** 1px Seam; internal dividers 1px Seam (summary grids) or Grid Hairline (rows).
- **Internal Padding:** 9–12px.
- **Catchment card:** a head with name (15px/700), mean figure "moy. 0,4 °C" (Frost Ink below 1 °C) and state pill; a 12px muted description with area in km²; then a table of rows under the column heads "°C", "j < 1", "j > 19": a 12px ramp swatch, river name with sensor code, value (right, 600, Frost or Heat Ink beyond a threshold), and the days below 1 °C and above 19 °C counted since 1 January (right; Frost or Heat Ink and 600 while currently beyond the threshold). Hover outlines the card in Seam Strong; a threshold-state change pulses it once at playback steps of 300ms or more (Signal Blue ring with the wash of the new state, fading to white over 1100ms).
- **Network summary:** two seamed rows: Moyenne, Minimum, Maximum (Minimum and Maximum name their river below), then "Sous 1 °C" and "Au-dessus de 19 °C" as n / 18 capteurs, in Frost or Heat Ink when non-zero, naming the rivers concerned.

### Inputs / Fields
- **Segmented control:** a Slate Ground track with 3px padding, holding 3px-radius segments at 13px/600 Ink Secondary. The pressed segment is filled: Bulletin Blue for the base map ("Plan IGN" / "Photo aérienne"), Ink for playback speed ("0,5×" to "4×"). The hour selector is a row of 25 cells, "Journée" then 00 to 23 (UTC), with the pressed cell in Ink.
- **Switch:** a 34×20 pill track in Seam Strong with a white 16px knob, turning Bulletin Blue when on; the knob slides 14px with the standard ease.
- **Timeline scrubber:** a native range input (0–364, one step per day) stretched invisibly over the year strip; a 2px Ink marker with a white halo outlines the current day, a 1px Ink Muted hover line and a tooltip (date, network mean, sensors beyond a threshold) follow the pointer, and keyboard focus outlines the strip.

### Navigation
There is no navigation. The interface is a single operating screen. Time is navigated with the timeline (previous / play / next, speed, year scrubber, hour cells, a click on either chart; keyboard: space, ← → by day or by hour, Home, End). The state is kept in the URL hash (`#d=235&h=14&c=Cpt_16`), so any day, hour and followed river can be shared and space by the map's zoom column (zoom in, zoom out, reframe, north) and the "Fond et couches" disclosure menu.

### Map symbology (signature)
- **Reaches:** a ramp-coloured line over an Ink casing at 0.55 opacity (white at 0.9 on aerial photography). Below 1 °C a white 1.4/1.8 dotted dash sits on top; above 19 °C a blurred Heat Glow halo (opacity 0.55) sits underneath. The selected reach gets an Ink ring and a white gap.
- **Sensors:** ramp-filled circles with a 2px white stroke, value labels with a white halo; the selected sensor gets an Ink ring. Sensor and station dots reserve their place before labels, so no label sits on a dot.
- **Hub'Eau stations:** a white disc with a 2.2px Ink ring and a core in the ramp colour of that day's (or hour's) measurement, Seam Strong when there is none, labelled "Station · Breil-sur-Roya" in Source Sans Pro Semibold. They are the only measured values on the map; a click opens the measured-versus-estimated panel.
- **Catchments:** Bulletin Blue outlines (white on aerial photography) and a fill that stays a faint Bulletin Blue (0.035), tints to Signal Blue as reaches drop below 1 °C and to Heat Tint as reaches exceed 19 °C. The study zone is outlined in Bulletin Blue at 0.9, and the area outside it is masked in Slate Ground at 0.58 (dark #0b1a2c at 0.5 on aerial photography, which is also desaturated). The Plan IGN basemap runs in its grey style with hillshade.
- **Legend:** a white overlay card titled "Température de l'eau (°C)" with the diverging bar, both threshold ticks, a bracket showing the current network range, and keys for reach, near-freezing, thermal stress, sensor, station and catchment tint. At 861–1100 it narrows to 250px; at ≤860 it sits flat under the map.

### Year strip and hours (signature)
Under the controls, a caption, then a 22px canvas histogram counting, for each day, the sensors below 1 °C (#2156a2, from the baseline) and above 19 °C (#a42d15, stacked above) on an 18-sensor scale, over a 24px canvas band of 365 cells coloured by the network's daily mean, with faint white month seams. Both are redrawn at device resolution on resize. A month axis follows. Below, the hour selector switches the whole screen between the daily reading ("Journée": mean, with cold and heat judged on the daily extremes) and one hour; playback steps by day or by hour accordingly.

### Followed panel and charts
A small kind line ("Cours d'eau suivi · capteur 16" or "Station de mesure Hub'Eau · 06700075"), the name (Headline), a meta line, a 10px ramp swatch, the Figure XL value, a state pill and a context line (daily minimum and maximum, or the change over the last hour with its uncertainty). Then two SVG charts sharing one renderer, each with a hover tooltip and a click that moves the time:
- **Année 2023** (150px, 0–25 °C, month ticks): the daily mean in Ink over its ±1.5 °C uncertainty band (±2.5 °C above 1,500 m), the Range Band of the 18 sensors, dashed threshold rules labelled 1 and 19 on the right, and Frost or Heat Wash blocks over cold and hot runs, labelled "n j" when wide enough.
- **Le … heure par heure** (112px, scaled to the day): the 24 hourly values with the same band, rules and blocks.
For a station, the measured curve (Signal Blue) is drawn beside the estimate made by a model calibrated without that station, and the keys name both. A "Bilan 2023" 2×2 seamed grid closes the panel: days below 1 °C, days above 19 °C ("au moins n j", since the model tends to underestimate summer peaks), Tmm30j (warmest 30-day mean) and minimum · maximum; for a station, days measured, daily error, bias, and hot days measured vs estimated.

## Do's and Don'ts

### Do:
- **Do** put the validity date in the band at display size and let it roll on every day or hour change; it is the system's signature.
- **Do** state each threshold twice: ramp colour plus a pill, dashes (cold) or a halo (heat), a histogram bar, a chart block, or Frost / Heat Ink figures.
- **Do** mark both thresholds wherever a temperature scale appears: the ink ticks and "1" / "19" labels on the legend, the dashed rules on the charts.
- **Do** set every changing figure in tabular numerals, right-aligned, with French formatting (0,2 °C, 14 h, 24 août).
- **Do** join in-flow cards with 1px Seam (#d6dce4) borders and 4px outer corners; keep shadows for map overlays and popovers.
- **Do** keep the ramp diverging around 10 °C, interpolated in CIELAB, with a stone midpoint and arms of symmetric lightness.
- **Do** compute map framing from the overlays actually on screen so no reach hides under a panel or the legend.
- **Do** label modelled data as estimated wherever values are introduced (band pill, method popover, legend keys, chart keys), and keep measured Hub'Eau values visibly distinct.

### Don't:
- **Don't** build the chrome as a dark dashboard with neon lines or translucent glass cards; the shell is light, opaque and seamed.
- **Don't** use ramp colours for chrome fills, or put a hue at the neutral midpoint; a blue, stone or red mark means a temperature.
- **Don't** encode either threshold by colour alone.
- **Don't** move layout during playback; values change, positions don't.
- **Don't** add decorative motion. Motion serves the re-issue (stamp roll, catchment pulse, colour tweens, marker and range slides) or direct manipulation (control transitions, requested camera moves), and all of it collapses under `prefers-reduced-motion`.
- **Don't** set UI chrome in uppercase tracked lettering; that device belongs to map area labels.
