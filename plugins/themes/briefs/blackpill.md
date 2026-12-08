# blackpill: brief (round 2, animated edit)

## Critique of the current sketch (sketches/blackpill.svg)
Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-blackpill/wide-8000.png, phone-8000.png
- It reads as "sad rainy night", but nothing in it says blackpill. There's no capsule, no city, no doomer, no "it's over". Take the title away and it could be any noir or rain theme.
- The figure is a keyhole silhouette (round head on a box with a wedge). It looks like a toilet sign, not a hunched person in a hood. That is the weakest element.
- The red drip in the top right is unclear. It is either stray UI or blood, and blood next to "blackpill" points toward self-harm. Remove it.
- The flat grey-black has no light source with color. Doomer imagery runs on orange sodium light against blue-black. Here the cone is white-grey, so the scene feels sterile, not lonely.
- On the phone crop the lamp and figure sit in the middle, right under the text column. The rain is a single layer of uniform streaks, so there's no depth and no camera.
- Good to keep: the restraint, the horizon line with a wet floor, and the slow rain speed.

## Concept
**"3:07 AM, it's over."** A single doomer loop as an edit: a lonely concrete housing block, a sodium lamp in the rain, a hooded figure seen from behind with cigarette smoke, and the black capsule as the icon. The capsule is a glossy black object treated almost like a product shot, lying on wet asphalt. It stays an object, never something being taken. The mood is late, cold, slowed + reverb and filmic. It is melancholy, not threatening. The tone is "doomerwave" (slowed 90s alt-rock, record crackle, post-Soviet panel blocks, night, the empty car or bus) and avoids the incel/hate layer of the term. Two colors only: blue-black night grey and sodium orange. The capsule is pure black with a cold white specular stripe, the one "pure" thing in the theme.

## Storyboard (seamless loop, 36 s)
All scenes are groups with `opacity` keyframes on one 36 s `animation` (percentages below). Camera movement = `transform` on the scene group (`transform-box: fill-box`, origin set by hand). Common layers throughout: rain (3 depths: far 0.9 s fine/dim, mid 1.3 s, near 1.8 s blurred thick, translate only), film grain (one `feTurbulence` rect, stepped `transform` shift, at most 2 positions per second, opacity 0.06), and vignette. Subject always in the upper third or left/right edge, never in the center column (x 520-1080) or the bottom band (y > 720).

| # | Time | Shot | Composition | Movement / camera | Transition out |
|---|---|---|---|---|---|
| 1 | 0-7 s (0-19.4%) | **The block.** Panel apartment block (9 storeys) seen from a low angle, top right. About 60 windows dark, 5 lit warm, one goes out slowly (opacity 1 -> 0 over 2 s, once). | Block fills x 1000-1600, y 0-560. Sky haze to the left. | Slow push-in scale 1.00 -> 1.06, translate -20 px. | Crossfade 1.2 s + chromatic split: red/cyan copy of the block drifts 6 px and back, once. |
| 2 | 6-14 s (16.7-38.9%) | **The lamp.** Cobra-head sodium lamp on the left, orange cone with rain visible inside it. Hooded figure from behind, seated on a curb, hunched, head bowed. Smoke curls up from the right hand. Faint stencil "it's over" in lowercase on a concrete wall top right (opacity 0.18). | Lamp head x 260, y 120. Figure x 180-380, y 380-650 (left edge). Wall text x 1180, y 210. | Lateral dolly left -> right (translateX 0 -> -40), scale 1.03. Smoke: 3 paths with `stroke-dashoffset` + translateY, 9 s per curl. Lamp hum: cone opacity 0.85 <-> 0.95 over 5 s (slow, no flicker). | Dip to grey-black 0.8 s. |
| 3 | 13-21 s (36.1-58.3%) | **The capsule.** Macro: one black capsule, 3/4 view, lying on wet asphalt. Rain ripples (rings) around it, orange lamp blur (bokeh, 4 circles) in the background. | Capsule at top right x 1050-1450, y 140-330, tilted -18 deg. Ripples in the right half. | Slow rotation of the capsule group -18 -> -14 deg plus push-in 1.0 -> 1.08. **Specular sweep**: a white highlight stripe slides along the capsule over 2.5 s, once per loop. Ripples: scale 0.2 -> 1 and opacity 0.5 -> 0, 3 s each, staggered. | Horizontal VHS line wipe: 3 thin bands shift 20 px, 1 s, while crossfading. |
| 4 | 20-28 s (55.6-77.8%) | **Night bus.** Through a rain-streaked bus window: city light streaks (orange/blue-grey) sliding past, faint reflection of the hooded head in the glass on the left. | Window frame left and top. Reflection x 120-340, y 80-360. Light streaks in band y 380-520 (behind the text, but low contrast at 0.25). | Streaks translateX loop 4 s (slow), drops on the glass slide diagonally (6 drops, 5-8 s). Camera sway +-4 px, 6 s. | Crossfade 1.5 s to scene 5. |
| 5 | 27-36 s (75-100%) | **Puddle / reflection.** Wet street seen from above at an angle, the sodium lamp upside down in a puddle, the figure's legs only, walking out of frame on the right. Back to the block (scene 1) via the reflection: the puddle surface becomes the block's lit window. | Puddle top left x 80-520, y 60-300. Feet top right. | Pull-out scale 1.08 -> 1.00 (mirrors scene 1's push, so the loop closes). Puddle ripples as in 3. | Crossfade 1 s into scene 1 (at 97-100% scene 1 is already up to 0.6). |

Reduced motion: the plain markup shows **scene 2** fully (opacity 1 in the markup, others 0 in the markup and raised by keyframes), smoke and rain at rest. That is the most recognisable still frame.
Flash rules: no scene changes faster than 0.8 s, chromatic/VHS effects once per transition, grain at most 2 steps per second at opacity <= 0.06, rain is thin and dim (never a large area changing).
Phone: put the panel block/capsule in a nested `<svg preserveAspectRatio="xMaxYMin meet">` and the figure/lamp in `xMinYMin meet`, so both stay in view on a narrow screen and stay out of the center.

## Blender models (bpy headless -> silhouette layers via potrace)
Render each model separately against transparency, in 3-4 posterized luma bands (Freestyle off, toon/emission shader), and trace each band as one path, so you get flat layered vectors (darkest -> lightest), max ~800 points per model.
1. **Hooded figure from behind, seated** (scene 2): low-poly human (box model or a basic mesh from metarig), knees up, elbows on knees, head bowed 25 deg, hood with a peak and a slight fold at the neck, right hand raised with a cigarette (thin cylinder + emission tip, orange). Light: sodium point light (2000 K, ~#ff9a3c) above and in front, so the hood rim and shoulders catch an orange edge and the back stays black. Cool fill from below (#3a4a5e, weak). Camera: 3/4 from behind, slightly above.
2. **Black capsule** (scene 3, the hero): capsule mesh (cylinder + 2 hemispheres, subdiv 2), two halves with a subtle seam ridge. Material: black, roughness 0.08, clearcoat. Light: one long thin area light (the "stripe" = the specular sweep), orange rim from behind-left (lamp), a few droplets (spheres, glass) on top. Render: 4 bands + a separate pass with only the specular stripe (becomes the animated highlight path).
3. **Panel block** (scene 1): box 9 storeys x 12 bays, window array (instanced), balconies as boxes on 2 columns, roof edge with antenna. Low camera, wide lens (18 mm) for drama. Only silhouette + window grid needed, so the windows become separate rects (lit/dark per class).
4. **Cobra-head streetlamp** (scene 2/5): pole + curved arm + flat head. Trace silhouette only; cone and glow are SVG gradients.
5. **Hood reflection + shoes** (scene 4/5): reuse the figure, render the head from the side for the window reflection; separate walking-legs pose (2 keyframe poses, crossfade = step).

## Palette (makeColors)
Roles: `accent #c9822f` (sodium orange, the one warm color), `danger #a23a32`, `success #6f8a6a`, `warning #b8923f`, `pro #7a8296` (cold steel).
Dark is the main mode (the scene is night). Light = "grey overcast morning after".
- **dark** (blue-black, a few % steps): surface-0 `#0c0e11`, surface-1 `#13161a`, surface-2 `#191d22`, surface-3 `#1f2329`, text-primary `#e4e7eb`, text-secondary `#b3b9c1`, text-muted `#8a919a`
- **light** (concrete grey): surface-0 `#d9dbde`, surface-1 `#e2e4e6`, surface-2 `#ebecee`, text-primary `#121417`, text-secondary `#3a3e44`, text-muted `#545a62`
- Scene colors: sky `#0a0c10 -> #1a1f27`, haze `#2a3140`, sodium `#ff9a3c` / glow `#c9822f` at 0.35, concrete `#3b3f45`, capsule `#050506` with highlight `#e8eef5`, lit windows `#d9a55a` (dim, 0.7). Light mode via `@media (prefers-color-scheme: light)`: lift sky to `#5a616b -> #8a9099` (dawn after rain), sodium off -> lamp cone at 0.15.
- Check: no line `Desktop won't paint this theme`; keep surface-3 close to surface-0.

## Type (style)
Lowercase energy, quiet, wide spacing. Generic families only.
- **Text**: `['sans']`, regular, fontSize 15, lineHeight 24, letterSpacing 0.3
- **Heading**: `['mono']`, medium, letterSpacing 2.5 (reads as a "subtitle in an edit")
- **UserMessage**: `['mono']`, regular, fontSize 14, lineHeight 22, letterSpacing 0.4
- **AssistantMessage**: `['sans']`, regular, fontSize 15, lineHeight 24, letterSpacing 0.3
- **ToolUse**: `['mono']`, color `#8a919a` (dark) / text-muted

## Message style
- **UserMessage**: square (radius 0), backgroundColor `#13161ae6` (dark) or `surface-1`, 1 px border `#c9822f55` only on the left side as a feel (otherwise border `#2a2f36`), padding 14. No rotate. Small shadow `{y:2, blur:10, color:'#0008'}`.
- **AssistantMessage**: radius 2, backgroundColor `#0f1215f0` (near opaque, rain must not be visible behind the words), padding 16, no border. Optional `fill` vector: a thin 1 px orange line at the top left (12 units), like the last glow of the lamp.
- **ToolUse**: backgroundColor `#191d22cc`, radius 0, paddingX 8, color text-muted.
- glass: `{ blur: 6, tint: '#0c0e11', opacity: 0.35 }` so the scene sits behind the text like a rainy window.

## Sound
- **Ambience**: (1) drone, rain = filtered noise, band ~1.5-4 kHz, very low. (2) drone, city hum ~55 Hz + 110 Hz, very soft, slow swell (30-40 s). (3) scatter: sparse low "drips" (short sine 600-900 Hz, quiet, every 4-9 s) and a rare distant swell (bus passing, filtered noise, ~every 40 s). The whole thing reads as slowed + reverb: long tails, nothing sharp.
- **Cues**: send = muted low click with a long tail; tool = barely audible tick; done = two soft low notes descending (minor third, slow); ask = single low tone; error = one low dull tone (no alarm); compact = short rain "whoosh"; click = muted drips per layer, left -> right low -> slightly higher.

## Avoid
- No blood, no red drip, no rope/bridge/edge/height shots, no handful of pills, no pill near a mouth or hand, no "taking" the pill. **One** capsule as an object, never as a dose.
- No hate, incel vocabulary, misogyny or slogans. The only text is the meme phrase "it's over", small and faint as graffiti. No other text in the scene.
- No real wojak/doomer drawing, no logos, no recognisable real building or brand (bus without logo/numbering).
- No fast flicker (streetlamp "flicker" = slow 5 s breath), no lightning, no large flashes, grain/chromatic effects only subtle and slow.
- No pure black over the whole frame: the grays stay blue-tinted. Pure black is for the capsule alone.
- No subject in the center column or the bottom band.
