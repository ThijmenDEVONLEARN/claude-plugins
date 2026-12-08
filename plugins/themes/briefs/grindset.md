# grindset: brief (ronde 2)

## Critique of the current sketch (sketches/grindset.svg)
Screenshots: /tmp/claude-0/s/043917509924/scratchpad/r-grindset/s_1600_1000.png, s_1600_9000.png, s_430_5000.png

- It reads as a crypto or trading-app splash screen, not as grindset. The meme is a lifestyle montage (4am, cold shower, black coffee, suit, car, jet, money). A chart is one shot in it, not the whole edit.
- Nothing human and no luxury objects, so none of the meme's signals are there: no clock, no cup, no car, no silhouette.
- Composition: the chart runs from bottom-left to top-right through the middle, under the chat text, and its lower half sits in the message-box zone. The candles at 600 to 900 px are right where the words go.
- The gold "sun" glow top-right is a flat yellow disc. It looks muddy, not like sunrise.
- Coins drifting up look like a mobile game.
- Ticker tape and the "4:00 AM" label are its best ideas. Keep both, but make the 4:00 a real clock.
- Motion is all ambient loops with no cuts or camera, so it never feels like an *edit*.
- On a phone (430 wide) the root has fixed width/height, so it crops to the left third. Drop `width`/`height` from the root.
- Green on green-black is "Matrix money". Grindset edits are graded near-monochrome (crushed blacks, cool steel) with one warm gold highlight.

## What grindset edits look like (research)
- The genre is hustle-culture memes and ironic "sigma grindset" edits, popular from mid-2020 and peaking in 2021. Early ones were Instagram reels cut from slick film clips, often American Psycho-style suits and offices, over the "Drive Forever" beat ([KYM: Sigma Grindset / Hustle Culture](https://knowyourmeme.com/memes/hustle-culture-memes-male-motivation-memes), [KYM: Drive Forever](https://knowyourmeme.com/sensitive/memes/sergio-valentinos-drive-forever-sigma-male-theme-song), [KYM editorial](https://knowyourmeme.com/editorials/what-is-hustle-culture-and-why-is-it-so-widely-mocked-on-the-internet-sigma-slang-and-other-memes-explained)).
- The stock morning-routine beats are waking before dawn (4 or 5am), a cold shower, and black coffee. The 2025 Ashton Hall routine video (3:52am start, more than 100M views) made the format a meme of its own ([Esquire AU](https://esquire.com.au/ashton-hall-morning-routine/), [Daily Dot](https://dailydot.com/culture/ashton-hall-morning-routine/)).
- The status shots are stepping out of a luxury car and boarding a private jet ([Emory Wheel](https://emorywheel.com/hustle-culture-is-causing-a-debilitating-and-toxic-obsession-with-productivity)).
- Edit grammar: velocity (slow-mo ramps into fast), a shake on the beat, motion blur, and bold aggressive caps text synced to the beat with one-line quotes, all over phonk ([phonk edit templates](https://resources.oreateai.com/resources/why-phonk-edit-templates-are-the-secret-to-viral-short-form-content), [velocity edit](https://pippit.capcut.com/templates/velocity-edit-phonk)). Our version is the *slow* half of velocity: long slow-mo pushes, no strobe, no fast shake.
- Grade (from common practice, not sourced): desaturated teal-black, crushed blacks, warm practical highlights (lamps, headlights, watch steel), film grain and letterbox bars.

## Concept
"4:00 AM. While they sleep." A 36 s slow-motion morning-to-night grind montage graded steel-black with a single gold highlight per shot. Each shot is a lit 3D object on black, framed off-center. Big caps words sit in the top letterbox bar, never mid-screen. It's ironic but clean, like a polished edit and not a meme collage. Dark is the idea. Light mode is "5am office": the same scenes as pale blueprint silhouettes on warm paper (see Palette).

## Storyboard: 6 shots x 6 s = 36 s seamless loop
One master clock: every scene group uses the same `animation: 36s linear infinite` with its own keyframes for opacity (crossfade window 0.8 s = 2.2% of 36 s). An inner group carries the camera move. Shot n is visible from n*16.67% to (n+1)*16.67%. Letterbox bars (rects 0-70 and 830-900, #000 at 0.85) stay fixed for all shots. The top bar holds the caption; the bottom bar stays empty, since that's the message box.

Safe zones (1600x900): subjects live in x 0-520 or x 1080-1600, y 80-620. Middle x 520-1080 holds only dark atmosphere (light streaks, grain). Nothing bright below y 680.

| # | t (s) | Shot | Composition | Camera (inner group transform) | Out-transition | Caption (top bar, right-aligned) |
|---|---|---|---|---|---|---|
| 1 | 0-6 | **Alarm 4:00** | Bedside digital clock, 3/4 view, left third (x 120-480, y 300-520). Digits "4:00" in gold segments. The room is deep blue-black, with window blinds as 5 faint cool slats top-right. | Slow push-in, scale 1.00 to 1.08, origin on the clock | Colons blink at 1 Hz (opacity .4 to 1, smooth); at 5.2 s the clock glow bleeds into a gold light-leak sweep (gradient rect translating L to R over 1.2 s) | `4:00 AM` |
| 2 | 6-12 | **Cold shower to black coffee** | Right third: a matte black mug of black coffee, lit from a window at left; 3 steam ribbons (stroked paths) rise above the subject. Optional: a few cold-shower droplet streaks (thin vertical lines, 0.15 opacity) falling across the left edge. | Slow orbit fake: translateX -30 px plus scale 1.04 to 1.0 (a pull back) | Crossfade 0.8 s | `NO DAYS OFF` |
| 3 | 12-18 | **The chart** | Reuse the sketch's candles and gold line, but only in the right 40% and y 120-560, on a monitor bezel seen at an angle (skewY -4). Reflection of the gold line on a dark desk below. | Lateral dolly: translateX +60 to -60 px; the gold line draws (dashoffset) over the shot | Glitch cut: two copies of the monitor group offset +-4 px in #3fd0ff and #ff4a5a at 0.25 opacity, sliding over 1.5 s (no flicker) | `SLEEP IS A TAX` |
| 4 | 18-24 | **Suit at the window** (hero) | A man in a suit seen from behind, a full-height silhouette on the left (x 140-440, y 110-660), hands in pockets, at a floor-to-ceiling window. The skyline spans the whole width at y 480-620, low and dark, with sparse gold window lights; dawn gradient band behind it. | Slow pull-back, scale 1.12 to 1.0 (the reveal) | Crossfade 0.8 s | `WHILE THEY SLEEP` |
| 5 | 24-30 | **The watch** | Macro of wrist plus steel watch, upper right (x 1100-1520, y 120-460), cuff edge visible. Hands set to 4:00. Dark dial, gold indices. | Slow rotate 0 to -3 deg plus scale 1.0 to 1.06 | A specular light sweep crosses the crystal (white gradient band 0.25 opacity, 1.5 s), then a whip-pan: the group slides -200 px with 6 horizontal motion-streak lines, 0.7 s | `TIME IS MONEY` |
| 6 | 30-36 | **Sports car at night** | Low 3/4 front of a generic wedge supercar, left third (x 60-560, y 380-640), headlights on (2 gold-white quads plus soft glow), wet ground reflection; city light streaks (long thin gold/red lines) pass behind in the middle band at y 300-420. | Slow track-in plus streaks translating at 20 s per screen. Hold the lights steady, no flicker. | Headlight glow scales up and fades to black over 1.2 s; out of black, shot 1's clock digits fade in (match cut: lights to digits) and the loop closes | `RISE AND GRIND` |

Optional 7th beat, only if under budget: a private-jet window (oval porthole, right third, cloud tops at dawn) slotted between 4 and 5, then make it 6 x 6 s by merging coffee and shower. Money counting (a fan of blank green-gray notes flicking) is a stretch goal. Keep the notes unmarked, no currency art.

Overlay on all shots: a static film-grain pattern rect (one `<pattern>` of ~40 tiny dots at 0.05 opacity, drifting translate 8 px over 2 s, which is not a flicker) and a vignette radial gradient. A thin ticker tape runs in the top bar under the caption at very low contrast (#ffffff22), 60 s per loop. Keep it from the sketch.

**Reduced-motion resting state:** in plain markup shot 4 (suit at window) has opacity 1, all others 0, inner transforms at identity, caption `WHILE THEY SLEEP`. That frame alone reads as grindset.

**Flash safety:** no opacity or brightness swing faster than 1 Hz. The colon blink is a smooth 1 Hz sine at ≤0.6 amplitude on a 20 px area. The headlight-to-black transition happens once per 36 s. No large-area pulses.

## Blender models (bpy 5.3 headless, then posterize, then potrace)
Render each model alone on pure black, orthographic or 35-50 mm, 1600x900 framed at its final screen position, then posterize to 3-4 tones (shadow, mid, key, highlight) and trace each tone as one path with potrace. Budget about 6-7k chars per shot (≤ 42k total, plus CSS ~6k, well under 55k). Use flat materials (Emission or Principled with high roughness) so tones band cleanly. Keep models low-poly, since silhouette quality is what counts.

| Model | Build | Lighting | Tones / colors |
|---|---|---|---|
| Alarm clock | Rounded box (bevel 0.15) plus slightly recessed face; digits drawn as SVG segments directly, not traced, so they stay crisp gold | Key: the digits themselves (gold area light inside the face). Rim: weak cool blue from the window, upper right | body #15181d / #22262d, rim #5b6b80, digits #e9b54a with glow |
| Coffee mug | Lathe (screw modifier) cylinder with handle torus, liquid disc inside | Hard window key from the left (sun lamp, warm), no fill; crisp rim on the handle | #0c0d10 / #23262b / #6d6a62 rim, coffee surface #1a120c with one gold specular ellipse |
| Monitor | Thin box plus stand; candles are SVG rects, not traced | Screen emission only | bezel #111317, screen #0b1210 |
| Man in suit | Mannequin from primitives, or a base mesh (MakeHuman-style proportions built from scaled cylinders/spheres): broad shoulders, jacket flare, hands in pockets, seen from behind. Only the silhouette matters | Strong backlight (dawn window) gives a pure silhouette plus a thin gold rim on shoulders and hair; skyline is separate extruded boxes with random emissive window faces | body #050607, rim #d8ad4f at 0.8; skyline #0e1116 / #161a20, lit windows #e9b54a; sky band #1a2230 to #3a2c1c |
| Watch | Cylinder case plus bezel ring, lugs, link bracelet (array modifier); wrist as tapered cylinder plus cuff plane | One softbox key upper left for a long steel specular, plus a gold kicker | steel #2a2e35 / #6f7680 / #d9dde3 spec, dial #0c0e12, indices and hands #d8ad4f |
| Sports car | Low wedge built from a subdivided cube: long hood, cab-forward cockpit, big rear haunches, 4 wheel cylinders with 5-spoke cut. Generic, no grille shape from a real make | Night: two headlight spot lights (warm white), a low cool street rim from behind, reflective plane under it rendered as a separate dimmer pass and flipped | body #0b0c0f / #1f2329 / #8b95a3 spec line, headlights #fff4d6 to #e9b54a glow, reflection at 0.3 opacity |

## Palette (makeColors, checked: no "Desktop won't paint" lines)
Steel-graphite grays with a faint cool tint, one gold accent, money green kept for success.

```js
roles: { accent: '#d8ad4f', danger: '#e5544b', success: '#3ccf7e', warning: '#f08a2c', pro: '#8f9bff' },
light: {
  roles: { accent: '#8a6414', danger: '#b02a22', success: '#1c7a46', warning: '#9a4f00', pro: '#4b52c4' },
  gray: { anchors: { 'surface-0': '#e7e4dd', 'surface-1': '#efece6', 'surface-2': '#f6f4ef',
    'text-primary': '#121316', 'text-secondary': '#383a40', 'text-muted': '#55585f' } } },
dark: { gray: { anchors: { 'surface-0': '#090a0c', 'surface-1': '#101216', 'surface-2': '#16191e', 'surface-3': '#1c2026',
    'text-primary': '#f2efe8', 'text-secondary': '#c8c4ba', 'text-muted': '#9d998f' } } },
```
Warning is orange, so it stays apart from the gold accent in code. Scene in light mode (`@media (prefers-color-scheme: light)`): background #e7e4dd, silhouettes #2a2d33, gold stays #b8892c, grain off. Or ship `only: 'dark'` if light looks weak.

## Type (generic families only)
| Part | family | weight | letterSpacing | size / lineHeight | notes |
|---|---|---|---|---|---|
| Text | sans | regular | 0.2 | 16 / 25 | clean, legible |
| Heading | sans | bold | 2.5 | 20 / 28 | caps-feel caption, like the edit's top-bar text |
| UserMessage | sans | semibold | 0.6 | 16 / 24 | the "statement" |
| AssistantMessage | sans | regular | 0.2 | 16 / 25 | calm |
| ToolUse | mono | (fixed) | (n/a) | (n/a) | color #d8ad4f dark / #8a6414 light, like a ticker |

## Message style
- UserMessage: backgroundColor #16191ef2 (dark, near-solid), radius 2, borderColor #d8ad4f, borderWidth 1, paddingX 16, paddingY 12, shadow {y 6, blur 18, color #0008}. Sharp, like a suit lapel. No rotate.
- AssistantMessage: backgroundColor #101216f0, radius 2, paddingX 18, paddingY 14, `fill.vector` with a 3 px gold bar on the left edge (slice) only, no other ornament.
- ToolUse: backgroundColor #0d0f12f5, radius 2, paddingX 10, color gold, mono.
- Set `bg-/text-user-message` and `bg-/text-assistant-message` per mode in `colors.inputs` so light mode gets #f6f4ef / #121316 paper versions with the same gold border.

## Sound
- Ambience: drone layer at A1 (55 Hz) sine plus soft fifth, very low gain, slow 0.05 Hz swell (a dark phonk sub-bass bed with no beat). Scatter layer: sparse soft high ticks, 0.3/s, like a ticker or a watch.
- Cues: send = short low-to-high two-tone (A3 to E4), dry. tool = single muted tick. done = soft metallic ping with a short gold-ish shimmer (no register "cha-ching", no system chime). error = low dull thud. compact = filtered whoosh. ask = two soft ticks. click = tiny tick.

## Avoid
- Brand logos and identifiable products: no car badge or real model shape (no prancing horse, no Lambo Y-lights), no watch crown logo or recognizable watch (no Rolex Submariner bezel), no coffee chain cup, no real ticker symbols or exchange UI, no real currency art on bills.
- Real people or film stills: no Bateman face or American Psycho frames, no influencer likeness. Use our own faceless silhouette, seen from behind.
- Strobe, flash cuts, fast shake, quick zoom pulses (edits do them, we can't). Red/blue chromatic offset only as a slow slide.
- Anything bright in the center column or the bottom 220 px.
- Green "Matrix" money tint as the base color, cartoon coins, money-bag or rocket emoji.
- Text-heavy quote cards. Keep to one caption per shot in the top bar, max 3 words.
