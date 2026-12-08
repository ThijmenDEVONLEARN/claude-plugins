# Brief: dexamphetamine / "Locked In"

Purely visual: hyperfocus, the "lock in" meme, the night grind at a desk. No pills, no dosing, no drug use, no text that names a substance anywhere in the scene, alt text or copy. The theme folder may be called `dexamphetamine`; everything the person sees says "Locked In".

## 0. What the earlier sketches taught (screenshots in /tmp/claude-0/s/043917509924/scratchpad/r-dex/)

| Sketch | Good | Bad | Keep |
| --- | --- | --- | --- |
| visuals.svg (teal glow, rays, target ring) | Best single image: one bright point on a dark field reads as "tunnel vision" at a glance; glow and vignette are cheap | Generic sci-fi HUD, a crosshair is a weapon read, the rays cut straight through the text column, no human element | The glow + vignette and the idea that ONE thing is lit |
| culture.svg (desk icons, timer ring, checklist) | Most on-theme: monitor, headphones, mug, clock, timer, checks are the real iconography | Flat clip-art UI icons, no depth or light; monitor/headphones/mug sit bottom-left where the message box goes; reads like a productivity-app landing page | The motif set (monitor glow, headphones, 3:07 clock, timer) and amber-on-cold-blue |
| motion.svg (converging frames, stepped scan) | Strongest MOTION idea: frames growing out of a focus point is a camera push you never finish; very restrained | Empty and abstract, no emotional hook, nothing to feel | The converging frames as the transition device, and the steps() scan as a metronome |

Verdict: none works alone. culture has the subject, visuals has the light, motion has the camera. The direction below puts a lit person (Blender, not icons) inside motion.svg's camera with visuals.svg's light.

## 1. Concept: "3:07 AM, locked in"

A 36 s edit in the style of the "lock in" TikTok/YouTube edits (slow push-ins, eye close-ups, slowed phonk-ish pacing, tunnel vignette) but quiet: one person at a desk at night, seen from behind, headphones on, lit only by a cool monitor. The camera keeps pushing in, the world at the edges dims and drifts away, we cut to the eyes, to the timer, through the screen, and pull back to the same desk. It never ends, which is the joke and the feeling: time vanishes.

Two lights only: cold monitor cyan (the work, the accent) and one tiny warm amber (the timer / clock: time). Everything else is near-black teal. Ironic-earnest: no slogans, the only word allowed in the scene is none.

Research behind it: the "lock in" meme (Know Your Meme, Daily Dot) runs on edits with slow zooms and slowed+reverb audio (Aang "Heartburn" edits, 2025 "Great Lock In" LeBron edits); the 3D-zoom phonk edit format sets the camera language (parallax push on stills); study-with-me night streams set the room (one light source, pomodoro timer, late-night city/room, lofi); the push-in narrows the field of view and a slow dolly-in on a face reads as the world closing in (StudioBinder/PremiumBeat on push-ins and the dolly zoom). We use the push and a very mild dolly-zoom (subject holds size while the background scales) instead of a literal Vertigo warp.

## 2. Layout rules (every scene)

- Canvas 1600x900, `xMidYMid slice`. Subject lives in the RIGHT third and upper half: x 1050 to 1600, y 60 to 560. The middle column (x 420 to 1180) above y 560 stays dark and low-detail: only vignette, faint frame lines, soft glow. The bottom band y > 700 is floor/desk shadow only, never a subject.
- Background value stays under ~12 % lightness except the monitor glow pool and the eyes band, so the glass veil plus solid message boxes keep text at full contrast.
- Every scene is one `<g class="sN">` with a 36 s animation for opacity (its time window) plus its own camera `<g>` for transform. Use `transform-box: fill-box` sparingly; give camera groups an explicit `transform-origin` in user units (e.g. `1300px 300px`, the focus point).
- Reduced-motion rest frame = Scene 1 at full opacity, camera at scale 1, timer ring at 3/4, all other scenes at opacity 0 in the plain markup.

## 3. Storyboard (36 s seamless loop)

Global: `animation: <name> 36s linear infinite` everywhere (one clock, so scenes cannot drift apart). Crossfades are 1.2 s. No property swings light/dark faster than once per 2 s. Easing inside keyframes: `cubic-bezier(.45,.05,.55,.95)` for camera, linear for sand and scan.

### S1. Wide, from behind (0.0 to 7.0 s)
- Composition: dark room, desk edge as a soft diagonal at y ~600 on the right. Person from behind in the right third, head ~(1300, 300), shoulders to y ~520, over-ear headphones as the brightest rim (cyan edge light). Monitor beyond the head, upper right, screen glow spilling a radial pool on the wall and the desk. Tiny wall clock top-right (1500, 110), amber hand at 3:07.
- Camera: slow push-in, scale 1.00 to 1.10, origin at the monitor (1330, 270), plus 12 px drift left (parallax: background group moves 0.6x as much as the figure group).
- Life: monitor glow breathes 8 s (opacity .55 to .7), steps() scan line inside the screen.
- Out: the push accelerates (1.10 to 1.35 over the last 1.2 s) while S2 fades in: push-through.

### S2. Over the shoulder, tunnel closing (6.0 to 13.0 s)
- Composition: closer: headphone ear cup and band large at right edge (x 1350 to 1600, y 120 to 480), monitor fills upper right with horizontal code-ish lines (plain rects, no letters). Edges: blurred "clutter" shapes (tabs, notification pills) drifting outward and fading (the ignored world).
- Camera: continue push, scale 1.00 to 1.08; the vignette radial mask closes from r 900 to r 520 around the monitor: the tunnel.
- Glitch: one slow chromatic split on the monitor group, a cyan copy and an amber copy offset by 0 to 3 px and back over 4 s, opacity .25. Never a jump cut.
- Out: crossfade 1.2 s to S3 while a 1 px bright horizontal line (the eye band's top) wipes open from the focus point.

### S3. Eyes (12.0 to 19.0 s)
- Composition: letterbox strip, only y 110 to 330 is drawn (rest stays black), right-weighted: eyes at x 980 to 1500. Face is barely there: lids, brow shadow, irises. Monitor reflection as two thin cyan rectangles in each iris sliding slowly left (the screen scrolling, mirrored).
- Camera: slow dolly-zoom feel: eye group scale 1.00 to 1.06, background shadow layer scale 1.00 to 0.94 (opposite), 7 s.
- Life: one slow blink at 15.5 s (lid closes 0.25 s, holds 0.1 s, opens 0.35 s): once per loop only. Pupils stay fixed: locked.
- Out: wipe: the letterbox strip collapses vertically to a 1 px line at y 220 (0.8 s), which becomes S4's timer arc start.

### S4. Timer / hourglass (18.5 to 25.5 s)
- Composition: hourglass upper right (centre ~(1320, 290), ~260 px tall) rendered from Blender, with a thin amber timer ring around it (r 190), arc at ~3/4 and closing. Small amber sand stream. Dark around it. Clock face ticks on the ring (12 marks).
- Camera: push 1.00 to 1.12 with a -1.5 deg roll, origin at the hourglass neck.
- Life: sand: top pile shape clipped by a rect that moves down (linear), bottom pile rises; stream is a 2 px rect with a slow dash offset. Ring arc: `stroke-dashoffset` advances linearly over the scene.
- Out: the ring flies toward the camera (scale 1 to 3, opacity to 0, 1.2 s) and becomes the first converging frame of S5.

### S5. Through the screen, the tunnel (25.0 to 31.5 s)
- Composition: motion.svg's converging frames, but now 16:10 monitor-shaped and cyan, all born at the focus point (1300, 290) and growing out to 2.2x, six frames staggered by 1/6 of the scene. Faint lines of "work" (rects) inside the inner frame. Blurred clutter at the extreme edges dissolving.
- Camera: the frames are the camera; the whole group also creeps scale 1.00 to 1.05.
- Out: frames dissolve; S6 starts as a light sweep across the frame.

### S6. Pull back, sweep, loop (31.0 to 36.0 s, plus overlap into S1)
- Composition: same wide as S1 but starting at scale 1.12 and pulling back to exactly S1's start (scale 1.00, no drift), so 36 s == 0 s.
- Light: one soft diagonal light sweep (a wide linearGradient band, opacity .0 to .12 to .0) crosses from left to right over 2.5 s: the only "light sweep" per loop.
- Implementation tip: S6 and S1 can share the same `<g>` (S1 art) with one keyframe list: scale 1.12 at 86 %, 1.00 at 100 %/0 %, 1.10 at 17 %, then hidden. Saves duplicating the figure paths.

Timing summary (s): S1 0 to 7 | S2 6 to 13 | S3 12 to 19 | S4 18.5 to 25.5 | S5 25 to 31.5 | S6/S1 31 to 36 to 7.

## 4. Blender models (bpy 5.3 headless, then potrace to layered paths)

Common: render each model alone, orthographic or the stated lens, transparent film, 1600x900 or the crop size, Filmic/AgX off (Standard view) so posterize thresholds are predictable. Posterize each render into 3 to 4 value bands (shadow, mid, lit, rim) and potrace each band into its own path, filled with palette hexes below. Simplify (`turdsize` ~8, `alphamax` ~1.0, opttolerance 0.4) to keep each model under its char budget. Total scene target < 55,000 chars.

1. **Person at desk, from behind** (S1/S6, also crops for S2), budget ~16k chars.
   - Mesh: simple stylized bust and upper torso (sculpted/low-poly is fine, no face needed), short hair mass, hoodie with hood down (soft fold at the neck), shoulders slightly forward (leaning in). Over-ear headphones: band (torus segment), two ear cups (cylinders with bevel), small cushion ring. Office chair back (rounded rectangle, a little lower than shoulders). Desk slab, monitor (thin bezel, 16:10, on a stand), small keyboard edge, mug at desk left of the figure (silhouette only), wall clock top right.
   - Camera: 35 mm, behind and slightly left, at shoulder height, looking at the monitor; figure lands in the right third per Layout rules.
   - Light: monitor screen as an emissive plane plus an area light (cyan #5fe3e6, strong) giving a rim on hair, headphone band, shoulder edges; a very weak warm point at the clock/timer (amber #ffb23f, ~5 % of the monitor) for the amber nick on the right cheek line; world near black (#030607). No fill light: the back of the figure should be almost pure silhouette with a bright rim.
   - Export layers: wall glow pool (do as SVG radialGradient, not potrace), silhouette (#05090b), mid (#0d1a1d), rim (#3fbfc4), hot rim on headphones (#b9fbf6), monitor screen (gradient, done in SVG), clock (paths).
   - S2 crop: second render, 60 mm, camera 0.6 m closer over the right shoulder, ear cup big at frame right.

2. **Eyes close-up** (S3), budget ~8k chars.
   - Mesh: upper face only (brow ridge, lids, eyes, top of nose bridge), neutral, no identity, no make-up; eyes open, looking straight at the screen (slightly down).
   - Camera: 85 mm, frontal, crop 1600x220 strip; eyes placed x 980 to 1500.
   - Light: monitor as a large rectangular area light just under camera (cyan, gives the screen reflection rectangles in the corneas and a cold underlight), nothing else. Render a second pass with lids closed for the blink (morph the lid paths; keep the same point count if you tween, else crossfade the two lid shapes over 0.25 s).
   - Export layers: skin shadow, skin lit, lid line, iris (dark teal #0c2a2c), pupil, corneal reflection rects as separate SVG rects (so they can slide).

3. **Hourglass / timer** (S4), budget ~6k chars.
   - Mesh: classic hourglass, two glass bulbs (lathe), two dark wood or matte metal caps and three thin posts; sand as a separate object in top and bottom bulbs (cone shapes) plus a thin stream cylinder.
   - Camera: 50 mm, frontal, slight low angle (5 deg up).
   - Light: cold monitor key from the left (cyan rim on the glass edges), warm amber small light behind the sand so the sand glows #ffb23f; glass as edge-only highlights (posterize the Fresnel rim, not the body).
   - Export layers: caps/posts (#0b1416 with #3a5a5e lit edge), glass rim highlights (#9fe9e8 at 40 % opacity), top sand, bottom sand, stream: sand layers separate so CSS can clip/move them.

Lighting language for all three: one cold key from the screen, one tiny warm accent for time, black elsewhere. Keep potraced highlights few and thin; let SVG gradients do glows (cheaper and smoother than traced bands).

## 5. Palette (verified with make-colors.js, 0 "won't paint" lines; the remaining soft lines are light-mode git/warning/switch pairs 0.02 to 0.4 under the DS bar)

```ts
const { theme, problems } = makeColors({
  label: 'Locked In',
  roles: { accent: '#19e3d1', danger: '#ff6b6b', success: '#5ee08a', warning: '#ffc857', pro: '#9d8cff' },
  light: {
    roles: { accent: '#00707a', danger: '#b32d2d', success: '#1f7a3c', warning: '#8a5a00', pro: '#5a45c0' },
    gray: { anchors: {
      'surface-0': '#e2eaec', 'surface-1': '#ebf2f3', 'surface-2': '#f4f9fa',
      'text-primary': '#06100f', 'text-secondary': '#2b3a3c', 'text-muted': '#44585b',
    } },
  },
  dark: {
    gray: { anchors: {
      'surface-0': '#060b0d', 'surface-1': '#0c1315', 'surface-2': '#121b1e', 'surface-3': '#182326',
      'text-primary': '#eaf6f6', 'text-secondary': '#b6c8ca', 'text-muted': '#8fa4a7',
    } },
  },
})
```

- Roles: accent = monitor cyan (the work), warning = amber (time, and the scene's only warm light), danger coral red, success mint green (distinct from cyan by hue and lightness), pro violet. Light mode = "desk lamp on, morning after": cold paper, same accent darkened to ink.
- Why cyan over the earlier "Acid" lime: the accent is motivated by the scene (it IS the monitor light), so the UI and the backdrop are lit by the same source. Lime stays in the drawer as an alt if this reads too calm.
- Scene-only colors (raw hex in the SVG): room #030607, silhouette #05090b, mid #0d1a1d, rim #3fbfc4, hot rim #b9fbf6, glow core #19e3d1 at .35, amber #ffb23f.
- Scene in light mode: the same night scene, but with `@media (prefers-color-scheme: light)` lift the room to #1a2a2e and lower glow opacity; or simpler, keep the scene dark and use glass tint from surface-0 per mode (glass is one value, so pick dark: `{ blur: 24, tint: '#060b0d', opacity: 0.62 }`). Recommend: ship the theme for both modes with this glass; check light mode looks intentional (a dark window behind light paper), otherwise fall back to `only: 'dark'`.

## 6. Type (generic families only)

Mono for chrome and the person's words (they are commands), a quiet sans for reading, tight and steady, no italics.

| Part | family | size | weight | letterSpacing | lineHeight | notes |
| --- | --- | --- | --- | --- | --- | --- |
| Text | sans | 15 | regular | 0.1 | 24 | long-grind reading rhythm |
| Heading | mono | 17 | bold | 0.8 | 26 | uppercase feel without caps; terminal headers |
| UserMessage | mono | 14 | medium | 0.2 | 22 | reads as a typed command |
| AssistantMessage | sans | 15 | regular | 0.1 | 24 | inherits Text; sizes repeated for clarity |
| ToolUse | mono | (fixed) | (fixed) | (fixed) | (fixed) | only `color` + `fontFamily` allowed: `color: 'text-secondary'`, `fontFamily: ['mono']` |

## 7. Message style

Solid boxes (the scene sits behind every row). Square corners: precision.

```ts
const style: ThemeStyle = {
  Text: { fontFamily: ['sans'], fontSize: 15, lineHeight: 24, letterSpacing: 0.1 },
  Heading: { fontFamily: ['mono'], fontSize: 17, fontWeight: 'bold', letterSpacing: 0.8, lineHeight: 26 },
  UserMessage: {
    fontFamily: ['mono'], fontSize: 14, fontWeight: 'medium', letterSpacing: 0.2, lineHeight: 22,
    color: 'text-primary', backgroundColor: 'surface-2', radius: 2,
    borderColor: 'border-accent', borderWidth: 1, paddingX: 14, paddingY: 10,
    shadow: { x: 0, y: 0, blur: 14, color: '#19e3d122' }, // faint monitor glow, raw so it is the same both modes
  },
  AssistantMessage: {
    color: 'text-primary', backgroundColor: 'surface-1', paddingX: 18, paddingY: 14,
    // viewfinder corners: the middle path fills the box so words never sit on the scene
    fill: { vector: { viewBox: 32, slice: 8, paths: [
      { d: 'M0 0H32V32H0Z', color: 'surface-1' },
      { d: 'M0 0H8V1.5H1.5V8H0Z', color: 'border-accent' },
      { d: 'M32 32H24V30.5H30.5V24H32Z', color: 'border-accent' },
    ] } },
  },
  ToolUse: { color: 'text-secondary', fontFamily: ['mono'], backgroundColor: 'surface-1', radius: 0, borderColor: 'border', borderWidth: 1, paddingX: 10, paddingY: 4 },
}
```

No `rotate` (locked = level). Two viewfinder corners (top-left, bottom-right), not four: four reads as a camera UI / target. Do not reuse the earlier style-sound.md vector as is: it had no middle fill.

## 8. Sound

Quiet room at 3 AM with headphones on: low hum, room floor, a sparse clock tick. Keep the earlier set (style-sound.md) with these changes:

```ts
const sound: ThemeSound = {
  ambience: { reverb: 0.12, layers: [
    { wave: 'sine', notes: ['A1', 'E2'], drone: true, gain: 0.09, filter: { type: 'lowpass', hz: 340 }, tremolo: { hz: 0.11, depth: 0.15 } }, // focus hum, breath-slow
    { wave: 'brown', drone: true, gain: 0.04, filter: { type: 'lowpass', hz: 220 } },                                                      // room floor
    { wave: 'pink', drone: true, gain: 0.015, filter: { type: 'bandpass', hz: 1800, to: 2400 } },                                         // monitor/fan air, barely there
    { wave: 'triangle', notes: ['E6'], scatter: 0.5, attack: 0.002, release: 0.03, gain: 0.03, pan: 0.3 },                                // distant clock tick
  ] },
  cues: { /* as style-sound.md: send A4 tick, tool E6 tick, done A4 then E5, ask E5 x2, error low saw, compact E4 then A3, click */ },
}
```

Everything under 0.15 gain, no chimes that sound like a system alert.

## 9. Avoid

- Any pill, capsule, prescription bottle, powder, line, needle, chemistry, molecule diagrams, or the word "dexamphetamine"/"Adderall"/"study drug" in the scene, alt text or copy. Alt text: "A person at a desk at night, headphones on, lit by a monitor; the camera pushes in to the eyes, a timer, and back."
- Hustle-bro iconography: RISE AND GRIND text, sigma/wolf/lion, energy drinks, rockets, brain-with-lightning, Matrix rain, neon FOCUS signs. No words in the scene at all.
- Crosshair/target reticles (visuals.svg): reads as a weapon. Use soft viewfinder corners only.
- Fast strobe, beat-synced flashes, quick cuts, shake, RGB jitter. Chromatic offset max 3 px, 4 s per cycle. Blink once per loop. Nothing > 3 changes/s; steps() scan at 0.6 s/step and <= 8 % opacity is the fastest thing on screen.
- Subjects in the middle column or the bottom band; rays or frame lines crossing the text column at more than ~15 % opacity.
- Flat icon clip-art (culture.svg) next to traced 3D renders: one rendering language, all from Blender plus SVG glows.
- Real faces, celebrities (LeBron edits are the reference, not the content), anime characters, logos, recognizable apps or OS chrome on the monitor (plain rects only).
- Pure #000/#fff; glow cores brighter than text-primary.

## Sources
- Know Your Meme: The Great Lock In of 2025 (knowyourmeme.com/memes/the-great-lock-in-of-2025), When You Gotta Lock In, Aang Locks In, 3D Photo Trend / Phonky Town, Tweaking vs Locked In
- Daily Dot: lock in meme (dailydot.com/memes/lock-in-meme/)
- Refinery29: "The Soft Life Is Over, This Year We're Locking In"
- Her Campus: StudyTok vs reality; Trill Mag: why study culture is trending; YouTube blog: study with me; Goodnotes: study-with-me channels (night streams, pomodoro 50/10)
- StudioBinder and PremiumBeat on the dolly zoom / push-in
