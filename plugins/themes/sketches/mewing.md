# mewing (edit, ronde 2)

Concept: "Shh. I'm mewing." A cold, slowed phonk edit of one male side profile in black silhouette, lit only by an ice rim on the jaw. Deadpan and half ironic. Profile only, ice cyan, tongue/palate, the shh-and-jaw gesture, one jaw angle. No frontal face, no gold.
Scene: mewing.svg (~49.5k chars, 1600x900, xMidYMid slice), a seamless 36 s loop of 5 scenes. Figures come from Blender (models/mewing/*.py: head after/before, hand poses A/B, midsagittal cross-section parts), traced with tools/trace.py.

| # | time | scene | motion |
|---|---|---|---|
| 1 PROFILE | 0-8 s | silhouette head, faint Frankfurt line | rim draws on (0-3 s), one light sweep ear to chin, push-in 1.00 to 1.10 on the jaw corner |
| 2 SHH | 8-15 s | hand rises, finger to lips, then finger along the jaw | hand A rises, crossfade to hand B, B slides toward the chin; cyan/rose rim ghost; dutch tilt -2.5 deg, pan left 40 px; soft wipe right to left |
| 3 CROSS-SECTION | 15-22 s | ice line art: skull, palate, teeth, mandible, airway, hyoid | tongue low to high against the palate (crossfade + scaleY), up-arrows, gonial arc draws, 128 to 112 deg, airway dashes flow, tilt-down pull-back |
| 4 BEFORE / AFTER | 22-29 s | soft DAY 1 jaw vs sharp DAY 365 jaw split by a divider | divider slides, light sweep on the after rim, scale 1.00 to 1.02 |
| 5 MOG | 29-36 s | close, tilted, ice particles, small shh glyph | pull back 1.25 to 1.00 and -2.5 to 0 deg, landing on scene 1's first frame |

Resting state (no animation): scene 4, divider at x 1280, DAY 1 / DAY 365, hand B at 0.6 on the jaw. Phone portrait (max-aspect-ratio 3/4): subject shifted into view, particles off. Light mode: a backlit radiograph (ground #dfe7ee to #c9d5df, silhouette #1a2430, white rim).

## makeColors
- roles: accent `#5cc8e8`, danger `#e2505a`, success `#49c08a`, warning `#dcae48`, pro `#9b86e6`
- dark (primary): surface-0 `#0b0e12`, surface-1 `#12171d`, surface-2 `#192029`, surface-3 `#1f2731`, text-primary `#eef6fc`, text-secondary `#c2d0dc`, text-muted `#8fa1b2`
- light: surface-0 `#e3eaf0`, surface-1 `#ebf1f5`, surface-2 `#f4f7fa`, text-primary `#0e1822`, text-secondary `#2f4152`, text-muted `#4a5d6f`
- scene: ground `#0e1319` to `#07090c` radial, silhouette `#030405`, tone layers `#0c1620` / `#1d3a4e` / `#9fdcf0`, rim `#d8f3ff` over a `#5cc8e8` blur glow, ghost `#5cc8e8` / `#ff6f8a` at 0.3, labels `#8fb4c8`

## style
| Part | fontFamily | weight | letterSpacing | size / lineHeight | note |
|---|---|---|---|---|---|
| Text | `['sans']` | regular | 0.2 | 15 / 24 | clean, cold |
| Heading | `['sans']` | bold | 3 | 18 / 26, italic | edit-caption look |
| UserMessage | `['sans']` | semibold | 0.6 | 15 / 23 | |
| AssistantMessage | `['sans']` | regular | 0.2 | 15 / 24 | |
| ToolUse | `['mono']` | | | | ice text `#9fdcf0` |

Bubbles: UserMessage solid `#141b23` (dark) / `#f4f8fb` (light), bottom-right corner chamfered (the "jaw corner") with a 1 px `#5cc8e8aa` line along it, radius 2 elsewhere, no rotate. AssistantMessage solid surface-1, radius 2, padding 14, 2 px left edge `#5cc8e866`, no shadow. ToolUse `#0e141acc`, radius 2, paddingX 8, mono, ice text. All near-solid because the scene moves underneath.

## sound
Ambience, very quiet slowed-phonk mood: sub drone ~49 Hz with a 0.1 Hz swell, a fifth up (~73 Hz) very low, faint 3-5 kHz "cold air" noise, sparse glassy ice ticks every 15-25 s. No beat, no cowbell, no real track. Cues: send = short downward sine glide ("shh"), click = dry tiny tick, tool = soft muted knock, done = two low notes a minor third apart with a long tail, ask = single soft high ping, error = low detuned thud, compact = filtered noise whoosh.
