# grindset
Concept: "4:00 AM. While they sleep." A 36 s slow-motion morning-to-night grind montage, graded steel-black with one warm gold highlight per shot. Ironic but clean: a polished edit, not a meme collage. Dark is the idea (ship `only: 'dark'` unless a light "5am office" scene is added later; the scene has no light-mode variant yet).

## Scene (sketches/grindset.svg, ~40k chars, pure vector)
Six shots x 6 s on one 36 s clock, 0.8 s crossfades, letterbox bars with a one-line caption top right and a faint ▲/▼ percent ticker under it (no real symbols).
1. Alarm 4:00: traced bedside clock, gold 7-segment "4:00" drawn as SVG on its face, colon breathes at 1 Hz, blinds top right, push-in; a gold light leak sweeps out. `4:00 AM`
2. Black coffee: traced matte mug at right, three steam ribbons, faint cold-shower streaks at left edge, slow pull back. `NO DAYS OFF`
3. The chart: monitor at right with candles and a gold line that draws in, slow lateral dolly, slow cyan/red offset slide. `SLEEP IS A TAX`
4. Suit at the window (hero, resting frame): faceless man in a suit from behind with a thin gold rim, dawn band, low skyline with sparse gold windows, pull-back reveal. `WHILE THEY SLEEP`
5. The watch: traced wrist, steel case and bracelet at upper right, SVG gold indices and hands at 4:00, specular sweep across the crystal, then a whip pan with motion streaks. `TIME IS MONEY`
6. Night car: traced generic wedge supercar at left, headlight glows, wet reflection, gold/red city streaks; the glow swells and fades into shot 1's digits. `RISE AND GRIND`
Overlays: drifting film grain (5%), vignette, dark centre band to keep the text column quiet. Nothing bright in the middle or below y 680. Phone (portrait aspect) moves side subjects to the middle with a media query. Reduced motion shows shot 4 only.
Models: models/grindset/*.py (Blender, traced with tools/trace.py).

## makeColors
- roles: accent #d8ad4f (gold), danger #e5544b, success #3ccf7e, warning #f08a2c (orange, apart from the gold), pro #8f9bff
- light roles: accent #8a6414, danger #b02a22, success #1c7a46, warning #9a4f00, pro #4b52c4
- light: surface-0 #e7e4dd, surface-1 #efece6, surface-2 #f6f4ef, text-primary #121316, text-secondary #383a40, text-muted #55585f
- dark: surface-0 #090a0c, surface-1 #101216, surface-2 #16191e, surface-3 #1c2026, text-primary #f2efe8, text-secondary #c8c4ba, text-muted #9d998f

## style (generic families only)
- Text: sans, regular, letterSpacing 0.2, 16 / 25
- Heading: sans, bold, letterSpacing 2.5, 20 / 28 (top-bar caption feel)
- UserMessage: sans semibold, letterSpacing 0.6, 16 / 24; backgroundColor #16191ef2, radius 2, border 1 #d8ad4f, paddingX 16, paddingY 12, shadow {y 6, blur 18, #0008}; no rotate
- AssistantMessage: sans regular, 0.2, 16 / 25; backgroundColor #101216f0, radius 2, paddingX 18, paddingY 14, fill.vector with a 3 px gold bar on the left edge only
- ToolUse: mono, color #d8ad4f (dark) / #8a6414 (light), backgroundColor #0d0f12f5, radius 2, paddingX 10
- colors.inputs: bg-/text-user-message and bg-/text-assistant-message per mode; light gets #f6f4ef / #121316 with the same gold border

## sound
Ambience: A1 (55 Hz) sine drone plus a soft fifth, very low gain, 0.05 Hz swell; scatter of soft high ticks at ~0.3/s like a watch. Cues: send = dry A3 to E4 two-tone, tool = muted tick, done = soft metallic ping with a short gold shimmer, error = low dull thud, compact = filtered whoosh, ask = two soft ticks, click = tiny tick.
