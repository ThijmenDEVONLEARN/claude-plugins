# Compose plugins/themes/sketches/hormesis.svg from the traced parts. Run from b-hormesis/.
import sys

part = lambda n: open(n + ".part").read()
L = 36.0  # loop length, seconds

# ---------- stroke font (4x7 grid) for HUD numbers and labels ----------
G = {
    "0": [[(0, 0), (4, 0), (4, 7), (0, 7), (0, 0)]],
    "1": [[(1, 1), (2, 0), (2, 7)]],
    "2": [[(0, 0), (4, 0), (4, 3.5), (0, 3.5), (0, 7), (4, 7)]],
    "3": [[(0, 0), (4, 0), (4, 7), (0, 7)], [(1, 3.5), (4, 3.5)]],
    "4": [[(0, 0), (0, 3.5), (4, 3.5)], [(4, 0), (4, 7)]],
    "5": [[(4, 0), (0, 0), (0, 3.5), (4, 3.5), (4, 7), (0, 7)]],
    "6": [[(4, 0), (0, 0), (0, 7), (4, 7), (4, 3.5), (0, 3.5)]],
    "7": [[(0, 0), (4, 0), (1.5, 7)]],
    "8": [[(0, 0), (4, 0), (4, 7), (0, 7), (0, 0)], [(0, 3.5), (4, 3.5)]],
    "9": [[(4, 3.5), (0, 3.5), (0, 0), (4, 0), (4, 7), (0, 7)]],
    ":": [[(2, 1.8), (2, 2.2)], [(2, 4.8), (2, 5.2)]],
    "/": [[(0, 7), (4, 0)]],
    "°": [[(0, 0), (1.5, 0), (1.5, 1.5), (0, 1.5), (0, 0)]],
    "C": [[(4, 1), (3, 0), (1, 0), (0, 1), (0, 6), (1, 7), (3, 7), (4, 6)]],
    "M": [[(0, 7), (0, 0), (2, 3.5), (4, 0), (4, 7)]],
    "I": [[(2, 0), (2, 7)]],
    "N": [[(0, 7), (0, 0), (4, 7), (4, 0)]],
    "H": [[(0, 0), (0, 7)], [(4, 0), (4, 7)], [(0, 3.5), (4, 3.5)]],
    "E": [[(4, 0), (0, 0), (0, 7), (4, 7)], [(0, 3.5), (3, 3.5)]],
    "A": [[(0, 7), (0, 0), (4, 0), (4, 7)], [(0, 3.5), (4, 3.5)]],
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 7)]],
    "O": [[(0, 0), (4, 0), (4, 7), (0, 7), (0, 0)]],
    "L": [[(0, 0), (0, 7), (4, 7)]],
    "D": [[(0, 0), (3, 0), (4, 1), (4, 6), (3, 7), (0, 7), (0, 0)]],
    "B": [[(0, 3.5), (3, 3.5), (4, 4.5), (4, 6), (3, 7), (0, 7), (0, 0), (3, 0), (4, 1), (4, 2.5), (3, 3.5)]],
    "P": [[(0, 7), (0, 0), (4, 0), (4, 3.5), (0, 3.5)]],
    "R": [[(0, 7), (0, 0), (4, 0), (4, 3.5), (0, 3.5), (4, 7)]],
    "W": [[(0, 0), (1, 7), (2, 3), (3, 7), (4, 0)]],
    "S": [[(4, 0), (0, 0), (0, 3.5), (4, 3.5), (4, 7), (0, 7)]],
}
ADV = {":": 3, "°": 2.5, "1": 3.5, "I": 3, " ": 3}


def f(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s or "0"


def text(s, x, y, size, track=1.6):
    """Path data for s; size = cap height in units."""
    k = size / 7
    d = ""
    for ch in s:
        for pl in G.get(ch, []):
            d += "M" + "L".join(f"{f(x + px * k)} {f(y + py * k)}" for px, py in pl)
        x += (ADV.get(ch, 4) + track) * k
    return d


# ---------- keyframes on the shared 36 s clock ----------
def kf(name, pts, prop="opacity", fmt=lambda v: f(v)):
    body = "".join(f"{f(t / L * 100)}%{{{prop}:{fmt(v)}}}" for t, v in pts)
    return f"@keyframes {name}{{{body}}}"


css = []
# scene opacity: the incoming scene fades in on top, the outgoing one drops once covered
css.append(kf("o1", [(0, 1), (7.2, 1), (7.3, 0), (34.5, 0), (36, 1)]))
css.append(kf("o2", [(0, 0), (5, 0), (7, 1), (14.2, 1), (14.3, 0), (36, 0)]))
css.append(kf("o3", [(0, 0), (12.5, 0), (14.2, 1), (20.2, 1), (20.3, 0), (36, 0)]))
css.append(kf("o4", [(0, 0), (18.5, 0), (20.2, 1), (26.2, 1), (26.3, 0), (36, 0)]))
css.append(kf("o5", [(0, 0), (24.2, 0), (26.2, 1), (30, 1), (33, 0), (36, 0)]))
css.append(kf("o6", [(0, 0), (29.9, 0), (30, 1), (36, 1)]))
T = lambda v: v
# cameras
css.append(kf("c1", [(0, "scale(1)"), (7.3, "scale(1.06)"), (34.5, "scale(1.06)"), (36, "scale(1)")], "transform", T))
css.append(kf("c2", [(0, "translate(0,0) scale(1)"), (5, "translate(0,0) scale(1)"), (14.3, "translate(-40px,0) scale(1.04)"), (36, "translate(0,0) scale(1)")], "transform", T))
css.append(kf("c3", [(0, "translateY(0) scale(1.04)"), (12.5, "translateY(0) scale(1.04)"), (20.3, "translateY(30px) scale(1)"), (36, "translateY(0) scale(1.04)")], "transform", T))
css.append(kf("c4", [(0, "translate(0,0)"), (18.5, "translate(0,0)"), (21.5, "translate(6px,-4px)"), (24, "translate(-5px,3px)"), (26.3, "translate(2px,5px)"), (36, "translate(0,0)")], "transform", T))
css.append(kf("c5", [(0, "scale(1)"), (24.2, "scale(1)"), (33, "scale(1.07)"), (36, "scale(1)")], "transform", T))
css.append(kf("c6", [(0, "scale(1.08)"), (29.9, "scale(1.08)"), (36, "scale(1)")], "transform", T))
# scene props
css.append(kf("tick", [(0, "scaleY(0)"), (0.5, "scaleY(0)"), (6.5, "scaleY(1)"), (36, "scaleY(1)")], "transform", T))
css.append(kf("ladle", [(0, "rotate(0)"), (14.5, "rotate(0)"), (16, "rotate(14deg)"), (17.5, "rotate(14deg)"), (19, "rotate(0)")], "transform", T))
css.append(kf("bloom", [(0, "scale(.6)"), (15, "scale(.6)"), (19, "scale(1.6)"), (36, "scale(1.6)")], "transform", T))
css.append(kf("bloomo", [(0, 0), (15, 0), (16.6, .45), (19, 0)]))
css.append(kf("hr", [(0, 1), (20, 1), (25, 0), (36, 0)], "stroke-dashoffset"))
css.append(kf("led", [(0, "scaleY(0)"), (25.5, "scaleY(0)"), (28.5, "scaleY(1)"), (36, "scaleY(1)")], "transform", T))
css.append(kf("merc", [(0, "scaleY(1)"), (31.5, "scaleY(1)"), (34.5, "scaleY(.17)"), (36, "scaleY(.17)")], "transform", T))
css.append(kf("t90", [(0, 1), (32.5, 1), (33.5, 0), (36, 0)]))
css.append(kf("t3", [(0, 0), (32.5, 0), (33.5, 1), (36, 1)]))
css.append(kf("seam", [(0, "translateX(0)"), (12.4, "translateX(0)"), (14.6, "translateX(-2400px)"), (36, "translateX(-2400px)")], "transform", T))
css.append(kf("gl", [(0, 0), (5.6, 0), (6, .12), (6.2, 0), (25.6, 0), (26, .12), (26.2, 0)]))

css_s = "".join(css) + """
.sc,.cam,.pv,.ld,.bl,.tk,.lv,.mc,.ph,.sw{transform-box:view-box}
#s1{animation:o1 36s linear infinite}#s2{animation:o2 36s linear infinite}#s3{animation:o3 36s linear infinite}
#s4{animation:o4 36s linear infinite}#s5{animation:o5 36s linear infinite}#s6{animation:o6 36s linear infinite}
#k1{transform-origin:300px 200px;animation:c1 36s ease-in-out infinite}
#k2{transform-origin:280px 330px;animation:c2 36s ease-in-out infinite}
#k3{transform-origin:1300px 700px;animation:c3 36s ease-in-out infinite}
#k4{animation:c4 36s ease-in-out infinite}
#k5{transform-origin:1450px 390px;animation:c5 36s ease-in-out infinite}
#k6{transform-origin:290px 600px;animation:c6 36s ease-out infinite}
.pl{animation:pl 6s ease-in-out infinite;opacity:.3}
@keyframes pl{0%,100%{opacity:0;transform:translate(0,10px) scale(.8)}50%{opacity:.5;transform:translate(0,0) scale(1)}}
.tk{transform-origin:0 640px;animation:tick 36s linear infinite}
.ic{animation:bob 8s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(-3px)}50%{transform:translateY(3px)}}
.rp{transform-box:fill-box;transform-origin:center;animation:rp 4s ease-out infinite;opacity:0}
@keyframes rp{0%{transform:scale(.3);opacity:.25}100%{transform:scale(1.6);opacity:0}}
.va{animation:va 11s ease-in-out infinite;opacity:.3}
@keyframes va{0%{transform:translateY(20px);opacity:0}40%{opacity:.35}100%{transform:translateY(-90px);opacity:0}}
.ld{transform-origin:1395px 236px;animation:ladle 36s ease-in-out infinite}
.bl{transform-origin:1505px 360px;animation:bloom 36s ease-out infinite,bloomo 36s ease-in-out infinite;opacity:0}
.gw{animation:gw 5s ease-in-out infinite}
@keyframes gw{0%,100%{opacity:.7}50%{opacity:1}}
.hz{animation:hz 4s ease-in-out infinite}
@keyframes hz{0%,100%{transform:translate(-2px,0)}50%{transform:translate(2px,-1px)}}
.hr{animation:hr 36s linear infinite}
.lv{transform-origin:0 700px;animation:led 36s linear infinite}
.rb{animation:gw 8s ease-in-out infinite}
.mc{transform-origin:0 316px;animation:merc 36s ease-in-out infinite}
.t9{animation:t90 36s linear infinite}.t3{animation:t3 36s linear infinite}
.sm{animation:seam 36s ease-in-out infinite}
.gl{animation:gl 36s linear infinite;opacity:0}
.pt{animation:pt 24s linear infinite}
@keyframes pt{0%{transform:translate(0,0)}50%{transform:translate(14px,-40px)}100%{transform:translate(0,-80px)}}
.sw{animation:sw 12s ease-in-out infinite}
@keyframes sw{0%{transform:translateX(-900px)}60%,100%{transform:translateX(2200px)}}
@media (max-aspect-ratio:3/4){.pl-l{transform:translate(520px,-40px)}.pl-r{transform:translate(-520px,-40px)}.pl-h{transform:translate(-600px,400px)}.pl-b{transform:translate(560px,120px)}}
"""

# ---------- defs ----------
tm, sv, bm, ic = part("tm"), part("sv"), part("bm"), part("ic")
U = lambda i, w, h: f'<use href="#{i}" width="{w}" height="{h}"/>'
TMW, TMH, SVW, SVH, BMW, BMH = 480.9, 440, 623.2, 400, 455, 420

defs = f"""<defs>{tm}{sv}{bm}{ic}
<radialGradient id="vap"><stop offset="0" stop-color="#e8fbff" stop-opacity=".55"/><stop offset="1" stop-color="#e8fbff" stop-opacity="0"/></radialGradient>
<radialGradient id="cold" cx=".25" cy=".3" r=".9"><stop offset="0" stop-color="#0f3a4f"/><stop offset=".55" stop-color="#0a2533"/><stop offset="1" stop-color="#06141c"/></radialGradient>
<radialGradient id="heat" cx=".85" cy=".75" r=".9"><stop offset="0" stop-color="#c25a14"/><stop offset=".35" stop-color="#6e2a0b"/><stop offset=".75" stop-color="#2a0e04"/><stop offset="1" stop-color="#140602"/></radialGradient>
<radialGradient id="red" cx=".9" cy=".42" r=".85"><stop offset="0" stop-color="#b0121e"/><stop offset=".4" stop-color="#5a0a10"/><stop offset="1" stop-color="#120204"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffb347" stop-opacity=".8"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="rbl"><stop offset="0" stop-color="#ff3b3b" stop-opacity=".35"/><stop offset="1" stop-color="#ff3b3b" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>
<radialGradient id="wat" cy=".4"><stop offset="0" stop-color="#16495f"/><stop offset="1" stop-color="#041017"/></radialGradient>
<linearGradient id="bnd"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="smg"><stop offset="0" stop-color="#ffb347" stop-opacity="0"/><stop offset=".45" stop-color="#ff8a2a" stop-opacity=".55"/><stop offset=".55" stop-color="#bfefff" stop-opacity=".35"/><stop offset="1" stop-color="#bfefff" stop-opacity="0"/></linearGradient>
<pattern id="led" width="36.7" height="34.4" patternUnits="userSpaceOnUse" x="1340" y="80"><circle cx="18.3" cy="17.2" r="7" fill="#ff4a3a"/><circle cx="18.3" cy="17.2" r="12" fill="#ff3b3b" opacity=".18"/></pattern>
<pattern id="gr" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#fff" opacity=".05"/><rect x="3" y="2" width="1" height="1" fill="#000" opacity=".12"/></pattern>
<linearGradient id="mg2" x2="0" y2="1"><stop offset=".62" stop-color="#fff"/><stop offset=".98" stop-color="#000"/></linearGradient>
<linearGradient id="mg1" x2="0" y2="1"><stop offset=".36" stop-color="#fff"/><stop offset=".62" stop-color="#000"/></linearGradient>
<mask id="m2"><rect width="481" height="440" fill="url(#mg2)"/></mask><mask id="m1"><rect width="481" height="440" fill="url(#mg1)"/></mask>
<clipPath id="ctm"><use href="#tm-0"/></clipPath><clipPath id="cbm"><use href="#bm-0"/></clipPath>
</defs>"""


def ices(pts, s=1.0):
    return "".join(f'<g transform="translate({x} {y}) scale({s})"><g class="ic" style="animation-delay:-{i * 1.7:.1f}s">{U("ic", 36.4, 40)}</g></g>'
                   for i, (x, y) in enumerate(pts))


def vapor(pts):
    return "".join(f'<ellipse class="va" style="animation-delay:-{i * 2.6:.1f}s" cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .45:.0f}" fill="url(#vap)"/>'
                   for i, (x, y, rx) in enumerate(pts))


HUD = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'


def thermo(merc_cls, labels):
    """Thermometer at the top right: tube, bulb, ticks, mercury, labels."""
    ticks = "".join(f"M1336 {y}h{12 if k % 2 == 0 else 7}" for k, y in enumerate(range(126, 300, 17)))
    return (f'<g {HUD} stroke="#8fd0e6" stroke-width="1.6"><rect x="1300" y="110" width="24" height="200" rx="12"/>'
            f'<circle cx="1312" cy="328" r="20"/><path stroke-width="1" opacity=".6" d="{ticks}"/></g>'
            f'<circle cx="1312" cy="328" r="13" fill="#bfefff"/>'
            f'<rect {merc_cls} x="1306" y="136" width="12" height="180" rx="6" fill="#bfefff"/>' + labels)


def label(s, x, y, size, color="#bfefff", w=2.2, cls="", op=1):
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} {HUD} stroke="{color}" stroke-width="{w}" opacity="{op}" d="{text(s, x, y, size)}"/>'


# ---------- scenes ----------
TMPOS = "translate(60 110) scale(.95)"
water_ice = ices([(50, 188), (110, 212), (395, 175), (350, 196), (140, 172)], .9)

s1 = f"""<g id="s1" class="sc" opacity="0"><rect width="1600" height="900" fill="url(#cold)"/>
<g id="k1" class="cam"><g class="pl-l"><g transform="translate(-20 80) scale(1.3)"><g mask="url(#m1)">{U("tm", TMW, TMH)}</g></g>
<g fill="url(#vap)"><ellipse class="pl" cx="460" cy="132" rx="70" ry="34"/><ellipse class="pl" style="animation-delay:-.4s" cx="525" cy="106" rx="95" ry="44"/><ellipse class="pl" style="animation-delay:-.8s" cx="595" cy="84" rx="125" ry="55"/></g></g>
<g class="pl-r"><path stroke="#bfefff" stroke-width="22" stroke-dasharray="2 14" opacity=".14" d="M1530 640V160"/>
<path class="tk" stroke="#bfefff" stroke-width="22" stroke-dasharray="2 14" opacity=".75" d="M1530 640V160"/>
{label("30", 1514, 130, 14, op=.7)}</g></g></g>"""

s2 = f"""<g id="s2" class="sc"><rect width="1600" height="900" fill="url(#cold)"/>
<g id="k2" class="cam"><g class="pl-l"><g transform="{TMPOS}">
<g class="gl" transform="translate(-3 0)"><rect width="{TMW}" height="{TMH}" fill="#ff3b3b" clip-path="url(#ctm)"/></g>
<g class="gl" transform="translate(3 0)"><rect width="{TMW}" height="{TMH}" fill="#38e8ff" clip-path="url(#ctm)"/></g>
<g mask="url(#m2)">{U("tm", TMW, TMH)}</g>
<g fill="none" stroke="#bfefff" stroke-width="1.5"><ellipse class="rp" cx="250" cy="190" rx="150" ry="34"/><ellipse class="rp" style="animation-delay:-2s" cx="250" cy="190" rx="150" ry="34"/></g>
{water_ice}{vapor([(200, 120, 90), (300, 110, 80), (110, 160, 70), (400, 150, 70)])}</g></g>
<g class="pl-h">{thermo('transform="translate(0 262.3) scale(1 .17)"', label("3°C", 1350, 230, 40, w=2.6) + label("02:47", 1350, 140, 22, "#8fd0e6"))}</g></g></g>"""

ladle = ('<g class="ld" fill="#2a1207" stroke="#ffb347" stroke-width="1.4" stroke-opacity=".6">'
         '<path d="M1390 232l96 84 8-9-96-84c-4-3-11 5-8 9z"/><path d="M1470 318c0-22 34-34 50-16 12 14 2 36-20 38-18 2-30-8-30-22z"/></g>')
s3 = f"""<g id="s3" class="sc" opacity="0"><rect width="1600" height="900" fill="url(#heat)"/>
<g id="k3" class="cam"><g class="pl-r"><g transform="translate(990 350) scale(.95)"><g class="hz" opacity=".1">{U("sv", SVW, SVH)}</g>{U("sv", SVW, SVH)}</g>
<ellipse class="gw" cx="1510" cy="400" rx="90" ry="40" fill="url(#glow)"/>
{ladle}<ellipse class="bl" cx="1505" cy="300" rx="120" ry="90" fill="url(#vap)"/>
{vapor([(1450, 330, 60), (1540, 300, 70), (1300, 380, 80)])}</g></g></g>"""

hr = "M80 140"
x, y = 80, 140
while x < 1500:
    base = 140 - (x - 80) / 1420 * 50
    hr += f"L{f(x + 30)} {f(base)}l6-4 6 4 8 0 5 10 7-40 7 46 6-16h{f(26 if x < 900 else 14)}"
    x += 30 + 38 + (26 if x < 900 else 14)
s4 = f"""<g id="s4" class="sc" opacity="0"><rect width="1600" height="900" fill="url(#heat)"/><rect width="1600" height="900" fill="#140602" opacity=".35"/>
<g id="k4" class="cam"><g class="pl-r"><g transform="translate(1080 210) scale(.95)">{U("bm", BMW, BMH)}</g>
{vapor([(1300, 220, 80), (1200, 260, 60)])}</g>
<path d="{hr}" {HUD} stroke="#ffb347" stroke-width="1.6" opacity=".22"/>
<path class="hr" d="{hr}" pathLength="1" stroke-dasharray="1" {HUD} stroke="#ffd08a" stroke-width="2" opacity=".85"/>
{label("62", 80, 162, 12, "#ffb347", 1.6)}{label("128 BPM", 1430, 60, 12, "#ffd08a", 1.6)}
<g class="pl-b"><path {HUD} stroke="#ffb347" stroke-width="1" opacity=".5" d="M70 580v-16h16M410 580v-16h-16M70 700v16h16M410 700v16h-16"/>
{label("57 / 11", 96, 596, 52, "#ffe2b8", 3)}{label("MIN HEAT", 96, 676, 11, "#ffb347", 1.5)}{label("MIN COLD", 286, 676, 11, "#8fd0e6", 1.5)}</g></g></g>"""

s5 = f"""<g id="s5" class="sc" opacity="0"><rect width="1600" height="900" fill="url(#red)"/>
<g id="k5" class="cam"><ellipse class="rb" cx="1450" cy="390" rx="520" ry="460" fill="url(#rbl)"/>
<g class="pl-r"><rect x="1330" y="70" width="240" height="640" rx="18" fill="#1a0507" stroke="#5a1218"/>
<rect x="1340" y="80" width="220" height="620" fill="url(#led)" opacity=".15"/>
<rect class="lv" x="1340" y="80" width="220" height="620" fill="url(#led)"/>
<g transform="translate(1010 330) scale(.78)">{U("bm", BMW, BMH)}<rect width="{BMW}" height="{BMH}" fill="#c0141e" opacity=".55" clip-path="url(#cbm)"/>
<g class="gl" transform="translate(-3 0)"><rect width="{BMW}" height="{BMH}" fill="#ff3b3b" clip-path="url(#cbm)"/></g>
<g class="gl" transform="translate(3 0)"><rect width="{BMW}" height="{BMH}" fill="#38e8ff" clip-path="url(#cbm)"/></g></g>
{label("660 NM", 1372, 734, 12, "#ff8a7a", 1.5, op=.8)}</g></g></g>"""

topice = ices([(150, 540), (230, 600), (330, 560), (380, 630), (190, 650), (280, 520)], 1.1)
s6 = f"""<g id="s6" class="sc" opacity="0"><rect width="1600" height="900" fill="url(#cold)"/>
<g id="k6" class="cam"><g class="pl-l"><ellipse cx="290" cy="612" rx="250" ry="132" fill="#020609"/>
<ellipse cx="290" cy="600" rx="230" ry="116" fill="url(#wat)" stroke="#3d7d97" stroke-width="3"/>
<ellipse class="rp" cx="290" cy="600" rx="120" ry="60" fill="none" stroke="#bfefff" stroke-width="1.5"/>{topice}
{vapor([(250, 520, 90), (360, 540, 70)])}</g>
<g class="pl-r">{thermo('class="mc"', label("90°C", 1350, 230, 40, "#ffb347", 2.6, "t9") + label("3°C", 1350, 230, 40, w=2.6, cls="t3"))}</g></g></g>"""

parts = [(i, x, y, r) for i, (x, y, r) in enumerate([(120, 820, 10), (300, 700, 6), (520, 860, 8), (700, 760, 5), (860, 880, 9),
                                                      (1020, 800, 6), (1180, 860, 7), (1380, 780, 10), (1500, 880, 6), (980, 300, 5),
                                                      (640, 260, 7), (1100, 120, 6), (420, 380, 5), (1250, 520, 8)])]
pts = "".join(f'<circle class="pt" style="animation-delay:-{i * 1.9:.1f}s" cx="{x}" cy="{y}" r="{r}" fill="url(#vap)"/>' for i, x, y, r in parts)

over = f"""<g opacity=".7">{pts}</g>
<g class="sm"><rect x="1700" y="-300" width="420" height="1500" fill="url(#smg)" transform="rotate(-12 1910 450)"/></g>
<g class="sw"><rect x="0" y="-300" width="260" height="1500" fill="url(#bnd)" transform="rotate(18 130 450)"/></g>
<rect width="1600" height="900" fill="url(#gr)"/><rect width="1600" height="900" fill="url(#vig)"/>
<path {HUD} stroke="#bfefff" stroke-width="1" opacity=".35" d="M40 70V40h30M1560 830v30h-30"/>"""

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'
       f'<!-- hormesis: contrast protocol, a 36 s loop of breath, plunge, heat, data, red light, reset -->'
       f'<style>{css_s}</style>{defs}<rect width="1600" height="900" fill="#06141c"/>'
       f'{s6}{s1}{s2}{s3}{s4}{s5}{over}</svg>')
open(sys.argv[1], "w").write(svg)
print(len(svg), "chars; css", len(css_s))
