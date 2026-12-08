# rice — brief (ronde 2, "edit")

## Critique of sketches/rice.svg (screenshots in /tmp/claude-0/s/043917509924/scratchpad/r-rice/)
- Clean and on-palette, but it reads as a **generic dark dashboard / UI kit**, not as a rice. Pill-shaped "code bars" with no glyphs look like skeleton loaders.
- **No wallpaper.** The wallpaper is the main thing in every unixporn shot, and here it is a flat navy with two faint radial glows.
- **Not tiled.** Four floating cards sit in the corners with uneven gaps, so the "tiling WM" idea (uniform gaps, a master/stack split, everything snapped) is lost. A big empty middle is right for text, but the edges should look snapped into a grid.
- Petals are teardrops that read as **rain or paint drips**, and the `<>` chips are cute but small and hard to make out.
- Motion is only ambient (bob, eq, petals). There is no "edit" energy, no workspace switch, no window pop-in, no camera. The glow pulse on the borders is the only accent.
- The root has a fixed `width`/`height`, so in a narrow box it crops left-anchored, not centered (phone shot). Drop the width/height and keep `xMidYMid slice`.
- Nothing for light mode. A rice can have a light variant (Latte), and the scene should have one too.
- Keep: the gradient active border (pink, mauve, blue), the cava window, the waybar pills, the size budget (26k).

## Research notes (how top unixporn showcases look)
- The typical showcase is a 30-60 s screen recording: an empty workspace with the wallpaper, then a launcher (rofi/wofi pill) opens, terminals **pop in** and auto-tile with even gaps, fetch output appears, the user cycles workspaces with a **horizontal slide** (sometimes `slidefade` or a vertical slide), opens a music player with **cava** bars, then a lock screen or a widget panel.
- Hyprland vocabulary for the motion: `windows popin 80%` (scale from ~0.8 plus fade, on an overshoot bezier like `0.05,0.9,0.1,1.05`), `workspaces slide` (whole screen pans one screen width, ~0.5-0.7 s), `fade` for layers, and `borderangle loop` (a gradient border whose angle turns slowly). Typical config: `gaps_in 5`, `gaps_out 10-20`, `rounding 10-14`, `border_size 2-3`, `col.active_border` = two- or three-stop gradient at 45deg, inactive border a dim gray, `blur` on terminals (size 6-8, passes 2-3), soft drop shadow.
- Common furniture: a floating or pill waybar (workspace dots where the active one is a wider pill, clock, CPU/RAM, volume, tray), a fastfetch/neofetch with ASCII art left and colored key: value lines right, plus the 8-color swatch row; btop with braille graphs; nvim with a statusline; cava; a music widget with cover art; eww dashboard widgets (circular meters, calendar).
- Palettes: Catppuccin (mauve/pink/blue on #1e1e2e), Nord, Tokyo Night, Rose Pine, Gruvbox. Wallpapers: pastel anime/lofi scenes, low-poly mountains, cozy rooms, a cat.
- Sources: [Hyprland wiki, Animations](https://wiki.hypr.land/Configuring/Advanced-and-Cool/Animations/), [Hyprland wiki, Variables](https://wiki.hypr.land/Configuring/Basics/Variables/), r/unixporn listings ([top](https://reddit.sudovanilla.org/r/unixporn/top)), [hyprland-rice topic](https://redirect.github.com/topics/hyprland-rice).

## Concept
"Dotfiles drop." The backdrop is the screen recording of someone showing off their rice: a pastel night landscape wallpaper, a floating pill bar, and four workspaces that slide by in turn, each with a different tiled layout in place. The camera is a slow screen-recorder push, and every switch is the real Hyprland horizontal slide. The middle stays the wallpaper's sky (empty for the chat text), and windows tile around the edges with uniform 14 px gaps.

## Composition (all scenes)
- Viewbox 1600x900, `xMidYMid slice`, **no root width/height**.
- **Safe zone:** x 430-1170, y 120-720 holds only wallpaper sky, distant hills, and petals. The bottom strip y > 760 holds only the far wallpaper (dark ground, grass), nothing busy.
- **Bar:** pill bar at top, y 12-48, inset 16, radius 18, surface #16151f at 85%. Left: 4 workspace dots, where the active one grows into a 40 px mauve pill and **slides along with each switch** (the only UI element that crosses scenes). Center: a clock pill with a fixed "21:37" in tiny monospace-like blocks or `<text>` in a generic mono family. Right: three pill widgets (cpu sparkline, volume, battery).
- **Window chrome:** radius 12, 2 px border. Active window: gradient stroke pink #f2c0e4 to mauve #c4a7f5 to blue #8cb6f8, angle turned slowly (see motion). Inactive: #3a3850. Fill #16151f at 88% plus a light 4% white top gradient for the "blur" look (no SVG filter blur over the wallpaper, too heavy; fake it with a translucent fill). Soft shadow as an offset darker rounded rect, no filters.
- Windows live in the **left column (x 30-420)** and **right column (x 1180-1570)**, never in the middle, tiled master/stack with 14 px gaps.

## Wallpaper (shared, under everything, does NOT slide)
A low-poly pastel night landscape: gradient sky (#1c1b2e top to #3b2f55 near horizon), a big soft moon at upper-middle (x 800, y 220, r 90, #f6dca6 at 20% with halo), 3 layers of low-poly mountains (mauve, lavender-blue, deep indigo), a lake reflection band, and a small low-poly cat sitting on a rock at bottom-right (x 1380, y 760) looking at the moon. Light mode: dawn version (sky #f4f2fb to #f6d6e8, mountains lilac and periwinkle, moon becomes a pale sun).
Why not slide: in a real rice the wallpaper is per-monitor; workspaces slide over it. That parallax (wallpaper still, windows sliding) is exactly what makes the switch read as a WM.

## Blender models
1. **Low-poly mountain range** (3 depth layers): subdivided plane with noise displacement, decimate to ~150 faces per layer, flat shading, orthographic camera from the front, render each layer separately as a flat-color silhouette with 2-3 face tones (lit side / shadow side). Trace with potracer into 3-4 paths per layer. Lighting: one sun from upper left (warm, matches the moon side) plus flat ambient; quantize to 3 tones per layer so the facets read.
2. **Low-poly cat** (sitting, back view, head turned 3/4 toward the moon): ~300 faces, 3 tones (body #2a293b, lit edge #c4a7f5 rim from the moon, ears inner pink). Same sun as the mountains plus a mauve rim light from the front. Trace to ≤ 6 paths. The tail gets its own path so it can sway (rotate ±6deg, 9 s).
Keep traced paths simplified (tolerance ~1.5) so the whole wallpaper stays ≤ 12k chars.

## Storyboard (36 s loop, 4 workspaces x 9 s)
Each workspace is a `<g>` holding its windows. One "strip" group holds the four workspaces side by side (x offset 0, 1600, 3200, 4800) plus a copy of WS1 at 6400 for the seamless wrap. The strip translates left by 1600 at each switch. Per 9 s: 7.8 s hold, 1.2 s slide on an ease-out with slight overshoot (`cubic-bezier(.05,.9,.1,1.05)` stretched; overshoot ≤ 12 px). At 36 s the strip is on the WS1 copy and snaps to 0 invisibly.

1. **WS1 "terminal" (0-9 s).** Left master: a tall kitty window with a fastfetch: ASCII art built from blocks (an abstract cat face from rounded rects, not a distro logo), right of it 8 key: value lines (short mauve label bar, longer text bar), then the 8-swatch color row. Right stack: two terminals, one with a prompt line and a blinking-slow cursor, one with a short `ls` grid of colored chips. On entry each window **pops in**: scale .82 to 1 plus opacity 0 to 1 over 0.5 s, staggered 0.15 s (only on the first scene of the loop; the copy at the end shows them already in place so the wrap matches).
2. **WS2 "monitor" (9-18 s).** Right master: btop with 4 braille-ish graphs (dots in rows), cpu bars, a memory donut. Left stack: a small htop list and a clock widget with a circular progress ring. Graph lines scroll left slowly (translateX loop 12 s).
3. **WS3 "music" (18-27 s).** Left: a music player window with square cover art (a mini version of the moon over mountains), title and progress bar that fills across the hold. Right: big cava window, 28 bars, each bar breathing 2.5-5 s (scaleY .35-1), colors running pink, mauve, blue, teal, peach, green. A faint mirrored reflection of the bars below at 15%. This is the "drop" of the edit: during this hold the camera pushes in to 1.04.
4. **WS4 "code" (27-36 s).** Left master: nvim with line numbers, colored token bars, a statusline in mauve, a cursor line highlight that steps down every 1.5 s (a soft move, not a blink). Right: a file tree and an eww-style widget column (weather icon, 3 circular meters). Before the slide back, the active border's gradient angle completes a full turn.

**Camera:** the whole scene minus the bar sits in a camera group: a slow push 1.00 to 1.03 and drift of 10-16 px across each 9 s hold, eased back to 1.00 during the slide so the switches read as screen-space. On WS3 the push goes to 1.04.
**Light sweep:** once per loop (at 18 s, the start of WS3), a soft diagonal white band at 6% opacity sweeps across the windows in 1.5 s. Once per 36 s, far under the flash limit.
**Chromatic offset:** during each slide only, a pink and a blue duplicate of the active border (1 px each side, 40% opacity) trail by 3-4 px and settle within 0.4 s. Never on text-sized details, never over the safe zone.
**Petals (ambient, all scenes):** 24 petals, now true sakura shapes (5-lobed with a notch, or the classic single petal with a notch at the wide end) in pink #f2c0e4 and #f7d6e8, plus 6 small `>_` chips. Fall 24-38 s with sway. They are in front of the wallpaper but behind the windows' column on the left/right; they cross the safe zone but stay small (≤ 14 px).

**Reduced motion (resting state):** strip at WS1, all windows at scale 1 and full opacity, cava bars at mixed heights, petals placed across the screen, border gradient at 45deg, cursor visible. That still frame should look like a finished screenshot post.

**Size budget:** wallpaper ≤ 12k, 4 workspaces ≈ 6-7k each, bar 2k, petals 4k: ≈ 46k total. Duplicate WS1 for the wrap via `<use>` to save ~6k. Reuse window chrome via `<use>` (symbol for title bar + dots).

## Palette (own hexes, Catppuccin-like; checked with makeColors: no "won't paint" lines)
```
roles:  accent #c4a7f5  danger #f28fab  success #a3dfa0  warning #f6dca6  pro #8cb6f8
dark (home mode, "night"):
  surface-0 #16151f  surface-1 #1c1b28  surface-2 #232232  surface-3 #2a293b
  text-primary #e2e0f5  text-secondary #c3c0dd  text-muted #a29fc0
light ("dawn", roles override):
  roles: accent #7c45e0  danger #cc1f45  success #3c8f2e  warning #b5730f  pro #2463d6
  surface-0 #e4e2f0  surface-1 #eceaf6  surface-2 #f4f2fb
  text-primary #2e2b45  text-secondary #46425f  text-muted #5d5878
codeTheme: { dark: 'catppuccin-mocha' if available, else default }
```
Scene extras: pink #f2c0e4, teal #94dccf, peach #f7b38a, rosewater #f5e0dc, inactive border #3a3850. Light warning #b5730f is a darker amber because the pale one fails on light surfaces.

## Type
| Part | family | weight | letterSpacing | size / lineHeight | color |
| --- | --- | --- | --- | --- | --- |
| Text | `code` | regular | 0 | 14 / 22 | theme text |
| Heading | `mono` | bold | 0.5 | (default size) | accent |
| UserMessage | `code` | medium | 0 | 14 / 22 | text-primary |
| AssistantMessage | `code` | regular | 0 | 14 / 22 | text-primary |
| ToolUse | `mono` | n/a | n/a | n/a | text-muted |

The whole conversation in a monospace face is the point: it is a terminal rice.

## Message style (terminal-window chrome)
- **UserMessage** = the focused window: backgroundColor `surface-3` (solid), radius 12, borderColor #c4a7f5 (dark) / #7c45e0 (light) via the message colors or a mode-following name, borderWidth 2, padding 14, shadow `{ y: 4, blur: 14, color: '#0006' }`. Optional vector `fill` with a 22 px title strip in `surface-2` and three 7 px dots (pink, amber, green) in the top-left slice, padTop 30. Gradient border is not possible as a stroke, so fake it with a vector fill: outer rounded path in a 3-stop gradient, inner path in surface color, inset 2.
- **AssistantMessage** = an unfocused tiled window: backgroundColor `surface-1`, radius 12, borderColor #3a3850, borderWidth 1, paddingX 16, paddingY 12, no shadow. No title strip (repeating dots on every run of words gets noisy).
- **ToolUse** = a prompt line: backgroundColor `surface-0`, radius 8, paddingX 10, color text-muted, family `mono`. Feels like a `❯ cmd` row.
- Keep every message background solid so text passes 3:1 over the busy backdrop. Set `backdrop.glass` light: `{ blur: 10, tint: '#16151f', opacity: .35 }` in dark so the chat column reads over the wallpaper.

## Sound
- Ambience: very low **lofi room**: a warm drone (two sine partials, a fifth apart, slow 12 s swell, very quiet) plus a sparse **keyboard scatter** (short filtered noise ticks, 0.3-0.8 per second, random pitch jitter, low volume). Nothing melodic.
- Cues: `click` = short soft "thock" (low-passed noise, 25 ms). `send` = two quick thocks (enter key). `tool` = a tiny high tick. `done` = soft two-tone up blip (a fourth). `ask` = single mid blip. `error` = two-tone down, muted. `compact` = short filtered whoosh (the workspace slide).

## Avoid
- **No distro logos** (Arch, NixOS, Debian swirl), no Hyprland/kitty/Catppuccin logos, no app icons. The fastfetch ASCII art is our own abstract cat built from blocks.
- No real anime characters or recognisable artist wallpapers; landscape plus cat is original.
- Nothing in the middle text column or bottom message strip except sky and small petals.
- No fast blink: cursor fades over ≥ 1.2 s, cava bars ≥ 2.5 s per cycle, slide flashes nothing. No full-screen brightness change.
- No SVG `filter` blur on large areas (perf); fake glass with translucent fills.
- No root `width`/`height`; no `<image>`; no fonts. If `<text>` is used for the clock or prompt, generic `monospace` only and keep it tiny; otherwise draw glyphs as rects.
- Don't let windows "float": everything snaps to the 14 px gap grid, or it stops reading as a tiling WM.
