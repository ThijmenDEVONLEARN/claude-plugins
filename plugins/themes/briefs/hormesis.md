# hormesis: design brief (round 2, "edit" backdrop)

## 1. Critique of the current sketch (sketches/hormesis.svg)

Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-hormesis/h2.png, h12.png, phone.png

- It reads as "winter vs. sauna wallpaper", or a Christmas card next to a cabin. Nothing says biohacking. There is no person, no tub, no red light, no breath, no numbers.
- The snowflakes are clip-art and the strongest element on screen. They are a Christmas symbol, and ice-bath culture never shows snowflakes: it shows ice cubes, a black tub, steam off skin and a timer.
- The split seam is a good idea (cold/heat contrast is the core of hormesis), but it sits at x=760-850. That is the middle, where the chat words go.
- The sauna side is a flat orange wall with a small stove. The steam wisps are nice but too thick and too orange.
- On a phone (slice crop) only snowflakes and the pool remain, so the heat half disappears.
- Motion is ambient only. Nothing reads as an edit: no camera moves, no scenes, no cuts.
- Keep: the ice/ember duality, the slow steam rise, the seam as a motif.

## 2. Research notes (what the edits look like)

Searches covered cold-plunge content, sauna and red-light products, and contrast-therapy routines (vice.com "how to cold plunge", plunge.com, peaksaunas.com contrast protocol, sunhomesaunas.com biohacking stack). These are the recurring visual codes:

- **Cold plunge**: a matte black or stainless tub outdoors at dawn, ice cubes floating, a man seen from behind or the side with only shoulders and head above water, breath vapor in the cold air, forearms resting on the rim. Footage is desaturated teal/steel, often near monochrome with crushed blacks.
- **Breathwork**: a close-up of an exhale plume, a counted rhythm ("30 breaths, hold"), slow inhale/exhale pacing. This is the natural metronome of the loop.
- **Sauna**: cedar slats, a stove with a stone basket, a ladle pouring water so a steam burst rises, amber and ember light, sweat beads. The camera usually sits low and looks up through steam.
- **Red light**: a rectangular panel with a grid of LEDs glowing deep red (660/850 nm), which bathes the room and skin in red. It is the third color and the most "biohacker" signal of all.
- **Data overlays** (the "Huberman" layer): a thermometer, °C/°F readouts (3 °C water / 90 °C sauna), a stopwatch timer, an HR line (heart rate climbing in heat, dropping in cold), "11 min cold / 57 min heat per week" style protocol stats, a dopamine-curve graph. These sit as thin HUD lines over the footage.
- **Edit grammar**: slow push-ins, speed-ramp feel, light leaks, a cold-to-hot color-grade swing, text cards with tracked-out caps, and heartbeat or breath on the soundtrack.

## 3. Concept

**"Contrast protocol."** One 36 s loop that walks through a contrast-therapy round: breathe, plunge, heat, red light, and back. The backdrop color-grades from steel-cyan cold to ember-amber heat to red-panel glow, then returns to cold. A thin HUD layer (thermometer, timer ticks, HR line) ties it together and makes it read as a biohacker's routine rather than a winter scene. A man seen from behind stays the recurring subject (the plunger), always pushed to the left or right third and the upper half.

## 4. Storyboard (36 s seamless loop, 6 scenes)

Every scene is a `<g>` with its own opacity keyframes on one shared 36 s clock (`animation: s1 36s linear infinite`, etc.). Camera moves are CSS `transform` on an inner `<g class="cam">` (transform-box: view-box). Transitions are 1.5-2 s crossfades or a slow diagonal wipe through a clipPath; there are no hard cuts and no flashes. Keep all subjects out of the box x 480-1120 / y 180-720 and out of the bottom band y > 760 on desktop. The HUD may run through the center only as hairlines at 0.15-0.25 opacity.

| # | Time | Scene | Composition | Camera / motion | Transition out |
|---|------|-------|-------------|-----------------|----------------|
| 1 | 0-6 s | **Breath** (dawn, cold) | Near-black teal ground. Upper left: the man's head and shoulders in profile-from-behind silhouette (Blender render). In front of his mouth, an exhale plume of 3-4 stacked soft white paths. Right edge: a vertical thin "breath counter" of 30 tick marks filling one by one. | Slow push-in, scale 1.00 to 1.06. The plume grows and fades on a 6 s inhale/exhale (opacity 0 to 0.5 to 0). Ticks fill at about 5/s via stroke-dashoffset, each a tiny length change with no brightness flash. | Crossfade 2 s; the plume dissolves into scene 2's surface mist. |
| 2 | 6-13 s | **The plunge** (hero) | The man in a black tub from behind, at the left third (x 80-460, y 120-560): shoulders, head, forearms on the rim, water line at chest. Floating ice cubes in the foreground water. Vapor rising off the water and his shoulders. Upper right: a thermometer HUD reading "3 °C" with the mercury low; a timer "02:47" in thin mono-like strokes, drawn as paths. | Slow pan right to left (translateX 0 to -40 px) plus a slight push-in. Ice cubes bob (translateY ±3 px, 7-9 s offsets). Concentric ripple rings spread from his shoulders (one every 4 s, opacity at most 0.25). Vapor wisps rise on 9-12 s cycles. | Diagonal wipe from bottom right (clipPath rect rotated -12°, translated over 2 s). The edge carries a soft warm gradient stripe: the "temperature seam" from the old sketch, now moving. |
| 3 | 13-19 s | **Heat** (sauna) | Right third: cedar bench slats in perspective (Blender), a stove basket of stones at the lower right (x 1200-1520, y 560-760, above the message band). A ladle silhouette tilts over the stones. Warm amber ground; the left half fades to dark cedar. | Camera low, slow tilt-up (translateY 0 to 30 px, scale 1.04 to 1.0). At 15 s the ladle tilts (rotate 0 to 14°, 1.5 s) and a big steam bloom rises from the stones (scale 0.6 to 1.6, opacity 0 to 0.45 to 0 over 4 s). Stone glow breathes 0.7 to 1.0 on a 5 s cycle. | Crossfade 1.5 s through amber. |
| 4 | 19-25 s | **HR / data beat** | The man seated on the sauna bench from behind (Blender, upper right, x 1060-1460), towel on shoulders, sweat beads as tiny highlights. Across the top third, a single thin HR line runs left to right, rising from 62 to about 128 bpm. Lower left: a stat card "57 min heat / 11 min cold" in tracked caps, drawn as paths. | The HR trace draws via stroke-dashoffset over 5 s (one sweep only; no blinking dot). Slight handheld drift on the cam group (translate ±6 px, 11 s ease). Heat-haze shimmer: a displacement-free trick, two copies of the slats offset 1-2 px with opacity 0.08 swaying on 4 s. | Red light rises: a red radial gradient fades up over 2 s. |
| 5 | 25-31 s | **Red light** | A tall LED panel at the right edge (x 1340-1560, y 80-700): a rounded rectangle with a 6x18 grid of small circles. The whole scene is grade-shifted to deep red/maroon. The man's silhouette, rim-lit red, faces the panel (from behind, at the right third). Left side: a deep shadow. | The panel LEDs fade on row by row from the bottom over 3 s (opacity steps 0.08 s apart per row; the panel area is small, and they turn on once and stay on, so it never alternates). A red bloom (radial, at most 0.35) breathes on 8 s. Slow push-in toward the panel. | Long 3 s crossfade back to cold teal: the grade swing (red to teal) is the "contrast" climax. |
| 6 | 31-36 s | **Reset** (back to cold) | The tub scene again but wider and calmer: a top-down-ish view of the tub as a dark ellipse at the lower left (x 60-520, y 460-740) with ice cubes, the water surface still, a single ripple. The thermometer HUD drops from 90 °C back to 3 °C (the mercury animates down). | Pull-back (scale 1.08 to 1.0) that lands exactly on scene 1's starting frame (same teal ground, same vignette) so 36 s to 0 s is invisible. | Crossfade into scene 1 (the loop seam). |

Always-on layer (over all scenes, under the vignette): faint drifting vapor particles (12-16 small blurred-looking ellipses drawn with radial gradients, not filters), a soft vignette, a 1 px HUD frame corner bracket at the top left and bottom right, and a slow light sweep (a diagonal soft white band at opacity 0.06 crossing every 12 s). For chromatic glitch, a red and a cyan copy of the hero silhouette offset ±2 px at opacity 0.12, sliding in only during the scene 2 and 5 transitions (0.6 s, once each).

**Reduced motion / resting state:** markup defaults show scene 2 (man in the ice tub, 3 °C thermometer, vapor at 0.3) with every other scene at opacity 0. This is the clearest single "hormesis" frame.

**Phone (slice crop to about 420 px wide):** put the tub hero in a nested `<svg preserveAspectRatio="xMinYMin meet">` pinned to the top left so it survives; the red panel sits in an `xMaxYMin` nested svg. Optionally use `@media (max-aspect-ratio: 3/4)` to shift the HUD to the top.

## 5. Blender models (headless bpy 5.3, render to silhouette layers, trace with potracer)

Render each as 2-4 flat value layers (shadow / mid / rim light) on transparent backgrounds, orthographic or 50 mm camera, then potrace each layer into a single path with its own fill. Target 2-4k chars per figure.

1. **Man in ice tub, from behind** (hero). Use a base-mesh human (metaballs or a simple sculpted torso + head + arms; no hair detail, short crop). Pose: sitting upright, shoulders square, arms resting along the rim, head slightly bowed. Tub: a cylinder (r 0.75 m, h 0.9 m), matte black, with a slight bevel on the rim. Water plane at chest height. Camera behind and slightly above (15°), 3/4 to the left. Lighting: a cool key from the upper left (5600-7000 K, blue-white), a thin rim from the back right to separate the shoulders, a dark ambient. Passes: silhouette, rim highlight (shoulders, ears, rim of the tub), water highlight.
2. **Ice cubes** (6-8 variants). Cubes 4-6 cm with beveled, slightly melted edges (subdivision + displace noise). Render top-down 3/4 with a bright edge pass. Trace two layers per cube: body (#9fd8ec at 0.5) and edge highlight (#e8fbff). Reuse with `<use>` and different transforms.
3. **Sauna bench and stones.** Bench: 3 tiers of slats (8 cm boards, 1 cm gaps) in perspective from low. Stove: a wire-mesh cage cylinder filled with 20-30 rounded stones (icospheres with displacement). Lighting: a warm point light inside the stones (orange 1800 K), plus a soft amber area light above. Passes: slats, slat gaps/shadow, stones, stone glow highlights.
4. **Man on sauna bench, from behind** (can reuse mesh 1, reposed): seated, elbows on knees, towel draped over the shoulders (cloth sim or a simple shaped plane). Warm rim from the stove side.
5. **Red LED panel** (optional; simple enough to draw directly in SVG): a rounded slab with an LED grid. Drawing it by hand in SVG is cheaper.
6. **Ladle**: a simple wooden ladle silhouette; draw by hand or trace a quick render.

## 6. Palette

Three grades in the scene: **cold** steel-teal (#06141c to #0f3a4f, highlights #bfefff), **heat** ember (#2a0e04 to #c25a14, glow #ffb347), **red light** (#2a0508 to #b0121e, bloom #ff3b3b at low opacity). UI stays cool-neutral, so the scene carries the heat.

makeColors (checked with make-colors.js: no "Desktop won't paint" lines, only minor sub-bar notes):

```ts
roles: { accent: '#38b6e8', danger: '#e5483a', success: '#3fae7c', warning: '#f08a24', pro: '#9a7fe0' },
light: {
  gray: { anchors: {
    'surface-0': '#e4edf1', 'surface-1': '#edf3f6', 'surface-2': '#f5f9fb',
    'text-primary': '#0c1b24', 'text-secondary': '#2c4654', 'text-muted': '#4a6473' } },
  roles: { accent: '#16729f', warning: '#b5600f', danger: '#c0352a' },
},
dark: {
  gray: { anchors: {
    'surface-0': '#0a1117', 'surface-1': '#111a21', 'surface-2': '#17222b', 'surface-3': '#1c2832',
    'text-primary': '#eef4f7', 'text-secondary': '#c3d2da', 'text-muted': '#93a7b3' } },
},
```

Role logic: accent is ice cyan (cold), warning is ember amber (heat), danger is red-light red, success is a recovery green, and pro is a breath violet. Dark is the home mode (dawn plunge). Light is "frosted glass in daylight", not an inversion. In light mode the scene can lift its grounds via `@media (prefers-color-scheme: light)`: cold #cfe3ea to #8fb9c9, heat #f3d2b0, red #f2c4c4, with the figures still dark. Glass: `{ blur: 20, tint: '#0a1117', opacity: 0.55 }` dark. In light mode the surfaces themselves are frosted.

## 7. Type

Clinical and athletic: a protocol sheet, not a spa brochure.

| Part | family | weight | letterSpacing | size / lineHeight | color |
|------|--------|--------|---------------|-------------------|-------|
| Text | `sans` | regular | 0.2 | 16 / 26 | (default text-primary) |
| Heading | `sans` | bold | 2.5 (reads as tracked caps) | 18 / 26 | accent-ish, ice cyan `#7fd3f0` dark; use `text-primary` in light if contrast fails |
| UserMessage | `sans` | medium | 0.3 | 16 / 25 | |
| AssistantMessage | `sans` | regular | 0.2 | 16 / 26 | |
| ToolUse | `mono` | (n/a) | (n/a) | (n/a) | ember `#f0a050` on dark |

## 8. Message style ("hot / cold" bubbles)

- **UserMessage = heat**: backgroundColor `#2a1409` (dark) / `#f6e3d2` (light, via `bg-user-message` in `colors.inputs`), borderColor `#f08a24` at 1 px, radius 14, paddingX 16, paddingY 12. Optional fill gradient: a top-left ember-to-cedar diagonal (#3a1a0a to #2a1409), very subtle.
- **AssistantMessage = cold**: backgroundColor `#0f1c24` near-opaque (dark) / `#eef5f8` (light), borderColor `#38b6e8` at 1 px with 60% alpha, radius 14, padding 16. A fill vector slice: a thin frost line along the top edge (2 px, #bfefff 40%), and one corner with a tiny thermometer tick mark set (3 short hairlines) as an ornament.
- **ToolUse**: mono, ember text, backgroundColor `#0a1117e6`, radius 6, paddingX 10, a left border feel via fill vector (a 3 px ember bar) so tool calls read as "timer entries".
- No rotation (a clinical protocol is not playful).

## 9. Sound

- **Ambience**: (1) a low noise drone, lowpassed and very quiet: sauna hiss / distant water. (2) A sparse tone scatter: soft high glassy pings every 6-14 s, like ice cubes knocking. (3) Optional: a very slow breath-like swell, noise with a filter sweep on about a 6 s period to echo scene 1's breathing. Reverb about 0.3 (tiled room).
- **Cues**: `send` = a short breath-in noise swoosh. `tool` = a tiny tick (stopwatch), very short and soft. `done` = a clear glass/ice "tink", two partials with a quick decay. `error` = a dull wooden knock (low tone, fast decay; the sauna bench). `compact` = a water-slosh noise burst. `ask` = a soft two-note rising tone. `click` = a pitch row of ice tinks, left to right.
- Keep everything below the speech band and quiet; nothing should sound like a system chime.

## 10. Avoid

- Snowflakes, Christmas, winter-landscape tropes, and the flat orange wall from the sketch.
- Brand gear (no Plunge, Sunlighten or Oura logos, no Huberman likeness or name, no Wim Hof likeness). The man is anonymous, seen from behind.
- Flashing: no LED blinking, no HR dot pulsing fast, no strobe on the scene 5 to 6 grade swing (keep it at 3 s or more). Ripples and ticks stay small and low-contrast.
- Gore or medical-alarm red over large areas. The red-light scene stays maroon, not alarm red, and peaks at most once per loop.
- Anything in the chat center or the message band. HUD lines stay hairline and faint there.
- SVG filters for blur and glow (cost, plus the risk of being held still); use radial gradients instead. Stay under about 55k chars total (budget: about 12k figures, 8k ice and stones, 10k HUD and paths for text, 10k CSS).
- Text in the scene as `<text>` (no embedded fonts, and the generic font varies); draw "3 °C", "02:47" and "57 / 11" as paths.
