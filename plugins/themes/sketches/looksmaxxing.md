# looksmaxxing
Concept: "FACE SCAN // ASCENSION". A cold, clinical face-analysis edit: one anonymous plaster bust (Blender, no likeness) is scanned, measured, rated and "ascends". Near-black stage, hard cold rim light, pale-gold measurement overlays, one ice-blue scan accent. Figure lives in the right third (left third in the eye macro); center and bottom stay empty.

Backdrop: looksmaxxing.svg, 36 s seamless loop, 6 scenes x 6 s (0.8 s crossfades, 1.2 s wipes into scenes 3 and 6):
1. Side profile, rim light, push-in 1.00 -> 1.08 on the jaw; gold gonial line draws chin -> gonion -> ramus, `GONIAL ANGLE 118°`. (Resting state for reduced motion.)
2. Front scan: one ice-blue band sweeps top to bottom once, 44 landmark dots fade in row by row, thin mesh, slight drift up.
3. Eye macro (2.6x, eyes on the left third): red canthal lines, `+6° CANTHAL TILT / HUNTER EYES`, iris glow fades up and down once, 40 px pan, held red/cyan offset copy fades in before the cut.
4. Ratios: pull out 1.15 -> 1.0; facial thirds, FWHR box, midface bracket, golden spiral draws over the cheek; ruler ticks on the right edge.
5. Rating card (top-left, outline): JAWLINE/EYES/SYMMETRY/MIDFACE/HARMONY bars fill; PSL steps 5.5 -> 6.5 -> 7.5 every 2 s; three-quarter bust.
6. BEFORE (soft-jaw variant, dim, left third) | AFTER (rim-lit, right third, slow push), `ASCENDED`; crossfades back to the profile.
Overlays: slow light sweep (once per scene), vignette, static film grain, top HUD title. Nothing alternates faster than 1x/s.
Models: models/looksmaxxing/bust.py (SDF bust: square jaw, sharp gonion, crop, almond eyes +9 deg tilt; VIEW=front|profile|tq|before|eyes, `before` = round soft jaw, `eyes` = close render for the macro; writes landmark JSON), compose.py (builds the SVG).

makeColors roles: accent #b8963e (dark #e8d9a8), danger #b5483a, success #5b8f6a, warning #c99a2e, pro #6f8fb8 (dark #a9c4e6)
- dark: surface-0 #0a0a0b, surface-1 #111113, surface-2 #18181b, surface-3 #1f1f22, text-primary #eeeae0, text-secondary #c9c4b6, text-muted #9d978a
- light ("clinic white / lab report"): surface-0 #eeede9, surface-1 #f4f3f0, surface-2 #fbfaf8, surface-3 #fbfaf8, text-primary #141416, text-secondary #3f3e3b, text-muted #5c5a55
Scene colors: bg #15171b -> #050506 radial; matte plaster ramp #0a0a0c / #25262a / #4f5056 / #8a8984 / rim #dfe3ea (before: #0b0b0d / #1d1e21 / #3a3b3f / #66676a); overlay gold #e8d9a8; scan #a9c4e6; canthal red #d0503f; glitch #c0473a / #4fa3b8.

Type (style):
- Text: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.2
- Heading: sans, semibold, fontSize 17, lineHeight 24, letterSpacing 2.5 (spaced-caps report)
- UserMessage: mono, medium, fontSize 14, lineHeight 22, letterSpacing 0.5; bg #141416 (dark) / #fbfaf8 (light), 1px border #e8d9a855, radius 2, paddingX 14, paddingY 10, no shadow; optional gold scan-frame corner brackets
- AssistantMessage: sans, regular, fontSize 15, lineHeight 24; backgroundColor surface-1, radius 2, padding 14, 2px gold left edge, no shadow
- ToolUse: code family, color #e8d9a8 (dark); bg #0f0f11ee, radius 2, paddingX 8
Sound: quiet and sparse. Ambience: low cold sine drone ~55 Hz + faint airy pad (~1.6 kHz filtered noise) + soft ruler ticks every 4-8 s. Cues: send = dry tick; tool = two quiet scanner blips; done = glass ping then a second at 1.618x; error = low muted thud; click = tiny tick.

Phone (max-aspect-ratio 3/4): bust groups shift into the visible strip (.R -430, eye macro +510, before/after scaled .75 side by side).
