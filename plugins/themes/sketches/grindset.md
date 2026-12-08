# grindset
Concept: 4am hustle culture as a trading terminal. Green candlesticks grow across a dark chart under a rising gold line, a ticker tape scrolls overhead, and gold coins drift up. Dark-only (`only: 'dark'`), bold condensed-feeling sans.

## makeColors (roles: accent #f5c84b gold, danger #e0524f, success #27d17f, warning #e8a317, pro #8a7be0)
- light (fallback, dark is the idea): surface-0 #eef3ee, surface-1 #f4f8f4, surface-2 #fafcfa, text-primary #0c1a13, text-secondary #2f4538, text-muted #4a6154
- dark: surface-0 #07100d, surface-1 #0d1a15, surface-2 #12231c, surface-3 #182c24, text-primary #eef6f0, text-secondary #c3d3c8, text-muted #98ad9f

## style (fontFamily is always sans)
- Text: weight medium, letterSpacing 0.2, fontSize 16
- Heading: weight bold, letterSpacing 1.5 (all-caps feel)
- UserMessage: weight bold, letterSpacing 0.8, gold border 1, bg surface-2, radius 6
- AssistantMessage: weight medium, letterSpacing 0.3, bg surface-1, green left-ish border #27d17f, radius 6
- ToolUse: weight semibold, letterSpacing 1.2, color #f5c84b, solid surface-1 bg

## sound
Ambience: very low drone (A1) with a sparse scatter of soft high "tick" clicks like a ticker. Cues: send = short rising two-tone, done = soft cash-register-ish gold ping (no system chime), error = low dull thud, click = tiny tick.

Motion: candles grow in staggered (19s loop), gold line draws (14s), ticker tape scrolls (40s), grid drifts (30s), sun glow breathes (11s), coins rise, arrow floats. SVG is ~17.6k chars; reduced-motion resting state is the full chart.
