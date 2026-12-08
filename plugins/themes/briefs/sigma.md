# sigma: design brief (ronde 2)

## Critique of the sketch (sketches/sigma.svg)
Screenshot: /tmp/claude-0/s/043917509924/scratchpad/r-sigma/s6000.png
- It reads as a "wolf at night" kids' illustration, not as sigma. The wolf is a stiff, flat polygon (fox/dog proportions, stick legs, cut-paper tail) with a puff of breath, and it doesn't howl.
- The core sigma icon is missing: no man in a suit and no city. Without those it's a nature scene.
- The grade is wrong. It's saturated navy with a cyan aurora, while sigma edits are near-monochrome, crushed blacks and hard highlights, with at most one cold or crimson accent. The aurora pushes it toward fantasy or a wallpaper app.
- The moon is a cartoon (flat grey crater discs), and a semi-transparent grey cloud is laid *over* it, so it looks like a rendering bug.
- Motion is ambient drift (clouds, twinkle), with no camera, no cuts and no "edit" feel. Nothing slow-motion, no zoom, no grain.
- Keep: the moon upper right, a subject on the left third, a clear centre and foot, and the low budget (12.6k).

## Research notes
- Sigma or phonk edits: slowed clips + Brazilian or drift phonk, labelled as a "sigma moment". The look comes from speed ramps (slow motion then a snap), grain or VHS texture, glow, and black-and-white or desaturated grading. ([KYM sigma male](https://knowyourmeme.com/editorials/what-makes-a-sigma-male-the-internet-slang-term-trend-and-memes-explained), [meme.com](https://meme.com/memes/american-psycho), [CapCut phonk templates](https://pippit.capcut.com/templates/phonk-sigma-male-template))
- Bateman iconography (suit, slicked hair, the composed stare, morning routine) is the visual shorthand ([KYM American Psycho](https://knowyourmeme.com/memes/american-psycho-patrick-bateman)), and red "lightning eyes" is the meme sting ([KYM lightning eyes](https://knowyourmeme.com/memes/patrick-bateman-and-joker-lightning-eyes)). We use the *silhouette* only: no face, no actor likeness, no film stills, no business-card replica, no axe or raincoat.
- The lone or sitting wolf at night is the meme's mascot ([KYM sitting wolf](https://knowyourmeme.com/memes/emo-wolf-lobos-con-frases-sitting-wolf)).
- City grade: "urban desaturated": pull the cool saturation down and keep a little warmth in the lights ([photoserge](https://www.photoserge.com/blog/cinematic-cityscape-photography-lightroom-technique)).
- By 2024 the genre was also ironic ("Those who know"). A touch of deadpan self-awareness is fine, but the art itself plays it straight and cool.

## Concept
**"Night shift."** A 36-second black-and-white phonk edit, minus the music video's speed. A man in a sharp suit walks alone through a rain-dark city, fixes his tie, and stands at a rooftop edge. Across the skyline a wolf answers the moon. The man and the wolf are never in the same frame except once, as a double exposure. Everything is graphite and silver, with rim light on the shoulders and the wolf's fur. The one accent is a thin cold-steel highlight, and a single slow crimson glint in the man's shadowed eye line appears once per loop (the "lightning eyes" nod, as a soft 2 s glow, never a flash).

The grade is monochrome with crushed blacks (#050607), mids in cool graphite, highlights in silver (#dfe5ea), and city window lights the only warm note (#c9a46a at 40% opacity, a few dozen tiny rects). Film grain comes from a static `feTurbulence` layer at 6 to 8% opacity, slowly translated (never re-seeded, since that would flicker). A soft vignette sits over everything.

## Layout rules (all scenes)
- viewBox 0 0 1600 900, slice. Subject lives in the **left third (x 60–520)** or the **right third (x 1080–1540)**. The band x 560–1040 stays sky or soft bokeh.
- Foot: y > 700 is dark ground, rooftop parapet or street. No subject detail there; it sits under the message box.
- Scenes are `<g class="s1">…<g class="s6">`, stacked, each with its own camera group `<g class="cam">` for transforms. The opacity keyframes of each scene share one 36 s timeline (`animation: 36s linear infinite`, offset by `animation-delay`).
- Reduced motion resting frame: **scene 5** (man at the rooftop edge, back to camera, wolf double exposure faint in the moon) is the plain-markup state at opacity 1. Every other scene has opacity 0 in markup.

## Storyboard (36 s seamless loop)
| # | Time | Shot | Composition | Motion / camera | Out-transition |
|---|------|------|-------------|-----------------|----------------|
| 1 | 0–6 s | **Skyline, rain** | Wide night skyline (3 parallax layers of towers, lit window grid) along y 380–700. Moon upper right behind thin haze, big, soft-edged with no craters (a subtle radial gradient only). Thin diagonal rain streaks. | Slow push-in, scale 1.00 to 1.06 from origin 70% 40%. Layers parallax (back 0.4x, front 1x). Rain translates diagonally. A few windows fade on or off over 4–8 s each. | Crossfade 1.2 s |
| 2 | 6–12 s | **The walk (slow-mo)** | Full-figure suited man, side profile, walking left to right in the left third (feet at y ≈ 690, head at y ≈ 300). Street lamps pass behind, bokeh circles in the centre band. Wet-pavement reflection: a flipped, blurred copy of the figure at 25%. | Walk cycle at slow-motion pace: 8 Blender frames swapped by `steps()` over 2.4 s per cycle (≈3.3 poses/s, which is shape change, not luminance flashing). Background pans right to left, translateX 0 to −220. Camera drifts 1.00 to 1.04. | Light-sweep wipe: a soft silver diagonal bar (20% opacity, 300 px wide, blurred) crosses the frame over 1.6 s, and the scene swaps under it |
| 3 | 12–18 s | **Tie adjust** | Waist-up silhouette, three-quarter back or profile with no face detail, right third. Hand at the collar knot. Strong rim light along the jaw, shoulder and lapel. Out-of-focus city lights behind, left and centre. | Slow zoom 1.00 to 1.14 on the knot (origin ≈ 78% 42%). Hand rises 18 px and settles (2 poses crossfaded over 1.5 s). Slow chromatic split: red and cyan copies of the rim path offset ±4 px, drifting over 6 s. **The crimson glint** blooms in the shadowed eye line at 14–16 s (opacity 0 to 0.8 to 0, 2 s). | Crossfade through black (0.8 s down, 0.8 s up, never faster) |
| 4 | 18–24 s | **The howl** | Realistic wolf, left third, on a rooftop ledge or water tower against the moon. The moon is now big and right of centre-top (x 1100–1450, y 80–430), so the wolf's raised muzzle points up-right toward it. City lights small below. | Wolf head rises from level to the full howl (3 poses crossfaded over 3 s, then held). Breath mist drifts from the muzzle. Fur rim light shimmers slowly (gradient offset). Camera slow tilt up, translateY 0 to +40, with a slight rotate of −0.6°. | Double-exposure dissolve: the wolf silhouette scales up and fades to 0.18 while scene 5 fades in (2 s) |
| 5 | 24–30 s | **Rooftop edge** (rest frame) | The man stands at the parapet, back to camera, hands in pockets, right third (x 1150–1400). The city below fills the bottom-left and centre with low lights. The wolf's head in howl pose remains as a faint double exposure inside the moon disc (upper left of the moon). | Very slow pull-back, 1.08 to 1.00. Jacket hem sways (2° rotate, 6 s ease). Clouds slide across the lower moon (opaque dark cloud shapes *behind* the haze layer, never a grey overlay on the moon). | Crossfade 1.5 s |
| 6 | 30–36 s | **Return to skyline** | The scene 1 skyline, wider (scale 0.96), with a tiny wolf silhouette howling on the far-right rooftop against the moon and the man gone. It ends on exactly scene 1's start frame. | Camera eases 0.96 to 1.00 so the loop lands on scene 1's first frame. Rain continues (shared layer across all scenes). | Seamless into scene 1 |

Global layers above all scenes: grain (static turbulence, translate 0 to (−40, −30) over 9 s, alternate), vignette (radial, still), and a letterbox hint (very subtle 2% darker top and bottom bands). Optional slow "speed-ramp" feel: scenes 2 and 4 use `cubic-bezier(.7,0,.3,1)` on the camera so the move surges and settles, which is the slow-mo edit cadence without cuts.

Flash safety: no scene-to-scene change faster than 0.8 s, the glint is small (<60 px) and runs once per 36 s, window lights fade over ≥4 s, and grain never re-seeds.

## Blender models (bpy 5.3 headless, then potrace)
Render each pose as a **silhouette mask** plus a **rim mask**, and trace both. Use Eevee or Workbench, 800 px tall, transparent film, orthographic or 50 mm.
- Silhouette pass: all materials pure black emission, world transparent, alpha to threshold to potrace, and the path fill #050607.
- Rim pass: one strong back light (area or sun from behind at 150–170°) on a white diffuse material, threshold the top ~8% of luminance, potrace, and fill silver #cfd8e0 (and accent steel #8fa6bd at 60% as a second, wider rim). Stack rim over silhouette.
- Simplify with potrace `alphamax 1.0`, `opttolerance 0.4`, and round coordinates to integers. Budget ≈2.5k chars per pose for the man and ≈3k for the wolf.

**Suited man.** Build it from a vertex skeleton with the **Skin modifier** (pelvis, spine, neck, head, arms, legs), plus a Subdivision modifier at level 1.
- Suit read: broad squared shoulders (scale the shoulder skin radii up and flatten them), a tapered waist, a jacket hem flared 4 cm past the hip (an extra skirt ring of verts), slim straight trousers with a break at the shoe, and pointed oxford shoes.
- Head: slicked-back hair as a smooth cap volume, and a strong jaw. No facial features are modelled at all.
- Tie: a thin wedge mesh on the chest, visible in profile as a sliver and in the rim pass.
- Rig with Rigify-free simple bones (or animate the skin verts directly).
- Poses:
  - walk cycle (8 frames, side view)
  - tie adjust (2 poses, 3/4 back view, right hand at the knot then pulling down)
  - standing back view, hands in pockets (1 pose, plus a hem variant)
- Proportions are fashion-tall (8.5 heads). The silhouette must read as "suit" at 120 px tall.

**Wolf.** Use a Skin-modifier skeleton for a grey wolf: a deep chest, a narrow waist, long legs, big feet, a bushy tail (a thick skin chain with radius peaking mid-tail), and pointed upright ears.
- Fur edge: add a Displace modifier (cloud texture, small strength) only on the neck ruff, chest, tail and back, so the potraced outline gets a fur ragged edge without noise elsewhere.
- Poses:
  - sitting / standing on ledge, head level
  - head raised 30°
  - full howl, muzzle ≈60° up, mouth slightly open, ears back, throat ruff stretched
- View it side or 3/4 from slightly below (camera low) so it towers against the moon.
- Rim from behind and above-right (the moon side). The rim pass on the fur is the money shot, so allow 2 rim layers.

**Environment** is pure SVG and not Blender. Make towers as rects with window grids from a `<pattern>` (max 3 patterns), a parapet, water tower, lamps, moon, haze and rain.

## Palette (makeColors)
roles: accent `#8fa6bd` (cold steel), danger `#b3262e` (the crimson glint), success `#5f8f74`, warning `#b8913f`, pro `#7d7896`
- **dark** (the main mode, night graphite): surface-0 `#0b0d10`, surface-1 `#121519`, surface-2 `#181c21`, surface-3 `#1d2228`, text-primary `#eceff2`, text-secondary `#b8bec6`, text-muted `#8e959e`
- **light** ("bone card": off-white business-card stock, cool grey ink): surface-0 `#e4e2dc`, surface-1 `#eceae5`, surface-2 `#f5f4f0`, surface-3 `#f5f4f0`, text-primary `#111316`, text-secondary `#363a40`, text-muted `#555a61`
- The scene stays night in both modes. In light mode, a `@media (prefers-color-scheme: light)` rule lifts the haze and fog layer (silver dawn fog, about +12% lightness on the sky gradient). The glass veil is `{ blur: 0, tint: '#0b0d10', opacity: 0 }` in dark mode, and in light mode it relies on the solid message backgrounds below.
- message inputs (after makeColors):
  - dark: bg-user-message `#1b1f25`, text-user-message `#eef1f4`, bg-assistant-message `#111418`, text-assistant-message `#e6e9ed`
  - light: bg-user-message `#d9d7d0`, text-user-message `#111316`, bg-assistant-message `#f3f2ee`, text-assistant-message `#15171a`

## Type
Cold, tailored and quiet. A sans for the body, and a wide-spaced serif for headings, like an embossed card.
| Part | family | weight | size / lineHeight | letterSpacing | notes |
|---|---|---|---|---|---|
| Text | sans | regular | 15 / 24 | 0.2 | |
| Heading | serif | semibold | 19 / 28 | 2.5 | reads as engraved caps-style card type |
| UserMessage | sans | semibold | 15 / 23 | 0.4 | |
| AssistantMessage | sans | regular | 15 / 24 | 0.15 | |
| ToolUse | mono | — | — | — | color + family only (spacing not allowed on ToolUse) |

## Message style
- **UserMessage**: `bg-user-message`, radius 2 (a sharp, tailored corner), borderWidth 1, borderColor `#2b323b` (light `#bdbab2`), padding 14, paddingX 18, shadow `{ y: 6, blur: 18, color: '#0008' }`. No rotate, since sigma doesn't tilt.
- **AssistantMessage**: `bg-assistant-message` at near-solid (dark `#111418f5`), radius 2, borderWidth 0, plus a vector fill `slice` with a single 2 px silver hairline on the left edge (a lapel stitch, `#8fa6bd`), padding 16, paddingLeft 20.
- **ToolUse**: color `#9aa6b2`, mono, backgroundColor `#0e1114ee` (light `#e9e7e1ee`), radius 0, paddingX 10, borderWidth 1, borderColor `#20262d`.

## Sound
Night city with a phonk undertone, and no beat loop (it plays for hours).
- **ambience**:
  - drone: very low sub (≈49 Hz, sine), slow 20 s swell, quiet. It's the 808 felt, not heard.
  - drone: filtered noise (low-pass ≈600 Hz), slow pan, for distant rain and traffic.
  - scatter: very sparse (1 per 25–40 s) metallic ping, short decay, high (≈1.6–2.2 kHz), quiet. It hints at the phonk cowbell without becoming one.
- **cues**:
  - send: short pitched-down sub thump (808 kick feel, 120 ms)
  - tool: dry tick
  - done: a low distant howl glide (sine 330 to 440 to 392 Hz, 1.2 s, soft attack, reverb-like tail)
  - ask: two low minor notes
  - error: a short detuned low buzz
  - compact: a soft tape-stop down-glide
  - click: a muted tap

## Avoid
- Any face, likeness or costume detail of a real actor or character (no specific film suit, no raincoat or axe, no business-card replica, no film quotes). Use a generic suited silhouette only.
- Cartoon wolf proportions, a flat polygon dog, or crater-disc moons. Never put a translucent grey cloud on top of the moon.
- Saturated blue or aurora colouring, neon, purple lightning, or literal "lightning eyes" strobes.
- Text overlays inside the scene ("SIGMA RULE #1", π, emojis). The art stays deadpan.
- Fast phonk cutting: cuts or crossfades under 0.8 s, grain that re-seeds, rain that flickers, window lights that blink.
- Subject in the centre band or the foot. Busy detail behind the text column.
- Over-budget silhouettes: keep each pose ≤3k chars, the whole scene ≤55k, ≤256 clip/mask/pattern total, and attributes quoted.
