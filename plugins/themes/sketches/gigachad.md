# gigachad
Concept: "THE STANDARD." A 36 s black-and-white edit of an original archetype, the Chad: a man-shaped monument with a jaw like an anvil, shot like a studio portrait, then revealed as marble. One hard key from the upper left, everything else falls into black; gold only on the laurel and the halo ring.
Backdrop: gigachad.svg (36 s loop, every animation on one 36 s clock). Figures modelled in Blender (models/gigachad/head.py, torso.py), traced with tools/trace.py, composed by models/gigachad/compose.py.

Scenes:
1. 0-8 s THE PORTRAIT: 3/4 head facing left, right third; push-in 1.00 to 1.08 on the jaw, one slow light sweep (2-6 s). Crossfade through black.
2. 8-16 s THE PROFILE: rim-lit profile on the left third over a dark grey sky; pan 40 px + scale 1.04 to 1.10; 2 px red/cyan split around 11 s (1 s in, 1 s out). Out: black bar wipe left to right (15-16 s).
3. 15-24.5 s MARBLE: same head recoloured as a marble bust on a plinth, gold halo ring, gold laurel (sways 2 deg), two fluted shafts far left; pull-out 1.12 to 1.00.
4. 23-30 s THE TORSO: armless marble torso, jaw underside cut by the top edge; tilt up 60 px to 0 + scale 1.05, light sweep bottom to top (25-29 s). Out: iris close to black.
5. 30-36 s THE STARE: scene-1 art pushed in at 1.6 on the eye, easing back to 1.0 so the last frame is frame 0; second 2 px split at 31-33 s.
Global: foot fade, vignette, 24 gold/bone dust motes on one 36 s drift, static film grain (feTurbulence, .06). Reduced motion shows scene 1 at scale 1. Phones (aspect <= 3:4) shift the subjects into the visible column via @media.

makeColors roles: accent #c9992e (dark #e0b64c), danger #b0392e, success #4a7d57, warning #c08a1a, pro #7a6aa6
- light (gallery marble): surface-0 #e9e6df, surface-1 #f1eee8, surface-2 #f7f5f0, surface-3 #f7f5f0, text-primary #121110, text-secondary #3b3833, text-muted #5a564e
- dark (studio black): surface-0 #0b0a09, surface-1 #141311, surface-2 #1c1a18, surface-3 #22201d, text-primary #f4f0e8, text-secondary #cdc7bb, text-muted #a59e91
Scene colors: bg #050505 to #1a1816 from upper left; figure tones #0b0a09 / #3a3733 / #8d8a83 / #e9e4d8; marble #2a2825 / #77736b / #bdb7ab / #f3eee4; gold #8a6516 / #c9992e / #f2d27a; split copies #ff3b30 / #20d4ff at .35.
Glass: light { blur: 18, tint: '#e9e6df', opacity: 0.72 }, dark { blur: 16, tint: '#0b0a09', opacity: 0.55 } (or one glass at .65).

Type (style), carved inscription:
- Text: serif, medium, fontSize 17, lineHeight 27, letterSpacing 0.2
- Heading: serif, bold, letterSpacing 2.5
- UserMessage: serif, semibold, 17/26, letterSpacing 0.4; the plinth: bg-user-message #f1eee8 light / #1c1a18 dark, radius 2, border #c9992e 1, paddingX 18, paddingY 12, shadow { y: 6, blur: 18, color: '#0008' }, no rotate
- AssistantMessage: serif, medium, 17/27, letterSpacing 0.2; backgroundColor surface-1, radius 0, paddingX 20, paddingY 14, vector fill with a 1 px gold rule (about 40 units) at the top-left corner only
- ToolUse: mono, gold (#8a6516 light / #e0b64c dark), backgroundColor surface-2, radius 0, paddingX 10, border #c9992e55 1
Sound: calm power, not phonk. Ambience: low sine drone A1 + fifth E2 (slow pad), very quiet pink-noise "studio air", sparse soft bells A4/E5 every 8-20 s, reverb .45. Cues: send low muted thud; tool tiny soft tick; done struck bell A4 + fifth ("gold"); ask two soft rising bells; error low detuned sine dropping a step; compact slow downward noise swell; click minimal tick.
