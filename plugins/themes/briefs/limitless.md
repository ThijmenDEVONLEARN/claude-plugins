# Limitless: brief (round 2, "edit")

## 1. Critique of the current sketch (`sketches/limitless.svg`)

Screenshot: `/tmp/claude-0/s/043917509924/scratchpad/r-limitless/shot-4000.png`

**It does not read as Limitless.** It reads as a generic "warp portal / hyperspace" wallpaper.

- The main subject is a tilted, glowing rounded-rect tunnel around a white sun. The film's zoom goes *through streets*: crosswalks, cabs, lamp posts, people, building edges. A geometric tunnel loses all of that.
- The pill is a **gold, opaque capsule**. In the film NZT is a **small clear, transparent round tablet**. The gold capsule is the "generic smart drug" cliche, not the film's.
- Teal and gold bokeh dots on a black skyline read as nightlife or crypto. The film's look is **daylight amber against cold grey-blue**, not neon bokeh at night.
- The film's two-state idea (drab blue-grey when off, warm saturated gold and sharp when on) is missing. The scene is one mood: dark gold.
- It has none of the recognizable beats: no NYC street canyon, no letters or numbers raining, no ticker or chart, no focus snap.
- Good to keep: the palette direction (amber core), slow dust drift, vignette, and keeping the lower-left and center fairly empty. The tunnel's continuous scale loop is the right *mechanism*. It needs street content instead of rectangles.

## 2. What makes the film recognizable (research)

- **Fractal or infinite zoom.** Director Neil Burger's own term. It is one continuous forward push through Manhattan streets, crowds and a club, ending on a bridge. Mostly practical photography stitched from a wide, a medium and a close lens, plus 4K reframing. Only the fall down the side of a building was CG. A second zoom fractures when the drug goes bad. (fxguide, ComputerWoche)
- **Two grades.** Off NZT, the film is drab grays and blues, slightly soft and dirty. On NZT, oranges and yellows flood in, with clearer focus, more vibrant color and a "pristine" feel. The grade change *is* the drug.
- **The pill.** A small, clear, round tablet held between fingertips.
- **Hyper-cognition motifs.** Letters and words rain down from the ceiling while he writes. Numbers and stock data float over the city. Multiple copies of him clean the apartment (time compression). Slight jump cuts.
- **Fan edits.** On TikTok and YouTube, "Limitless / NZT" edits use the velocity-edit grammar: fast push, a slow-motion hold on the beat, a zoom punch, motion blur and a warm grade. They usually run over phonk or a driving electronic track. For a backdrop we keep the *grammar* (push, hold, push) but at calm speed, with **no white flash frames**.

Sources: fxguide "Fractal zooms and other side effects in Limitless"; ComputerWoche/TechHive "Infinite Zoom: How the Opening of Limitless Was Created"; AWN "Going Limitless Look"; Wikipedia; GradeSaver imagery notes; velocity-edit guides (oembed.org, morphic.com).

## 3. Concept

**"Clear pill, gold city."** A 36 s loop that starts in cold blue-grey Manhattan. A clear tablet catches the light, an amber grade sweeps across the frame, and the camera dives into an endless self-similar street zoom. Glyphs and numbers rain, tickers climb, and then the color drains back to blue-grey, landing exactly on frame one. It reads as a calm edit of the film's "on / off" duality.

Screen-safety rule for every scene: put the subject in the **top band (y < 300)** and the **left and right thirds**. The vanishing point of any zoom sits at **x ≈ 1180, y ≈ 280**. The center (x 450-1150, y 250-650) stays low-contrast, and the bottom 200 px stays dark and empty.

## 4. Storyboard (36 s, seamless)

Global: one `.cam` group with a 36 s keyframed `transform` (scale and translate). Each scene is a `<g>` with its own 36 s opacity timeline, so they crossfade and never cut hard. A full-frame `.grade` rect (`mix-blend-mode: color` or plain low-opacity overlay) animates between steel `#5d7286` and amber `#e0a030` at opacity 0.25 to 0.35. That gives the film's grade switch as a slow tint, never a flash.

| # | Time | Composition | What moves | Camera | Transition out |
|---|------|-------------|------------|--------|----------------|
| 1 OFF | 0-6 s | Desaturated street canyon in grey-blue. Building walls frame left and right edges, the street recedes to the vanishing point (upper right). Small walking figure (back view, lower left at x≈220, y≈620, about 180 px tall). Fine rain streaks at opacity 0.15. | Rain drifts down (8 s cycle, translate only). The figure walks in place via a 2-frame pose swap at 1 Hz, or just a slow drift right. | Slow push, scale 1.00 to 1.04 | At 5-6 s the clear tablet fades in, big, in the top-left corner (x≈260, y≈170, about 160 px). A rim highlight glides across it. |
| 2 SWALLOW | 6-11 s | Tablet top-left. Behind it the same street, now blurred (pre-blurred duplicate layer). | Light sweep: a soft diagonal amber gradient band crosses the frame left to right over 2.5 s. Behind it, the grade rect goes steel to amber. A focus snap crossfades the blurred street (opacity 1 to 0) over the sharp street in 0.8 s. The tablet rotates 15 deg. | Push 1.04 to 1.12 toward the vanishing point | The tablet scales up and slides off the top-left edge. The street hands off to scene 3. |
| 3 FRACTAL ZOOM | 11-20 s | The signature shot. A street corridor of 4 nested copies of one "street tile" (walls, windows, lamp posts, a generic yellow cab, a crosswalk). Each copy is 2.2x smaller, centered on the vanishing point (1180, 280). Warm gold grade. | Each nested copy runs `scale(s) → scale(s*2.2)` linearly over 3 s with staggered delay, opacity 0 at the smallest and outermost size. Result: an infinite dive with no seam. Faint 2 px red/cyan chromatic offset on the outer copy (static offset, slow 6 s drift). | Inherent zoom plus a gentle 2 deg roll over 9 s | The innermost tile's window grid dissolves into glyphs (scene 4). |
| 4 LETTERS RAIN | 20-26 s | Dark warm interior. A ceiling band across the top, two columns of falling glyphs (serif letters, a few digits) at the left (x 60-380) and right (x 1220-1540) edges. Center stays empty. | Glyph columns fall slowly (each column translateY 0 to 900 over 7-11 s, different speeds, opacity fade at the ends). Glyphs are traced paths, not `<text>`, since fonts are not embedded. | Slow tilt-down feel: the `.cam` translateY goes from -20 to +10 | The glyphs turn into ticker digits as they reach the bottom third. Crossfade. |
| 5 MARKET | 26-32 s | Golden-hour skyline silhouette across the top 280 px, with a suspension-bridge cable fan (generic, no landmark detail) in the upper-left. Two thin ticker ribbons in perspective along the top edge. One rising line chart (amber stroke) climbing from the left edge into the upper right. | Tickers scroll horizontally (20 s cycle, slow). The chart line draws on via `stroke-dashoffset` over 5 s. A sun glint slides along the cables. | Slow pan right, translateX 0 to -60 | The color drains. The grade goes amber to steel over 3 s. |
| 6 COMEDOWN | 32-36 s | The same street canyon as scene 1, in blue-grey. A faint second, offset copy of the street (opacity 0.15, offset 6 px) gives the "fracture" ghost from the bad-trip zoom. | The ghost offset settles to 0. Rain returns. | Scale eases back to 1.00. The last frame equals the first frame. | Loop. |

Timing notes: no opacity or color change faster than 0.5 s; nothing alternates light and dark more than once per 2 s. Reduced motion should show the rest state: scene 3 frame (gold street corridor, upper right) with scene 1's figure hidden, the tablet small in the top-left, grade amber at 0.25. So the markup default opacity is 1 for scene 3 and 0 for the others; animations take over from there.

Budget: about 6 scenes of traced art. Keep each traced layer to 3-5 flat tones, simplify paths (potrace `turdsize` high, `alphamax` ~1.2) and reuse the street tile via `<use>` for the nested zoom. Target under 50,000 chars.

## 5. Blender models (render, then trace to vector layers)

All flat-shaded or Eevee renders with an emission or toon look, high contrast, rendered at 1600x900 with a transparent background. Trace to separate tone layers (shadow, mid, light, rim).

1. **Clear tablet.** A round biconvex disc, 8 mm look, bevelled edge, a center score line, *no* imprint or logo. Glass BSDF, IOR 1.5, very faint warm tint. Pose: tilted 30 deg toward the camera, seen 3/4 from above. Lighting: one hard key from top-left (gives a bright crescent rim), a warm amber fill from the right, and a black background so traces give a crescent highlight, edge caustic and a dark core. Also render a version held between two generic fingertips, cropped to the fingers only, with no hand detail beyond silhouette.
2. **Street tile (the fractal unit).** A one-point-perspective Manhattan-style canyon: two flanking 12-20 storey blocks with window grids, fire escapes, cornices, street lamps, a crosswalk, one generic boxy yellow cab (no markings or roof sign text) and 3-4 pedestrian mannequins. Camera at 1.6 m, 24 mm, vanishing point placed at (1180, 280) of the frame. Two lighting passes: **OFF** (overcast sky, cool, low contrast) and **ON** (low sun from the vanishing point direction, long shadows, amber key). Render the tile so its inner window at the vanishing point is exactly 1/2.2 scale of the frame, so nested copies line up.
3. **Walking figure.** A neutral mannequin (Blender default human base mesh or simple primitives) in a slim jacket, back view, mid-stride, 2 poses (contact and passing) for the walk swap. Rim light from behind, silhouette only. No face and no likeness of any actor.
4. **Ceiling and glyphs.** A low plaster ceiling plane with a pendant lamp at top. Extruded serif letters and digits (Blender's built-in font is fine, traced, never embedded) hanging at different depths. Warm practical light from below. Render 3 depth layers for parallax.
5. **Skyline and bridge.** A generic skyline silhouette strip (box towers, a couple of setbacks and spires, no recognizable signature building), plus a suspension-bridge cable fan (stone tower with two pointed arches, generic). Sun behind, low, gold. Trace to 2 tones plus a glint line.

## 6. Palette (`makeColors`)

Idea: dark mode = "on NZT" (warm gold on espresso), light mode = "daylight clarity" (crisp warm paper). The cold steel blue of "off" lives in `pro`.

```ts
roles: { accent: '#d49a1c', danger: '#b8432f', success: '#4f8a3c', warning: '#c46a12', pro: '#4f7a99' },
light: { gray: { anchors: {
  'surface-0': '#ede3cc', 'surface-1': '#f4ecda', 'surface-2': '#faf5e8', 'surface-3': '#faf5e8',
  'text-primary': '#1c1810', 'text-secondary': '#463c2b', 'text-muted': '#65583f' } } },
dark: { gray: { anchors: {
  'surface-0': '#13100a', 'surface-1': '#1a160f', 'surface-2': '#211c13', 'surface-3': '#272117',
  'text-primary': '#f6ecd4', 'text-secondary': '#d8c9a6', 'text-muted': '#aa9a78' } } },
```

Scene colors: steel `#5d7286`, `#8a9aa8`, ink `#0c0f14` (OFF); amber `#e0a030`, gold `#ffd36a`, highlight `#fff6dc`, shadow `#2a1a08` (ON); glass rim `#f4fbff`. The scene is dark in both modes; on light mode use `glass: { blur: 0, tint: '#ede3cc', opacity: 0.35 }` or a lighter grade overlay via `@media (prefers-color-scheme: light)`.

## 7. Type (`style`)

Feel: a sharp, focused mind. Precise sans for the words, a confident serif for headings, mono for the ticker.

| Part | family | weight | letterSpacing | size / lineHeight |
|------|--------|--------|---------------|-------------------|
| Text | sans | regular | 0.2 | 16 / 26 |
| Heading | serif | semibold | 0.4 | (inherits size scale) |
| UserMessage | sans | medium | 0.3 | 16 / 25 |
| AssistantMessage | sans | regular | 0.2 | 16 / 26 |
| ToolUse | mono | (only color and family allowed) | n/a | n/a |

## 8. Message style ideas

- **AssistantMessage**: nearly opaque `surface-1`, radius 4, a 2 px left border in accent gold (a "focus" rule). Optional `fill.vector` slice: a thin gold hairline along the top edge that fades to the right, like a light sweep.
- **UserMessage**: `surface-2` with a 1 px steel-blue `pro` border, radius 14 (rounded like the tablet), soft amber shadow `{ y: 2, blur: 10, color: '#d49a1c33' }`. Two variants with rotate 0 and 0.5.
- **ToolUse**: mono, amber text on `#1a160fee` (dark) or `#faf5e8ee` (light), radius 2, paddingX 8, like a ticker chip.
- Message colors: add `text-assistant-message` and `bg-assistant-message` per mode only if contrast needs it. Keep backgrounds solid over the busy backdrop.

## 9. Sound ideas

- **Ambience**: a low warm drone (two sine layers a fifth apart, about 55 and 82 Hz, very quiet) plus a sparse scatter of soft high glassy ticks, like a mind clicking into place, and a faint filtered-noise layer for city hum. Keep it below conversation level.
- **Cues**: `send`, a short rising glassy blip (the tablet). `tool`, a soft ticker click. `done`, a warm two-note rise (fifth up). `error`, a low dull thud with fast decay. `ask`, a single bell-like tone. `compact`, a short downward filter sweep (the comedown). No system-chime imitations.

## 10. Avoid

- No film logo, title type, poster art, the NZT name on the pill, or the studio's marks. No real actor likeness (figure is always a back-view silhouette).
- No white flash frames, strobe, or velocity-edit "flash on the hit". Nothing lighter/darker or color-alternating faster than 3x per second; no large area pulsing.
- No gold capsule (wrong pill). No neon/cyberpunk bokeh, no space-tunnel geometry.
- Keep the center and bottom message area clear and low contrast; subjects only in the top band and side thirds.
- No `<image>`, no embedded fonts, no `<text>` for glyph rain (trace them), plain comments only, under ~55,000 chars.
