# vaporwave — edit brief (ronde 2)

## Critique of the sketch (sketches/vaporwave.svg)
Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-vaporwave/shot-0.png, shot-phone.png
- **It reads as synthwave, not vaporwave.** Striped sun, magenta grid and black palms make a standard "outrun" poster. None of the things that only vaporwave has are in it: checkerboard floor, Win95 windows, Japanese text, dolphins, the dead-mall mood, pastel pink and teal.
- **The bust is the weakest part.** It is a flat lavender blob with circles for curls and a smile drawn as a single line. It has no shading, no face planes and no neck cut. It looks more like a mascot than marble. The plinth is a plain rectangle that floats above the grid with no shadow, so it is not standing on anything.
- **The colors are too saturated and too dark.** Deep purple plus hot pink is the 80s Miami palette. Vaporwave is more washed out: bubblegum pink, mint/cyan, lilac and a milky haze, as if seen through tape.
- **Composition:** the sun sits on the right third and the bust on the left, so the middle is clear for text, which is good. But in the phone crop the sun disappears and the bust fills the column behind the words. Cloud bars cross through the center.
- **Motion:** each element loops on its own and nothing cuts. There are no camera moves or scenes, so it does not work as an edit.
- What to keep: the grid perspective, the striped sun as one motif among several, and palms as silhouettes.

## Research: canonical visuals
- Floral Shoppe (Macintosh Plus, 2011) set the template: a Helios bust, a pink ground, cyan type, a low-res skyline and a checkered food-court floor. ([USC Understanding Vaporwave](https://scalar.usc.edu/works/understanding-vaporwave/vaporwavetopoi.16), [Bandcamp Daily: Iconography of Vaporwave](https://daily.bandcamp.com/features/vaporwave-iconography-column), [TheCollector](https://www.thecollector.com/vaporwave-art-retro-tech-mall-culture/))
- The core vocabulary is palms, dolphins, pools, sunsets, checkerboards, Japanese writing, awkward WordArt-style type, Greek statues, old computer graphics and the empty mall. ([Creative Market moodboard](https://creativemarket.com/blog/moodboard-series-vaporwave), [Adobe](https://www.adobe.com/uk/express/learn/blog/what-is-vaporwave))
- Edit style is a VHS filter over clean digital art: scanlines, slight RGB-channel offset (chromatic aberration), soft horizontal blur, tracking bands and colour bleed. The palette is mostly pink and teal. ([PremiumBeat](https://www.premiumbeat.com/blog/synthwave-vaporwave-visual-styles), [Maxon VHS docs](https://help.maxon.net/rg/en-us/Content/html/Stylize_vhs.html))
- My own observation on how the edits feel: slowed and reverbed, floating and unhurried, objects rotating on their own like a 90s screensaver or a CD-ROM demo. Typical moves are slow dolly-ins on a statue, a window "opening" and becoming the next scene, and the screen filling with a solid colour or a VHS tape wipe.

## Concept
**"ＳＵＮＳＥＴ　ＭＡＬＬ ２０００"**: a screensaver dream in a mall that closed in 1999. A marble bust floats in pastel space, Win95-style windows open onto other places (a checkered atrium, a pool with a dolphin, a grid at sunset), and the camera slides from one window into the next. It is calm, lonely, sweet and a little broken, as if the tape has been played too often. Dark mode is the mall at night under neon. Light mode is the same loop at noon in milky pastel (same scene, with tints changed through `prefers-color-scheme`).

## Storyboard: 36 s seamless loop (6 scenes × 6 s, crossfade/wipe 0.8 s)
The camera moves are `transform` on one `#cam` group per scene (translate/scale, eased with `cubic-bezier(.45,0,.55,1)`). A constant VHS layer sits over everything: scanlines at 6 % opacity, a soft tracking band that crawls downward once every 9 s, and a cyan/pink copy of the key subject offset 2–3 px that drifts slowly. No flicker.

| # | t (s) | Composition | Motion / camera | Transition out |
|---|---|---|---|---|
| 1 HELIOS | 0–6 | Bust in three-quarter profile, **left third** (x 180–560), looking right toward a striped pastel sun at upper right. Low-poly wireframe horizon grid on the floor. Katakana tag 「ヘリオス」 in small cyan in the corner. | Dolly-in scale 1.00→1.08 on the bust. The sun sinks 20 px. Chromatic copy of the bust drifts ±3 px. | A Win95 window scales up from the bust's eye to full frame ("window wipe", 0.8 s). |
| 2 WINDOW | 6–12 | A desktop filled with teal; one large retro window frame (grey bevel, title bar with a gradient from pink to lilac, three blank square buttons) shows a **checkerboard atrium** in perspective, a fountain and two palms in planters. A second small window "ＰＬＥＡＳＥ　ＷＡＩＴ" with a progress bar in the lower right corner. | Camera pans 60 px to the right. The progress bar fills over 6 s. The fountain particles rise slowly. | Push into the window: scale 1→2.2 into the atrium, with the frame passing out of view. |
| 3 ATRIUM | 12–18 | Endless checker floor (pink/white or lilac/mint) receding to a vanishing point **off center at upper right**. A row of Doric columns on the left. A low escalator silhouette. Closed shop with pastel neon "ＯＰＥＮ" sign, not lit. | Slow truck to the left along the columns (translateX −140). The checker floor scrolls toward the camera (pattern offset). Light sweep: one soft diagonal gloss bar crosses the floor once in 6 s. | Horizontal VHS tracking wipe: a 120 px band of RGB-split noise (static, not blinking) slides down and reveals scene 4. |
| 4 POOL | 18–24 | Cyan pool on a checkered rim. A **dolphin** arcs out of the water at the **right third**, with palms in silhouette behind it and a pink sky gradient. Water ripple lines. | Dolphin arc: a 6 s path, half above the water, smooth easing. Ripple rings grow and fade (one per 3 s). Camera tilts up from water level (translateY 40→0). | Crossfade through a solid lilac blend (0.8 s). |
| 5 ORBIT | 24–30 | Black-violet "screensaver space". The bust, a column fragment and a small dolphin figure float and rotate slowly, like floating CD-ROM objects. Japanese tag 「永遠」 in vertical cyan in the top left. Stars as slow points. | Each object rotates ±8° and bobs 10 px with a different phase. Camera zooms out 1.1→1.0. | Scale-down "minimize": the whole scene shrinks into a Win95-style taskbar button at bottom left, then the sunset grid opens. |
| 6 SUNSET GRID | 30–36 | Classic grid floor (cyan lines, pink fog at the horizon), a striped sun at center-right *above* the message area, palm pair on the right, broken column on the left, the bust silhouetted small on a pedestal at far left. | Grid scrolls toward the viewer (one tile per 2 s). Sun stripes slide down slowly. Camera pushes 1.0→1.05 and slides to the left. | The bust silhouette lines up with the scene 1 composition and crossfades into it, which closes the loop. |

Rules for the loop: each scene is a `<g>` with an opacity keyframe on the shared 36 s timeline (`animation: s1 36s infinite`). Every keyframe ends where frame 0 starts. Subjects stay in the left third (x < 560) or the right third (x > 1050) and above y 640. Center (x 560–1040, y 200–700) holds only floor, sky or a faint pattern. **Reduced motion** at rest: show scene 6 (the sunset grid with the bust), all other scenes at opacity 0. Phone crop (xMidYMid slice cuts left and right): place the sun and the scene-6 bust in a nested `<svg>` with `xMaxYMin meet` or move them inward with an `@media (max-aspect-ratio: 3/4)` rule.

## Blender models (render to flat-shaded vector layers via the T0 pipeline)
Render each one orthographic, toon-shaded at 3–4 luminance bands, potrace each band into a path, and keep it under about 6 kB per model.
1. **Classical marble bust** (a Helios-like generic Greek youth, not a copy of a specific museum piece): head in three-quarter view, short curls as sculpted lumps (not circles), a straight nose, empty eyes (no pupils), a neck cut off clean at the chest, and a round socle. Use sculpt or a metaball/subdivided base. 4 bands: highlight `#fff4fb`, light `#f3d6ee`, mid `#c9a7e0`, shadow `#7a5fb5`. Also render a **silhouette-only** version for scene 6.
2. **Dolphin**: a stylized bottlenose, smooth body, arched pose (one frame) plus a straight swim pose for scene 5. Bands in cyan/teal `#bff7ff`, `#5fe3f0`, `#2a9fc0`, belly `#ffd6ef`.
3. **Palm trees**: two variants (straight and curved trunk), 7–9 fronds. Silhouette only, with a single dark tone per mode (dark `#2a0f4a`, light `#7a4f9e`) and a thin pink rim line.
4. **Column**: a fluted Doric column, both full and broken (snapped top, with a chunk on the floor). 3 bands, marble white to lilac.
- **Lighting** (all models): key light low and warm-pink from the right (`#ff7ac8`, toward the sun), a strong cyan rim from back-left (`#4ff0ff`), and a weak lavender fill from the front. The resulting bands show a pink face and a cyan edge, which is the signature look. Use no specular noise, so the result stays clean for potrace.
- Make it all yourself, generic and unbranded.

## Palette (makeColors, tested: no "won't paint" lines, only light-mode git/border warnings below the design system's bar)
Roles (both modes): accent `#ff3fa4` (hot pink), danger `#ff4f6d`, success `#2fd9b8` (mint/teal), warning `#ffb347` (sunset amber), pro `#9b7bff` (lilac).
- **Dark** (mall at night): surface-0 `#140a2b`, surface-1 `#1c1038`, surface-2 `#241644`, surface-3 `#2a1a4e`, text-primary `#fdeeff`, text-secondary `#dcc6f2`, text-muted `#b9a0dc`.
- **Light** (milk-pastel noon): surface-0 `#eadcf5`, surface-1 `#f3e9fb`, surface-2 `#fbf5ff`, text-primary `#24103f`, text-secondary `#47306a`, text-muted `#5e4785`.
- Scene colors (not anchors): sky gradient `#ff9ad5`→`#b18cff`→`#5ad8ff`, grid cyan `#4ff0ff`, sun `#ffe38a`→`#ff6fb5`, checker `#ffd1ec`/`#f8f8ff` (light) and `#3a1f63`/`#ff7ac8` at 40 % (dark), Win95 grey bevel `#c8c0d8` / `#ffffff` / `#6b5f80`, title bar `#ff6fb5`→`#9b7bff`.
- Glass: `{ blur: 6, tint: '#140a2b', opacity: 0.35 }` in dark. Keep the light veil thin (`#fbf5ff`, 0.25).

## Type (generic families only)
| Part | family | weight | letterSpacing | size / lineHeight | note |
|---|---|---|---|---|---|
| Text | sans | regular | 0.6 | 16 / 26 | Airy and a little wide, like a mall-directory sign. |
| Heading | serif | bold | 4 | 22 / 30 | Wide-tracked serif gives the "ＡＥＳＴＨＥＴＩＣ" fullwidth feel without fullwidth glyphs, and fits the classical reference. |
| UserMessage | mono | medium | 0.4 | 15 / 24 | The window's typed text. |
| AssistantMessage | sans | regular | 0.6 | 16 / 26 | Same as Text. |
| ToolUse | code | – | – | – | color cyan (dark `#7be8f5` on solid bg), as a terminal line. |

## Message style: retro window chrome
- **AssistantMessage = Win95-style window** (generic bevel, no logo): `fill.vector` with `slice` and a 26 pt title bar along the top, gradient pink to lilac drawn as two paths, three small blank square "buttons" in the top-right corner slice, and a 2 px light/dark bevel along the edges. `backgroundColor` dark `#1c1038`, light `#fbf5ff` (matches the middle). `radius` 0, `paddingTop` 34, `paddingX` 16, `shadow { x:4, y:4, blur:0, color:'#ff3fa455' }` (hard offset shadow, 90s style).
- **UserMessage** = small dialog: `backgroundColor` surface-2, `borderColor` `#4ff0ff`, `borderWidth` 2, radius 0, hard shadow `{x:3,y:3,blur:0,color:'#4ff0ff55'}`. Optional `rotate` list `[-0.5, 0.5]` (subtle, as a floating desktop).
- **ToolUse**: `backgroundColor` `#0e0620ee` (dark) / `#24103fee` (light), cyan text, radius 0, paddingX 8, reads as a DOS prompt line.
- Check that text stays ≥3:1 on the title-bar colors (the text sits under the bar, so it only needs a solid middle).

## Sound (ThemeSound, numbers only)
- **Ambience** "empty mall": a slow detuned pad (two drones a major seventh apart, lowpass, slow vibrato like tape wow), a quiet pink-noise drone at a fountain-hiss level, and a sparse **scatter** of soft electric-piano/chime notes from a pentatonic set (Major 7th mall-muzak feel, one every 4–9 s). Keep it very quiet.
- **Cues**: send = soft bubbly "blip" (sine, quick pitch-up). done = two-note rising chime with a long reverb tail (slowed muzak). tool = tiny low tick. error = short detuned downward glide, not harsh. ask = a single bell. click = near silent.
- Do not imitate any OS startup sound or system chime.

## Avoid
- No OS logos, no Windows flag or Start-button logo, no Mac apple, no copied Floral Shoppe cover, no real museum-bust photo trace, no brand names (Arizona, Fiji, Sony, etc.), and no real Japanese brand logos. Use generic window chrome only.
- Don't fall back to synthwave alone (black, hot pink and chrome). The checker, window and dolphin scenes carry the identity.
- No flashing glitch: chromatic offset drifts and the tracking band crawls. Nothing alternates light and dark faster than 3/s, and no full-frame static noise.
- Do not put subjects in the center or at the foot. Use no `<image>`, no embedded fonts, no filters stacked on large areas (performance), and keep it under ~55 k chars.
- No pure white or black large areas: tint everything toward pink, lilac or cyan.
- Use Japanese text only as sparse short decorative tags, since the scene cannot rely on font glyphs (draw as paths or skip).
