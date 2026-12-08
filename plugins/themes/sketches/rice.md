# rice
Concept: "Dotfiles drop". The screen recording of someone showing off their tiling-WM rice: a low-poly pastel night wallpaper (moon, three mountain layers, lake, a low-poly cat on a rock looking at the moon), a floating pill bar, and four workspaces that slide by with the Hyprland horizontal slide.
Scene: rice.svg (65.2k chars). Models: models/rice/mountains.py (3 low-poly ridges, one ortho camera each) and models/rice/cat.py (cat + rock, tail rendered separately with PART=tail), traced with tools/trace.py (3 layers per ridge, 4 layers for cat and tail).

## Edit (36 s loop, 4 workspaces x 9 s: 7.8 s hold + 1.2 s slide on cubic-bezier(.05,.9,.1,1.05))
1. WS1 terminal: fastfetch with a block-pixel cat face, key/value lines and the 8-swatch row (left master, active); prompt terminal and `ls` grid (right stack). Windows pop in (scale .82 to 1) while the WS1 copy slides in at the wrap.
2. WS2 monitor: btop with scrolling braille dot graphs and a memory donut (right master, active); htop list and a seven-segment clock widget with a ring (left).
3. WS3 music: player with cover art (mini moon over the traced mountains) and a progress bar that fills during the hold; cava with 28 breathing bars plus a 15% mirrored reflection. Camera push to 1.045.
4. WS4 code: nvim with token bars, a cursor-line highlight that steps every 1.5 s, mauve statusline; file tree and a widget panel (weather, 3 ring meters).
- Wallpaper does not slide (per-monitor), workspaces do; the bar's mauve workspace pill slides with each switch.
- Camera: push 1.00 to 1.03 (WS3 1.045) with 12 px drift per hold, eased back during the slide.
- Active border: pink/mauve/blue gradient turning once per 9 s (rotating gradient rect clipped to a ring). Chromatic pink/blue border copies trail 4 px during each slide and settle in 0.4 s.
- Light sweep: one 6% white diagonal band at 18 s. Petals: 24 notched sakura petals + 6 `>_` chips, 18/36 s falls with sway. Cat tail sways +-6deg over 9 s. Cursor fades over 2.4 s.
- Reduced motion: WS1 in place, all windows visible, cava at mixed heights, petals spread, border at 45deg.
- Light mode (`prefers-color-scheme: light`): dawn wallpaper (sky #f4f2fb to #f6d6e8, lilac/periwinkle mountains, pale sun); windows stay dark.
- Phone (430 wide): shows the wallpaper sky, moon, mountains and lake only; windows sit outside the crop by design.

## makeColors (roles: accent #c4a7f5, danger #f28fab, success #a3dfa0, warning #f6dca6, pro #8cb6f8)
Dark (night, home mode):
- surface-0 #16151f, surface-1 #1c1b28, surface-2 #232232, surface-3 #2a293b
- text-primary #e2e0f5, text-secondary #c3c0dd, text-muted #a29fc0
- codeTheme dark: 'catppuccin-mocha' if available, else default
Light (dawn):
- roles: accent #7c45e0, danger #cc1f45, success #3c8f2e, warning #b5730f, pro #2463d6
- surface-0 #e4e2f0, surface-1 #eceaf6, surface-2 #f4f2fb
- text-primary #2e2b45, text-secondary #46425f, text-muted #5d5878
Scene extras: pink #f2c0e4, teal #94dccf, peach #f7b38a, rosewater #f5e0dc, inactive border #3a3850.

## style
- Text: code, regular, letterSpacing 0, fontSize 14, lineHeight 22
- Heading: mono, bold, letterSpacing 0.5, color accent
- UserMessage: code medium 14/22; backgroundColor surface-3, radius 12, borderColor #c4a7f5 (dark) / #7c45e0 (light), borderWidth 2, padding 14, shadow { y: 4, blur: 14, color: '#0006' }; optional vector fill with a 22 px surface-2 title strip and three 7 px dots, padTop 30
- AssistantMessage: code regular 14/22; backgroundColor surface-1, radius 12, borderColor #3a3850, borderWidth 1, paddingX 16, paddingY 12
- ToolUse: mono, color text-muted, radius 8, backgroundColor surface-0, paddingX 10
- backdrop.glass (dark): { blur: 10, tint: '#16151f', opacity: .35 }

## sound
Ambience: lofi room, a quiet two-sine drone a fifth apart (12 s swell) plus a sparse keyboard scatter (0.3-0.8 ticks/s). Cues: click = soft thock, send = two thocks, tool = tiny high tick, done = two-tone up blip (a fourth), ask = single mid blip, error = muted two-tone down, compact = short filtered whoosh.
