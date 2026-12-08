# hormesis
Concept: "contrast protocol", stress that makes you stronger. A 36 s edit through one contrast-therapy round: breathe, plunge, heat, data, red light, reset. The grade swings steel-teal cold, ember heat, maroon red light, back to cold. Thin HUD (thermometer, timer, HR line, protocol stats) makes it a biohacker routine, not a winter scene.
Scene: hormesis.svg (47.1k chars). Figures traced from Blender (models/hormesis/: tub.py, benchman.py, ice.py, body.py; compose.py builds the SVG). The sauna (cedar slats converging to a left vanishing point, cage heater with a stone heap and glow, wooden ladle) and the bench man's towel, ears and hair are drawn flat in compose.py, because tracing melted the slats. stove.py is the old traced sauna and is no longer used.

## Loop (36 s, shared clock, crossfades, camera moves on `.cam` groups)
1. 0-7 s Breath: man in the tub close-up, exhale plume on 6 s, 30-tick breath counter fills. Push-in.
2. 5-14 s Plunge (resting state): man in black ice tub from behind, bobbing ice cubes, ripples, vapor, thermometer "3 °C", timer "02:47". Pan left; red/cyan glitch copies for 0.6 s on entry. Warm/cold seam band sweeps across at 12.5-14.5 s.
3. 13-20 s Heat: slatted cedar bench and stone heater, ladle tilts at 15 s, steam bloom, stove glow. Tilt-up.
4. 19-26 s Data: man on the top tier of the scene-3 sauna (tier lip in front of his hips), towel on his shoulders, HR line draws 62 to 128 BPM, stat card "57 / 11" (min heat / min cold). Handheld drift.
5. 25-33 s Red light: 6x18 LED panel fills from the bottom once, man tinted red, "660 NM", bloom breathes 8 s. Push-in, 3 s fade back to cold.
6. 30-36 s Reset: top-down tub with ice, thermometer drops 90 °C to 3 °C, pull-back into scene 1.
Always on: vapor particles, slow light sweep (12 s), grain pattern, vignette, corner brackets. Phone (aspect <= 3/4): side subjects shift into the centre strip, HUD drops below the tub.
Reduced motion: scene 2 only.

## Palette (scene)
Cold #06141c to #0f3a4f, highlights #bfefff / #8fd0e6. Heat #2a0e04 to #c25a14, glow #ffb347. Red #120204 to #b0121e, bloom #ff3b3b (max .35).

## makeColors
roles: accent #38b6e8, danger #e5483a, success #3fae7c, warning #f08a24, pro #9a7fe0
Dark (home): surface-0 #0a1117, surface-1 #111a21, surface-2 #17222b, surface-3 #1c2832; text-primary #eef4f7, text-secondary #c3d2da, text-muted #93a7b3
Light: surface-0 #e4edf1, surface-1 #edf3f6, surface-2 #f5f9fb; text-primary #0c1b24, text-secondary #2c4654, text-muted #4a6473; roles accent #16729f, warning #b5600f, danger #c0352a
Glass (dark): { blur: 20, tint: '#0a1117', opacity: 0.55 }

## Type
- Text: sans, regular, letterSpacing 0.2, 16 / 26
- Heading: sans, bold, letterSpacing 2.5, 18 / 26, #7fd3f0 dark (text-primary in light)
- UserMessage: sans, medium, letterSpacing 0.3, 16 / 25
- AssistantMessage: sans, regular, 0.2, 16 / 26
- ToolUse: mono, #f0a050 on dark

## Style ("hot / cold" bubbles, no rotation)
- UserMessage = heat: bg #2a1409 (dark) / #f6e3d2 (light via bg-user-message), border #f08a24 1 px, radius 14, paddingX 16, paddingY 12.
- AssistantMessage = cold: bg #0f1c24 / #eef5f8, border #38b6e8 at 60% 1 px, radius 14, padding 16; optional frost line along the top edge.
- ToolUse: mono, ember text, bg #0a1117e6, radius 6, paddingX 10, 3 px ember left bar.

## Sound
Ambience: low lowpassed noise drone (sauna hiss), sparse high glassy pings every 6-14 s (ice), optional 6 s breath swell; reverb ~0.3.
Cues: send breath-in swoosh; tool soft stopwatch tick; done glass "tink" (two partials); error dull wood knock; compact water slosh; ask soft rising two-note; click row of ice tinks.
