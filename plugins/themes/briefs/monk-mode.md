# monk-mode: design brief (ronde 2, "edit")

## Critique of the current sketch (sketches/monk-mode.svg)
Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-monk-mode/s1500.png, s6000.png, phone.png
- What works: the restraint. A near-black room, one candle, an ember glow and a smoke thread is the right mood and the right palette, and the candle sits low-right, away from the text.
- Most of it is invisible. About 85% of the frame is #0a0807 with nothing in it. The enso and the tally are around 1.3:1 against the ground and read as smudges. On a phone crop only the enso and tally are left, and the candle (the one subject) is cut off.
- It reads as "candle wallpaper", not monk mode. There is no person, no discipline ritual and no dawn. Nothing says isolation, self-improvement or "day 47". The tally is the only trend signal, and it is too faint to read.
- No edit language. It is one static shot with ambient loops: no scenes, no camera, no cuts. Ronde 2 asks for a 30-40 s story with pushes and transitions.
- Keep: the candle, the smoke, the ember-on-black palette, the tally idea and the breathing glow. Drop: the free-floating enso ring, which reads as a loading spinner.

## Research: what a monk-mode edit looks like
The trend (#monkmode, billions of TikTok views) is a period of isolation and strict routine towards one goal: no phone, no socials, early rise, training, reading, journaling, meditation, cold exposure. Its edits sit next to "stoic / sigma / discipline" faceless motivation channels:
- Grade: dark, desaturated, crushed blacks with one warm practical light (candle, sunrise, desk lamp). Often near-monochrome with one ember or dawn accent.
- Subjects: a lone silhouette, never a face. Seated meditation, a figure walking away up a mountain path, a hooded figure reading by candle, a monk in a robe at a temple gate in mist, a samurai-like posture (kneeling, upright, still), a phone face-down, a clock at 04:30, a cold shower stream, an open journal.
- Places: mountain temple at dawn, mist between ridges, an empty stone floor, a bare room with one window.
- Cutting: slow push-ins (Ken Burns), long holds, a dip to black between scenes, slow light sweeps, light film grain, the odd faint chromatic split on a cut. On-screen text is sparse lowercase or spaced caps ("day 47", "disappear", "no one is coming"). Audio is slowed/ambient, low drones and a bowl or bell.
- Wallpaper side: meditating silhouette on a ridge at sunrise, a robe with one orange scarf against grey mountains, a candle on stone, simple silhouettes on muted ground.
Tasteful rules for us: no kanji or fake Japanese, no Buddha statues or religious icons, no flags, no muscle flexing. The discipline is shown through ritual and stillness.

Sources: [Harper's Bazaar SG: the monk mode movement](https://www.harpersbazaar.com.sg/bazaar-man/monk-mode), [Dexerto: monk mode explained](https://dexerto.com/entertainment/what-is-monk-mode-viral-productivity-trend-explained-2326710), [WEF: monk mode](https://www.weforum.org/stories/2023/02/monk-mode-boost-productivity/), [Kinfolk: good habits](https://www.kinfolk.com/good-habits/), [CapCut monk mode templates](https://www.capcut.com/explore/monk-mode-tiktok), [OutlierKit: stoic motivation channel cluster](https://outlierkit.com/channel/stoic-soul), [wallpapers.com minimalist buddhist / meditation](https://wallpapers.com/minimalist-buddhist-pictures).

## Concept
"Day 47." One person, one day of monk mode, from 04:30 darkness to dawn on the mountain, told as a slow edit. Ember on black. The same robed figure carries every scene, and a tally of days grows by one mark per loop pass (visually: the newest mark lights). The loop ends in the candle where it began, so the day resets. That is the point of the trend: repeat.

## Storyboard (36 s seamless loop, 5 scenes)
All scenes live in one SVG as five `<g>` groups. Each group has its own camera `<g>` with a CSS transform (scale/translate) and an opacity envelope on one shared 36 s timeline (`animation: 36s linear infinite`, with offsets via keyframe percentages, not delays, so all of them stay in phase). Subjects sit in the outer thirds (left 0-30% or right 70-100%) and the top 60%; the center column and the bottom 18% stay quiet. Each scene's resting state, for reduced motion, is scene 1 fully visible, the others at opacity 0.

1. **04:30, candle (0-8 s).** Black room, a low stone ledge on the right. Candle (the current sketch, kept) plus a small digital-style clock reading 04:30 drawn as plain vector segments, upper-left, dim ember. A phone lies face-down beside the candle, dark. Camera: slow push-in on the candle, scale 1.00 to 1.08, origin at the flame. Motion: flame sway 5 s, smoke rising 14 s, glow breathing 9 s. Transition at 7-8 s: the smoke thickens and drifts across, and a crossfade happens through it (smoke wipe).
2. **Stillness, seated monk (8-16 s).** The meditating figure in profile, robe, lower-left third, lit from the right by the candle's warm rim, the rest of the body in black. Incense stick with one smoke thread. Camera: slow lateral pan (translateX -30 px) plus scale 1.04 to 1.10. Motion: breathing, the chest/shoulder group scales 1.000 to 1.012 over a 6 s cycle. The smoke thread curls. Transition at 15-16 s: a slow horizontal light sweep (soft white-to-ember gradient band at 0.15 opacity, 1.2 s to cross) that reveals scene 3.
3. **Discipline, the ritual (16-23 s).** Two short sub-shots that read as a "routine montage" without a fast cut: (a) an open journal and pen on a low table, right third, lines of writing drawn as faint strokes appearing left to right (stroke-dashoffset, 3 s); (b) at 19.5 s, a 1 s crossfade to a cold-water stream: a vertical band of thin pale-blue-grey lines falling (translateY loop at 2 s per cycle, low contrast, no flicker) over the same figure's shoulder silhouette, upper right. Camera: tight push (scale 1.10 to 1.16). Transition at 22-23 s: dip to black, then a 2 px chromatic offset (an ember copy and a cool copy of the outline offset by +/-2 px, fading in and out over 1 s) as the edit's one glitch beat.
4. **Dawn, the mountain (23-31 s).** Wide shot. Layered ridgelines in 4 tones of ink-grey, mist bands between them, a sky gradient from black at the top to a low ember-rose horizon. The monk, small, stands or sits on a ledge at the right third, back to camera; the robe has the only saturated color (deep ember scarf). A temple roofline silhouette, generic (one curved eave, no signage), sits on a far ridge left. Camera: the biggest move of the loop, a slow pull-back (scale 1.18 to 1.00) plus tilt (translateY +24 px), so the world opens. Motion: mist bands drift at different speeds (parallax, 20-40 s cycles cut to fit), the sun disc rises 20 px behind the far ridge. Transition at 30-31 s: the sun's glow brightens slightly, then the frame dips to deep brown (not white, no flash).
5. **Day 47, the tally (31-36 s).** Back in the dark room, close on the stone wall: tally marks scratched in groups of five, upper left (moved up from the bottom so the message box does not cover them), the newest mark ember and glowing. Small spaced-caps text drawn as paths, never live font: "DAY 47" (a path built in Blender/potrace or hand-drawn strokes). Camera: hold, then a slow push toward the newest mark. At 35-36 s, crossfade into scene 1's candle; the frames match because both use the same ember-glow position on the right, which hides the seam.

Timing check: no element changes brightness faster than one cycle per 2 s; every crossfade is at least 0.8 s long; the light sweep covers the frame once per loop; the cold-water lines move but do not change luminance.

## Blender figures and models
Render each as a flat silhouette or a two-tone (shadow + rim) through the pipeline (bpy, then potrace to SVG paths). Keep the poly count low and the potrace output to simplified curves (turdsize 4-8, alphamax 1.0) so the whole scene stays under about 55,000 chars.
- **Seated monk, side profile**: a lotus/seiza hybrid (cross-legged, straight back, hands in lap), loose robe with a draped fold over one shoulder, shaved head, no face detail. Render a silhouette layer plus a rim-light layer (key light from the right, warm, so potrace extracts one ember rim shape).
- **Standing monk from behind**: robe, scarf hanging, hands clasped behind the back, for scene 4 (tiny, about 90 px tall).
- **Candle**: reuse the current sketch's candle; optionally re-render with slight wax drips for the outline.
- **Incense stick + bowl**: a thin stick in a small stone bowl.
- **Journal + pen**: open book at 3/4 view from above, two-tone.
- **Phone face-down**: one rounded rectangle, dark, a slight sheen line.
- **Mountain ridges**: four procedural landscape layers (displace a plane with noise, render as silhouettes from a low camera), one temple eave silhouette (simple curved roof on posts, no ornaments).
Lighting: one warm point light (about 2200 K, candle) for interiors; one low, warm sun behind the ridges plus a volume-mist pass (rendered separately and traced as 2-3 banded shapes) for dawn. Render silhouettes on transparent ground, black-and-white, high contrast, for clean potrace.

## Palette (makeColors)
Roles: accent `#e07a2e` (ember), danger `#c2453a`, success `#7f9a5c` (moss), warning `#d49a3a` (brass), pro `#9a7aa8` (dusk violet). Light-mode accent override `#a9521c`.
Dark (home mode; ember-lit stone):
- surface-0 `#0c0a09`, surface-1 `#151210`, surface-2 `#1c1815`, surface-3 `#221d1a`
- text-primary `#f0e6d8`, text-secondary `#c8bba9`, text-muted `#a29482`
Light (rice paper at dawn, ink and ember):
- surface-0 `#e9e1d3`, surface-1 `#f0e9dc`, surface-2 `#f6f1e6`, surface-3 `#f6f1e6`
- text-primary `#1e1813`, text-secondary `#463a2f`, text-muted `#64564a`
Scene colors (raw, inside the SVG): ground `#0a0807`, stone `#1a1512`, ink ridges `#16130f` / `#221c18` / `#2f2721` / `#3f342c`, mist `#6b5e55` at 0.15-0.3, flame `#ff5a12` to `#fff0c8`, ember glow `#ff6a1a`, dawn horizon `#c46a4a` to `#e8a27a`, cold water `#8fa3ad` at 0.25. Light mode: the scene can stay dark (it is a night-to-dawn piece), or a `@media (prefers-color-scheme: light)` block lifts the sky to dawn paper (`#e9dccb`) and turns ridges to ink washes; preferred: lift it, so both modes feel deliberate.

## Type (generic families only)
- Text: `serif`, regular, letterSpacing 0.2, fontSize 17, lineHeight 28. A quiet book page.
- Heading: `serif`, semibold, letterSpacing 2, fontSize 20, lineHeight 28, color accent. Reads as engraved spaced caps.
- UserMessage: `sans`, medium, letterSpacing 0.6, fontSize 15, lineHeight 24. Short and clipped, like a written rule.
- AssistantMessage: `serif`, regular, letterSpacing 0.2, fontSize 17, lineHeight 28.
- ToolUse: `mono`, color text-muted (the "log of the day").

## Message style
- UserMessage: backgroundColor surface-1 (nearly opaque so the backdrop cannot drop contrast below 3:1), borderColor `#3b2a20` (dark) / `#c9b8a2` (light), borderWidth 1, radius 2, paddingX 16, paddingY 12, shadow none. Optional vector fill: one thin ember stroke on the left edge (a "candle line"), drawn in the left slice.
- AssistantMessage: backgroundColor surface-0 at about 0.92 alpha (`#0c0a09eb` dark / `#e9e1d3eb` light), radius 2, padding 18, no border, no shadow. It reads as words on stone.
- ToolUse: backgroundColor surface-2, radius 2, paddingX 8, no shadow.
- No rotate: stillness is the theme.

## Sound (ThemeSound)
- Ambience: a drone at about 55 Hz, very low, with a 12 s swell; a second drone a fifth up (about 82 Hz), quieter; a sparse scatter of soft wood-crackle / candle-tick noise, 1 event per 4-8 s, low-passed; optionally a very faint wind-noise drone for the mountain.
- Cues: `done` a single low singing-bowl tone (about 220 Hz with a long, 3-4 s decay); `send` a soft wooden tick; `tool` a faint brush/paper scratch; `ask` a higher, short bowl tap; `error` a muted lower bowl (about 147 Hz), short; `compact` a long exhale of filtered noise. Everything quiet, nothing that sounds like a system chime.

## Avoid
- Kanji, fake East Asian script, Buddha statues, religious symbols, flags, torii-as-logo, any brand.
- Faces, muscles, money, cars, phonk-style fast cuts and strobes; anything brighter than a candle; white flashes between scenes (use dips to black or brown).
- Live `<text>` (no embedded fonts; draw "DAY 47" and the clock as paths).
- Subjects in the center column or bottom fifth; the floating enso ring; elements below 2:1 against the ground that read as smudges.
- Large luminance pulses: the breathing glow must stay a slow 9 s, small-amplitude change.
- Heavy potrace output; keep each figure's path under about 4,000 chars.
