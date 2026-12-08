# rice
Concept: a ricer's tiling-WM desktop. Waybar on top, floating neovim/btop/cava/fastfetch windows with gradient active borders, and code-chip petals (sakura plus tiny `<>` chips) drifting down.
Scene: rice.svg (26.6k chars, the biggest; trim petal count to 30 if size matters). Motion: windows bob 7px on 9-13s cycles, cava bars breathe, 46 petals fall for 22-40s each with sway, active-border glow pulse.

## makeColors (roles: accent #cba6f7, danger #f38ba8, success #a6e3a1, warning #f9e2af, pro #89b4fa)
Dark (Mocha, home mode):
- surface-0 #181825, surface-1 #1e1e2e, surface-2 #262637, surface-3 #313244
- text-primary #cdd6f4, text-secondary #bac2de, text-muted #a6adc8
- codeTheme dark: 'catppuccin-mocha' if offered
Light (Latte):
- surface-0 #e6e9ef, surface-1 #eff1f5, surface-2 #f5f6fa
- text-primary #3c3f58, text-secondary #4c4f69, text-muted #5c5f77
- light roles override: accent #8839ef, danger #d20f39, success #40a02b, warning #df8e1d, pro #1e66f5

## style
- Text: code, regular, letterSpacing 0, fontSize 14, lineHeight 22
- Heading: mono, bold, letterSpacing 0.5, color accent
- UserMessage: backgroundColor surface-3, radius 12, borderColor #cba6f7, borderWidth 2 (hyprland active border)
- AssistantMessage: backgroundColor surface-1, radius 12, borderColor #45475a, borderWidth 1
- ToolUse: code, color text-muted, radius 8, backgroundColor surface-0

## sound (optional)
Ambience: none or very soft keyboard-switch scatter. Cues: click = short thock, done = soft two-tone blip.
