# cyberpunk

Concept: "Last train's gone." A 36-second night walk through a rain-soaked megacity canyon, as one seamless loop of six shots. Calm and wet, a bit dangerous, never loud. Signs use invented stroke glyphs (no real script, words or brands).

## The edit (cyberpunk.svg, ~69k chars, pure vector)

Models are built in Blender (models/cyberpunk/*.py) and traced to tone layers: the canyon and the street use flat emission shading (flat.py: facets by orientation plus depth fog) so they trace to crisp architecture; the figure and the car are rim-lit and traced with trace.py.

| # | Time | Shot | Camera | Out |
|---|------|------|--------|-----|
| 1 | 0-6 s | Canyon from above, vanishing point in fog, glyph boards on both walls, car streaks sliding to the vanishing point, a tiny figure on the street | push-in 1.00 to 1.08 | crossfade + tilt down |
| 2 | 6-12 s | Street level: food stalls with amber awnings, lanterns and steam on the left, magenta glyph board on the right, sagging cables | truck left 0 to -70 | light sweep |
| 3 | 12-18 s | Same street higher; flying car (Blender) glides right to left with a headlight cone and under-glow | follow pan + 1.03 | single chromatic split |
| 4 | 18-24 s | Hero: lone figure under an umbrella at the left third, cyan glyph board and icosahedron hologram at the right, shadow + reflection | dolly-in 1.06 from the figure | crossfade |
| 5 | 24-30 s | Puddle world: kerb with boots and coat hem, city reflected upside down below, ripple rings | pan up 40 | four-band slice glitch |
| 6 | 30-36 s | Crane up: the canyon pulled back, ends on the exact first frame of scene 1 | translateY 80 to 0, scale 1.10 to 1.00 | hard match |

Always on: far rain (0.15, 2.4 s), near rain (0.25, 1.6 s, steeper), drifting fog band (40 s), vignette. Signs breathe 1.0 to 0.6 over 7-9 s; nothing blinks or flashes.

Resting state (reduced motion): scene 4, the figure shot, is the only scene at opacity 1 in the markup; cameras rest at identity.

Phone / portrait (`@media (max-aspect-ratio:3/4)`): subject groups slide toward the middle (.pl +390, .pr -400, street +250) so the figure, stalls and signs stay in a 430-wide crop.

Light mode (`prefers-color-scheme: light`): "grey dawn in the smog". Six custom properties swap sky, fog and facade tones to lavender-grey and neon drops to 0.7.

Scene palette: night #06041a to #120a33, facades #08061a / #1a1440 / #3a2a78, cyan neon #19e3ff, magenta #ff2bd0, amber stall #ffb03a, acid green #5cff9d (one small board), fog #2a1f5a.

## makeColors
- roles: accent `#19d9f0`, danger `#ff3d6e`, success `#34e0a1`, warning `#ffb23f`, pro `#c26bff`
- dark (primary): surface-0 `#08061a`, surface-1 `#0e0b26`, surface-2 `#151132`, surface-3 `#1a1539`, text-primary `#ecf3ff`, text-secondary `#c3c8ea`, text-muted `#9c9ccb`
- git: added `#34e0a1`, removed `#ff3d6e`, modified `#19d9f0`, merged `#c26bff`, conflicting `#ff2bd0`
- light ("grey dawn in the smog"): surface-0 `#e4e1ee`, surface-1 `#edeaf4`, surface-2 `#f6f4fa`, surface-3 `#f6f4fa`, text-primary `#15112a`, text-secondary `#3c3558`, text-muted `#565074`; roles accent `#00809a`, pro `#9a2fc4`
- codeTheme dark: `tokyo-night` if available

## style
| Part | family | weight | letterSpacing | size / lineHeight | colour |
|------|--------|--------|---------------|-------------------|--------|
| Text | sans | regular | 0.2 | 15 / 24 | text-primary |
| Heading | mono | bold | 2 | 18 / 26 | cyan `#19d9f0` (light `#00809a`) |
| UserMessage | code | medium | 0.4 | 15 / 23 | text-primary |
| AssistantMessage | sans | regular | 0.2 | 15 / 24 | text-primary |
| ToolUse | code | n/a | n/a | n/a | cyan |

- AssistantMessage: bg `#0e0b26f2`, vector fill with the top-right corner chamfered 10 pt, 2x18 cyan tick bar top-left, 1 pt cyan border at 35%, padding 16/12, shadow `{ y: 0, blur: 14, color: '#19d9f022' }`.
- UserMessage: bg `#1a1539f2`, chamfer mirrored to bottom-left, magenta tick bar, rotate 0.
- ToolUse: cyan, bg `#08061ad9`, radius 2, paddingX 8, 1 pt cyan border at 30%.
- Light mode: `bg-user-message` `#f6f4fa`, `bg-assistant-message` `#edeaf4`, teal tick instead of glow. Check 3:1 in both modes.

## sound
- Ambience: pink-noise rain low-passed ~1.8 kHz (gain ~0.18, 0.05 Hz wobble); sub hum 49 Hz + quiet detuned 98 Hz (~0.06); scatter: distant car pass every 18-35 s (~0.05), soft two-note sign blip A5/E5 every 25-45 s (~0.03).
- Cues: send = short rising saw blip through a low-pass (120 ms); tool = tiny relay click; compact = down-swept filtered hiss (300 ms); done = soft E5-B5 sine chime with a little delay; ask = A3 then C4; error = short quiet detuned square falling a minor third; click = faint tick.
