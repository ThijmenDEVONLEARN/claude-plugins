# blackpill
Concept: "3:07 AM, it's over." A doomerwave edit: a panel block at night, a hooded figure smoking under a sodium lamp, one glossy black capsule on wet asphalt (an object, never a dose), a night bus window, a puddle. Blue-black night plus sodium orange, melancholy rather than threatening.
Backdrop: blackpill.svg, a 36 s seamless loop of 5 scenes (Blender models traced to vector, see models/blackpill/):
1. block (0-7 s): 9-storey panel block, low angle, 5 lit windows, one goes out, standing behind a dark row of garages on the wet ground; push-in, red/cyan split on the way out
2. lamp (6-14 s, the resting scene): cobra-head lamp, orange cone with rain in it, hooded figure on the curb (all blue-black, one thin orange rim on the hood and lamp-side shoulder, elbow on the knee, short cigarette) with smoke, faint sprayed stencil "it's over" on a wall; dolly left to right; cone breathes over 5 s
3. capsule (13-21 s): macro of the black capsule, orange bokeh, rain ripples, one cold specular sweep (a narrow soft stripe clipped to the capsule); rotate and push-in, VHS line wipe out
4. night bus (20-28 s): window frame, sliding city light streaks, faint mirrored reflection of the hooded figure, drops on the glass, small sway
5. puddle (27-36 s): lamp upside down in a puddle, one stride pose of trouser legs and sneakers gliding out of frame right (only the trailing heel catches orange), pull-out, a warm window glows up in the puddle into scene 1
Overlays: 3 depths of rain, grain (2 steps/s, opacity 0.06), vignette. Light mode lifts the sky to a grey dawn and dims the cone. Phone (aspect <= 3/4) moves each subject into the upper part of the visible column.

makeColors roles: accent #c9822f, danger #a23a32, success #6f8a6a, warning #b8923f, pro #7a8296
- dark (main, blue-black): surface-0 #0c0e11, surface-1 #13161a, surface-2 #191d22, surface-3 #1f2329, text-primary #e4e7eb, text-secondary #b3b9c1, text-muted #8a919a
- light (overcast morning after): surface-0 #d9dbde, surface-1 #e2e4e6, surface-2 #ebecee, text-primary #121417, text-secondary #3a3e44, text-muted #545a62
- scene: sky #0a0c10 -> #1a1f27, haze #2a3140, sodium #ff9a3c / glow #c9822f, concrete #3b3f45, capsule #040405 with highlight #e8eef5, lit windows #d9a55a

Type (style), lowercase energy, quiet, wide spacing:
- Text: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.3
- Heading: mono, medium, letterSpacing 2.5
- UserMessage: mono, regular, fontSize 14, lineHeight 22, letterSpacing 0.4; radius 0, bg #13161ae6 (dark) / surface-1, 1px border #2a2f36 (left feel #c9822f55), padding 14, shadow y2 blur10 #0008
- AssistantMessage: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.3; radius 2, bg #0f1215f0, padding 16, no border, optional 12-unit 1px orange line top left
- ToolUse: mono, color #8a919a (dark) / text-muted; bg #191d22cc, radius 0, paddingX 8
- glass: { blur: 6, tint: '#0c0e11', opacity: 0.35 }
Sound: rain noise (1.5-4 kHz, very low) + city hum 55/110 Hz with slow 30-40 s swell + sparse low drips and a rare distant bus swell; slowed + reverb feel. Cues: send muted low click, tool barely audible tick, done two soft low notes descending a minor third, ask single low tone, error one dull low tone, compact short rain whoosh, click muted drips low to slightly higher.
