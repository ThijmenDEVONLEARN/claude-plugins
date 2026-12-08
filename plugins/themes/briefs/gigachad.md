# gigachad: design brief (ronde 2, edit backdrop)

## Critique of the round-1 sketch (sketches/gigachad.svg)
Screenshot: /tmp/claude-0/s/043917509924/scratchpad/r-gigachad/wide.png
- It reads as "Roman emperor bust" or a shop mannequin, not gigachad. The one feature that carries the meme, the absurd square jaw, is missing: the chin is soft, the neck is a thin tube, and the closed eye looks sleepy.
- The figure is flat: one left-to-right gradient, no hard light, no cut planes. Gigachad is about extreme contrast: rim light on one edge, cheek and jaw falling into black.
- The fluted column at the far left is just thin lines on a strip and reads as a UI glitch.
- Dust and sun rays are a pleasant start, but nothing moves like an edit: no push-in, no cut, no reveal. It is a still image with sparkles.
- Keep: black/bone/gold palette, laurel as an accent, subject on the right third, safe center.

## What the meme looks like (research)
- Source is a black-and-white art photo series: soft but shadow-heavy studio light, bodies and faces pushed to "mythological" proportions. The edit version strips color entirely. The figure is the "winning" side of a comparison.
- Edits ("sigma"/phonk style): a slow creeping zoom to build tension, a hard cut or whip on the beat, film grain, vignette, a small red/cyan channel split on hits (about 2-3 px), low saturation, slow cuts. We keep the push-ins and the channel split but drop the one-frame white flashes (flash limit).
- Statue edits: Greek/Roman marble busts on pure black, museum lighting, "statue PFP" profile crops, marble-to-flesh morphs. Gold shows up as laurel, halo ring or thin type rules.
- Variants: blue-tinted giant chad against stars. Not used; we stay monochrome plus one gold.

Sources: [Know Your Meme: Gigachad](https://knowyourmeme.com/memes/gigachad), [Daily Dot: meme history](https://www.dailydot.com/entertainment/meme-history-gigachad/), [Fast Company: year of the chad](https://www.fastcompany.com/91249481/2024-was-the-year-of-the-chad), [Phonk edit camera notes](https://hailuoai.video/knowledge/phonk-edit-camera-speed-kineticism), [Phonk drift edit guide](https://onsetengine.pages.dev/guides/make-phonk-drift-edits), [Statue PFPs](https://knowyourmeme.com/memes/statue-profile-pictures), [CapCut dark aesthetic](https://www.capcut.com/resource/how-to-make-a-dark-aesthetic-video)

## Concept
"THE STANDARD." A 36 s black-and-white edit of an original archetype, the Chad: a man-shaped monument with a jaw like an anvil, shot like a studio portrait and then revealed to be marble. One hard key light from the upper left, everything else falls into black. Gold appears only as the light catching a laurel, a thin ring and the edge of the jaw. The mood is calm and unbothered. It never shouts; it pushes in slowly and lets the jaw do the work.

Original archetype, not the real model: cropped buzz cut with a sharp hairline, heavy brow shelf, deep-set eyes in shadow, short straight nose, jaw wider than the cheekbones with a hard 90-degree gonial angle, cleft chin, neck as wide as the head, trapezius sloping like a roof. Proportions exaggerated past human (jaw width about 1.25x cheekbones), so it reads as caricature archetype, not a portrait of anyone.

## Layout rules (all scenes)
- viewBox 0 0 1600 900, slice. Subject lives in the right third (x 1050-1600) or the left third (x 0-520). Center column x 560-1040 and the bottom band y > 720 stay dark and empty, apart from grain, dust and vignette.
- Each scene is a `<g class="sN">` with its own camera group `<g class="camN">` inside; cuts are opacity crossfades between scene groups, camera moves are `transform: scale/translate` on the camera group with `transform-origin` set on the face.
- Total cycle 36 s, every animation uses `animation-duration: 36s` with keyframe percentages, so everything is in sync and the loop is seamless (0% and 100% identical).
- Reduced motion resting state (plain markup, no animation): scene 1 visible at full opacity, all others opacity 0, camera at scale 1.

## Storyboard (36 s loop)

| # | Time | Composition | Motion / camera | Out-transition |
|---|------|-------------|-----------------|----------------|
| 1 | 0-8 s | THE PORTRAIT. 3/4 head and shoulders facing left, right third, x 1080-1600, chin at y 560. Key light upper left: forehead, cheekbone, nose bridge and the whole jaw edge in bone white; far side of face in black. Grain over all. | Slow push-in, scale 1.00 to 1.08, origin on the jaw (x 1300, y 520). A light sweep (a soft diagonal band, opacity .0 to .25 to .0) slides across the face once, 2-6 s. | 1.2 s crossfade through black (scene 1 out while 2 in, both dim to .2 at midpoint). |
| 2 | 8-15 s | THE PROFILE. Hard profile facing left, now on the LEFT third (x 60-520), only the rim of brow, nose, lips, chin and jaw line lit, the rest a black silhouette against a dark grey sky gradient. The jaw line is the brightest line on screen. | Slow pan right to left 40 px plus scale 1.04 to 1.10. A slow 2 px red/cyan channel split on the rim light, in for 1 s and out for 1 s around 11 s (two offset copies of the rim path, `mix-blend-mode: screen`, translateX 0 to 2 px). | Horizontal wipe: a black bar 600 px wide slides left to right over 1 s, revealing scene 3 behind. |
| 3 | 15-23 s | MARBLE. Same 3/4 head as scene 1 but as a marble bust on a plinth, right third, with veining (thin grey paths at .15 opacity), a gold laurel at the temple and a thin gold halo ring behind the head (r 260, stroke 1.5, partly hidden behind the head). Two fluted column shafts in the far left, deep in shadow, drawn as proper flutes with highlight/shadow pairs. | Slow pull-out, scale 1.12 to 1.00 (opposite of scene 1, so the eye feels a breath). Gold dust drifts up (the existing dust, slower: 20-40 s). Laurel leaves sway 2 deg. | 1.5 s crossfade, scene 4 fades in while scene 3's halo stays until 24 s. |
| 4 | 23-30 s | THE TORSO. Marble torso from collarbone to waist, the head cropped off at the jaw, right third: trapezius, deltoids, pectorals and the eight-pack carved as planes with hard shadows. Only the jaw underside is visible at the top edge, so the jaw still owns the frame. | Slow tilt up: translateY +60 to 0 (camera rising from abs to jaw), scale 1.0 to 1.05. A light sweep runs bottom to top over the torso 25-29 s. | Iris close: a radial vignette mask grows from the edges to black over 1.5 s. |
| 5 | 30-36 s | THE STARE. Extreme close-up crop of the scene-1 head: only the brow, one shadowed eye and the cheekbone, filling the right third top (y 80-520). Then the crop eases back towards scene 1 framing. | Scale 1.60 to 1.00 slowly with ease-in-out on the scene-1 artwork (reuse the same paths via `<use>`), so the final frame equals frame 0 of scene 1 exactly. A second 2 px channel split at 31-33 s. | Seamless: at 36 s it is scene 1 at scale 1.00. |

Global layers (always on, above scenes): film grain (feTurbulence, baseFrequency .9, numOctaves 1, 0.06 opacity, static or stepped at most 2x/s with tiny translate, never flicker), vignette radial black to 70% at edges, 18-30 gold/white dust motes.

Motion safety: no strobe, no white flash on cuts (all cuts go through black or a wipe), the channel split is 2 px and eased over 1 s, light sweeps are single slow passes. Nothing alternates light/dark more than once per second.

## Blender: figures and lighting
Pipeline: model in bpy, render each view as a hard-lit B&W silhouette pass, posterize to 4-5 tones, trace with potracer into layered paths (black base, then 3-4 lighter tone layers). Keep each figure under about 9,000 chars of path data.

Models (all original, built from primitives and sculpt-free modifiers):
1. CHAD HEAD: subdivided cube base, proportional edits for a flat-top skull, brow ridge pushed forward 8%, eye sockets inset deep, short straight nose, jaw built from a separate beveled box (bevel 0.03, segments 2) wider than the cranium, squared gonial angles, cleft chin from a small boolean notch. Thick cylinder neck (diameter equal to jaw width), shoulders as two flattened ellipsoids sloping 25 deg. Buzz-cut hair as a slightly offset shell with a crisp hairline. Renders: 3/4 facing left (rotate Z 35 deg), true profile facing left (Z 90 deg), and the ECU crop of 3/4.
2. MARBLE BUST: the same head with a Displace (Voronoi, small) for chisel texture, cut flat at mid-chest on a square plinth. Laurel: 2 arcs of 9 leaf meshes around the temple (gold layer, traced separately).
3. MARBLE TORSO: base mesh from a cube with mirror modifier; pectorals, 8 abdominal blocks and the serratus as beveled boxes, union with a remesh (voxel 0.02) and a Smooth Corrective, so planes stay faceted. Crop at jaw underside and hips.
4. COLUMNS: cylinder with 20 flutes (array of boolean cuts), simple capital; render once, trace as 3 tones.

Lighting (same for all renders, so they cut together):
- Key: one area light, upper left front (azimuth -50 deg, elevation 40 deg), strength high, size small, so the falloff into shadow is hard.
- Rim: one narrow area light behind right (azimuth 150 deg) for an edge line on the jaw and shoulder.
- No fill. World black. Camera 85 mm equivalent for the head, 50 mm for the torso.
- Workbench or Eevee, Filmic/AgX high contrast, then threshold at 3 levels: black (#0b0a09), shadow grey (#3a3733), mid (#8d8a83), highlight (#e9e4d8). Rim layer as a separate trace in #f6f1e6.

## Palette
Monochrome with one gold. Neutral grays tinted a touch warm (like old photo paper and marble), gold kept for accent only.

makeColors roles: accent `#c9992e` (dark mode override `#e0b64c`), danger `#b0392e`, success `#4a7d57`, warning `#c08a1a`, pro `#7a6aa6`

Light (gallery marble):
- surface-0 `#e9e6df`, surface-1 `#f1eee8`, surface-2 `#f7f5f0`, surface-3 `#f7f5f0`
- text-primary `#121110`, text-secondary `#3b3833`, text-muted `#5a564e`

Dark (studio black):
- surface-0 `#0b0a09`, surface-1 `#141311`, surface-2 `#1c1a18`, surface-3 `#22201d`
- text-primary `#f4f0e8`, text-secondary `#cdc7bb`, text-muted `#a59e91`

Scene colors: background `#050505` to `#1a1816` radial from upper left; figure tones as above; gold `#c9992e` / `#f2d27a` highlight; channel split copies `#ff3b30` and `#20d4ff` at .35 opacity. The scene stays dark in both modes (it is B&W photography); in light mode use glass `{ blur: 18, tint: '#e9e6df', opacity: 0.72 }`, in dark `{ blur: 16, tint: '#0b0a09', opacity: 0.55 }` (pick per mode in the hook, or one glass with opacity .65 if per-mode is not possible).

## Type
Character: carved inscription, wide tracking, confident weight. Serif for monument, mono for the tool rows as "spec sheet".
- Text: `['serif']`, medium, fontSize 17, lineHeight 27, letterSpacing 0.2
- Heading: `['serif']`, bold, letterSpacing 2.5 (reads as engraved capitals; size from the app)
- UserMessage: `['serif']`, semibold, fontSize 17, lineHeight 26, letterSpacing 0.4
- AssistantMessage: `['serif']`, medium, fontSize 17, lineHeight 27, letterSpacing 0.2
- ToolUse: `['mono']`, color accent gold (`#8a6516` light / `#e0b64c` dark via a role-aware color name or per-mode inputs)

## Message style
- UserMessage: the plinth. Solid bone `#f1eee8` (light) / `#1c1a18` (dark) via `bg-user-message` inputs, square corners radius 2, gold left border look: borderColor `#c9992e`, borderWidth 1, paddingX 18, paddingY 12, shadow `{ y: 6, blur: 18, color: '#0008' }`. No rotate (a monument does not tilt).
- AssistantMessage: backgroundColor `surface-1` (nearly opaque over the backdrop, needed for the 3:1 check), radius 0, paddingX 20, paddingY 14, no border, a thin vector `fill` with a 1 px gold rule at the top-left corner only (slice corner ornament, about 40 units long), middle solid surface-1 color.
- ToolUse: backgroundColor `surface-2`, radius 0, paddingX 10, mono gold text, borderColor `#c9992e55`, borderWidth 1.

## Sound
Calm power, not phonk (it plays for hours).
- Ambience: a low sine drone on A1 plus a fifth E2 at low gain (choir-like pad, slow), a very quiet pink-noise drone for "studio air", and a sparse scatter of soft bell notes (A4, E5) every 8-20 s. reverb .45.
- Cues: send = one low muted thud (low sine, short); tool = a tiny soft tick (short noise burst, very quiet); done = a single struck bell on A4 with the fifth above, medium release ("gold"); ask = two soft rising bell notes; error = one low detuned sine dropping a step; compact = a slow downward noise swell; click = minimal tick. No bass drop, no cowbell (that is phonk, too loud for work).

## Avoid
- Any likeness of the real photographed model, his name, the "Sleek'N'Tears" look as a copy, or tracing a photo. Build the head from primitives; push proportions into caricature.
- Michelangelo's David or any real statue copied. Generic classical vocabulary only.
- White flashes on cuts, fast beat-zooms, shake, or channel split above 3 px or faster than 1 s in/out.
- Color beyond gray and gold (no blue chad, no neon).
- Subject in the center or bottom band; text over the face.
- Soft-gradient mannequin shading (round-1 problem). Faces are planes with hard terminator lines.
- Meme captions or words in the scene ("sigma", "chad", "yes"): the jaw tells the joke.
- Scene size over 55,000 chars: reuse the head via `<use>` for scenes 1, 3 (with marble overlay) and 5.
