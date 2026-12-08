# mewing (brief, ronde 2)

## Sketch critique (sketches/mewing.svg, screenshots at 1.5 s and 8 s)
- Reads as a generic "cephalometric chart". Nothing in it says *mewing the meme*: no shh gesture, no finger along the jaw, no before/after, no edit energy. Next to looksmaxxing (also a clinical face chart) it is the same idea in blue instead of gold.
- The head is a hand-drawn egg: bulbous cranium, soft pouty chin, almost no gonial angle. For a theme about a jawline, the jaw is the weakest line in the picture.
- The tongue lens floats in front of the lower face, outside the mouth, looking like a lip or a lozenge. In mewing the tongue sits *inside*, flat against the palate behind the teeth. That diagram is the trend's one real image and the sketch gets it wrong.
- The scan band is a hard-edged gray slab with a square top (it starts at y=80), which looks like a rendering bug. The left ruler (00/40/80/120) has nothing to do with the subject.
- Good to keep: the slow outline draw-on, the gonial-angle arc with a degree label, the cold charcoal ground, and the subject placed right of center.

## Research notes
- The defining gesture is **"Bye Bye" mewing / 🤫🧏‍♂️**: index finger to closed lips ("shh, I'm mewing, can't talk"), then the finger points at or slides along the jawline ("look at this jaw", i.e. mogging the viewer). It started with a June 2023 TikTok edit of a male model set to Lumi Athena's slowed phonk track "ICEWHORE!" and spread from late 2023, ending up in classrooms as a dismissive "can't talk" gesture. (Know Your Meme: "Bye Bye" Mewing Shh, Mewing; dictionary.com slang)
- The source is Mike and John Mew's "orthotropics": tongue flat on the roof of the mouth, lips sealed, teeth lightly together. Its standard visual is a **sagittal diagram** showing the tongue low (before) and the tongue up against the palate (after). Mainstream orthodontics does not support it, and the trend is half ironic. (Wikipedia, Mewing (orthotropics); Healthline; WebMD)
- The edit look, from the phonk/mogging edit genre: near-monochrome, high-contrast **side-profile** shots, hard rim light on the jaw, slow push-ins, slowed-and-reverbed audio, a slight chromatic ghost, cold "ice" grading, and before/after split comparisons ("day 1 vs day 365").
- **How it differs from looksmaxxing:** looksmaxxing is frontal, gold, golden ratio, face-mesh analysis. Mewing is **profile only, ice cyan, tongue/palate, the shh-and-jaw gesture and a single jaw angle**. Never show a frontal face, a golden spiral or gold.

## Concept
"Shh. I'm mewing." A cold, slowed phonk edit of a single male side profile in silhouette. The only bright thing is a rim of ice light on the jaw. A hand comes up: shh, then the finger slides along the jawline. The edit cuts inside the skull to the tongue pressing the palate, wipes from a soft BEFORE jaw to a sharp AFTER jaw, then pulls back to the opening shot. It is deadpan and half ironic, and it looks like a clip.

## Storyboard: 36 s seamless loop, 5 scenes
Canvas 1600x900, `xMidYMid slice`. Subject lives in **x 1020-1560, y 90-740**. Keep x 420-1000 (text column) and y > 760 (message box) free of anything bright. Each scene is a `<g>` whose opacity and transform run on one shared 36 s keyframe timeline, with each scene's on-window expressed as percentages (8 s = 22.2%). The camera is one wrapper `<g class="cam">` per scene with `transform-origin` on the jaw corner (about 1180 610). Every transition lasts at least 0.8 s, there is at most one cut per 6 s, and no full-frame luminance jump: crossfades go through the dark ground, never through white.

| # | Time | Composition | Motion | Camera | Out-transition |
|---|------|-------------|--------|--------|----------------|
| 1 PROFILE | 0-8 s | Black silhouette head facing right, chin slightly raised. A thin ice rim traces nose, lips, chin and jaw to the ear. Faint horizontal "Frankfurt" guide line. | The rim draws on along the jaw (stroke-dashoffset, 0-3 s), then one soft light sweep (blurred gradient band, 1.2 s) slides along the jaw, ear to chin, once. | Slow push-in, scale 1.00 to 1.10 toward the jaw corner, ease-in-out. | 1 s crossfade through dark, with the next scene starting at scale 1.06 so the push appears to continue. |
| 2 SHH | 8-15 s | Same profile, tighter. The hand enters from lower right: index finger to lips, other fingers curled (pose A, 8-11 s). It then moves to pose B, finger touching under the ear, and slides along the jawline to the chin (11-14 s). | Hand rises translateY 80 to 0 (1 s). Pose A to B is a 0.8 s crossfade between two traced hand paths, then the B group translates along the jaw vector (about 230 px, rotate -8 deg). A chromatic ghost (two copies of the rim, cyan +4 px and rose -4 px at 0.35 opacity) drifts apart and back over 6 s. | Dutch tilt 0 to -2.5 deg, slow pan left 40 px. | Iris/vertical wipe: a soft-edged mask rectangle slides right to left over 1 s, revealing scene 3 behind it. |
| 3 CROSS-SECTION | 15-22 s | Sagittal cut of the same profile in line art: skull outline, maxilla, hard palate, teeth, mandible, airway. **Tongue inside the mouth**, low at first. | The tongue path morphs low to high against the palate. Do it as a crossfade between two traced tongue shapes plus a scaleY 0.9 to 1.0 on the high one over 3 s, with two small up-arrows. The gonial arc sweeps and its label crossfades "128°" to "112°". The airway dashes flow slowly. | Slow tilt-down pan 30 px, scale 1.04 to 1.0 (a gentle pull-back that reads as "studying"). | 1 s crossfade. |
| 4 BEFORE / AFTER | 22-29 s | Full profile again, split by a vertical divider line with a small round handle. Left of the divider: the soft, recessed "before" jaw (same head, rounder chin, lower tongue). Right: the sharp "after" jaw. Small caps labels "DAY 1" and "DAY 365" near the top of the subject area. | The divider slides from x 1060 to x 1500 over 3 s (eased), clipping the two versions (one `clipPath` rect animated by transform). Holds 2 s. The rim on the after jaw gets one light sweep. | Static, with a very slight scale 1.0 to 1.02. | Crossfade 1 s into a closer frame. |
| 5 MOG | 29-36 s | Low-angle close-up of jaw and chin from scene 1, lit from behind, with slow ice particles (20-30 tiny dots) drifting up. A small drawn shh glyph (finger-to-lips line icon, no emoji font) fades in near the top right of the subject zone, then out. | Particles drift (translateY -60, 12 s linear, staggered). The rim brightens once over 2 s and fades back. | Pull-back from scale 1.25 to 1.00 and rotate -2.5 to 0 deg, landing **exactly on scene 1's first frame** (same transform, rim fully drawn at reduced opacity so scene 1's draw-on starts from a faint rim). | Seamless: frame 36 s = frame 0 s. |

**Reduced motion / resting state:** in plain markup show scene 4 composed statically: profile with the sharp jaw, a faint ice rim, the divider at x 1280 with DAY 1 / DAY 365, and the shh hand (pose B) resting on the jaw at 0.6 opacity. All other scene groups start at `opacity="0"` in markup, and only CSS brings them in. That one still frame says "mewing" on its own.

**Phone portrait:** wrap the subject in a nested `<svg x="800" width="800" preserveAspectRatio="xMaxYMid meet">`, so a narrow box keeps the head on the right edge rather than cropping it, and drop the particles via `@media (max-aspect-ratio: 3/4)`.

**Budget:** under 55,000 characters. Roughly 4 heads x 3 tone layers at about 2.5 KB each after simplification, 2 hand poses at about 1.5 KB, cross-section about 5 KB, CSS about 6 KB. Use `<use>` to reuse the head silhouette across scenes 1, 2, 4 and 5 rather than duplicating it.

## Blender models (headless bpy 5.3, ortho camera, trace with potracer)
1. **Male head, side profile.** Neutral male head (sculpted or built from a subdivided base mesh), young adult, short cropped hair, no beard. Exaggerate the mewing ideal: forward-grown maxilla, defined chin, **sharp gonial angle about 112-115 deg**, flat under-chin (strong cervicomental angle), slight upward chin tilt. Make a second shape key, "before": rounder chin, retruded mandible, softer gonial angle about 128 deg, a bit of submental fullness. The camera is orthographic, exactly lateral (looking -X), so it is a pure profile. Render each as separate passes: (a) silhouette mask, (b) rim-light-only mask, thresholded into a thin crescent along nose, lips, chin and jaw, (c) optional mid-shadow on cheek and neck. Each pass gets one potrace with turdsize about 20 and alphamax 1.0, then paths are simplified to about 1 px tolerance.
2. **Hand, two poses.** A rigged or simple hand mesh, right hand, seen from the same lateral camera. Pose A: index finger extended vertical, fingertip at the lips, other fingers curled, thumb tucked (the shh). Pose B: index finger extended horizontal along the jaw, fingertip under the earlobe, palm toward the face. Render as silhouette plus rim pass in the same light as the head, so it composites seamlessly. Keep the wrist cut off by a soft gradient mask at the frame's lower right.
3. **Skull cross-section.** Boolean-slice the head at the midsagittal plane. Inside it, simple modeled parts: cranium shell, maxilla with hard palate, upper and lower incisors and molars as blocks, mandible, a tongue blob (two shape keys: low/resting and high/flat against the palate), airway tube, hyoid dot. Render with Freestyle line art only (crease plus silhouette, 2 px), white on black, and trace each part separately so the tongue can be its own animated path.

**Lighting (all renders):** a single strong area light behind the subject and slightly above (about 150 deg azimuth from camera, 20 deg elevation), cold white 7500 K. No front key: the face should be about 95% black with only a rim. A very weak cool fill (about 3%) from camera left, only to separate the hair from black. The world is black. Thresholding produces the silhouette and rim masks, and the colors in the SVG are applied by fill, not taken from the render.

## Palette (makeColors, verified: no "won't paint" lines)
Ice, not gold. Dark is primary: the edit at night. Light is "frosted x-ray film".
- roles: accent `#5cc8e8` (ice cyan), danger `#e2505a`, success `#49c08a`, warning `#dcae48`, pro `#9b86e6`
- dark: surface-0 `#0b0e12`, surface-1 `#12171d`, surface-2 `#192029`, surface-3 `#1f2731`, text-primary `#eef6fc`, text-secondary `#c2d0dc`, text-muted `#8fa1b2`
- light: surface-0 `#e3eaf0`, surface-1 `#ebf1f5`, surface-2 `#f4f7fa`, text-primary `#0e1822`, text-secondary `#2f4152`, text-muted `#4a5d6f`
- Scene colors: ground `#07090c` to `#0e1319` radial (lighter behind the head). Silhouette `#030405`. Rim `#d8f3ff` with a `#5cc8e8` glow (feGaussianBlur 6, at most 3 filters total). Chromatic ghost `#5cc8e8` / `#ff6f8a` at 0.3. Labels `#8fb4c8`. Light mode (`@media (prefers-color-scheme: light)`): ground `#dfe7ee` to `#c9d5df`, silhouette `#1a2430`, rim `#ffffff` over a `#5cc8e8` glow. It reads like a backlit radiograph, a second version of the idea rather than an inversion.

## Type (generic families only)
| Part | family | weight | letterSpacing | size / lineHeight | note |
|---|---|---|---|---|---|
| Text | `sans` | regular | 0.2 | 15 / 24 | clean, cold |
| Heading | `sans` | bold | 3 | 18 / 26, italic | the edit-caption look: wide, slanted, deadpan |
| UserMessage | `sans` | semibold | 0.6 | 15 / 23 | |
| AssistantMessage | `sans` | regular | 0.2 | 15 / 24 | |
| ToolUse | `mono` | n/a | n/a | n/a | color accent ice `#9fdcf0` (dark) via rule |

## Message style
- **UserMessage:** solid `#141b23` (dark) / `#f4f8fb` (light, via `bg-user-message` in colors.inputs) plus a vector `slice` fill with one corner chamfered at a sharp angle, the "jaw corner", in the bottom-right only. Add a 1 px ice line `#5cc8e8aa` along the chamfer. Radius 2 elsewhere. No rotate: mewing is rigid.
- **AssistantMessage:** `surface-1` solid, radius 2, padding 14, a 2 px left edge in `#5cc8e866` drawn in the vector fill, no shadow.
- **ToolUse:** `backgroundColor` `#0e141acc`, radius 2, paddingX 8, mono, ice text.
- Every message background must be solid or nearly so, because the scene moves under it.

## Sound
- Ambience (a slowed-phonk mood, kept very quiet): a sub drone at about 49 Hz with a slow 0.1 Hz swell, a second drone a fifth up (about 73 Hz) very low, and a faint filtered "cold air" noise layer (band around 3-5 kHz, very low gain). Add a sparse scatter of glassy high ticks, like ice crystals, about every 15-25 s. No beat and no cowbell; it only hints at phonk.
- Cues: `send` = short downward sine glide, a slowed "shh" feel. `click` = dry tiny tick. `tool` = soft muted knock. `done` = two low notes a minor third apart with a long reverb-like tail. `ask` = single soft high ping. `error` = low detuned thud. `compact` = filtered noise whoosh. Use none of the ICEWHORE melody or any real track.

## Avoid
- Frontal faces, face meshes, golden-ratio spirals, gold: that is the looksmaxxing theme.
- Emoji, or text drawn as fonts inside the SVG beyond short small-caps labels (DAY 1, DAY 365, 112°, GONIAL). No embedded fonts or images.
- Any real person's likeness (models or influencers from the edits), Mew's portrait, TikTok/CapCut UI or logos.
- Fast phonk-edit flicker, strobe cuts, beat-synced flashes, shake. Everything slow, and every cut at least 0.8 s of crossfade through dark.
- A tongue drawn outside the mouth, or a cartoon tongue sticking out.
- Medical claims in labels ("fixes jaw" etc.): keep it deadpan and ironic, since the technique is not evidence-based.
- Anything bright in the center column or near the bottom message box.

Sources: [KYM "Bye Bye" Mewing Shh](https://knowyourmeme.com/memes/bye-bye-mewing-shh), [KYM Mewing](https://knowyourmeme.com/memes/mewing), [KYM mewing explainer](https://knowyourmeme.com/editorials/guides/what-does-mewing-mean-the-looksmaxxing-slang-term-and-its-memes-explained), [Wikipedia: Mewing (orthotropics)](https://www.wikipedia.com/wiki/Mewing_(orthotropics)), [dictionary.com: mewing](https://www.dictionary.com/e/slang/mewing/), [Healthline: mewing](https://www.healthline.com/health/mewing)
