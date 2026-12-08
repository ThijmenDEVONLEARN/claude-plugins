# cyberpunk

Concept: a rain-soaked neon megacity at night, magenta and cyan signs pulsing slowly, hover-cars gliding past between the towers, the whole skyline mirrored in a wet street. Calm, glowing, a little dangerous, with the center left dark for the words.

Motion (cyberpunk.svg): window grids and 4 sign groups pulse on separate 5-11s loops, a horizon glow breathes (12s), 4 hover-cars cross at 38-64s each, two rain layers fall (0.9s and 1.3s loops), street reflection and puddle streaks shimmer (6s), fog drifts (40s). Nothing flashes.

## makeColors
- roles: accent `#18e6ff` (cyan), danger `#ff3b6b`, success `#3ee6a0`, warning `#ffb347`, pro `#b07cff`
- dark (primary, `only: 'dark'`): surface-0 `#07041a`, surface-1 `#0d0829`, surface-2 `#140d38`, surface-3 `#1a1146`, text-primary `#eaf6ff`, text-secondary `#bfc6ee`, text-muted `#9a97c9`
- light (fallback): surface-0 `#ece6f7`, surface-1 `#f3eefb`, surface-2 `#faf7ff`, text-primary `#1b1233`, text-secondary `#473a6b`, text-muted `#5f5384`; accent `#007f99`, magenta `#c0179e` reserved for git/pro tint
- git: added `#3ee6a0`, removed `#ff3b6b`, modified `#18e6ff`, merged `#b07cff`, conflicting `#ff2bd6`

## style
- Text: fontFamily ['mono'], fontWeight regular, letterSpacing 0.3, fontSize 15, lineHeight 24
- Heading: ['code'], bold, letterSpacing 1.5 (cyan `#18e6ff`)
- UserMessage: ['code'], medium, letterSpacing 0.4, bg `#1a1146`, magenta `#ff2bd6` 1px border, radius 4
- AssistantMessage: ['mono'], regular, letterSpacing 0.3, bg `#0d0829`, cyan 1px border at low alpha, radius 4
- ToolUse: ['code'], color `#18e6ff`, semibold, letterSpacing 0.2

## sound
Ambience: low pink-noise "rain" drone (gain ~0.2) plus a very sparse, soft sine/saw hum at ~55 Hz, and a scatter of quiet distant bell-like blips every 20-40s. Cues: send = short rising synth blip, tool = tiny relay click, done = soft two-note cyan chime (E5, B5), ask = low question tone, error = detuned buzz that falls, click = faint tick.
