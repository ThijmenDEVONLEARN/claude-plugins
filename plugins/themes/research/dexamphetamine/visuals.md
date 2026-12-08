# Locked in: visual metaphors (ranked)

1. **Tunnel-vision vignette** (sharp, lit center; dark, blurred periphery). Literal "tunnel vision". One radial gradient does it and it costs nothing. Also keeps the text area calm.
2. **Single glowing task** (one bright node, everything else dimmed). Hyperfocus as "one thing exists". Gives a hero accent point; put it off-center so it never sits behind text.
3. **Converging lines / speed rays** pointing at the focus. Reads as attention being pulled in. Cheap (line elements), slow drift keeps it calm.
4. **Blurred clutter at the edges** (dim tabs, notifications, panels drifting). The ignored world. Needs a feGaussianBlur (few filter tags); pairs with 1.
5. **Scanning crosshair / viewfinder brackets** plus a slow scan line. Target lock; good small detail on the focus node.
6. **Contracting focus rings** (pulses flowing inward). Concentration tightening; slow 7s loop, fades so no flashing.
7. **Clutter-clearing** (items sliding out, grid snapping into order). Strong story but needs more motion and reads busy; better as UI (tidy bubbles) than backdrop.
8. **Neural lightning**. Cliche, tends to look sci-fi/flashy, risks the flash limit; skip.

## Pick: combine 1 + 2 (with 3, 4, 5 as supporting parts)
Tunnel vignette + one glowing task at an off-center focal point (upper right), rays converging on it, blurred clutter at the edges. Palette: near-black blue-gray ground, cold mint/teal (#5fe3d0) as the single accent, so "locked in" = one bright color on a quiet field. Type suggestion: mono/sans, tight weight, sharp radii, thin 1-2px lines.

## Sketch
`visuals.svg` (5.5k chars, 1600x900, slice, CSS only): drifting blurred clutter, inward-flowing rings, pulsing core, slow scan line. Reduced motion: animations off; rings stay at opacity 0, core and rays still fully drawn. Verified with playwright screenshot.
