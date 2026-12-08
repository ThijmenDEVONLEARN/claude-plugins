# aura

**Concept: "Stillness."** An original figure (a lean young man in a long dark coat, collar up, hands in pockets, shaggy hair over one eye) stands completely calm on a broken stone plateau at night. He does nothing; the world reacts. Figure, close-up, floating rocks and plateau are Blender models (`models/aura/`) traced to layered vector paths; aura tongues, rim glow, shockwave, cracks, speed lines, embers, letterbox and the "+1000" tag are drawn by hand in the SVG.

**Edit (36 s seamless loop, one master timeline):**
1. Calm (0-6 s): wide, faint rim, rocks on the ground, slow push-in to 1.04, coat hem sways.
2. Gathering (6-13 s): aura tongues rise off the shoulders, rocks lift and turn, push to 1.10, letterbox slides in, the world dims to 25%.
3. Close-up (13-19 s): head and shoulders bottom-left, eye glint opens, wisps pass, 1.5 deg dutch tilt, one slow red/cyan chromatic split; 1.2 s crossfade out.
4. Release (19-25 s): one shockwave ring from his feet, rocks pushed outward 40 px, cracks glow, coat flares, speed lines at 30%, a 3-step camera shake over 1.2 s, a 1 s violet veil instead of an impact frame.
5. Afterglow (25-31 s): steady rim aura, "+1000" pale-gold tag (paths) fades in top-right, pull back, letterbox out.
6. Settle (31-36 s): rocks drift down, aura shrinks, every value returns to its 0% value.

**Resting state (reduced motion):** scene 5 still: wide framing, steady aura, rocks mid-air, no letterbox, tag or chromatic layer. Phones (`max-aspect-ratio: 3/4`): the world scales to 0.75 and moves into the visible strip, bottom-left; the tag shifts in. Light mode: dawn sky `#d9d1f0` to `#f3effa`, figure stays dark.

**Scene colors:** sky `#07060f` to `#1b1440`, figure `#05040a` / `#0d0a1c` / `#261c55` / rim `#b49cff`, coat rim `#6b4cff`, aura edge `#9b6bff`, aura core `#efe6ff`, crack glow `#b48cff`, gold tag and embers `#ffd27a`, rock top `#120e22`, rock underside `#7a5ad6`.

## makeColors
Dark is the main mode, with a light (dawn) twin.
- Roles: accent `#8f5cff`, danger `#e5485f`, success `#3fbf8f`, warning `#f2b632`, pro `#c77dff`
- Dark: surface-0 `#0c0a16`, surface-1 `#131022`, surface-2 `#1a162e`, surface-3 `#1f1a36`, text-primary `#f1ecff`, text-secondary `#cbc2e6`, text-muted `#a197c4`
- Light: surface-0 `#e9e4f5`, surface-1 `#f2eefa`, surface-2 `#f9f7fd`, text-primary `#17132a`, text-secondary `#3a3358`, text-muted `#595178`

## style
| Part | fontFamily | fontWeight | letterSpacing | fontSize / lineHeight | Notes |
| --- | --- | --- | --- | --- | --- |
| Text | sans | regular | 0.2 | 15 / 24 | |
| Heading | sans | bold | 2 | 18 / 26 | italic |
| UserMessage | sans | semibold | 0.6 | 15 / 23 | |
| AssistantMessage | sans | regular | 0.2 | 15 / 24 | |
| ToolUse | mono | | | | color `text-muted` |

Bubbles:
- UserMessage: `#1c1440` (dark) / `#efe9fb` (light, via `bg-user-message`), radius 14, padding 14, 1 px `#8f5cff` border, still violet glow shadow `{ x: 0, y: 0, blur: 18, color: '#8f5cff55' }`, no rotate.
- AssistantMessage: `surface-1`, radius 12, paddingX 16, paddingY 12, 1 px `#2c2550` border, no shadow; optional fill `#151129` to `#1a1531` top to bottom.
- ToolUse: `#110e20e6`, radius 6, paddingX 8, mono, `text-muted`.

## sound
Quiet, low, sparse: a held breath.
- Ambience: `drone` ~55 Hz sine with a faint fifth (82 Hz), slow ~36 s swell; `drone` low-passed noise wind, slow swell; `scatter` sparse 2-3 kHz glints, one every 6-10 s (the embers).
- Cues: `send` short rising filtered-noise whoosh (~250 ms); `done` low soft bell with a fifth, long decay; `tool` muted tick; `ask` two soft rising tones; `compact` low fading thump; `error` low detuned thud; `click` barely-there tick.
