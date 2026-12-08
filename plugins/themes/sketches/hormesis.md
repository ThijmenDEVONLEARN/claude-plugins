# hormesis
Concept: stress that makes you stronger. The screen is split on a slanted seam: cold-plunge side (deep ice blue, frozen pool, snowflakes that slowly draw themselves) against sauna side (amber cedar planks, glowing stones, steam rising).
Scene: hormesis.svg (17.1k chars). Motion: crystals draw over 34-48s then fade and restart (resting state is fully drawn), steam wisps rise on 14-23s cycles, stove glow, pool ripples, seam breathes.

## makeColors (roles: accent #2f9bd0, danger #d0453a, success #3f9a6a, warning #e0861f, pro #8a78d0)
Dark (home mode, ink-navy with warm lean):
- surface-0 #0b1a24, surface-1 #12232f, surface-2 #1a2f3d, surface-3 #213a4a
- text-primary #eaf6fb, text-secondary #bcd6e3, text-muted #94b4c4
Light (frost white with cedar warmth):
- surface-0 #e2eef3, surface-1 #eaf3f7, surface-2 #f2f8fb
- text-primary #0f2230, text-secondary #2f4d5e, text-muted #476578
- light accent #1a78a8, light warning #b86412

## style
- Text: sans, regular, letterSpacing 0.2, fontSize 16, lineHeight 26
- Heading: sans, semibold, letterSpacing 2.5, color #7fd3f0 (cold) with ToolUse in amber for contrast
- UserMessage: backgroundColor #2a1a10-ish amber-brown (#3a2113), radius 14, borderColor #e0861f, borderWidth 1 (hot)
- AssistantMessage: backgroundColor surface-1, radius 14, borderColor #2f9bd0, borderWidth 1 (cold)
- ToolUse: mono, color #e0a060, radius 8, backgroundColor surface-0

## sound (optional)
Ambience: low filtered-noise bed (steam hiss) plus rare soft water drip scatter. Cues: done = a clear glass tone; error = dull wood knock.
