# aura

**Concept:** "+1000 aura" anime power-up. A spiky-haired silhouette stands in layered violet and gold flame, with rising sparks, shockwave rings, radial speed lines and a bold "+1000 AURA" tag. The figure sits left and the type top-right, so the chat column stays clear.
**Motion (all slow):** flames sway and stretch at 3-7s, three rings expand every 6s, speed lines stream outward, sparks rise over 7-15s, rocks drift up, the halo breathes. Nothing flashes.

## makeColors
Dark-first (`only: 'dark'`), with a light twin.
- Roles: accent `#9b6bff`, danger `#ff5a6e`, success `#4fd1a1`, warning `#ffc83d`, pro `#d98cff`
- Dark: surface-0 `#0d0818`, surface-1 `#150d27`, surface-2 `#1d1236`, surface-3 `#241743`, text-primary `#f4ecff`, text-secondary `#cfc0ee`, text-muted `#a893d2`
- Light: surface-0 `#ece4fa`, surface-1 `#f3edfc`, surface-2 `#faf7ff`, text-primary `#1d1236`, text-secondary `#3d2d66`, text-muted `#5a4a85`

## style
| Part | fontFamily | fontWeight | letterSpacing |
| --- | --- | --- | --- |
| Text | sans | regular | 0.2 |
| Heading | sans | bold (italic) | 1.5 |
| UserMessage | sans | semibold | 0.4 |
| AssistantMessage | sans | medium | 0.2 |
| ToolUse | mono | regular | 0 |

Bubbles:
- UserMessage: `#2a1760` fill with a gold `#ffc83d` 1px border.
- AssistantMessage: near-opaque `#1d1236` with a violet border.

## sound
- Ambience: a low drone (about 55 Hz, with a faint fifth) that swells slowly, plus a sparse high "spark" scatter of soft glints.
- Cues:
  - `send`: short rising whoosh.
  - `done`: gold bell chord.
  - `tool`: soft tick.
  - `error`: low detuned thud.
