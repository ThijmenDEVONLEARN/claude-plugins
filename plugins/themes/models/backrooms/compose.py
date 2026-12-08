# Compose sketches/backrooms.svg from the traced shots + vector overlays. Full pipeline:
#   W=640 $PY flat_render.py f                      # unlit palette renders s1..s5
#   W=1600 CAMS=s4 ENTITY=1 $PY flat_render.py fe   # shot 4 with the figure, for its mask
#   for i in 1..5: $PY trace_room.py f/s$i.png p/a$i.part a$i 0.002 10
#   $PY trace_room.py fe/s4.png p/ent.part ent --mask-dark 60   (then add fill="#1d1a0c")
#   W=800 PROJ=p/extra.json: exec level0.py in bpy without rendering (wallpaper, ceiling seams, VPs)
#   python3 compose.py p ../../sketches/backrooms.svg
# Timeline 36 s: s1 0-6, s2 6-12, s3 12-18, s4 18-24 (figure), s5 24-30, s1 again 30-36 as shot 6.
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyphs import text  # noqa: E402

D, OUT = sys.argv[1], sys.argv[2]
part = lambda n: open(os.path.join(D, n + ".part")).read().strip()
X = json.load(open(os.path.join(D, "extra.json")))  # level0.py PROJ output


def lum(c):
    return .299 * int(c[:2], 16) + .587 * int(c[2:4], 16) + .114 * int(c[4:], 16)


def p(t):  # seconds -> keyframe percent
    return f"{t / 36 * 100:.2f}".rstrip("0").rstrip(".") + "%"


def kf(name, pts):
    return "@keyframes " + name + "{" + "".join(p(t) + "{" + v + "}" for t, v in pts) + "}"


# opacity windows: later shots sit on top and fade in; the one below stays until covered
op = [
    kf("o1", [(0, "opacity:1"), (6.6, "opacity:1"), (6.7, "opacity:0"), (29.3, "opacity:0"), (29.4, "opacity:1")]),
    kf("o2", [(0, "opacity:0"), (5.4, "opacity:0"), (6.6, "opacity:1"), (12.6, "opacity:1"), (12.7, "opacity:0")]),
    kf("o3", [(0, "opacity:0"), (11.4, "opacity:0"), (12.6, "opacity:1"), (18.6, "opacity:1"), (18.7, "opacity:0")]),
    kf("o4", [(0, "opacity:0"), (17.4, "opacity:0"), (18.6, "opacity:1"), (24.2, "opacity:1"), (24.3, "opacity:0")]),
    kf("o5", [(0, "opacity:0"), (23.8, "opacity:0"), (24.2, "opacity:1"), (29.4, "opacity:1"), (30.6, "opacity:0")]),
]
mv = [
    kf("m1", [(0, "transform:none"), (5.4, "transform:scale(1.06)"), (6.7, "transform:translate(-40px,0) scale(1.07)"),
              (29.4, "transform:translate(70px,-6px) scale(1.1)"), (36, "transform:none")]),
    kf("m2", [(0, "transform:none"), (5.4, "transform:none"), (12.6, "transform:translate(0,-12px) scale(1.08)"), (36, "transform:translate(0,-12px) scale(1.08)")]),
    kf("m3", [(0, "transform:translate(0,30px) rotate(-1.5deg)"), (11.4, "transform:translate(0,30px) rotate(-1.5deg)"),
              (15.5, "transform:translate(0,4px) rotate(-.3deg)"), (18.6, "transform:translate(0,-6px) rotate(0)"), (36, "transform:translate(0,-6px)")]),
    kf("m4", [(0, "transform:none"), (17.4, "transform:none"), (24.2, "transform:scale(1.12)"), (36, "transform:scale(1.12)")]),
    kf("m5", [(0, "transform:none"), (23.8, "transform:none"), (30.6, "transform:translate(-60px,0)"), (36, "transform:translate(-60px,0)")]),
]
# push origins: vanishing points from Blender; shot 3 looks up (no VP on screen), shot 4 zooms on the figure
VP = {k: v["vp"] for k, v in X.items()}
VP["s3"], VP["s4"] = [800, 450], [1176, 470]
css = "".join(op + mv)
css += "".join(f"#s{i}{{animation:o{i} 36s linear infinite}}#m{i}{{transform-origin:{VP['s%d' % i][0]}px {VP['s%d' % i][1]}px;animation:m{i} 36s ease-in-out infinite}}" for i in range(1, 6))
css += ("#s2,#s3,#s4,#s5{opacity:0}.cv{fill:none;stroke:none;marker-start:url(#v);marker-mid:url(#v)}"
        # handheld: 36 s path (calmer while the figure shows, 18-24; looser after), 12 s bob, 18 s roll
        "#cam{transform:rotate(-1.5deg) scale(1.07);transform-origin:800px 450px}"
        + kf("hx", [(0, "transform:translate(0,0)"), (3.1, "transform:translate(6px,1px)"), (6.4, "transform:translate(-5px,-1px)"),
                    (9.2, "transform:translate(8px,0)"), (13, "transform:translate(-7px,2px)"), (16.4, "transform:translate(4px,-1px)"),
                    (19.5, "transform:translate(-2px,0)"), (22.6, "transform:translate(2px,1px)"), (25.4, "transform:translate(-11px,-1px)"),
                    (28.1, "transform:translate(10px,2px)"), (31.3, "transform:translate(-7px,0)"), (33.8, "transform:translate(4px,-1px)"), (36, "transform:translate(0,0)")])
        + "#hx{animation:hx 36s ease-in-out infinite}"
        + kf("hy", [(0, "transform:translate(0,0) rotate(0)"), (3.5, "transform:translate(0,4px) rotate(.4deg)"), (6.8, "transform:translate(0,-3px) rotate(-.3deg)"),
                    (9.4, "transform:translate(0,5px) rotate(.5deg)"), (12, "transform:translate(0,0) rotate(0)")])
        + "#hy{transform-origin:800px 450px;animation:hy 12s ease-in-out infinite}"
        + kf("pd", [(0, "opacity:1"), (8.3, "opacity:1"), (9, "opacity:.82"), (9.7, "opacity:1"), (36, "opacity:1")]) + "#a2>path:last-child{animation:pd 36s ease-in-out infinite}"
        + kf("ef", [(0, "opacity:0"), (18.6, "opacity:0"), (21.5, "opacity:.75"), (36, "opacity:.75")]) + "#ef{opacity:0;animation:ef 36s linear infinite}"
        + kf("cr", [(0, "transform:translate(-2px,0)"), (4.5, "transform:translate(-3px,0)"), (9, "transform:translate(-1.5px,0)"),
                    (13.5, "transform:translate(-3px,0)"), (18, "transform:translate(-1.5px,0)"), (23.9, "transform:translate(-2px,0)"),
                    (24.2, "transform:translate(-6px,0)"), (24.7, "transform:translate(-2px,0)"), (27, "transform:translate(-3px,0)"),
                    (31.5, "transform:translate(-1.5px,0)"), (36, "transform:translate(-2px,0)")])
        + kf("cb", [(0, "transform:translate(2px,0)"), (4.5, "transform:translate(3px,0)"), (9, "transform:translate(1.5px,0)"),
                    (13.5, "transform:translate(3px,0)"), (18, "transform:translate(1.5px,0)"), (23.9, "transform:translate(2px,0)"),
                    (24.2, "transform:translate(6px,0)"), (24.7, "transform:translate(2px,0)"), (27, "transform:translate(3px,0)"),
                    (31.5, "transform:translate(1.5px,0)"), (36, "transform:translate(2px,0)")])
        + ".cr{transform:translate(-2px,0);animation:cr 36s linear infinite}.cb{transform:translate(2px,0);animation:cb 36s linear infinite}"
        + ".cr,.cb{mix-blend-mode:screen;opacity:.18}"
        + "@keyframes gr{to{transform:translate(37px,37px)}}"
        + "#gr{animation:gr 4s linear infinite}"
        + "@keyframes tb{0%{transform:translate(0,-60px)}100%{transform:translate(0,960px)}}#tb,#tc{animation:tb 12s linear infinite}"
        + "".join(f"#c{k}{{opacity:{1 if k == 0 else 0};animation:c{k} 36s steps(1) infinite}}" for k in range(6))
        + "".join(kf(f"c{k}", [(0, f"opacity:{1 if k == 0 else 0}")] + [(6 * k, "opacity:1")] * (k > 0) + [(6 * k + 6, "opacity:0")] * (k < 5)
                     ) for k in range(6))
        + "#dk{opacity:0}@media (prefers-color-scheme:dark){#dk{opacity:.55}}"
        # pin the HUD corners into the visible part of the sliced box
        + "#hl{transform-origin:70px 62px}#hr{transform-origin:1530px 62px}"
        + "".join(f"@media (max-aspect-ratio:{a}){{#hl{{transform:translate({o}px,0) scale({k})}}#hr{{transform:translate(-{o}px,0) scale({k})}}}}"
                  for a, o, k in (("16/9", 60, 1), ("8/5", 200, .9), ("4/3", 350, .8), ("1/1", 462, .65), ("3/4", 560, .55))))

SHADOW = "#1a1604"
INK = "#f2efd8"


def hud(d):
    return f'<path d="{d}" fill="{SHADOW}" fill-opacity=".6" transform="translate(2 2)"/><path d="{d}" fill="{INK}"/>'


left = text("PLAY", 70, 62, 5) + "M206 62l30 17.5l-30 17.5z" + text("SP", 70, 112, 4)
right = text("SEP. 23 1996", 1530 - 12 * 30, 62, 5)
cnt_static = text("0:00:", 1530 - 7 * 24, 112, 4) + text("0", 1530 - 1 * 24, 112, 4)
digits = "".join(f'<g id="c{k}"><path d="{text(str(k), 1530 - 2 * 24, 112, 4)}" fill="{INK}"/></g>' for k in range(6))

scenes = []
for i in range(1, 6):
    body = part(f"a{i}")
    lid = f"a{i}-1"
    # ceiling seams clipped to the ceiling tones (first layer at least as light as ceiling)
    layers = re.findall(r'id="(a%d-\d+)" fill="#(\w{6})"' % i, body)
    ceil = next(n for n, c in layers if lum(c) >= 196)
    e = X[f"s{i}"]
    extra = (f'<clipPath id="k{i}"><use href="#{ceil}"/></clipPath>'
             f'<path clip-path="url(#k{i})" d="{e["grid"]}" stroke="#a59c6c" stroke-width="2.2"/>'
             f'<path d="{e["wp"]}" stroke="#6b5e28" stroke-opacity=".3" stroke-width="1.3"/>'
             + "".join(f'<path d="{d}" stroke-width="{int(w) * .8:g}" class="cv"/>' for w, d in e["cv"].items()))
    ent = f'<g id="ef">{part("ent")}</g>' if i == 4 and os.path.exists(os.path.join(D, "ent.part")) else ""
    scenes.append(f'<g id="s{i}"><g id="m{i}">{body}{extra}{ent}'
                  f'<use href="#{lid}" class="cr" fill="#ff3b30"/><use href="#{lid}" class="cb" fill="#00c8ff"/></g></g>')

grain = "".join(f'<rect x="{(i * 23) % 37}" y="{(i * 17 + i * i) % 37}" width="1.4" height="1.4"/>' for i in range(30))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>{css}</style>
<defs>
<pattern id="pg" width="37" height="37" patternUnits="userSpaceOnUse"><g fill="#1a1604">{grain}</g><g fill="#fff8d0">{grain.replace('<rect x="', '<rect x="1')}</g></pattern>
<pattern id="ps" width="8" height="3" patternUnits="userSpaceOnUse"><rect width="8" height="1" fill="#1a1604"/></pattern>
<radialGradient id="vg" cx="800" cy="450" r="980" gradientUnits="userSpaceOnUse"><stop offset=".45" stop-color="#1a1604" stop-opacity="0"/><stop offset=".8" stop-color="#1a1604" stop-opacity=".45"/><stop offset="1" stop-color="#1a1604" stop-opacity=".75"/></radialGradient>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8" stop-opacity="0"/><stop offset=".5" stop-color="#fff6c8"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient>
<marker id="v" viewBox="0 0 8 5" markerWidth="8" markerHeight="5" refX="4" refY="2.5" orient="0" markerUnits="strokeWidth"><path d="M1.5 4L4 1.5L6.5 4" fill="none" stroke="#6b5e28" stroke-opacity=".45" stroke-width=".9"/></marker>
<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1604" stop-opacity="0"/><stop offset="1" stop-color="#1a1604" stop-opacity=".28"/></linearGradient>
<clipPath id="tk"><rect id="tc" x="-100" y="15" width="1800" height="10"/></clipPath>
</defs>
<rect width="1600" height="900" fill="#c9b552"/>
<g id="cam"><g id="hx"><g id="hy">{''.join(scenes)}</g></g></g>
<g clip-path="url(#tk)" opacity=".5"><use href="#cam" x="5"/></g>
<rect id="tb" x="0" y="0" width="1600" height="40" fill="url(#bg)" opacity=".08"/>
<g opacity=".07"><rect id="gr" x="-40" y="-40" width="1680" height="980" fill="url(#pg)"/></g>
<rect width="1600" height="900" fill="url(#ps)" opacity=".05"/>
<rect y="430" width="1600" height="470" fill="url(#fl)"/>
<rect width="1600" height="900" fill="url(#vg)"/>
<rect id="dk" width="1600" height="900" fill="#0d0b04"/>
<g id="hl">{hud(left)}</g>
<g id="hr">{hud(right + cnt_static)}<path d="{text('0', 1530 - 2 * 24, 112, 4)}" fill="{SHADOW}" fill-opacity=".6" transform="translate(2 2)"/>{digits}</g>
</svg>'''
open(OUT, "w").write(svg)
print(len(svg), "chars;", "css", len(css))
