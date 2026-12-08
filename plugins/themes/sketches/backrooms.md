# backrooms
Concept: "Camera found, tape still running." A 36 s camcorder loop through Level 0: mono-yellow rooms, damp carpet, humming drop ceiling, empty openings with more rooms behind, a tall featureless figure far away once, then the tape wraps to where it started.
Scene: backrooms.svg (~78k chars). Built in Blender (models/backrooms/level0.py: one seeded module set, walls with 1.2 x 2.1 openings, 0.6 x 1.2 ceiling tiles, 2x4 panels every 2.4 m, one dead tube, damp patch, capsule figure), rendered unlit per surface (flat_render.py) and traced to flat tones (trace_room.py); wallpaper lines + chevrons and ceiling seams are projected from the 3D scene as vector lines.
Shots: 1 room with wall left / opening right (0-6 s, push-in, pan left out) - 2 corridor with side openings (6-12, dolly, one panel dip at 9 s) - 3 looking up at the drop ceiling, dead tube (12-18, tilt settle) - 4 through a wide opening, figure in the far right gap (18-24, slow zoom, figure 0 -> .75) - 5 turn away, carpet + damp patch (24-30, pan right) - 6 shot 1 again converging to its start (30-36).
Overlay: PLAY / SP / SEP. 23 1996 / counter (tens of seconds step every 6 s) in blocky vector glyphs, corners pinned with @media on narrow boxes; drifting grain, static scanlines, 12 s tracking band with a 5 px offset strip, red/cyan edge copies drifting 1.5-3 px (6 px once at the 24 s cut), handheld sway (36/12 s), -1.5 deg Dutch angle, lens vignette. Nothing faster than one change per 0.5 s. Reduced motion: shot 1 with overlay. Dark: a #0d0b04 veil at .55.

## makeColors (roles: accent #8a6f12, danger #b0412c, success #5f7a2e, warning #a8740a, pro #6d5a8a)
Light ("lights on"):
- surface-0 #e2d695, surface-1 #eae0a6, surface-2 #f2eabb, surface-3 #f2eabb
- text-primary #262005, text-secondary #4d430e, text-muted #645818
Dark ("after hours"):
- surface-0 #16140a, surface-1 #1f1c0e, surface-2 #282412, surface-3 #2d2814
- text-primary #f0e9b8, text-secondary #cfc88f, text-muted #a8a16c
- dark roles: accent #d9c441, warning #e0a83a

Scene tones: wall #c9b552, wall shade #a8953c, far wall #bbad61 / #d7c66a, ceiling #d8d0a0, seams #a59c6c, panel #fff6c8, carpet #8a7b38, damp #5a4e1e, wallpaper line #6b5e28 @ .3, figure #1d1a0c, overlay #f2efd8 with #1a1604 shadow.

## style
- Text: mono, regular, fontSize 15, lineHeight 24, letterSpacing 0.2 (tape log)
- Heading: sans, semibold, fontSize 17, lineHeight 24, letterSpacing 2 (signage)
- UserMessage: mono medium 15/24, letterSpacing 0.4; backgroundColor surface-2 (solid), radius 0, borderColor #8a7a2c, borderWidth 1, padding 14, shadow {x 0, y 2, blur 0, color #1a160433} (index card)
- AssistantMessage: mono regular 15/24, letterSpacing 0.2; backgroundColor surface-1 (solid), radius 0, paddingX 16, paddingY 12, borderColor #b7a34655, borderWidth 1, no shadow
- ToolUse: code, color text-muted, backgroundColor surface-0, radius 0, paddingX 8
- Keep every message background opaque (bright, busy backdrop).

## sound
Ambience: 60 Hz sine hum (very low) + 120 Hz lower, narrow band-pass noise 8-10 kHz ballast whine barely audible, gain wobble ~9 s; rare soft low thump every 20-40 s.
Cues: click = dry tick; send = tape-transport clunk (low noise, 80 ms); done = soft hum swell; error = hum dropout 150 ms. No chimes.
