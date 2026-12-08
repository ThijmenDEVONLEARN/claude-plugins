# dexamphetamine ("Locked In")
Concept: 3:07 AM, locked in. A 36 s "lock in" edit, quiet: one person at a desk at night, seen from behind, headphones on, lit only by a cold monitor. The camera pushes in, the world at the edges dims and drifts away, cuts to the eyes, to an hourglass timer, through the screen, and pulls back to the same desk. Two lights only: monitor cyan (the work) and one tiny amber (time). No words, no pills, nothing that names a substance; everything the person sees says "Locked In".
Alt text: "A person at a desk at night, headphones on, lit by a monitor; the camera pushes in to the eyes, a timer, and back."

Backdrop: dexamphetamine.svg (36 s seamless loop, one clock; all figures from Blender, models in ../models/dexamphetamine/, traced to tone layers)
- S1 0-7 s: wide from behind, push 1.00 to 1.10 at the monitor, figure drifts 12 px (background 0.6x), glow breathes 9 s, stepped scan in the screen; headphone band rim and ear-cup outline drawn as cyan strokes over the trace; push-through to 1.35.
- S2 6-13 s: over the shoulder, ear cup at right, screen with code-ish bars, tunnel vignette closes (r 900 to 520), one 3 px cyan/amber chromatic split, ignored "tabs/notifications" drift out at the left edge; 1 px line wipes open.
- S3 12-19 s: eye strip (y 110-330): skin traced from Blender (brow, shallow sockets, nose bridge, 5 tone bands), eyes drawn as vector on top: almond opening, crease, hooded upper lid over the iris top, dim whites, iris #0c2a2c, small pupil, two cyan glints on the iris sliding left. Dolly-zoom feel (eyes 1.06 / glow 0.94); one blink at 15.5 s (an upper-lid shape with a lash line slides down inside the opening and covers iris, pupil and glints); strip collapses to a line.
- S4 18.5-25.5 s: hourglass with draining/rising amber sand, 12 tick marks, amber ring at 3/4 closing; push 1.12 with -1.5 deg roll; ring flies to 3x.
- S5 25-31.5 s: six cyan 16:10 frames born at the focus point and growing to 2.2x (6 s cycle, 1 s stagger), faint work lines inside.
- S6 31-36 s: S1 art pulls back from 1.12 to 1.00, one soft diagonal light sweep.
- Reduced motion rest = S1 at scale 1, other scenes opacity 0. Phone (portrait): the whole scene shifts 430 px left so the figure stays in view.

makeColors roles: accent #19e3d1, danger #ff6b6b, success #5ee08a, warning #ffc857, pro #9d8cff (light roles: accent #00707a, danger #b32d2d, success #1f7a3c, warning #8a5a00, pro #5a45c0)
- light (desk lamp on, morning after): surface-0 #e2eaec, surface-1 #ebf2f3, surface-2 #f4f9fa, text-primary #06100f, text-secondary #2b3a3c, text-muted #44585b
- dark (3 AM): surface-0 #060b0d, surface-1 #0c1315, surface-2 #121b1e, surface-3 #182326, text-primary #eaf6f6, text-secondary #b6c8ca, text-muted #8fa4a7
- Scene-only: room #030607, silhouette #05090b, mid #0f2023, rim #3fbfc4, hot rim #b9fbf6, glow #19e3d1 at .35, amber #ffb23f
- glass: { blur: 24, tint: '#060b0d', opacity: 0.62 } (scene stays dark in both modes)

Type (style), square corners, solid boxes:
- Text: sans, regular, fontSize 15, lineHeight 24, letterSpacing 0.1
- Heading: mono, bold, fontSize 17, lineHeight 26, letterSpacing 0.8
- UserMessage: mono, medium, 14/22, letterSpacing 0.2; surface-2, radius 2, 1px border-accent, faint glow shadow #19e3d122
- AssistantMessage: sans 15/24 on surface-1; vector fill with two viewfinder corners (top-left, bottom-right) in border-accent, middle filled
- ToolUse: mono, color text-secondary, surface-1, radius 0, 1px border
- No rotate (locked = level).

Sound: quiet room at 3 AM with headphones on: A1+E2 sine hum (lowpass 340, slow tremolo), brown room floor, barely-there pink fan air, sparse E6 clock tick; cues as before (send A4 tick, done A4 then E5, error low saw); everything under 0.15 gain, no alert chimes.
