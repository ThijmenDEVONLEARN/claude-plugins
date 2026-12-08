# anabolic
Concept: "PUMP / CYCLE", a 36 s phonk-style gym edit, Golden Era dungeon to Mass Monster stage and back to the iron. Black canvas, one hard light per scene, red the only colour besides chrome and the amber/garnet glass. Anonymous figures (no likeness of real athletes), no doses, no text.

Backdrop: anabolic.svg (72.7k chars), six 6 s scenes with 1.2 s crossfades, each with its own slow camera move:
1. Golden Era dungeon: monochrome front lat spread under a bare bulb, dust rising, red bleeds in at the cut (push-in 1.00 to 1.08).
2. The pump: side-lit front double biceps (upper body to the knees, right third), veins draw in along biceps and forearms, peak swells once, chalk falls; a chalk cloud carries the cut (tilt up with a 0.6 deg roll).
3. The glass: amber and garnet crimp-cap vials and a capped syringe on a chrome tray, red backlight, light sweep, swelling bead, a 4 px chromatic offset that eases in and out; a barbell-sleeve wipe out (dolly right to left).
4. Mass Monster stage (resting frame): most muscular under a hard top spot, rim highlight sliding over the shoulders, haze, slow flex (low hero push).
5. Lineup: rear lat spread, side chest and front double biceps silhouettes against a red cyc with a floor reflection, staggered pose hits (pull-out).
6. The iron: back double biceps facing a mirror (reflection breathes 0.3 s late), loaded barbell on a rack, exit-sign glow, plate glint, chalk drift (push to the bar).
Overlays: grain shifted twice a second at 5%, vignette, a red light leak drifting in 12 s. Nothing alternates faster than once a second. Subjects stay out of x 520-1080 and the bottom 260 px; on a phone only haze shows.
Models: ../models/anabolic/body.py (posable metaball bodybuilder, POSE=latspread|dbl|crab|sidechest|rearlat|backdbl), props.py (vials, syringe, tray, barbell, rack), compose.py (builds the SVG from trace.py parts). Figures render twice (LIGHT=key, LIGHT=rim; satin skin) and are traced as near-black body + dark-red key planes + a separate thin hot rim layer; scene 4 has one eased impact zoom on the drop (18.6-19.5 s).

makeColors roles: accent #c8161f (light-mode accent #a50f18), danger #ff3b30, success #5d9c4a, warning #e0a020 (amber glass), pro #8a2a3c (garnet glass); codeTheme dark 'monokai'
- light (chalk and steel): surface-0 #e7e5e3, surface-1 #efedeb, surface-2 #f7f5f3, surface-3 #f7f5f3, text-primary #141213, text-secondary #3b3638, text-muted #5a5456
- dark (iron and blood): surface-0 #0a0808, surface-1 #130f10, surface-2 #1c1617, surface-3 #231c1d, text-primary #f5f1ef, text-secondary #d0c7c5, text-muted #a29897
Scene colours: black #050404, blood #b3121b, hot rim #ff4a3d, rim white #ffe9e4, chrome #c9ced5 / #5b6068, amber glass #d98a1c, garnet glass #6e0f1c, monochrome #0b0909 to #d6cdc7.

Type (style):
- Text: sans, medium, letterSpacing 0.2, fontSize 16, lineHeight 25
- Heading: sans, bold, letterSpacing 2.5, fontSize 22, lineHeight 28
- UserMessage: sans, semibold, letterSpacing 0.4, fontSize 16; bg #9e1018, text #fff4f2, radius 2, shadow {y 4, blur 12, #0009}, paddingX 18, paddingY 12; two rules rotate -0.6 and 0.4 (edit-caption tilt)
- AssistantMessage: sans, regular, fontSize 16, lineHeight 25; bg surface-1, 1 px chrome border #5b6068, radius 2, paddingTop 14; optional vector fill with a 3 px red top stripe like a plate rim
- ToolUse: mono, color #ff6b63, bg #140c0d, borderWidth 1 #3a1416, radius 0
Sound: drone ~49 Hz, filtered ventilation noise, sparse plate-on-rack ticks 4-9 s apart; send = chalk clap, tool = plate clink (~1.2 and ~2.9 kHz), done = low plate thud (~70 Hz), ask = quiet rising two-note tick, error = short rasp, compact = barbell rolled on the rack, click = knurl tick. No heart-monitor beeps.
