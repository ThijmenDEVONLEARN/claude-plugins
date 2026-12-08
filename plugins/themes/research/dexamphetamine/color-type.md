# dexamphetamine / "locked in": color and type

Verified with make-colors.js (scratch: /tmp/claude-0/s/043917509924/scratchpad/dex/run.mjs). All three palettes pass with no "Desktop won't paint" line. Remaining `problems` lines are soft misses (light mode git/warning/switch-hover pairs, 0.1-0.4 under the DS bar), same set the design system's own pairs sit near; B also has dark on-accent/fill-accent-hover 4.02:1.

Idea: tunnel vision. Near-black ground tinted toward one hue, one hot accent, everything else recedes. Light mode = "lit desk, bone paper" with the accent darkened to ink-strength (accent role overridden per mode so it keeps contrast).

## A. Acid (RECOMMENDED)  off-black green + acid lime
roles (dark): accent #c6f432, danger #ff5c4d, success #3ddc84, warning #ffb020, pro #b48cff
light roles override: accent #4f6b00, danger #b3261e, success #1f7a3f, warning #8a5a00, pro #6b45b8
dark anchors: s0 #0a0b09, s1 #111310, s2 #181b16, s3 #1e221b, text-primary #f1f4e8, secondary #c3c9b4, muted #9aa088
light anchors: s0 #e6e9de, s1 #eef1e6, s2 #f6f8ef, text-primary #0d0f0a, secondary #32372b, muted #4c5242
Soft problems: 26 lines, all light mode except on-danger/fill-danger-hover 4.02:1 (dark).

## B. Signal  ink blue-black + hot orange
roles (dark): accent #ff5a1f, danger #ff4d6d, success #34d399, warning #ffc233, pro #a78bfa
light override: accent #b83a00, danger #b0203f, success #1b7a54, warning #8a5c00, pro #6544c4
dark anchors: s0 #0b0c0f, s1 #121418, s2 #191c21, s3 #1f2228, text #f3f2ee / #c4c4c0 / #9b9ca0
light anchors: s0 #e9e8e4, s1 #f1f0ec, s2 #f8f7f4, text #0e0f12 / #34363d / #4f525b
Soft problems: 29 lines, includes on-accent hover 3.98 (light) and 4.02 (dark). Warm accent reads urgent more than focused; danger/accent are close in hue.

## C. Cyan Tunnel  deep teal-black + electric cyan
roles (dark): accent #19e3d1, danger #ff6b6b, success #5ee08a, warning #ffc857, pro #9d8cff
light override: accent #00707a, danger #b32d2d, success #1f7a3c, warning #8a5a00, pro #5a45c0
dark anchors: s0 #060b0d, s1 #0c1315, s2 #121b1e, s3 #182326, text #eaf6f6 / #b6c8ca / #8fa4a7
light anchors: s0 #e2eaec, s1 #ebf2f3, s2 #f4f9fa, text #06100f / #2b3a3c / #44585b
Soft problems: 25 lines, all light mode. Cleanest, calmest, least "alert".

## Type (shared; tune per palette)
Principle: mono-flavoured sharpness for chrome, a quiet sans for reading, tight and dense (tunnel), no italics, no decoration.
- Text: fontFamily ['sans'], fontSize 15, fontWeight 'regular', letterSpacing 0, lineHeight 24 (steady rhythm, readable for long grinds)
- Heading: ['mono'], fontSize 17, fontWeight 'bold', letterSpacing 0.6 (range -1..4), lineHeight 24. Mono heads give the terminal/"locked in" feel without hurting body copy.
- UserMessage: ['code'] feel is not available on message rules beyond ThemeTypeRule font; use fontFamily ['mono'], fontSize 14, fontWeight 'medium', letterSpacing 0.2, lineHeight 22, color text-primary, backgroundColor surface-2 (solid, since a backdrop sits behind), left edge accent via fill/border. Reads as a command you typed.
- AssistantMessage: no box (leave bare for focus) or surface-1 solid; inherits Text (sans 15/24).
- ToolUse: ['mono'], fontSize 12, fontWeight 'regular', letterSpacing 0.3, color text-muted-ish (use 'text-secondary'), small radius 4, solid surface-1. Tool noise recedes.
All sizes within 11-28; lineHeight >= fontSize and in points.

## Recommendation
Go with A (Acid): highest alert energy, one accent against an almost-black ground, passes cleanly, and the lime has no clash with danger/success since success is a minty green and danger a coral red. Use C as the fallback if lime proves too loud on long sessions. Keep backdrop art dark and low-chroma so the accent stays the only bright thing.
