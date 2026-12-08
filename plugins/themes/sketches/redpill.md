# redpill

Concept: "Choose, fall, wake." A 36 s seamless edit told with objects only, no faces. Cold teal rain (the simulation) and a mirror pane; an open palm offers a blue and a red capsule; the camera pushes onto the red one; floating round sunglasses reflect the palm with only the red capsule; a rabbit-hole tunnel of rings and glyphs; a warm red room where one upright red capsule rests on a reflective floor while the rain turns red, then cools back to teal. The rain's temperature is the story: red means awake.

## Scene (sketches/redpill.svg, ~40k chars)
| # | Time | Scene | Motion |
| --- | --- | --- | --- |
| 1 | 0-7 s | Simulation: teal rain, mirror pane with mirrored rain | rain push-in 1.00 to 1.06, sheen sweep, RGB-split outline on the cut |
| 2 | 7-15 s | The offer (resting scene): Blender palm with blue + red capsules | dolly 1 to 1.12 with a 2 deg roll, capsules bob 9 s / 12 s, clipped light sweep, push to 1.6 on the red capsule |
| 3 | 15-21 s | Floating sunglasses; left lens reflects palm + red capsule, right lens the rain | 60 px pan, reflection parallax, +-2 px red/teal lens split, iris wipe (left lens scales to 4) |
| 4 | 21-28 s | Rabbit hole: one traced ring reused 6x with invented glyphs, 6 s fall loop | tunnel rotates 12 deg, pink centre glow peaks at 0.5 (no white flash) |
| 5 | 28-36 s | Awake: upright red capsule, halo, floor line, faint reflection | pull-back 1.08 to 1, halo breathes once, rain red to teal from 32 s |

Rain: invented stroked glyphs (10), 3 column templates reused by `<use>`, two depth layers, column durations 9/12/18/36 s. One field drawn twice: teal layer and a mirrored red `<use>`, crossfaded on the 36 s clock. Mutating glyphs toggle every 6 s. Overlays: scanlines, static grain, vignette, left and bottom dimming for the chat. Subject in the right third (x 1080-1500, y 120-560); under 3:4 aspect the subject group shifts 480 px left so phones keep it. Reduced motion shows scene 2 with both rain layers half on.

Models: plugins/themes/models/redpill/ (palm.py with PART=hand|blue|red, shades.py, tunnel.py, awake.py), traced with tools/trace.py at 4 layers (ring 1 layer as a symbol).

## makeColors
roles: accent `#e8283a`, danger `#ff4a3d`, success `#2fd28a`, warning `#f0a531`, pro `#4f8dff` (the blue capsule)

- dark (primary): surface-0 `#0a0507`, surface-1 `#12080b`, surface-2 `#1a0c10`, surface-3 `#211015`, text-primary `#f7e8e6`, text-secondary `#d9bcb9`, text-muted `#ad8f8d`
- light ("lab paper"): surface-0 `#efe3e1`, surface-1 `#f5ebe9`, surface-2 `#fbf4f2`, text-primary `#24090c`, text-secondary `#4e2629`, text-muted `#6c4245`

Scene colors: void `#05080a`/`#0a0507`, teal rain `#2fd2c0` (heads `#e9fffb`), red rain `#ff4655` (heads `#ffe3e0`), capsule red `#d0121f`, capsule blue `#1a4fd8`. The scene stays dark in light mode; add glass `{ blur: 0, tint: '#efe3e1', opacity: 0.18 }` only if the light UI clashes.

## style
| Part | fontFamily | fontWeight | letterSpacing | size / lineHeight |
| --- | --- | --- | --- | --- |
| Text | `['mono']` | regular | 0.3 | 14 / 22 |
| Heading | `['sans']` | bold | 2 | 18 / 26 |
| UserMessage | `['mono']` | medium | 0.6 | 14 / 22 |
| AssistantMessage | `['mono']` | regular | 0.3 | 14 / 22 |
| ToolUse | `['code']` | - | - | color `#ff7a84` |

- UserMessage: bg `#1c070b`, border `#e8283a` 1 px, radius [14, 14, 4, 14], paddingX 16, paddingY 10, shadow 0 0 14 `#e8283a33`.
- AssistantMessage: bg `#0d0709f2`, radius 2, padding 16, border `#2b1217` 1 px, vector fill with a 1 px teal-to-red top hairline (`#2fd2c0` to `#e8283a`, 0.6).
- ToolUse: color `#ff7a84`, bg `#140609e6`, radius 2, paddingX 8, border `#3a1219` 1 px.
- Light mode inputs: `bg-user-message` `#fbe9e8`, `text-user-message` `#24090c`, `bg-assistant-message` `#fbf4f2`, `text-assistant-message` `#24090c`. No rotate.

## sound
Ambience: 55 Hz sine drone with an 82.4 Hz fifth at -10 dB and a 0.05 Hz filter sweep; a scatter of soft band-passed 3-5 kHz data ticks (~0.6/s, random pan); rare 660 Hz glassy ping (~1 per 20 s). Cues: send = falling sine 880 to 440 Hz, 90 ms; tool = dry tick; done = soft rising A3 to E4, 300 ms; ask = single mid ping; error = muffled 70 Hz thud; compact = short downward noise whoosh; click = tiny dry tick. All quiet.
