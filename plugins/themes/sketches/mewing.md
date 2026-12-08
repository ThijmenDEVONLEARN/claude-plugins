# mewing (sketch)

Concept: a cold clinical cephalometric chart on charcoal. A side-profile head is traced by a slowly drawing glowing outline, the sharp jawline lights last, while angle arcs, marching measurement lines, a scanning light band, a flowing airway and an upward-pressing tongue sit quietly beside it.
Scene: mewing.svg (7.4 KB, 1600x900, 11 independent CSS animations; resting state = fully drawn outline).

## makeColors
- roles: accent `#6fb4ee`, danger `#e0605e`, success `#5fc79a`, warning `#d9ae4f`, pro `#9a8ee0`
- light: surface-0 `#e6edf4`, surface-1 `#eef3f8`, surface-2 `#f6f9fc`, text-primary `#12202e`, text-secondary `#34475a`, text-muted `#4c6075`
- dark (primary, charcoal): surface-0 `#14171c`, surface-1 `#1b1f26`, surface-2 `#232831`, surface-3 `#2a303a`, text-primary `#eaf3fb`, text-secondary `#bccbda`, text-muted `#93a5b8`

## style
| Part | fontFamily | fontWeight | letterSpacing |
| --- | --- | --- | --- |
| Text | `['sans']` | regular | 0.2 |
| Heading | `['sans']` | semibold | 1.5 (uppercase feel, wide) |
| UserMessage | `['sans']` | medium | 0.4 |
| AssistantMessage | `['sans']` | regular | 0.2 |
| ToolUse | `['mono']` | regular | 0.6 |

Bubbles: solid near-opaque `surface-1` fill, 1px `#6fb4ee55` border, radius 6, no rotate; user bubble slightly colder (`#202a36`).

## sound
Ambience: very low drone (~55 Hz) with a faint cold air-noise layer, sparse high glass "tick" scatter every 20s or so. Cues: click = tiny dry tick, send = short rising sine, done = soft two-note clinical ping (fifth apart), error = low single muted knock.
