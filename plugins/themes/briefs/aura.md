# aura: design brief (ronde 2)

## Critique of the current sketch (`sketches/aura.svg`)

Screenshots: `/tmp/claude-0/s/043917509924/scratchpad/r-aura/s3000.png` (1600x900) and `/tmp/claude-0/s/043917509924/scratchpad/r-aura/phone.png` (420x900).

- **What works:** the color story (violet flame, gold core, near-black ground) reads as "power-up" right away. The figure sits left and the chat column on the right stays clear, and the 24.8k-char budget leaves room.
- **The figure is the weakest part.** It's a blocky stick-man in a gorilla stance with spiky "Super Saiyan" hair. It reads as a clip-art villain, not someone farming aura. Aura farming is about stillness: calm posture, hands in pockets, eyes half closed, the world going wild around a person who does nothing. The fists-out stance says "about to fight", which is the opposite mood. The spiky hair also points straight at Dragon Ball, which isn't our own art.
- **The flame is a flat wall** of cones behind the body. The aura should hug the silhouette (a rim of light that flows up off the shoulders and coat) and not sit as a campfire behind it.
- **Nothing moves the camera.** The ronde-2 "edit" feel is missing: no push-in, no cut, no letterbox, no slow-mo beat. It's a single static poster with ambient loops.
- **Speed lines and rings fight each other:** radial rays spin, rings expand and rain streaks fall, all at once and all equally bright. No hierarchy, no build and release.
- **"+1000 AURA" type is a big text block** that the brief can't use (no embedded fonts, and system font rendering of a bold italic varies a lot). On mobile it's cropped away entirely, and the figure fills the whole phone screen, under where the words sit.
- **Rocks are tiny grey squares.** Debris floating up is one of the main tells of the genre and needs to be bigger, chunkier, lit from below, at several depths.
- **Phone crop puts the dark torso dead center** behind the text. Pin the subject with a nested `<svg>` (`xMinYMax meet`), and on narrow boxes scale it down and push it to the bottom-left corner above the message box.

## Research: what aura edits look like

- "Aura farming" is anime-fan slang (2024, mainstream on TikTok in 2025) for looking powerful with minimal effort: a character who barely moves but commands the scene. Classic examples are a cape-wearer posing on a cliff or a calm figure walking up stairs while everything is epic around him ([Know Your Meme](https://knowyourmeme.com/memes/aura-farming), [KYM explainer](https://knowyourmeme.com/editorials/guides/what-is-aura-farming-the-viral-internet-slang-and-its-memes-explained), [Daily Dot](https://dailydot.com/scrolling-in-the-deep-aura-farming), [Re:Zero stairs edit](https://trending.knowyourmeme.com/editorials/guides/what-is-the-aura-monster-or-rezero-stairs-meme-the-viral-subaru-staircase-edit-from-rezero-explained)).
- The edit grammar: a slow, stoic clip, slowed further, then hard-synced to a phonk or slowed bass drop. Typical moves: a slow push-in on the face, letterbox bars, a slight desaturation with one glowing color, chromatic edges, a held "impact frame" (in real edits 1-3 frames of inverted black/white, which we must replace with a gentle version), then shake, debris and shockwave after it ([yelzkizi](https://yelzkizi.org/anime-fx-blender-after-effects-tutorial/), [Citrine transitions digest](https://recapio.com/digest/best-transitons-to-level-up-your-edits-after-effects-guide-by-citrine)).
- The aura itself is built from a rim of glow that follows the silhouette, stacked outer glows, flicker by turbulent displacement, and a white core inside a colored edge ([aejuice](https://aejuice.com/blog/how-to-make-a-super-saiyan-aura-in-after-effects/)). Timing contrast is everything: slow anticipation, then a fast release.
- The "+1000 aura" caption appears as an on-screen tally in many edits. We'll keep it as a small, optional HUD element, not a headline.

## Concept

**"Stillness."** An original figure (a lean young man in a long dark coat, collar up, hands in pockets, hair falling over one eye, no spikes) stands completely calm on a broken stone plateau at night. He does nothing. The world reacts: his coat hem and hair lift, rocks rise off the ground, the air bends, a pale violet-to-white aura climbs off his shoulders like heat, and a shockwave rolls out once per loop. The joke and the appeal are the same: maximum drama, zero effort. The whole loop is one slow breath in and one breath out.

Place him bottom-left, roughly 30% of the frame height on desktop, his head near the 1/3 line. The chat column (center) and the message box (bottom) stay quiet: there's only faint dust and the edge of the ground glow there.

## Storyboard (36 s seamless loop)

One `<g class="cam">` wraps the world and carries the camera moves (`transform: translate/scale`, ease-in-out, `transform-origin` on the figure's head). Each scene's extra layers fade in and out on their own opacity keyframes over the same 36 s timeline, so the loop is one master cycle and scene 6 ends exactly on scene 1's first frame.

| # | Time | Composition | Motion | Camera | Out-transition |
|---|------|-------------|--------|--------|----------------|
| 1. Calm | 0-6 s | Wide. Figure small at bottom-left on the plateau, dark sky with a few slow stars, a faint violet rim on the coat only. Rocks resting on the ground. | Coat hem sways a few px (4 s period). Dust drifts right. | Very slow push-in, scale 1.00 to 1.04. | The ground glow brightens over 1.5 s (a smooth swell, no step). |
| 2. Gathering | 6-13 s | Same framing. Aura appears as 3 thin flame tongues rising off the shoulders, small rocks begin to lift 20-60 px. | Aura tongues stretch upward (5-7 s periods). Rocks float up, rotate 10-30 deg. Hair strands lift. | Push continues to 1.10, drifts 20 px right. Black letterbox bars slide in to ~7% height (2 s ease). | The scene desaturates slightly (a dark overlay rises to 25%) as the aura gets brighter: "the world dims, he glows." |
| 3. Close-up | 13-19 s | A second figure layer: head-and-shoulders crop, same figure, much bigger, still bottom-left, with the eye under the hair catching a thin white-violet glint. | The eye glint opens over 1.2 s and holds. Wisps flow past the jaw. | Hold with a 1.5 deg slow dutch tilt. A chromatic split (red and cyan copies at 30% opacity, offset 3-4 px) drifts in and out once, over 3 s. | Slow 1.2 s crossfade back to the wide layer (no cut flash). |
| 4. Release | 19-25 s | Wide again, aura at full height (top of figure to 2x his height), rocks at mid-air, cracks glowing in the ground under him. | One shockwave ring expands from his feet over 3 s (only one per loop). Rocks pushed outward by 40 px as it passes. Coat flares out to one side. Speed lines stream up behind him at 30% opacity. | A single gentle "shake": 3 small offsets of 4-6 px spread over 1.2 s (so at most ~2.5 moves per second), then still. Scale bumps 1.10 to 1.14. | The "impact frame" replacement: a smooth 1 s fade of a violet veil to 35% and back, never black/white inversion. |
| 5. Afterglow | 25-31 s | Same framing, aura settles to a steady rim. Small "+1000" HUD tag fades in at top-right in pale gold, about 64 px tall, shapes drawn as paths. | Embers rise slowly. Rocks hang in the air, rotating very slowly. Tag rises 10 px while fading in and out over 5 s. | Slow pull-back from 1.14 to 1.02. Letterbox bars slide out. | Overlay lifts back to 0, color returns. |
| 6. Settle | 31-36 s | Back to the scene 1 framing. | Rocks drift down to their resting positions, aura shrinks to the faint coat rim, hair and coat drop. | Scale ends at 1.00. | Seamless: every value ends at its 0% value. |

**Reduced motion / resting state:** the plain markup draws the scene 5 still: wide framing, steady rim aura, rocks hanging mid-air, no letterbox, no HUD tag, no chromatic layer. That frame is the poster.

**Small boxes:** in `@media (max-aspect-ratio: 3/4)` scale the figure group to ~0.7 and pin it bottom-left above the message box. The close-up layer (scene 3) stays in the left 40% of the frame.

## Blender models

Use the venv at `/tmp/claude-0/s/043917509924/scratchpad/bl/bin/python` and the shared pipeline in `plugins/themes/tools/`. Render flat silhouettes (Workbench, flat lighting, object-index colors) and trace them with potracer into a few compound paths each. Keep each figure under ~6k chars after tracing.

1. **Figure, wide (main asset):** stylized male, ~8 heads tall, slim. Long coat to mid-calf, high collar, open at the front over a dark shirt. Hands in pockets, weight on one leg, slight hip shift, chin a bit down, head turned 15 deg toward camera-right. Shaggy medium hair, a lock over one eye. Render 3/4 view, from a low angle (camera at knee height, 35 mm) so he looks tall.
   - Export as separate traced layers: body+coat (one dark path), coat-hem flap (own group so it can sway, pivot at the waist), 3-4 hair-strand groups (pivots at the scalp), a rim-light pass (render a backlight-only pass with a strong rim, trace only the lit edge) for the aura edge.
   - Two coat-hem poses (rest, flared) if a single skew/rotate won't sell it: cross-fade between them in scene 4.
2. **Figure, close-up:** same model, head and shoulders, camera at chin height, 85 mm, shoulder toward camera. Trace hair separately. A small eye-glint shape is drawn by hand on top.
3. **Floating rocks:** 6-8 low-poly broken stones (Ico sphere, subdivided, Displace with a Voronoi texture, then Decimate to ~40 faces), 3 sizes. Render each with 2 tones (top dark, underside lit violet from below), traced as 2 paths each. Reuse each shape 2-3 times with `<use>` at different scales and rotations.
4. **Plateau:** a cracked slab (plane, cell-fracture or knife cuts) seen from the same low camera. Trace the crack lines as a separate stroke path for the glow in scene 4.

**Lighting (for the trace passes and as a reference for the SVG gradients):** key light low and from below-front (the aura's light, violet-white, strong), a cool blue rim from behind-left, almost no fill. Faces stay mostly in shadow except the underside of the chin and the eye. Rocks are lit from below only.

Hand-drawn in SVG, not modeled: the aura flames (layered blurred paths in 3 tones), shockwave ring (ellipse in perspective, stroke gradient), speed lines, embers, stars, letterbox, the "+1000" tag (draw the digits as paths, a heavy italic sans).

## Palette

The world is near-monochrome night indigo, and the aura is the only saturated thing: violet edge, white-lilac core, with one gold note for the tag and the ember highlights. Dark is the main mode. Light mode is a second version: the same scene at dawn, pale lilac sky, the figure still dark, the aura becomes a soft violet haze.

```ts
makeColors({
  label: 'Aura',
  roles: { accent: '#8f5cff', danger: '#e5485f', success: '#3fbf8f', warning: '#f2b632', pro: '#c77dff' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0c0a16',
        'surface-1': '#131022',
        'surface-2': '#1a162e',
        'surface-3': '#1f1a36',
        'text-primary': '#f1ecff',
        'text-secondary': '#cbc2e6',
        'text-muted': '#a197c4',
      },
    },
  },
  light: {
    gray: {
      anchors: {
        'surface-0': '#e9e4f5',
        'surface-1': '#f2eefa',
        'surface-2': '#f9f7fd',
        'text-primary': '#17132a',
        'text-secondary': '#3a3358',
        'text-muted': '#595178',
      },
    },
  },
})
```

Scene colors (not anchors): sky `#07060f` to `#1b1440`, figure `#05040a`, coat rim `#6b4cff`, aura edge `#9b6bff`, aura core `#efe6ff`, crack glow `#b48cff`, gold tag and embers `#ffd27a`, rock top `#2a2445`, rock underside `#7a5ad6`. In light mode the sky becomes `#d9d1f0` to `#f3effa` and the figure stays `#14102a`.

Keep the dark `surface-3` close to `surface-0` as given (the look spec warns that a light `surface-3` is the usual reason Desktop refuses a theme). Rerun `makeColors` and fix any line that starts `Desktop won't paint this theme`.

## Type

Calm and confident, not shouty. A clean sans with a little air, headings in wide caps-like spacing, like an edit's subtitle card.

| Part | fontFamily | fontWeight | letterSpacing | fontSize / lineHeight | Notes |
|------|-----------|-----------|---------------|------------------------|-------|
| Text | `sans` | regular | 0.2 | 15 / 24 | |
| Heading | `sans` | bold | 2 | 18 / 26 | italic: true |
| UserMessage | `sans` | semibold | 0.6 | 15 / 23 | |
| AssistantMessage | `sans` | regular | 0.2 | 15 / 24 | |
| ToolUse | `mono` | (color + family only) | | | color `text-muted` |

## Message style

- **UserMessage:** the "aura" bubble. `backgroundColor` `#1c1440` (dark) / `#efe9fb` (light, via `bg-user-message` in `colors.inputs`), radius 14, padding 14, borderWidth 1, borderColor `#8f5cff`, shadow `{ x: 0, y: 0, blur: 18, color: '#8f5cff55' }` (a soft violet glow, still). No rotate: he doesn't tilt.
- **AssistantMessage:** calm glass card. `backgroundColor` `surface-1` (near-opaque so text keeps contrast over the scene), radius 12, paddingX 16, paddingY 12, borderWidth 1, borderColor `#2c2550` (dark), shadow `none`. Optional `fill` gradient from `#151129` to `#1a1531` top-to-bottom.
- **ToolUse:** backgroundColor `#110e20e6`, radius 6, paddingX 8, `mono`, color `text-muted`.
- Over the backdrop every text color needs an opaque enough fill under it. Check both modes.

## Sound

Quiet, low, sparse: a held breath, not a phonk drop (no beat, it plays for hours).

- **Ambience:**
  - `drone`: ~55 Hz sine with a faint fifth (82 Hz), very slow swell (~36 s, matched to the loop), low gain.
  - `drone`: soft filtered noise "wind" band, low-passed, slow swell.
  - `scatter`: sparse high glints (2-3 kHz, short decay), on average one every 6-10 s, very quiet. These are the embers.
- **Cues:**
  - `send`: short rising filtered-noise whoosh (~250 ms), like the aura flaring.
  - `done`: low soft bell with a fifth above, long decay, quiet.
  - `tool`: muted tick, very short.
  - `ask`: two soft rising tones.
  - `compact`: low thump that fades, like the shockwave settling.
  - `error`: low detuned thud, short.
  - `click`: barely there tick.

## Avoid

- **No flashing:** nothing alternates light/dark or color more than 3x per second, even during the power-up. The real edits use 1-3 frame black/white "impact frames"; we replace them with a 1 s violet veil fade. The camera shake is 3 offsets over 1.2 s, never a jitter. Only one shockwave per loop. The aura flicker is slow shape motion (5-7 s periods), not opacity strobing. No large area pulsing faster than about one cycle per 3 s.
- No Dragon Ball spikes, gold Super Saiyan hair, glowing yellow full-body aura, scouters, or any recognizable character, pose or logo (no Jinwoo coat-and-shadows, no Piccolo cape). Original figure only.
- No "+1000 AURA" headline in the middle, no text in `<text>` tags (draw any glyphs as paths), no embedded fonts or images.
- Nothing in the center column or bottom 20% beyond faint dust and ground glow. On phones, pin the figure to the corner.
- Don't let the aura glow cover the figure: the figure stays the darkest shape in the frame, the light comes off its edges.
- Don't stack every effect at once (the current sketch's main fault). Each scene has one hero motion.
- Keep the SVG under ~55,000 chars, quote all attributes, plain comments only, `<use>` for repeated rocks.
