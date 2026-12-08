# monk-mode
Concept: "Day 47." One person, one day of monk mode, from 04:30 darkness to dawn on the mountain, told as a slow 36 s edit in ember on black. The loop ends on the candle where it began: the day resets.
Scene: monk-mode.svg (~38k chars). Figures are Blender models (../models/monk-mode/*.py) traced with tools/trace.py.

## Edit (36 s, one shared timeline)
1. 0-8 s, 04:30: candle on a stone ledge (right), phone face-down, 04:30 clock (vector segments, upper left). Push-in 1.00 to 1.08 on the flame. Smoke wipe out.
2. 8-16 s, stillness: seated monk in profile (lower left), ember rim from the candle side, incense thread. Pan -30 px, scale 1.04 to 1.10, 6 s breathing. Light sweep out.
3. 16-23 s, ritual: open journal (right), writing lines draw in; 19-20 s crossfade to a cold-water stream over the monk's head and shoulder (upper right). Push 1.10 to 1.16. Dip to black.
4. 23-31 s, dawn: four traced ridgelines with mist, a generic temple eave on the far left peak, the sun rising behind the ridge, the monk standing small on a ledge right with an ember scarf. One chromatic offset beat on entry. Pull-back 1.18 to 1.00 with a 24 px tilt. Dip to brown.
5. 31-36 s, day 47: 47 scratched tally marks upper left, the newest one ember, "DAY 47" drawn as strokes. Slow push to the newest mark, crossfade into scene 1 (same ember glow position).
Resting state (reduced motion): scene 1 only. Phone (aspect below 1:1): outer-third subjects slide toward the middle.

## makeColors (roles: accent #e07a2e, danger #c2453a, success #7f9a5c, warning #d49a3a, pro #9a7aa8; light accent override #a9521c)
Dark (home mode, ember-lit stone):
- surface-0 #0c0a09, surface-1 #151210, surface-2 #1c1815, surface-3 #221d1a
- text-primary #f0e6d8, text-secondary #c8bba9, text-muted #a29482
Light (rice paper at dawn, ink and ember):
- surface-0 #e9e1d3, surface-1 #f0e9dc, surface-2 #f6f1e6, surface-3 #f6f1e6
- text-primary #1e1813, text-secondary #463a2f, text-muted #64564a
Scene colors: ground #0a0807, ridges #0e0b09 / #1d1713 / #2e2520 / #4a3a32, mist #8a7468, flame #ff5a12 to #fff0c8, ember glow #ff6a1a, dawn #c46a4a to #e8a27a, cold water #8fa3ad. The scene stays dark in both modes (a night-to-dawn piece).

## style
- Text: serif, regular, letterSpacing 0.2, fontSize 17, lineHeight 28
- Heading: serif, semibold, letterSpacing 2, fontSize 20, lineHeight 28, color accent
- UserMessage: sans, medium, letterSpacing 0.6, fontSize 15, lineHeight 24; backgroundColor surface-1, borderColor #3b2a20 (dark) / #c9b8a2 (light), borderWidth 1, radius 2, paddingX 16, paddingY 12, shadow none; optional thin ember "candle line" on the left edge (vector fill)
- AssistantMessage: serif, regular, letterSpacing 0.2, fontSize 17, lineHeight 28; backgroundColor #0c0a09eb (dark) / #e9e1d3eb (light), radius 2, padding 18, no border, no shadow
- ToolUse: mono, color text-muted, backgroundColor surface-2, radius 2, paddingX 8
- No rotate: stillness is the theme.

## sound
Ambience: drone ~55 Hz with a 12 s swell, a quieter fifth (~82 Hz), sparse low-passed wood-crackle scatter (1 per 4-8 s), optional faint wind. Cues: done = low singing bowl ~220 Hz, 3-4 s decay; send = soft wooden tick; tool = faint brush/paper scratch; ask = short higher bowl tap; error = muted bowl ~147 Hz, short; compact = long filtered-noise exhale.
