# vaporwave
Concept: "SUNSET MALL 2000", a screensaver dream in a mall that closed in 1999. A marble bust floats in pastel space, retro windows open onto other places, the camera slides from one into the next. Calm, lonely, sweet, a little broken (VHS tape played too often). Dark = the mall at night under neon; light = the same loop at milky-pastel noon (tints via prefers-color-scheme).

Scene: vaporwave.svg (~54.8k chars, pure vector). Models from Blender (models/vaporwave/: bust.py, dolphin.py, palms.py, column.py), traced with tools/trace.py plus an extra cyan-rim / pink-belly hue layer.
36 s seamless loop, 6 scenes x 6 s:
1. HELIOS: bust (three-quarter, left third, cyan rim + RGB-offset copies) faces a striped sun upper right over a wire grid; katakana tag as strokes. Dolly-in 1.00 to 1.08, sun sinks 20 px.
2. WINDOW: teal desktop, retro window opens from the bust's eye onto a checker atrium (fountain, palms in planters); "please wait" window whose bar fills over 6 s. Pan 60 px, then push 2.2x into the window.
3. ATRIUM: checker floor to an off-center vanishing point, three Doric columns, closed shop with an unlit OPEN sign, escalator rail. Truck left 140 px, floor zooms, one gloss bar crosses. Out: VHS tracking band slides down.
4. POOL: pink sky, palms with pink rim, dolphin arcs out of the water at the right third, checkered rim, ripples every 3 s, tilt up 40 px. Out: through a solid lilac blend.
5. ORBIT: violet screensaver space, bust / broken column / dolphin float and rotate +-8 deg, vertical katakana tag, slow stars. Out: minimizes into a taskbar button bottom left.
6. SUNSET GRID (resting state): striped sun center-right, cyan grid scrolling toward the viewer, pink fog, palm pair right, broken column and bust silhouette on a pedestal far left. Push 1.05 and slide left, crossfades into scene 1.
Overlay: scanlines, a soft band crawling down every 9 s, drifting cyan/pink chroma copies. No flashing. Phone (max-aspect-ratio 3/4): side subjects move inward, the window scene scales to fit.

## makeColors (roles both modes: accent #ff3fa4, danger #ff4f6d, success #2fd9b8, warning #ffb347, pro #9b7bff)
Dark (mall at night):
- surface-0 #140a2b, surface-1 #1c1038, surface-2 #241644, surface-3 #2a1a4e
- text-primary #fdeeff, text-secondary #dcc6f2, text-muted #b9a0dc
Light (milk-pastel noon):
- surface-0 #eadcf5, surface-1 #f3e9fb, surface-2 #fbf5ff
- text-primary #24103f, text-secondary #47306a, text-muted #5e4785
Scene colors: sky #ff9ad5 / #b18cff / #5ad8ff, grid #4ff0ff, sun #ffe38a to #ff6fb5, checker #ffd1ec/#f3e9fb (light) and #3a1f63/#ff7ac8 (dark), bevel #c8c0d8/#fbf5ff/#6b5f80, title bar #ff6fb5 to #9b7bff, marble #fff4fb/#f3d6ee/#c9a7e0/#7a5fb5, rim cyan #8ff4ff, palms #2a0f4a (dark) / #7a4f9e (light).
Glass: dark { blur 6, tint #140a2b, opacity 0.35 }, light { tint #fbf5ff, opacity 0.25 }.

## style
- Text: sans, regular, letterSpacing 0.6, fontSize 16, lineHeight 26 (mall-directory sign)
- Heading: serif, bold, letterSpacing 4, fontSize 22, lineHeight 30 (wide-tracked "aesthetic")
- UserMessage: mono, medium, letterSpacing 0.4, 15/24; backgroundColor surface-2, borderColor #4ff0ff, borderWidth 2, radius 0, shadow {x 3, y 3, blur 0, color #4ff0ff55}, rotate [-0.5, 0.5]
- AssistantMessage: sans regular 0.6, 16/26; retro window: fill.vector with slice, 26 pt title bar (pink to lilac, two paths), three blank square buttons in the top-right corner slice, 2 px light/dark bevel; backgroundColor dark #1c1038 / light #fbf5ff, radius 0, paddingTop 34, paddingX 16, shadow {x 4, y 4, blur 0, color #ff3fa455}
- ToolUse: code, color #7be8f5, backgroundColor #0e0620ee (dark) / #24103fee (light), radius 0, paddingX 8 (DOS prompt line)

## sound
Ambience "empty mall": two detuned pad drones a major seventh apart (lowpass, slow tape-wow vibrato), a quiet pink-noise drone at fountain-hiss level, sparse scatter of soft e-piano/chime notes from a pentatonic set every 4-9 s. Very quiet.
Cues: send = soft bubbly blip (sine, quick pitch-up); done = two-note rising chime, long tail; tool = tiny low tick; error = short detuned downward glide; ask = single bell; click = near silent. No OS chimes.
