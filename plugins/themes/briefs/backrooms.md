# backrooms — edit brief (ronde 2)

## Critique of sketches/backrooms.svg (screenshots in /tmp/claude-0/s/043917509924/scratchpad/r-backrooms/a.png, phone.png)
- Reads as "clean yellow hospital corridor", not Backrooms. One long symmetric one-point hallway is the wrong architecture: Level 0 is a maze of *rooms*, wall segments standing at random, openings with no doors, corners everywhere, no end.
- Floor is gridded linoleum tiles. It must be soft, dull, stained carpet with no grid at all. The grid belongs on the ceiling.
- Wallpaper is wide flat bands. The real thing is a busy, fine pattern: thin vertical lines with small chevron or arrow motifs between them, washed out and slightly sick yellow-green.
- Two dark closed doors. Level 0 has no doors, only empty rectangular openings that show more yellow rooms behind.
- Glowing end-of-hall at x 1130 sits next to the text column and is the only focal point. Too heavenly, it should be dim and oppressive.
- No found-footage layer at all: no camcorder overlay, no grain, no edge bleed, no handheld motion. That is half the recognition.
- Phone crop (430 wide) shows only a striped wall. Nothing tells you where you are.
- Good to keep: the drop ceiling with recessed light panels, the hue family, slow hum timings, no flashing.

## Concept
"Camera found, tape still running." A 36 s loop of a camcorder tape: someone walks slowly through Level 0, turns corners, looks through openings, sees something tall standing far away, turns back, and the tape wraps to where it started. Everything is the same mono-yellow, same hum, and the loop itself is the horror: you never get out. The camera is the narrator: limited view, slow sway, small corrections, VHS softness. No jump scare, no gore, no fast flicker.

## Reference facts (research)
- Origin photo: yellowed rooms with patterned wallpaper, indistinct carpet, bright fluorescents, tiled drop ceiling, shot at a slight Dutch angle (identified as a 2002/2003 Oshkosh store renovation photo). The Dutch angle is worth copying: tilt the camera 1-2 degrees.
- Level 0 lore: mono-yellow walls, damp carpet, constant fluorescent hum louder than normal, non-Euclidean layout, no two rooms alike; wiki lore mentions "a strange love for arrows and vertical lines" in the wallpaper and a chevron pattern.
- Kane Pixels look: built in Blender, then degraded to VHS (grain, softness, date overlay), single handheld camcorder. Own art only: do not copy his entities or overlay layout. Our entity is a generic, featureless tall thin shape.

## Storyboard (36 s seamless, 6 scenes x 6 s, 1.2 s crossfade overlapping each cut)
Global layers on top of every scene: camcorder overlay, grain, edge chroma, vignette, tracking band (see "Found-footage layer").

| # | t (s) | Shot | Motion | Out |
|---|-------|------|--------|-----|
| 1 | 0-6 | Wide room, three-quarter view: wall segment left, opening right showing another lit room, ceiling grid overhead. Vanishing point left of center (x ~660, y ~360): beside the text column on desktop, still inside the 430 px phone window. | Slow push-in scale 1.00 -> 1.06, handheld sway on. | Crossfade + 40 px pan left (camera "turns"). |
| 2 | 6-12 | Low angle down a short corridor with an opening on the right wall at mid distance, ceiling panels receding. | Dolly forward (scale 1.0 -> 1.08, translateY -12). One panel group dims 100% -> 82% -> 100% over 1.4 s at t 9. | Crossfade. |
| 3 | 12-18 | Looking up: close drop ceiling, two 2x4 light panels with diffuser grid, one with a dead tube (darker half). Wall top and wallpaper pattern edge in lower-left. | Slow tilt: translateY +30 then settle, rotate -1.5 -> 0 deg. | Tilt back down, crossfade. |
| 4 | 18-24 | Through an empty doorway: frame of the opening in foreground (dark-ish near edges), beyond it rooms stacked into haze. Far away, in a 3rd opening, a tall thin silhouette (fills ~6% of frame height), right third, upper half. | Very slow zoom toward it scale 1.0 -> 1.12 over 6 s, sway reduced (camera "holds breath"). Silhouette opacity 0 -> .75 -> .75. | Hard-ish cut softened to 0.4 s fade, plus one chroma split widening 2 -> 6 px for 0.5 s (single event). |
| 5 | 24-30 | Same doorway, silhouette gone. Carpet close in the foreground, darker damp patch. | Fast-feeling but still slow pan right 60 px over 6 s ("turn away"), sway amplitude up 1.5x. | Crossfade. |
| 6 | 30-36 | Return: framing converges onto scene 1's composition (same Blender camera with offset that animates back to scene 1's start). | Ends at exactly scene 1's transform state, so t 36 == t 0. | Loop. |

Timing rule: every CSS animation period divides 36 s (36, 18, 12, 9, 6, 4) so the whole SVG loops cleanly. Use one master `animation: 36s linear infinite` per scene group with keyframe opacity windows, plus sway on a wrapper.

## Camera (CSS transforms on wrapper groups)
- `#cam` wrapper: handheld sway = two nested groups, translate keyframes with 4-5 off-grid points, periods 9 s (x amplitude 8 px) and 12 s (y amplitude 5 px), plus rotate -0.6..+0.6 deg on 18 s. ease-in-out. Base rotate -1.5 deg (Dutch angle).
- Per scene group: its own scale/translate push as in the table, transform-origin set near its vanishing point.
- Scale never below 1.04 on the wrapper so sway never shows edges.

## Found-footage layer (vector only, corners only)
- Top-left: "PLAY" with a solid right-pointing triangle, and a small blinking-free "SP". Top-right: date "SEP. 23 1996" and below it a running counter "0:00:00". Draw all glyphs as 7-segment or blocky vector paths (no `<text>`, no fonts). Off-white #f2efd8 with 2 px dark offset shadow #1a1604 at 60%.
- Counter: animate by swapping 6 pre-drawn digit groups for the seconds-tens column only (opacity steps, 1 change per 6 s). Never animate the ones column (1 Hz change is ok legally but busy; skip it).
- Grain: one `<pattern>` of ~60 tiny dots, translated in steps every 0.5 s is too fast; instead drift it continuously (translate 0 -> 37 px on 4 s linear). Opacity .07.
- Scanlines: second pattern, 1 px lines every 3 px, opacity .05, static.
- Tracking band: one soft 40 px horizontal gradient band moving top -> bottom over 12 s, opacity .08, with a 3 px horizontal skew of the content it overlaps faked by a duplicated thin strip offset +4 px. One pass per 12 s.
- Edge chroma: a copy of the strongest lines (wall edges, opening frames) in #ff3b30 at x -2 px and #00c8ff at x +2 px, opacity .18, mix-blend screen; offset drifts 1.5 <-> 3 px on 9 s. Widen to 6 px only at the 18->24 s cut.
- Vignette: radial, strong (edges to 70% #1a1604), corners darker, like a cheap lens.
- Reduced motion: the resting markup is scene 1 at t 0 with overlay, grain and chroma at their base values, other scenes at opacity 0, silhouette at 0.

## Blender (bpy 5.3 headless, /tmp/claude-0/s/043917509924/scratchpad/bl/bin/python)
- Build one Level 0 module set in meters: floor 30 x 30 m, ceiling at 2.7 m, drop-ceiling grid 0.6 x 1.2 m tiles as thin raised strips, 2x4 ft light panels (0.6 x 1.2) every 2.4 m, emission strength high, slight warm-green. Random wall segments 0.15 m thick, 2.7 m high, lengths 1.5-6 m, on a 1.2 m grid, with rectangular openings 1.0 x 2.1 m cut in by boolean. Seeded random so it is repeatable.
- Wallpaper: procedural texture = thin vertical lines every 8 cm plus small upward chevrons every 12 cm between them, low contrast (two yellows ~8% apart). Rendered at the sizes used, it should read as texture on near walls and dissolve into flat yellow in the distance.
- Carpet: noise bump, darker, slightly brown-olive, with 1-2 darker stain decals.
- Entity: a simple tall thin capsule-and-cylinder figure 2.6-3 m tall, long arms, no face, matte near-black. Seen only as a silhouette in scene 4.
- Lighting: emission from panels only + weak world fill (#d6c56a). Fog via volume scatter, density low, so distance goes paler and flatter (the "endless" read).
- Cameras: 35 mm-equivalent wide (24 mm lens), height 1.55 m, tilt as per storyboard; 6 cameras, one per scene; scene 6 camera = scene 1 camera with small offset.
- Render: EEVEE, 1600x900, then posterize each frame to 6-7 flat tones in the palette below and trace with potracer (turdsize high, alphamax 1.0, opticurve on) for tonal areas. Render wall/opening edges with Freestyle and trace or export as lines for the chroma copy. Budget per scene ~6-7k chars of path data, total SVG under 55k. Merge same-color shapes into one path. Drop wallpaper detail on far walls; keep it only on the nearest wall plane per scene.

## Palette (makeColors)
Roles (both modes): accent #8a6f12, danger #b0412c, success #5f7a2e, warning #a8740a, pro #6d5a8a. Dark-mode roles: accent #d9c441, warning #e0a83a.

Light ("lights on"):
- surface-0 #e2d695, surface-1 #eae0a6, surface-2 #f2eabb, surface-3 #f2eabb
- text-primary #262005, text-secondary #4d430e, text-muted #645818

Dark ("after hours", panels off, one row still on):
- surface-0 #16140a, surface-1 #1f1c0e, surface-2 #282412, surface-3 #2d2814
- text-primary #f0e9b8, text-secondary #cfc88f, text-muted #a8a16c

Scene tones (raw, for the SVG): wall #c9b552, wall shade #a8953c, wallpaper line #b7a346, ceiling #d8d0a0, ceiling grid #a59c6c, panel #fff6c8, carpet #8a7b38, carpet dark #6b5e28, opening depth #e6d880, entity #1d1a0c, overlay white #f2efd8. Dark mode: same scene but multiply to ~45% and keep one panel row lit; gate with `@media (prefers-color-scheme: dark)` swapping a top `fill-opacity` overlay of #0d0b04 at .55, not separate art.

## Type (generic families only)
- Text: mono, regular, fontSize 15, lineHeight 24, letterSpacing 0.2 (incident-report / tape log)
- Heading: sans, semibold, fontSize 17, lineHeight 24, letterSpacing 2 (signage)
- UserMessage: mono, medium, fontSize 15, lineHeight 24, letterSpacing 0.4
- AssistantMessage: mono, regular, fontSize 15, lineHeight 24, letterSpacing 0.2
- ToolUse: code, color text-muted

## Message style
- UserMessage: backgroundColor surface-2 (solid), radius 0, borderColor #8a7a2c, borderWidth 1, padding 14, shadow { x 0, y 2, blur 0, color #1a160433 } (index card on the wall). Optional vector fill: a thin chevron strip along the top 6 px.
- AssistantMessage: backgroundColor surface-1 (solid), radius 0, paddingX 16, paddingY 12, borderColor #b7a34655, borderWidth 1, no shadow.
- ToolUse: backgroundColor surface-0, radius 0, paddingX 8, color text-muted.
- Keep every message background opaque: the backdrop is bright yellow and busy, 3:1 fails without it.

## Sound (ThemeSound)
- Ambience: drone at 60 Hz sine (mains hum), very low gain; second drone at 120 Hz, lower; a narrow band-pass noise around 8-10 kHz for ballast whine, barely audible; slow gain wobble over ~9 s. Optional scatter: rare soft low thump (distant footstep-like), one per 20-40 s.
- Cues: click = dry short tick; send = tape-transport clunk (low noise burst, 80 ms); done = soft hum swell; error = brief dropout (hum ducks for 150 ms). No chimes.

## Avoid
- Flicker faster than 3x/s, strobe tubes, any big-area light/dark alternation. Lamp dips max one per 6 s scene, each a single smooth 1+ s dip to >=80%.
- Doors, exit signs, people, faces, blood, jump scares, red emergency light.
- Grid on the floor; clean saturated lemon yellow; heaven-white glow at the end.
- Copying Kane Pixels' entity designs, his overlay layout or the original photo.
- `<text>` / fonts in the SVG; overlay glyphs in the center or the bottom band (message box). Subject and silhouette in the outer thirds, upper half.
- Phone crop: pin the overlay corners with nested `<svg preserveAspectRatio="xMinYMin meet">` / `xMaxYMin meet` so PLAY and date always show; keep a vanishing point or opening inside x 600-1000, upper half, in at least scenes 1, 2 and 4 so a phone sees a room, not just a wall.
