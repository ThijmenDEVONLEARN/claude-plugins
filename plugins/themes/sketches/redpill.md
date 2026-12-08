# redpill

Concept: you just woke up outside the simulation. Black room, red glyph rain falling in slow independent columns, one red/white capsule turning in a halo while a scanline sweeps down. Moving parts: glyph columns (22-55s), pill spin (48s), pill tilt and bob, halo pulse, ring ping (12s), scanline sweep (16s).

## makeColors
roles: accent `#ff2a3a`, danger `#ff4d4d`, success `#3ddc84`, warning `#f2a33a`, pro `#c06bff`

- dark (primary, use `only: 'dark'`): surface-0 `#0b0406`, surface-1 `#150709`, surface-2 `#1f0b0e`, surface-3 `#2a1013`, text-primary `#fbe9e7`, text-secondary `#e0b9b6`, text-muted `#b48b88`
- light (paper-and-blood fallback): surface-0 `#f3e4e1`, surface-1 `#f8ece9`, surface-2 `#fcf3f1`, text-primary `#2a0a0d`, text-secondary `#5a2a2e`, text-muted `#7a4a4d`

## style
| Part | fontFamily | fontWeight | letterSpacing |
| --- | --- | --- | --- |
| Text | `['mono']` | regular | 0.2 |
| Heading | `['mono']` | bold | 1.5 |
| UserMessage | `['mono']` | medium | 0.4 (bg `#2a0a0e`, red `#ff2a3a` 1px border, radius 4) |
| AssistantMessage | `['mono']` | regular | 0.2 (bg `#120507` solid, radius 2) |
| ToolUse | `['code']` | regular | 0 (color `#ff7a80`) |

## sound
Ambience: low drone ~55 Hz with a faint 110 Hz fifth, plus a very sparse scatter of soft high ticks like distant data. Cues: send = short falling blip, done = soft two-note rising "wake" tone, error = dull low thud, click = tiny dry tick; keep all quiet.
