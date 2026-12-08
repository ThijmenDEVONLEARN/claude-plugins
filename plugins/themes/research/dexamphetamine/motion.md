# dexamphetamine / locked in: motion

Rule for all three: nothing flashes, the lively part lives in the upper right (away from the text column and message box), and the still markup is a finished picture for reduced motion.

## 1. Converging frames + stepped scan (BUILT: motion.svg)
- Six thin 16:9 frames share one off-center focus point (1240,280) and grow outward from 0.12x to 2.1x, 32 s per loop, staggered by 1/6 so one frame is always being born and one dying. Ease `cubic-bezier(.45,.05,.55,.95)`; opacity 0 to .38 at 12 %, .14 at 60 %, 0 at the end, so frames dissolve before they reach the text.
- A 1 px hairline steps down the screen on `steps(60,end)` over 36 s: a tick every 0.6 s, 15 px each. This is the metronome; steps give precision, the slow rate and about 7 % opacity keep it from reading as flicker.
- Amber focus ring breathes 6 s ease-in-out (scale .94 to 1.06, opacity .55 to .95) around a dot: the one warm accent, a single locked point.
- Why: converging rectangles give a tunnel/zoom-in feel (tunnel vision) with constant gentle forward motion and no object to track. Non-scaling stroke keeps lines hairline at every size.
- Reduced motion: each frame carries its mid-life scale and opacity as attributes, the scan sits at y=620, the ring is at rest, so four nested frames, crosshair and ring show as a composed still.
- 3.6 kB, no filters, one pattern and one mask.

## 2. Grid-locked orbiters
- 12x7 dot lattice (50 px pitch) in the upper right; 5 micro-particles (r 2.5) each walk a square loop of lattice nodes on `steps(4)`, 3 s per side, phase-offset so only one moves at a time. Everything snaps to the grid: precision. One amber particle, the rest teal. Rest: particles parked on nodes. Risk: stepped motion of several dots grabs attention most, so keep opacity under .5.

## 3. Breathing focus ring (lowest energy)
- One ring plus guide rings (r 60/140/260) pulsing on an 8 s inhale, 2 s hold, 8 s exhale cycle (ease-in-out, scale 1 to 1.05, opacity .3 to .6). Calmest of the three, reads least energized; the fallback if scan ticks annoy.

## Verified
Playwright (system Chrome) screenshots at 0, 5, 12 and 20 s plus a no-animation rest frame: frames converge on the ring, scan steps down, rest frame is a clean composition. Not run through the real app Backdrop.
