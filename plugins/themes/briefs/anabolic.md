# anabolic: brief (ronde 2)

Purely visual art about the look of steroid-era bodybuilding. No doses, no schedules, no cycle names with numbers, no how-to. Vials and syringes are props, like the barbell.

## 1. Critique of the current sketch

Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-anabolic/a1.png (desktop) and /tmp/claude-0/s/043917509924/scratchpad/r-anabolic/phone.png (430 px wide).

- **The figure reads as a diagram, not a body.** Round ball fists on stick forearms, a trapezoid torso, the abs as four horizontal lines and a centre seam. It has no deltoid cap, no lat flare, no traps, no taper to the waist. A mass monster lives on silhouette and shadow, and this has neither. It is the weakest part, and the user asked for better models.
- **The props look like clip art.** Four identical jam jars with paper labels "TEST/TREN" in a row read as a product shelf. The syringe is a flat ruler with a red fill, and the barbell plates are plain rectangles cropped off the bottom right, sitting in the message-box zone.
- **No edit language.** Everything sits still and wobbles in place: a 1.6 s throb, sway, sweat drops. There are no scenes, no camera move and no cut. It is a poster with jitter, not an edit.
- **The light is right in spirit, wrong in execution.** The red spotlight cone is a flat translucent trapezoid. Gym and stage light are hard top or side light with deep falloff, rim highlights on oiled skin, and haze in the beam.
- **The ECG line** across the top is a hospital cliché and fights the gym mood. Drop it, or keep a faint echo only in sound.
- **On phone** the figure lands dead centre, under the chat text, and the left arm is cut off.
- **What to keep:** the near-black blood-red ground, chrome as the second material, and the amber-versus-garnet glass pair as colour notes.

## 2. Research notes

- **Phonk gym edits** (TikTok, CapCut, After Effects packs): slowed footage of a pose or a lockout, then a speed ramp into an *impact zoom* on the beat drop. Deep Glow on highlights, Twixtor slow motion, film grain, slight handheld shake, a high-contrast crushed-black grade, bold condensed type, and texture overlays (dust, scratches). Red/black or desaturated with one red channel. Sources: [captions.ai grit style](https://captions.ai/styles/grit), [Filmora gym LUT tips](https://filmora.wondershare.com/video-creative-tips/tiktok-gym-workout-luts-high-energy.html), [CapCut phonk gym templates](https://pippit.capcut.com/templates/phonk-edit-gym).
- **Poses** (the mandatories): front double biceps (elbows above the shoulders, lats flared), front lat spread, side chest, back double biceps, rear lat spread, side triceps, abs and thighs, and most muscular (the "crab", traps up and arms in front). Sources: [StrengthLog](https://www.strengthlog.com/bodybuilding-poses/), [BarBend history of poses](https://barbend.com/news/history-of-bodybuilding-poses/).
- **Eras:** Golden Era (the 70s, Venice) is black-and-white gym photography with spare light in a dim "dungeon", aesthetic V-taper and vacuum, shot as art by Zeller and Neveux. The Mass Monster era (the 90s and 2000s) is pure size on stage. Fans still miss the old black backdrop with a hard key and complain that modern LED screens wash it out. Side light brings out striations. Sources: [Dave Draper on the photographers](https://davedraper.com/physique-photographer.html), [Draper on the Golden Era](https://davedraper.com/article-872-golden-era.html), [EssentiallySports on lighting](https://essentiallysports.com/bodybuilding-news-resurfaced-images-of-serbian-bodybuilding-legend-lead-to-fans-venting-their-frustration-towards-poor-olympia-lighting-bring-back-black-backdrops), [BarBend on the eras](https://barbend.com/news/bodybuilding-eras-explained/).
- **Takeaway for vector art:** the black backdrop plus a hard top or side key is the subject. Silhouette mass, three to four flat tone steps per muscle, and a thin hot rim line on the oil sheen trace very well to vector and look premium.

## 3. Concept

**"PUMP / CYCLE"**: a 36 s phonk edit that travels from a Golden Era black-and-white gym to the Mass Monster stage and back to the iron. Black is the canvas. One hard light per scene, red the only colour besides chrome and the amber/garnet glass. Figures are generic and anonymous (no likeness of real athletes): huge, oiled, rim-lit, mostly in silhouette, faces in shadow. The camera never stops moving, slowly. Every cut lands on the 1.6 s "beat" grid of the sound, but no change in brightness happens faster than once a second.

Layout rule for every scene: the subject sits in the **left third or right third, upper two-thirds** (x < 520 or x > 1080, y < 620). The middle band (x 520–1080) holds only haze, grain and dark gradient. The bottom 260 px holds only the floor, fog and a dim plate edge.

## 4. Storyboard (seamless loop, 36 s = 6 × 6 s, each scene with ~1.2 s overlap)

Implementation: one `<g class="sN">` per scene, each with a 36 s opacity keyframe (fade in over 1.2 s, hold, fade out over 1.2 s), and an inner `<g>` for the camera (scale/translate over the scene's ~7 s window). Scene 6 hands off into scene 1, so the loop has no seam. Global layers run on top the whole time: grain (a static noise pattern shifted on a slow stepped translate, max 2 steps a second, low opacity), vignette, and a red light leak that drifts across in 12 s.

| # | Time | Scene and composition | What moves | Camera | Transition out |
|---|---|---|---|---|---|
| 1 | 0–6 s | **Golden Era dungeon.** Monochrome (warm grey on black, red at 0). A V-taper figure in a **front lat spread** in the left third, lit by one bare bulb top-left. Dust motes in the beam; a rack of dumbbells as dark shapes on the right edge. | Dust drifts upward, the bulb glow breathes (5 s), the chest rises a slow 1.5% on a breath. | Slow push-in, scale 1.00→1.08, toward the figure. | The red channel bleeds in from the bulb: the grey layer fades as a red duplicate fades up (a 1.2 s crossfade) = "colour arrives". |
| 2 | 6–12 s | **The pump.** Close crop of a **double-biceps arm** filling the right third, side-lit from the right in hard red; veins as thin bright paths along the forearm and biceps. The rest is black with chalk dust. | Veins "fill" with a stroke-dashoffset draw over 2 s, then glow at hold; chalk dust falls slowly; the biceps peak swells 3% once. | Slow tilt up the arm (translateY 40→-20) with a 0.6° roll. | A chalk-dust cloud drifts across and covers the frame (a soft white-grey at 35%, 1.2 s), and the next scene appears behind it. |
| 3 | 12–18 s | **The glass.** Still life in the upper right: an amber vial and a garnet vial on a chrome tray beside a capped syringe lying flat. Glass is rendered with refractions: highlight strips, liquid meniscus, the shadow of the label. Etched label shapes only (bars, no legible dose text; at most the words TEST and TREN in small caps). A red backlight behind them. | A slow light sweep (a white gradient band) crosses the glass in 3 s; a bead of liquid at the needle cap swells and holds (no drip); the amber caustic on the tray shimmers at 4 s. | Slow lateral dolly from right to left (translateX 60→-20) plus a 2–3 px chromatic offset (red/cyan copies) that eases in and out once. | A hard cut is not allowed, so use a **wipe**: a dark vertical bar (a barbell sleeve in extreme close-up) sweeps right to left over 1 s. |
| 4 | 18–24 s | **Mass Monster stage.** Black backdrop, a single hard top spot. A colossal figure in **most muscular** (the "crab"), traps to the ears, placed in the left third, cropped at mid-thigh. Oil sheen as narrow rim lines on the delts, traps and forearms. Stage haze rising in the cone. | Haze drifts; the rim highlight slides slowly across the shoulders (a gradient offset over 4 s) as if he turns 5°; a slow tremor of the flex (scale 1→1.015, 2 s). | Slow push from a low angle (scale 1.05→1.15, translateY 20→0): the "hero" shot. | The top spot dims over 1.2 s to near black while scene 5's key light rises. |
| 5 | 24–30 s | **Lineup in silhouette.** Three figures on the stage edge, right third and far left, in **side chest**, **front double biceps** and **rear lat spread**, pure black against a deep red cyclorama glow with a gradient floor reflection. Small, at mid-distance, leaving the middle empty. | The cyc glow breathes (6 s); one figure at a time "hits" its pose (a 2% scale over 1.5 s, staggered by 2 s). | Slow pull-out (scale 1.12→1.00), a wide establishing shot. | A crossfade into the gym, with the stage floor matching the gym floor. |
| 6 | 30–36 s | **The iron.** A dark gym at night: a loaded barbell on a rack in the upper right (plates with rim bevels and a raised hub), chalk on the knurling, a red exit-sign glow. A **back double biceps** silhouette in the upper left, back to the camera, facing a mirror reflection. | Chalk dust drifts off the bar; the mirror reflection lags the figure by 0.3 s on a slow breath; the plates catch a slow glint. | Slow push toward the bar, then an ease-out that matches scene 1's start scale. | The red drains back to monochrome over 1.2 s and becomes scene 1 (the loop point). |

Reduced motion: the resting markup shows scene 4 (most muscular on the black stage) at full opacity and all other scenes at 0, the camera at scale 1, the veins drawn and the grain static.

Budget: six scenes of traced figures must stay under ~55,000 characters. Trace each figure to 3–4 tone layers (shadow, mid, highlight, rim) with potrace simplification (turdsize ~10, alphamax ~1.2, opttolerance ~0.4) and 1-decimal coordinates. Scene 5 reuses the silhouette layers from other poses, scaled down (`<use>` is fine, mind the link limit). Prefer about 6–8 kB per hero figure.

## 5. Blender models (build in the T0 pipeline, /home/user/claude-plugins/plugins/themes/tools/)

One base male mesh, sculpted or shape-keyed to **extreme mass**: a deltoid cap wider than the head, a trap shelf, lats flaring into a narrow waist (the Golden Era variant gets a narrower waist and a smaller trap; the Mass Monster variant gets a thicker waist, full trap and quad sweep). No face detail (it stays in shadow), short hair or bald, a generic look that resembles no real athlete. A posing trunk only.

Poses (rig with a simple armature, render each separately):
1. **Front lat spread**, Golden Era variant, three-quarter front from slightly low. Scene 1.
2. **Front double biceps arm close-up**: camera at elbow height, 85 mm, biceps peak and forearm in frame. Add vein geometry as thin tubes or a displacement map so the trace gives lines. Scene 2.
3. **Most muscular (crab)**, Mass Monster variant, frontal from a low angle (camera at hip height, 50 mm). Scene 4.
4. **Side chest**, **front double biceps** (full body) and **rear lat spread**: three silhouette-only renders for the scene 5 lineup.
5. **Back double biceps** from behind, plus a mirrored copy for the reflection. Scene 6.

Props (simple hard-surface models): a glass vial with a crimp cap (two liquid colours), a capped syringe, a chrome tray, a loaded Olympic barbell with bevelled plates on a rack, a dumbbell rack (only for silhouette).

Lighting (all on a pure black world, no fill):
- **Stage key:** one hard spot straight overhead, slightly forward (size 0.1, high power), plus **two rim lights** behind at ±120° (one red #e0262f, one cool white) so the outline catches a hot edge. That rim is the "oil sheen".
- **Golden Era:** one bare point lamp top-left at 45°, warm white, render desaturated.
- **Arm close-up:** a hard side key from camera right at 90° (striations), a small red rim from behind.
- Skin material: a dark tan diffuse with **low roughness (0.25) and a clearcoat** for the oil look, so the speculars trace into clean highlight shapes.
- Render with Workbench or EEVEE at 1600×900, then posterize to 4 levels (black, shadow, mid, highlight) plus a separate rim pass (an emission-only mask), each traced to its own layer. The red tint goes in the SVG fills, not the render.

## 6. Palette (makeColors)

The scene is dark, but the theme serves both modes. Keep the sketch's values, which are good, with a slightly warmer chalk light.

Roles: accent `#c8161f` (blood red), danger `#ff3b30`, success `#5d9c4a`, warning `#e0a020` (amber, the "test" glass), pro `#8a2a3c` (garnet, the "tren" glass).
Light mode accent override: `#a50f18`.

- **light (chalk and steel):** surface-0 `#e7e5e3`, surface-1 `#efedeb`, surface-2 `#f7f5f3`, surface-3 `#f7f5f3`, text-primary `#141213`, text-secondary `#3b3638`, text-muted `#5a5456`.
- **dark (iron and blood):** surface-0 `#0a0808`, surface-1 `#130f10`, surface-2 `#1c1617`, surface-3 `#231c1d`, text-primary `#f5f1ef`, text-secondary `#d0c7c5`, text-muted `#a29897`.

Scene colours: black `#050404`, blood `#b3121b`, hot rim `#ff4a3d`, rim white `#ffe9e4`, chrome `#c9ced5`/`#5b6068`, amber glass `#d98a1c`, garnet glass `#6e0f1c`, monochrome greys `#2a2627`→`#bdb5b0`. `codeTheme`: dark `'monokai'` or similar.

## 7. Type (style)

- **Text:** `['sans']`, medium, letterSpacing 0.2, fontSize 16, lineHeight 25.
- **Heading:** `['sans']`, bold, letterSpacing 2.5 (wide, poster-like caps feel), fontSize 22, lineHeight 28.
- **UserMessage:** `['sans']`, semibold, letterSpacing 0.4, fontSize 16; blood-red bg `#9e1018`, text `#fff4f2`, radius 2, shadow `{y:4, blur:12, color:'#0009'}`, paddingX 18 / paddingY 12. Optional two rules with rotate -0.6 and 0.4 for a slight "edit caption" tilt.
- **AssistantMessage:** `['sans']`, regular, fontSize 16, lineHeight 25; bg `surface-1`, a 1 px chrome border `#5b6068`, radius 2, paddingTop 14. Optional vector `fill`: a thin red top stripe (a 3 px strip in a slice) like a weight-plate rim.
- **ToolUse:** `['mono']`, color `#ff6b63`, bg `#140c0d`, a left border impression (borderWidth 1, `#3a1416`), radius 0.

## 8. Message style ideas

- User messages are "hits": solid red, tight corners, like edit captions burned into the frame.
- Assistant messages are a dark steel plate with a chrome hairline edge, so the words sit on iron.
- Tool rows are terminal-dark with a red mono, like a gym clock or an LED rep counter.
- No skulls, syringes or vials inside bubbles: keep the props in the backdrop only.

## 9. Sound (ThemeSound, quiet and sparse)

- **Ambience:** a low drone at ~49 Hz (a slow phonk 808 feel, very quiet), a filtered noise layer like distant gym air and ventilation, and a sparse scatter of soft metallic ticks (plate touching rack), each 4–9 s apart. Optionally a sub-throb at 1.6 s matched to the scene grid, kept below the drone.
- **Cues:** send = a short chalk clap (a noise burst, high-passed, 80 ms); tool = a soft plate clink (two inharmonic partials ~1.2 kHz and ~2.9 kHz, a fast decay); done = a low dull thud of a plate set down (~70 Hz, 250 ms); ask = a rising two-note cowbell-like phonk tick, very quiet; error = a short rasp (band-passed noise, 150 ms); compact = a barbell rolled on a rack (a filtered noise sweep downward); click = a tiny knurl tick.
- No beeps that sound like a heart monitor or a system chime.

## 10. Avoid

- **No dosing, cycles, mg/ml numbers, brand-like pharma labels or instructions.** At most the words TEST and TREN etched in small caps, or no text at all.
- No real logos (Olympia, IFBB, Gold's, supplement brands), no likeness of real bodybuilders (Arnold, Coleman, Yates and so on), no real gym names.
- No flashing: no light/dark alternation faster than 3x a second anywhere, no large area that pulses fast, no strobe on the beat drop. The "impact zoom" is eased over at least 0.8 s, never a jump cut. Grain shifts at most twice a second and stays at low opacity.
- Keep the middle band (x 520–1080) and the bottom 260 px free of subjects; on a phone (slice crop) the left/right figures may leave the frame, which is fine, and only haze shows behind the text.
- No hospital ECG line, no blood drips or wounds, no needle in skin. The syringe stays capped and still.
- Stay within the engine limits: pure vector, no images or fonts, under ~55,000 characters, every attribute quoted, plain comments, a finished resting frame for reduced motion.
