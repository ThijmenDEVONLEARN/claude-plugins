# limitless
Concept: "Clear pill, gold city." An edit of the film's on/off duality: drab blue-grey Manhattan street, a clear round tablet catches the light, an amber grade sweeps in and the camera dives into an endless self-similar street zoom; letters rain, the market climbs, then the colour drains back to steel.

Backdrop: limitless.svg (36 s seamless loop, 68k chars). Art from Blender (models/limitless/*.py), traced to flat tone layers:
1. OFF 0-6 s: soft, steel-graded street canyon, back-view walker lower left, fine rain, slow push.
2. SWALLOW 6-11 s: clear tablet top-left with a gliding rim highlight, amber light band sweeps the frame, steel grade gives way to amber, focus snap (blur layer fades out).
3. FRACTAL ZOOM 11-20 s: four nested copies of one street tile (each 2.2x, scaled about the vanishing point 1180,280) dive continuously, gentle 2 deg roll.
4. LETTERS RAIN 20-26 s: warm interior, ceiling band, swaying pendant lamp, six columns of falling traced glyphs at the side edges.
5. MARKET 26-32 s: golden skyline strip with a generic stone bridge tower + cable fan, two scrolling ticker ribbons, an amber chart line that draws itself, a sun glint sliding down the cables.
6. COMEDOWN 32-36 s: back to the soft steel street with a fading ghost offset; lands on frame one.
Overlays: grade rects (steel mix-blend color / amber overlay), center scrim, bottom fade, vignette, static grain. Nothing faster than one change per 0.8 s, no flashes.
Reduced motion / resting state: the gold street corridor with the small tablet top-left and a 0.25 amber grade.

makeColors roles: accent #d49a1c, danger #b8432f, success #4f8a3c, warning #c46a12, pro #4f7a99 (the cold "off" steel)
- light (daylight clarity, warm paper): surface-0 #ede3cc, surface-1 #f4ecda, surface-2 #faf5e8, surface-3 #faf5e8, text-primary #1c1810, text-secondary #463c2b, text-muted #65583f; backdrop glass { blur: 0, tint: '#ede3cc', opacity: 0.35 }
- dark (on NZT, gold on espresso): surface-0 #13100a, surface-1 #1a160f, surface-2 #211c13, surface-3 #272117, text-primary #f6ecd4, text-secondary #d8c9a6, text-muted #aa9a78
Scene colours: steel #5d7286 / #8a9aa8, ink #0c0f14, amber #e0a030, gold #ffd36a, highlight #fff6dc, shadow #2a1a08, glass rim #f4fbff.

Type (style): a sharp, focused mind.
- Text: sans, regular, letterSpacing 0.2, fontSize 16, lineHeight 26
- Heading: serif, semibold, letterSpacing 0.4
- UserMessage: sans, medium, letterSpacing 0.3, 16/25; surface-2 bg, 1px pro (steel) border, radius 14, shadow { y: 2, blur: 10, color: '#d49a1c33' }, variants rotate 0 and 0.5
- AssistantMessage: sans, regular, 16/26; nearly opaque surface-1, radius 4, 2px accent-gold left border, optional thin gold hairline along the top fading right
- ToolUse: mono, amber text on #1a160fee (dark) / #faf5e8ee (light), radius 2, paddingX 8 (a ticker chip)
Sound: warm low drone (~55 + 82 Hz) with sparse glassy ticks and faint filtered city hum. send = short rising glassy blip, tool = soft ticker click, done = warm fifth up, error = low dull thud, ask = single bell tone, compact = short downward filter sweep.
