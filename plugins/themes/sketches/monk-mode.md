# monk-mode
Concept: discipline and no-distraction focus. A near-black room, one candle on the right, one ember-orange glow that breathes, a thread of smoke, and a tally of clean days bottom-left whose newest mark glows.
Scene: monk-mode.svg (6.7k chars). Motion: 9s breathing glow, 5s flame sway, 14s smoke wisps, expanding rings, 4-minute enso turn.

## makeColors (roles: accent #e8742a, danger #c4473a, success #7e9a5a, warning #d99a3a, pro #a07c9e)
Dark (the home mode, use only: 'dark' if single-mode):
- surface-0 #0b0908, surface-1 #141110, surface-2 #1c1816, surface-3 #231e1b
- text-primary #f1e6d8, text-secondary #c9bcab, text-muted #a39684
Light (parchment, ink and ember):
- surface-0 #ece3d4, surface-1 #f2eadc, surface-2 #f8f2e6
- text-primary #1f1812, text-secondary #4a3d30, text-muted #66574a
- light accent override #b8531a

## style
- Text: serif, regular, letterSpacing 0.3, fontSize 17, lineHeight 28
- Heading: serif, semibold, letterSpacing 1.5 (small-caps feel), color ember
- UserMessage: no bubble fill, borderColor #3b2a20, borderWidth 1, radius 2, paddingX 14
- AssistantMessage: backgroundColor surface-1, no border, radius 2, shadow none
- ToolUse: fontFamily serif (italic), color text-muted, radius 2, no shadow

## sound (optional)
Ambience: very low drone (~55 Hz) with a slow 12s swell, sparse soft wood-crackle scatter. Cues: done = a single low singing-bowl tone; send = soft tick; error = muted lower tone. Keep everything under -30 dB.
