# sigma
"Night shift": a 36 s monochrome phonk-edit loop without the speed. Graphite and silver, crushed blacks, rim light, warm window lights as the only warm note and one slow crimson glint. Scene: sigma.svg (~75k chars, 1600x900 slice; figures traced from Blender models in models/sigma/).

Scenes (one 36 s timeline, crossfades >= 0.8 s):
1. 0-6 s skyline in rain, soft moon upper right, slow push-in with 3-layer parallax.
2. 6-12 s the walk: suited man in profile, left third, 8-pose walk cycle (2.4 s, steps), lamps and bokeh pan, wet-street reflection. Out: silver light-sweep wipe.
3. 12-18 s tie adjust: waist-up 3/4 back view, right third, hand at the knot (2 poses), slow zoom, red/cyan rim split, crimson glint at the eye line once (2 s). Out: through black.
4. 18-24 s the howl: wolf on a rooftop ledge, left third, head rises level -> 30 deg -> howl, breath mist, big moon right of centre, camera tilt.
5. 24-30 s rooftop edge (rest frame for reduced motion): man at the parapet, back to camera, faint howling wolf as double exposure in the moon, dark clouds slide behind the haze.
6. 30-36 s skyline again, wider, tiny howling wolf on the far-right tower against the moon; lands on scene 1's first frame.
Global: diagonal rain, static grain (translated, never re-seeded), vignette, faint letterbox. Light mode lifts a silver dawn fog over the night scene.

## makeColors
roles: accent #8fa6bd (cold steel), danger #b3262e (crimson glint), success #5f8f74, warning #b8913f, pro #7d7896
- dark (main): surface-0 #0b0d10, surface-1 #121519, surface-2 #181c21, surface-3 #1d2228, text-primary #eceff2, text-secondary #b8bec6, text-muted #8e959e
- light ("bone card"): surface-0 #e4e2dc, surface-1 #eceae5, surface-2 #f5f4f0, surface-3 #f5f4f0, text-primary #111316, text-secondary #363a40, text-muted #555a61
- messages dark: bg-user-message #1b1f25, text-user-message #eef1f4, bg-assistant-message #111418, text-assistant-message #e6e9ed
- messages light: bg-user-message #d9d7d0, text-user-message #111316, bg-assistant-message #f3f2ee, text-assistant-message #15171a
- glass: { blur: 0, tint: '#0b0d10', opacity: 0 }
- scene grade: blacks #050607, graphite mids, silver highlights #dfe5ea / #cfd8e0, window lights #c9a46a at ~40%

## type
- Text: sans, regular, 15/24, letterSpacing 0.2
- Heading: serif, semibold, 19/28, letterSpacing 2.5 (engraved card type)
- UserMessage: sans, semibold, 15/23, letterSpacing 0.4
- AssistantMessage: sans, regular, 15/24, letterSpacing 0.15
- ToolUse: mono, color #9aa6b2

## style
- UserMessage: bg-user-message, radius 2, borderWidth 1, borderColor #2b323b (light #bdbab2), padding 14, paddingX 18, shadow { y: 6, blur: 18, color: '#0008' }, no rotate
- AssistantMessage: bg-assistant-message near-solid (dark #111418f5), radius 2, borderWidth 0, vector fill slice with a 2 px #8fa6bd hairline on the left edge (lapel stitch), padding 16, paddingLeft 20
- ToolUse: color #9aa6b2, mono, backgroundColor #0e1114ee (light #e9e7e1ee), radius 0, paddingX 10, borderWidth 1, borderColor #20262d

## sound
Night city with a phonk undertone, no beat loop.
- ambience: sub drone ~49 Hz sine with a slow 20 s swell; low-passed noise (~600 Hz) slowly panned for rain and traffic; a very sparse (1 per 25-40 s) quiet metallic ping at 1.6-2.2 kHz.
- cues: send = short pitched-down sub thump (120 ms); tool = dry tick; done = low distant howl glide 330 -> 440 -> 392 Hz over 1.2 s with soft attack and tail; ask = two low minor notes; error = short detuned low buzz; compact = soft tape-stop down-glide; click = muted tap.
