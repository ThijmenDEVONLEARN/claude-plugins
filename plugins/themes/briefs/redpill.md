# redpill: design brief (round 2, "edit")

## 1. The current sketch, honestly

Screenshots: `/tmp/claude-0/s/043917509924/scratchpad/r-redpill/s_1600_8000.png` (desktop) and `s_430_1000.png` (phone).

What works
- Red-on-near-black reads as "redpill" at a glance, and the glossy capsule with the red half and the pale half is clean.
- Glyph columns have a bright head and a fading trail, which is the core of the digital-rain look. Motion is slow and calm.

What doesn't
- It's one object floating in a void. Nothing says choice: there's no blue capsule, no hand, no mirror, no rabbit hole. Without the choice it reads as a pharmacy ad with Matrix wallpaper.
- There's no edit. One pose spins for 48 s. No camera, no cuts, no story beat.
- On a phone the capsule falls out of the crop (it sits at x≈1230 of 1600, and slice cuts it away) and the frame is just faint rain. The root has fixed `width`/`height`, which leaves a white strip under the 900 px height at 430×932. Drop them.
- The scan beam rests at y≈740, right behind the message box.
- The glyphs are a handful of stroked runes repeated in order, so the columns look tiled. The trails are all one red, so the rain has no depth.
- The whole field is uniformly red, so there's nothing to wake up *from*. The red has no meaning.

Keep: the capsule gradients, the head-bright rain idea, the vignette and scanline pattern. Throw away the composition.

## 2. What redpill edits do (research notes)

- Fan "wake up" edits cut on beats between digital rain, a close-up of an offered hand, a sunglasses or mirror reflection, and a fall or tunnel. Typical overlays are grain, scanlines, RGB split on cuts, slow push-ins and a light leak or sweep (phonk/glitchcore grammar; see sources).
- The canonical rain grammar (analysis by Carl Newton, Rezmason's matrix project): columns run at different speeds, the leading glyph is near-white with glow, the trail fades over about 20 glyphs, and glyphs mutate in place while the column falls. Mirrored half-width katakana and digits were chosen so it doesn't read as real code. **Ours:** invent our own glyph set (angular stroked marks, half-width) and never use katakana strings copied from the film.
- The emotional arc is cold, uniform simulation, then a choice, then a fall, then waking. The palette shift (cold blue-green rain to warm red) is the cheapest way to tell that story without a face.

Sources: [Digital rain (Wikipedia)](https://en.wikipedia.org/wiki/Digital_rain), [Analysis of the digital rain](https://carlnewton.github.io/digital-rain-analysis), [Rezmason/matrix](https://github.com/Rezmason/matrix/blob/master/README.md), [No Film School on the rain's origin](https://nofilmschool.com/matrix-digital-rain-origin), [Glitch art and TikTok (Polyester)](https://www.polyesterzine.com/features/glitch-art-digital-decay-and-why-tiktok-is-celebrating-imperfect-technology), [Glitchcore as a TikTok aesthetic](https://www.yahoo.com/entertainment/glitchcore-tiktok-aesthetic-microgenre-latest-215637109.html).

## 3. Concept

**"Choose, fall, wake."** A 36 s loop told entirely with objects and no faces. Cold blue-teal rain (the simulation) gives way to an open palm holding two capsules, red and blue. The camera chooses red: it pushes into the red capsule, goes through a sunglasses reflection, and drops down a rabbit-hole tunnel of rain. It lands in a warm red room where the rain now falls red, and then the red rain cools back to blue-teal and the loop starts over. The temperature of the rain is the narrative. Red means awake.

Placement rule for every scene: the subject lives in the **right third** (x 1080–1500, y 120–560). The left and center stay darker for the chat, and nothing bright goes below y≈640. A nested `<svg preserveAspectRatio="xMaxYMid meet">` pins the subject group so phones keep it (they crop to the right edge, x≈1100–1600). Rain is full-bleed in the root and may be cropped.

## 4. Storyboard (36 s, seamless)

One master clock: every scene group uses `animation: 36s linear infinite` with keyframes in percent, so all parts stay in phase forever. 1 s ≈ 2.78 %. Crossfades are opacity ramps of 1.2–1.8 s, and nothing alternates faster than once per 6 s.

| # | Time | Scene | Composition | Motion / camera | Out-transition |
|---|---|---|---|---|---|
| 1 | 0–7 s | **Simulation** | Full-bleed rain in cold teal (`#2fd2c0` heads, `#0d3b40` trails) over `#05080a`. In the right third, a faint vertical "mirror" pane (a tall rounded rect with a gradient sheen) reflects a slower, mirrored copy of the rain. | Slow push-in of the whole rain group (scale 1.00→1.06 from origin 1300 340). The sheen sweeps across the mirror once (7 s). | The mirror pane brightens to 0.6 opacity, then a 1.5 s crossfade to the hand. A red/teal chromatic offset (two copies at ±3 px, opacity 0.25) appears for 1.5 s only. |
| 2 | 7–15 s | **The offer** | Blender open palm, seen slightly from below, fingers loose, at x 1120–1480, y 180–520. Two glossy capsules lie on it: blue on the left, red on the right. Rain is dimmed to 35 % behind it. | Camera slow dolly-in plus a 2° roll (scale 1→1.12, rotate -1°→1°). The capsules bob ±4 px on separate 8 s/9 s phases. One soft specular light sweep crosses both capsules (a 4 s linear gradient bar, opacity 0.35). | The camera pushes onto the red capsule (scale to 1.6 centered on the red capsule, 1.8 s ease-in). The blue capsule and the palm fade out, and the red fills the right third. |
| 3 | 15–21 s | **Reflection** | Close-up of a pair of round, frameless dark sunglass lenses (no face, no frame logo, just two lenses and a bridge, floating). Each lens reflects a tiny palm with **only the red capsule** (left lens) and the rain (right lens). The rain behind is starting to warm, interpolating teal→magenta. | Lateral pan right→left by 60 px over 6 s. The reflections drift opposite (parallax 20 px). A slow chromatic split stays at ±2 px. | Iris wipe: the left lens scales up (1→4 over 1.6 s) until its dark glass fills the frame, and we're "inside" the lens. |
| 4 | 21–28 s | **Rabbit hole** | Blender tunnel: 10–12 concentric, slightly off-axis rings of rain glyph walls receding to a vanishing point at (1290, 330). Rain now runs *radially* inward along the walls in warm red (`#ff3b4a` heads). | Fall: each ring scales 0.4→2.4 and fades in, then out, staggered so it loops inside the scene (7 s / 6 rings = 1.17 s offset, each ring passing a point roughly once per 7 s, which is far under 3 Hz). The whole tunnel rotates 0→12°. | The tunnel center brightens to a warm white-pink disk (max opacity 0.5), and a 1.8 s crossfade to the room. No white flash. |
| 5 | 28–36 s | **Awake** | Dark warm red room: full-bleed rain now red (`#ff4655` heads, `#4a0b12` trails). In the right third, a single red capsule rests upright on a thin reflective floor line at y≈560 with a soft halo, and its reflection sits beneath. | Very slow pull-back (scale 1.08→1.00). The halo breathes once (opacity 0.35→0.55→0.35 across 8 s). From 32 s the rain hue eases red→teal (the colors of the head and trail fills are interpolated in keyframes). | At 34.5–36 s the capsule and floor fade out and the mirror pane from scene 1 fades in, so frame 36 = frame 0. |

Loop check: scene 1's first keyframe and scene 5's last keyframe must be identical (rain teal, mirror at rest opacity 0.25, camera scale 1.00).

Rain implementation (the backbone of every scene): about 26 columns, each a `<g>` with 14–22 glyphs as `<use>` of about 10 symbol glyphs, stroked, with `fill="none"`. The head glyph is `#e9fffb` (teal phase) or `#ffe3e0` (red phase), and the trail stops step down in opacity. Fall durations vary from 9 to 24 s per column, with each column's duration a divisor of 36 s (9, 12, 18, 36) so the loop stays seamless. Color temperature: put the rain in two stacked layers, teal and red, and crossfade the layers' opacity on the 36 s clock instead of animating fill on hundreds of nodes. Mutation: 4–6 columns swap one glyph via a 2-state opacity toggle every 4–6 s (well under 3 Hz).

Reduced-motion resting state (plain markup): scene 2 composition. The palm and both capsules are visible, rain at 35 %, teal and red rain layers both at 0.5 so it reads as "the moment of choice". All other scene groups are at opacity 0.

## 5. Blender models (headless bpy → silhouette layers → potrace)

Render each model orthographic or 50 mm, 1600×900, in transparent film. Then split it into 3–5 flat tonal layers (shadow, mid, key, specular) by luminance threshold and potrace each one to a path. Keep every model under ~6 k chars of path data.

1. **Open palm with two capsules.** A low-poly stylised hand (start from a box, subdivide 2, sculpt with proportional edit; no scanned or downloaded hands). Palm up, fingers slightly curled, thumb relaxed, wrist cut off by the frame edge to the right (no sleeve, no skin texture). Material: neutral warm gray `#c9b2ab`, roughness 0.6. **Capsules:** UV-sphere-capped cylinders (length 2.6, radius 0.5), two-tone. Red cap `#d0121f` + `#ff5a55` highlight with clearcoat 1, roughness 0.15. Blue cap `#1a4fd8` + `#7aa4ff`. Both have a pale `#efe3df` other half. Export the capsules as separate layers so they can bob and be targeted by the push-in.
2. **Sunglasses reflection.** Two round lenses (thin torus rims, radius 1, no brand shapes) and a thin bridge, with no face. The glass is principled with metallic 0.9, roughness 0.05, near black `#0a0a10`. Render the reflection separately: a small render of the palm + red capsule mapped onto a sphere-cap mirror, which gives fisheye distortion. Potrace it into 3 layers clipped by a circle clipPath per lens.
3. **Rabbit-hole tunnel.** A tube (40 segments, length 30) with a slight S-curve. Camera inside looking down its axis, the vanishing point offset up-right. Render just the ring edges (Freestyle lines or emissive edge loops) as 10–12 ellipses at depth, then trace each ring once and reuse it with `<use>` + scale in SVG. Ring stroke `#ff3b4a` → `#5a0a12` by depth. Glyph walls are SVG `<use>` glyphs placed along each ring, not traced.

Lighting (all models): key light warm red-pink area light from upper right (`#ff6a70`, 600 W), cool teal rim from the left (`#3fe0d0`, 250 W) to sell the two worlds, and a weak fill from below (`#2a0a10`). World black. In scene 2 the rim is teal-dominant. Scenes 4–5 use key only.

## 6. Palette

Dark is primary, and light is "lab paper" (the white room before the fall). Checked with `makeColors`: no "Desktop won't paint" lines, only the design system's own sub-bar warnings.

```ts
makeColors({
  label: 'Redpill',
  roles: { accent: '#e8283a', danger: '#ff4a3d', success: '#2fd28a', warning: '#f0a531', pro: '#4f8dff' },
  light: { gray: { anchors: {
    'surface-0': '#efe3e1', 'surface-1': '#f5ebe9', 'surface-2': '#fbf4f2',
    'text-primary': '#24090c', 'text-secondary': '#4e2629', 'text-muted': '#6c4245' } } },
  dark: { gray: { anchors: {
    'surface-0': '#0a0507', 'surface-1': '#12080b', 'surface-2': '#1a0c10', 'surface-3': '#211015',
    'text-primary': '#f7e8e6', 'text-secondary': '#d9bcb9', 'text-muted': '#ad8f8d' } } },
})
```

Roles: accent is the red pill. `pro` is the blue pill (literals in code show blue, a quiet nod to the other choice). `success` stays green with a slight teal lean, toward the simulation rain.

Scene colors: void `#05080a`/`#0a0507`, teal rain `#2fd2c0` / `#0d3b40`, red rain `#ff4655` / `#4a0b12`, heads `#e9fffb` / `#ffe3e0`, capsule red `#d0121f`, capsule blue `#1a4fd8`. Light mode: the scene stays dark (it's a window into the rain) but wear a `glass` of `{ blur: 0, tint: '#efe3e1', opacity: 0.18 }` only if testing shows the light UI clashing. Otherwise leave it as is.

## 7. Type

Terminal-honest, slightly wide-tracked mono, with headings in sans caps-feel spacing like a system message.

| Part | fontFamily | fontWeight | letterSpacing | fontSize / lineHeight |
|---|---|---|---|---|
| Text | `['mono']` | regular | 0.3 | 14 / 22 |
| Heading | `['sans']` | bold | 2 | 18 / 26 |
| UserMessage | `['mono']` | medium | 0.6 | 14 / 22 |
| AssistantMessage | `['mono']` | regular | 0.3 | 14 / 22 |
| ToolUse | `['code']` | (n/a) | (n/a) | color `#ff7a84` (dark) |

## 8. Message style

- **UserMessage**: you, the one choosing. `backgroundColor: '#1c070b'`, `borderColor: '#e8283a'`, `borderWidth: 1`, `radius: [14, 14, 4, 14]` (capsule-ish, one sharp corner), `paddingX: 16`, `paddingY: 10`, `shadow: { x: 0, y: 0, blur: 14, color: '#e8283a33' }`. Optional vector fill: a capsule slice, with a 2 px red seam line across the right end at 70 % width, tinted `#e8283a55`.
- **AssistantMessage**: terminal pane. `backgroundColor: '#0d0709f2'` (near-solid for contrast), `radius: 2`, `padding: 16`, `borderColor: '#2b1217'`, `borderWidth: 1`, and a vector fill with a 1 px teal-to-red top hairline (`#2fd2c0` → `#e8283a`, opacity 0.6). That hairline is the only place both worlds meet in the UI.
- **ToolUse**: `color: '#ff7a84'`, `backgroundColor: '#140609e6'`, `radius: 2`, `paddingX: 8`, `borderColor: '#3a1219'`, `borderWidth: 1`.
- Light mode: put the mode-aware colors in `colors.inputs` (`bg-user-message` `#fbe9e8`, `text-user-message` `#24090c`, `bg-assistant-message` `#fbf4f2`, `text-assistant-message` `#24090c`), and let the style rules name `surface-1` and `text-primary` instead of the raw darks where possible.
- No rotate. It's a terminal.

## 9. Sound

- **Ambience**: a drone at 55 Hz sine, very low, with a 82.4 Hz (fifth) layer at -10 dB and a slow 0.05 Hz filter sweep (the hum of the room). A scatter of soft high "data" ticks: band-passed noise blips around 3–5 kHz, 0.6 per second, random pan, very quiet. Optional second scatter: rare (one per 20 s) low glassy pings at 660 Hz, like a capsule tapping a palm.
- **Cues**: `send` = short falling sine blip 880→440 Hz, 90 ms. `tool` = dry tick. `done` = soft two-note rising "wake" (A3→E4), 300 ms with a gentle release. `ask` = single mid ping. `error` = muffled low thud at 70 Hz. `compact` = short downward noise whoosh (the fall). `click` = tiny dry tick. Everything quiet, no chimes that mimic the OS.

## 10. Avoid

- No movie stills, title fonts, logos, actor likenesses, leather coats, trench silhouettes, or faces of any kind (the sunglasses float alone). No copied katakana strings. Use invented glyphs.
- No "redpill" ideology text, slogans or manosphere references. The theme is about waking up from a simulation, nothing more.
- No green-on-black Matrix default. The rain is teal (simulation) or red (awake).
- No white flash at any transition. The tunnel's exit peaks at 0.5 opacity pink. Chromatic offsets only during crossfades, with opacity ≤0.25 and amplitude ≤3 px.
- No bright element below y≈640 or in the center column (x 450–1100, y 200–640). Remove the old scan beam at y 740.
- No fixed `width`/`height` on the root svg. No per-node fill animation on hundreds of glyphs. Crossfade the two rain layers instead.
- Keep it under ~55 k chars: trace models into few layers, and reuse glyphs and rings via `<use>`.
