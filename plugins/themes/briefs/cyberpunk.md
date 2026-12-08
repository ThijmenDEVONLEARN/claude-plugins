# cyberpunk — design brief (ronde 2, "edit")

## 1. Critique of the current sketch (sketches/cyberpunk.svg, 50,021 chars)

Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-cyberpunk/s500.png, s6000.png, s15000.png, phone.png

- **It reads as a synthwave skyline, not as cyberpunk.** It is a flat, front-on row of boxes on a purple gradient. There is no perspective, no street level, no people and no holograms, and the signs are empty rounded boxes with dashes. Nothing says dense, layered, lived-in city.
- **The windows look like confetti.** Thousands of tiny dots in random cyan, magenta and amber fight each other and give no sense of floors. They probably eat most of the 50k budget too.
- **The cars are tiny beans.** About 60 px wide, with no silhouette or headlight beam, so they read as UFOs.
- **The reflection is too literal.** A mirrored copy of the skyline gets cut off by a hard horizon line at y=650. The puddle streaks are thin horizontal lines with no ripples.
- **The rain is uniform.** Two layers with the same angle and weight, and no near/far depth, so it looks like screen noise. Repeating every 0.9-1.3 s is fine for motion but not for mood.
- **There is no camera and no story.** Everything pulses in place, so it doesn't feel like an "edit".
- **Phone crop:** an empty sky above, and the buildings fall straight into the message-box zone.
- **What works:** the dark top centre, the cyan/magenta/amber triad, slow sign breathing and no flashing. Keep all of these.

## 2. Research takeaways

- Strong neon-rain images use **deep one- or two-point perspective**: a canyon street whose vanishing point sits *in* the signs, with dark shapes framing the edges. Neon colour alone is not enough without a subject or story ([Skylum, cyberpunk aesthetic](https://blog.skylum.com/cyberpunk-aesthetic/); [Creative Bloq, moody cyberpunk scene](https://www.creativebloq.com/art/digital-art/how-to-make-a-moody-cyberpunk-scene-in-photoshop)).
- **Keep most of the frame dark** and choose which highlights matter. Fog separates depth layers, and wet ground doubles every light ([Skylum](https://blog.skylum.com/cyberpunk-aesthetic/)).
- The recurring hero motif is the **lone figure in the rainy alley**: back to camera, under an umbrella, small against the signs ([Lone Detective in a Neon Rainy Alley](https://www.piclumen.com/explore/69797db1d0ac491f29bc93ec/); [Neon rain solitude live wallpaper](https://wallpapers.com/live-wallpaper/neon-rain-solitude-0144a96bf874014d/)).
- **Edit grammar:** push-in keyframes, mirrored pans, speed ramps, puddle-reflection shots, and chromatic-aberration or slice-glitch accents between cuts. Teal and pink against a warm accent is the standard grade ([Filmora, cyberpunk filter](https://filmora.wondershare.com/customize-video/cyberpunk-filter.html); [Filmora, city alley night](https://filmora.wondershare.com/video-creative-tips/city-alley-night-cinematic-filter.html); [Filmora, rainy-day looks](https://filmora.wondershare.com/video-creative-tips/tiktok-rainy-day-luts-moody-look.html)).
- Looping live wallpapers are short seamless parallax loops. We go longer, at 36 s, but the parallax-layer idea carries over directly.

## 3. Concept

**"Last train's gone."** A 36-second night walk through a rain-soaked megacity canyon. The camera starts high among the towers and holograms, drops down to the street with its steaming food stalls, gets buzzed by a flying car, finds a lone figure in a long coat under an umbrella, dips into a puddle where the city hangs upside down, and cranes back up to where it started. It is calm and wet, a bit dangerous, and never loud.

Signs are **invented glyphs**: blocky, stroke-based characters that *feel* like kanji or hangul but aren't any real script, set in vertical stacks. No real words, brands, logos, game or film references.

**Layout rule for every scene:** the subject lives in the outer columns, x 0-420 and x 1180-1600. The centre column, x 480-1120 and y 120-720, stays dim (fog or dark facade with only sparse lights). Nothing bright sits below y 760 in the middle 60% (the message box). Rain can cross everything at about 0.25 opacity.

## 4. Storyboard — 36 s seamless loop, 6 scenes

One master timeline of 36 s. Each scene is a `<g class="sc sN">` with an opacity keyframe on the shared 36 s clock (offset with `animation-delay`) and a "camera" transform on an inner `<g class="cam">`. Crossfades last 1.2 s, and the glitch wipes are a single slow event. Use `transform-box: fill-box` and `transform-origin` per camera group.

| # | Time | Shot / composition | Camera move | Motion inside | Out-transition |
|---|------|--------------------|-------------|---------------|----------------|
| 1 | 0-6 s | **Canyon from above.** Two-point perspective up a street canyon. Tower walls frame left and right and converge to a vanishing point at about (800, 260) in thick fog. A tall vertical holo-sign glyph stack hangs on the right wall, a horizontal billboard on the left. Two lanes of flying cars run as streaks along the canyon toward the vanishing point. | Slow push-in, scale 1.00 to 1.07, origin at the vanishing point | Car streaks slide toward the vanishing point (`<use>` of one car, 3 sizes). Signs breathe at 0.6-1.0 opacity over 6-9 s. | Crossfade plus tilt down (scene 2 starts at translateY -60 and settles at 0) |
| 2 | 6-12 s | **Street level, vendors.** Eye-level side street. Left: a stack of 3 food stalls with amber-lit awnings, steam plumes and hanging paper-lantern shapes. Right: a vertical glyph sign in magenta, AC units, cables crossing overhead. Centre: dark wet road receding into fog. | Lateral truck left to right, translateX 0 to -70 | Steam rises (3 blurred paths, translateY plus fade, 5-7 s). Awning lights breathe. A cable sags slightly (rotate ±0.5°). | **Light sweep:** a soft white-cyan diagonal band (opacity ≤0.18) crosses left to right over 1.6 s, scene 3 fades in under it |
| 3 | 12-18 s | **Flyby.** Same street but higher. A large flying car (Blender model, 3/4 front view, about 420 px) glides in from the right edge, banks slightly and exits at the left above the stalls. Headlight cone on the rain, under-glow reflected on the road. | Slight follow-pan, translateX +40, plus scale 1.00 to 1.03 | Car path takes 4.5 s, eased. Headlight cone is a gradient path that moves with it. Rain near the car is lit (one rain tile tinted cyan, clipped to the cone). | **Chromatic split:** cyan and magenta copies of the car silhouette offset ±6 px and fade to 0 over 0.8 s, one event only. Crossfade to 4 |
| 4 | 18-24 s | **The figure.** Hero shot. A lone figure in a trench coat under a dark umbrella, back three-quarters to camera, standing at **left third** (x about 230-380, feet at y about 700, height about 330). Behind: a glyph sign in cyan on the right wall, a small hologram (a slowly rotating abstract wireframe shape, not a logo) floating at upper right. Puddle reflection under the figure. | Slow dolly-in, scale 1.00 to 1.06, origin at the figure | Rain drips off umbrella rim (5 short drops on a 2 s loop). The coat hem sways (skewX ±1°, 6 s). The hologram rotates (scaleX 1 to -1 to 1 over 12 s, shimmer opacity 0.5-0.8). | Crossfade plus tilt down into the reflection |
| 5 | 24-30 s | **Puddle world.** Low angle on the wet ground. The top 40% is a dark kerb and the figure's boots and coat hem. The lower area is the city reflected upside down, wavy, with the glyph signs and a car streak reversed. | Slow pan up, translateY 0 to -40 | Ripple rings expand and fade (ellipses, scale 0.2 to 1, 2.5-3.5 s, 4 rings staggered so no spot pulses >1/s). The reflection wobbles (skewX ±0.6°, 7 s). | **Slice glitch:** 4 horizontal bands of scene 6 slide in from ±80 px to 0 over 1.2 s (a single, eased event, not a flicker) |
| 6 | 30-36 s | **Crane up.** Starts as a tighter version of the scene 1 canyon, pulled back. The figure is a tiny silhouette at the bottom-left street level, and the canyon walls rise. | Crane up and pull back, translateY +80 to 0 and scale 1.10 to 1.00, ending on **the exact first frame of scene 1** | Car streaks resume. Signs breathe. | Hard match to scene 1 (identical framing, so the loop is seamless) |

**Always-on layers** (outside the scenes, so they never cut): far rain (thin, 0.15 opacity, 2.4 s loop), near rain (thicker, 0.25 opacity, 1.6 s loop, steeper angle), fog band drifting (40 s alternate), and a very faint vignette.

**Reduced motion / resting state:** in the plain markup, scene 4 (the figure) has `opacity="1"` and every other scene has `opacity="0"`. Cameras rest at the identity transform, and rain rests at its normal offset. The still frame is the hero shot.

**Flash safety:** no element changes opacity faster than one cycle per 2 s except the rain, which is translation, not brightness. Sweeps and glitches are single eased events. Signs never blink on or off; they breathe between 0.6 and 1.0.

## 5. Blender models (bpy 5.3, headless) and lighting

Render each model as **flat posterized layers** for potrace. Use Workbench or EEVEE with emission and shadeless object colours, a 3-5 tone ramp per model, and an orthographic or fixed perspective camera matching the shot. Then trace each tone to one path with potracer, simplify with alphamax about 1.0 and opttolerance 0.4, and round coordinates to integers.

1. **City block in perspective** (scenes 1, 6 and the scene 5 reflection)
   - Two facing rows of 5-7 towers: boxes with setbacks, balconies (array modifier), vertical fins, walkway bridges between the rows, rooftop antennae and water tanks, and AC-unit clusters.
   - Camera: 24 mm, placed low in the canyon looking up and down the street to give two-point convergence. Render once, and reuse it flipped for scene 6 and mirrored for scene 5.
   - Output layers: facade silhouette (2 tones), lit-window mask (one colour, as a **pattern fill** clipped to facades, not individual rects), and sign panel quads (plain rectangles, glyphs added in SVG).
   - Street-level variant for scenes 2-3: same kit, camera at 1.6 m, stall boxes with sloped awnings, lantern spheres and cable curves (bezier, bevel 0).
2. **Flying car**
   - A low wedge sedan with no wheels, four ducted-fan pods, a wraparound light bar front and rear, and a canopy glass.
   - Two renders: 3/4 front at about 25° bank (scene 3 hero) and side profile (streaks in scenes 1 and 6, reused via `<use>` at 3 scales).
   - Tones: body dark, body rim (cyan on top edges), glass, light bar, under-glow.
3. **Figure with umbrella**
   - A low-poly human in a knee-length trench coat (cloth sim, or a sculpted flare at the hem), collar up, hands in pockets or one hand on the umbrella shaft.
   - Umbrella: an 8-rib canopy, slightly tilted toward camera-right. Pose: back three-quarters, weight on one leg.
   - Tones: silhouette (near-black #0a0716), cyan rim light on the left contour, magenta rim on the right, umbrella top catching a faint highlight. Render a second pass of the silhouette flipped and squashed for the puddle reflection.
4. **Hologram:** an icosphere wireframe, or a stylised fish-like ribbon from twisted curves, rendered as line art (Freestyle). Use a **simple non-trademark shape**.

**Lighting rig** (shared): no sun. Key light is the sign emission (cyan area light on screen-right, magenta on screen-left), plus an amber area light from the stall awnings in street shots and a faint cool fill from the sky (#1a1446). Use strong rim lighting so silhouettes separate from fog. Wet-ground reflection is faked in SVG (a flipped group, blurred, at 0.35 opacity, with a gradient mask).

## 6. Budget (target ≤ 48,000 chars total, current is 50,021)

| Part | Budget |
|------|--------|
| CSS (timeline, cameras, rain, ripples) | ~6k |
| Canyon city layers (2 tones + bridges) | ~10k |
| Street plus stalls plus cables | ~8k |
| Car, 2 views (reused with `<use>`) | ~4k |
| Figure plus reflection (`<use>` with transform) | ~3.5k |
| Glyph set: 10 `<symbol>`s, composed into signs with `<use>` | ~3k |
| Window pattern(s), rain patterns, gradients, filters | ~3k |
| Hologram, ripples, steam, fog, sweep, glitch bands | ~4k |
| Headroom | ~6k |

Rules: reuse geometry through `<use>`. Use one `feGaussianBlur` glow filter, applied to groups and not per element (≤4 filters total). Keep integer coordinates. Kill the per-dot windows. Stay well clear of 256 clips, masks and patterns combined.

## 7. Palette (makeColors)

Scene colours: night #06041a to #120a33, cyan neon #19e3ff, magenta neon #ff2bd0, amber stall #ffb03a, acid green accent #5cff9d (one small sign only), fog #2a1f5a.

```ts
roles: { accent: '#19d9f0', danger: '#ff3d6e', success: '#34e0a1', warning: '#ffb23f', pro: '#c26bff' }
dark: { gray: { anchors: {
  'surface-0': '#08061a', 'surface-1': '#0e0b26', 'surface-2': '#151132', 'surface-3': '#1a1539',
  'text-primary': '#ecf3ff', 'text-secondary': '#c3c8ea', 'text-muted': '#9c9ccb' } },
  git: { added: '#34e0a1', removed: '#ff3d6e', modified: '#19d9f0', merged: '#c26bff', conflicting: '#ff2bd0' } }
light: { gray: { anchors: {   // "grey dawn in the smog"
  'surface-0': '#e4e1ee', 'surface-1': '#edeaf4', 'surface-2': '#f6f4fa', 'surface-3': '#f6f4fa',
  'text-primary': '#15112a', 'text-secondary': '#3c3558', 'text-muted': '#565074' } },
  roles: { accent: '#00809a', pro: '#9a2fc4' } }
codeTheme: { dark: 'tokyo-night' (if available, else leave default) }
```

Dark is the primary mode. Light is a real second version, the same city at grey dawn: in the scene, `@media (prefers-color-scheme: light)` swaps only the sky, fog and facade fills (about 6 CSS custom-property values) to smoggy lavender-grey, and the neon drops to 0.7. Do not invert it.

## 8. Type

| Part | family | weight | letterSpacing | size / lineHeight | colour |
|------|--------|--------|---------------|-------------------|--------|
| Text | `sans` | regular | 0.2 | 15 / 24 | text-primary |
| Heading | `mono` | bold | 2 | 18 / 26 | accent cyan (#19d9f0 dark, #00809a light) |
| UserMessage | `code` | medium | 0.4 | 15 / 23 | text-primary |
| AssistantMessage | `sans` | regular | 0.2 | 15 / 24 | text-primary |
| ToolUse | `code` (colour + family only) | n/a | n/a | n/a | accent cyan |

Mono headings feel like HUD labels, and sans body text stays readable over hours. Don't use mono everywhere: it was too heavy in the sketch.

## 9. Message style

- **AssistantMessage:** `backgroundColor` `#0e0b26f2` (near-solid so text passes 3:1 over any neon). Use a vector `fill` with a **chamfered corner**: the top-right corner is cut at 45° with a 10 pt slice, and a thin cyan tick bar (2 × 18) sits at the top-left. Border is drawn in the path as a 1 pt cyan line at 35% alpha. paddingX 16, paddingY 12, shadow `{ y: 0, blur: 14, color: '#19d9f022' }`.
- **UserMessage:** `backgroundColor` `#1a1539f2`, the same chamfer mirrored to the bottom-left, a magenta tick bar, and `rotate` 0 (no tilting in a HUD look). Radius is implied by the path; no rounded corners.
- **ToolUse:** colour cyan, `backgroundColor` `#08061ad9`, radius 2, paddingX 8, a 1 pt cyan border at 30% alpha.
- **Light mode:** set `bg-user-message` / `bg-assistant-message` via `colors.inputs.light` to `#f6f4fa` / `#edeaf4`, and use a teal tick instead of glow.
- Verify the 3:1 rule in both modes, and check with a long code block at a large text size.

## 10. Sound (ThemeSound)

- **Ambience**
  - Drone 1: pink-noise "rain", low-passed at about 1.8 kHz, gain about 0.18, slow amplitude wobble (0.05 Hz).
  - Drone 2: a sub hum, sine at 49 Hz plus a quiet detuned 98 Hz, gain about 0.06 (city transformer).
  - Scatter: distant car pass, band-passed noise swelling over 1.5 s, every 18-35 s, gain about 0.05.
  - Scatter: a soft two-note "sign" blip (sine, A5 then E5, 60 ms each), every 25-45 s, gain about 0.03.
- **Cues**
  - send: short rising saw blip through a low-pass (120 ms)
  - tool: tiny relay click
  - compact: a down-swept filtered noise "hiss" (300 ms)
  - done: soft two-note chime, E5 then B5, sine with a little delay
  - ask: low two-tone question (A3 then C4)
  - error: a detuned square buzz falling a minor third, kept short and quiet
  - click: faint tick
- Keep everything quiet and sparse, and don't imitate system chimes.

## 11. Avoid

- Any logos, brand names, real words in signs, real kanji or hangul, or references to games or films (no recognisable vehicle, character, coat-and-gun pose or yellow-black UI tropes).
- Blinking or flickering neon. Glitch "stutter" loops. Any area pulsing faster than once every 2 s. Big full-screen brightness swings during crossfades: cross through dark, never through white.
- Confetti windows (random multicolour dots). Use one window pattern per facade tone.
- A bright subject in the centre column or the bottom-centre message zone. The figure belongs at the left third, signs at the edges.
- A flat front-on skyline. Every city shot needs perspective depth and fog layers.
- Pure #000 or #fff. Purple-on-purple low contrast for text. Mono for body text.
- Embedded fonts, images or `<text>` glyphs (draw glyphs as paths), CDATA, or comments containing `<`, `--`, `href`, `word(` or `@`.
- Going over about 50k chars. Use `<use>` reuse first, and cut detail in the centre column before cutting the hero.
