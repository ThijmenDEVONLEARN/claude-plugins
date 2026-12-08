# looksmaxxing — edit brief (ronde 2)

## Critique of the current sketch (sketches/looksmaxxing.svg)
Screenshot: /tmp/claude-0/s/043917509924/scratchpad/r-looksmaxxing/s7.png
- It reads as "biometric / sacred geometry", not looksmaxxing. The face is an egg: no jaw, no chin, no cheekbones, no eyes. The two things the subculture obsesses over (jawline and eye area) are missing.
- No side profile, no gonial-angle line, no canthal-tilt line across real eyes, no PSL number, no before/after. Those are the signs a viewer uses to recognise the theme in under a second.
- The golden spiral on the left is the strongest piece but on its own it says "design class", not "face".
- Motion is ambient (a scan bar, a 90 s ring). There is no camera, no cut, no scene change, so no "edit" feel.
- Good to keep: near-black with pale-gold line work, thin dashed guides, the ruler tick column, restraint. The palette is right; the subject is too abstract.

## What the subculture looks like (research)
- Edits freeze a face and overlay measurement lines: a red/white line through both eye corners for canthal tilt (the 2023 TikTok filter), a line down the jaw to the ear for gonial angle, facial thirds, FWHR box, midface ratio.
- Face-rating apps (PSLScore, Ascension, Facemax, Umax-style) show: landmark dots on the face, a big score ("PSL 6.5", "8.2/10"), category bars (Jawline, Eyes, Symmetry, Midface, Skin), percent "potential", and a "before → after / ascension" split.
- Vocabulary on screen: PSL, HTN / chadlite / chad tiers, mog/mogging, hunter eyes, positive canthal tilt, gonial angle 120 deg, FWHR 2.0, mewing, ascend.
- Edit mood: Patrick Bateman morning-routine monologue, phonk, slow push-ins on a stern three-quarter or side profile, hard rim light from behind, desaturated cold grade with one accent color, film grain, slow-mo, "lightning eyes" glow, black frames between cuts.
- Note the scene is criticised (body dysmorphia, incel origins). The theme should look like the clinical/edit aesthetic, with no slurs, no tier insults ("sub5", "incel"), no real faces.

Sources: [HuffPost canthal tilt](https://huffingtonpost.co.uk/entry/canthal-tilt-trend-tik-tok_l_64dcc907e4b05a467803d59f), [Know Your Meme canthal tilt](https://amp.knowyourmeme.com/memes/canthal-tilt), [Wikipedia Looksmaxxing](https://en.wikipedia.com/wiki/Looksmaxxing), [The Gryphon: Patrick Bateman and mewing culture](https://thegryphon.co.uk/2025/04/16/patrick-bateman-the-blueprint-for-looksmaxxing-and-mewing-culture), [KYM Bateman lightning eyes](https://knowyourmeme.com/memes/patrick-bateman-and-joker-lightning-eyes), [Mr Porter](https://www.mrporter.com/en-us/journal/lifestyle/social-media-looksmaxxing-trends-25288082), [PSLScore app](https://apps.apple.com/app/id6757188817), [Ascension app](https://apps.apple.com/app/id6751127924), [Perfect Corp glossary](https://www.perfectcorp.com/business/blog/general/looksmaxxing-terms).

## Concept
"FACE SCAN // ASCENSION". A cold, clinical face-analysis edit: one anonymous sculpted male bust (marble/plaster, never a real person) is scanned, measured, rated and "ascends". Hard rim light on a near-black stage, pale-gold measurement overlays, one ice-blue accent for the scan. The figure always lives on the right third (or left third in scene 3), so center and bottom stay empty for chat.

## Storyboard (36 s seamless loop, 6 scenes x 6 s incl. 0.8 s overlaps)
All camera moves are CSS transforms on a wrapping `<g>` (scale/translate, ease-in-out). Transitions are crossfades (0.8 s) or a slow horizontal wipe via an animated clipPath rect. Nothing alternates light/dark faster than 1x/s; the "glitch" is a static 4-6 px red/cyan offset copy of the line art fading in over 0.4 s, never strobing.

1. **0-6 s · Side profile, rim light.** Bust in pure profile facing left, on the right third, mostly silhouette with a thin cold-white rim on brow, nose, lips, chin, jaw. Camera: slow push-in 1.00 → 1.08 toward the jaw. A gold line draws itself (stroke-dashoffset) from chin along the mandible to the ear, then the ramus up: label `GONIAL ANGLE 118°` in mono, small. Transition: crossfade.
2. **6-12 s · Front scan.** Front view of the same bust, right third. Ice-blue scan band sweeps top to bottom once (6 s, single pass). Landmark dots fade in behind it row by row (68-point style), thin mesh lines connect them. Camera: static, slight 1.02 drift up. Transition: wipe left to right.
3. **12-18 s · Eye macro / canthal tilt.** Extreme crop on the eye region (scale ~2.6 on the front bust, eyes on the left third this time). A single straight line through both canthi, tilted, with `+6° CANTHAL TILT` and `HUNTER EYES` tags. Soft cold glow ring on the irises fades up and down once (the "lightning eyes" nod, no flicker). Camera: slow lateral pan 40 px. Transition: chromatic offset fades in, then crossfade.
4. **18-24 s · Ratios.** Pull back to front view, right third. Facial thirds lines, FWHR box, midface ratio bracket, and a faint golden spiral (reuse the current sketch's spiral) laid over the cheek-to-jaw curve. Ruler tick column on the far right edge. Camera: pull out 1.15 → 1.0. Transition: crossfade.
5. **24-30 s · Rating UI.** Three-quarter view bust, right third; on the upper-left a thin rating card (outline only, no fill block) with category bars filling slowly: JAWLINE, EYES, SYMMETRY, MIDFACE, HARMONY; big `PSL` with a number that steps 5.5 → 6.5 → 7.5 (steps every 2 s; opacity-swap of three static `<text>`s). Transition: horizontal wipe.
6. **30-36 s · Ascension / mog.** Split frame: left half of a thin divider a dim, soft-jaw version of the bust (desaturated, low opacity, "BEFORE"), right a sharp, rim-lit one ("AFTER"), label `ASCENDED`. Camera: slow push on AFTER, then fade to the profile silhouette so frame 36 = frame 0.

Reduced motion resting state: scene 1 fully drawn (profile + gonial line + label) at opacity 1, all other scenes opacity 0.

## Blender models (bpy headless → potrace → SVG)
- **Bust A, chiseled male head on neck stump, sculpted/classical, no hair detail beyond a short crop mass.** Strong square mandible, high cheekbones, prominent chin, low brow ridge, slight positive canthal tilt, deep-set almond eyes. Generic, no likeness. Build from a UV sphere + sculpt-by-script (proportional edits on vertex groups) or a low-poly hand mesh; neutral plaster material.
- Renders (orthographic camera, 1600 wide, transparent bg):
  - Profile (90°), front (0°), three-quarter (35°).
  - Eye-region close crop from the front render (crop in SVG, no extra render needed).
  - "Before" variant: same mesh with a shape key softening the jaw and chin (+ rounder face), one front render.
- **Lighting:** black world. One hard rim/back light, cold white (#dfe8ff), 150° behind camera-right; one very weak key from front-left (5-10%) so the face reads as 2-3 tone bands; no fill. Output 3 value bands (shadow / mid / rim) for potrace, plus a line pass (Freestyle or edge detect) for the contour.
- Trace to at most 3-4 flat layers per view; keep each view under ~8 kB of path data so the whole scene stays under 55,000 chars. Landmark coordinates: export 2D projected positions of ~40 named vertices (eye corners, nose tip, chin, gonion, zygion, brow) as JSON so overlays line up exactly.

## Palette
Dark-first (the edit lives in the dark); light mode is a "clinic white / lab report" version.
Roles: accent `#b8963e` (dark override `#e8d9a8`), danger `#b5483a`, success `#5b8f6a`, warning `#c99a2e`, pro `#6f8fb8` (ice blue, ties to the scan; dark override `#a9c4e6`).
- dark: surface-0 `#0a0a0b`, surface-1 `#111113`, surface-2 `#18181b`, surface-3 `#1f1f22`, text-primary `#eeeae0`, text-secondary `#c9c4b6`, text-muted `#9d978a`
- light: surface-0 `#eeede9`, surface-1 `#f4f3f0`, surface-2 `#fbfaf8`, surface-3 `#fbfaf8`, text-primary `#141416`, text-secondary `#3f3e3b`, text-muted `#5c5a55`
Scene colors: bg `#060607` → `#0d0e10` radial; rim `#dfe8ff`; overlay gold `#e8d9a8` at 40-70%; scan `#a9c4e6`; glitch offsets `#c0473a` / `#4fa3b8` at 25%. Light-mode scene: same composition on `#e9e8e4` with graphite `#2a2a2c` silhouette and gold `#8a6d24` lines.

## Type (generic families only)
- Text: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.2
- Heading: sans, semibold, fontSize 17, lineHeight 24, letterSpacing 2.5 (spaced-caps report feel)
- UserMessage: mono, medium, fontSize 14, lineHeight 22, letterSpacing 0.5
- AssistantMessage: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.2
- ToolUse: code, color accent gold (`#e8d9a8` dark)

## Message style
Like a rating-app card: sharp corners (radius 2), hairline border, no rotate.
- UserMessage: backgroundColor `#141416` (dark) / `#fbfaf8` (light, via bg-user-message input), borderWidth 1, borderColor `#e8d9a855`, paddingX 14, paddingY 10, shadow none. Optional vector fill: four tiny gold corner brackets (scan-frame corners) in the slice corners, solid middle.
- AssistantMessage: backgroundColor `surface-1`, radius 2, padding 14, a 2 px gold left edge via vector fill, no shadow.
- ToolUse: backgroundColor `#0f0f11ee`, radius 2, paddingX 8, mono feel via code family.

## Sound
Quiet and sparse. Ambience: one low cold sine drone (~55 Hz, very low gain) plus a faint airy high pad (~1.6 kHz filtered noise) and a sparse `scatter` of soft ruler ticks (one every 4-8 s). Cues: send = short dry tick; tool = two quiet scanner blips; done = single glass ping then a second ping at 1.618x frequency, soft; error = low muted thud; click = tiny tick. No phonk loop, no cowbell, no system-chime imitation.

## Avoid
- Real people or likenesses (no Bateman, Chico, Gandy, influencers), film stills, logos, app UIs copied 1:1.
- Slurs and tier insults (incel, sub5, "it's over" blackpill text); keep labels to measurements and PSL numbers.
- Flashing or light/dark alternation >3x/s; no fast-pulsing large areas; the glitch is a held offset, not a strobe; scan band passes once per scene.
- Anything in the center column or the bottom ~25% (message box); figures stay in the outer thirds, labels near the top or outer edge.
- Bloat: total SVG under 55,000 chars; reuse one bust via `<use>` with different transforms where views allow.
