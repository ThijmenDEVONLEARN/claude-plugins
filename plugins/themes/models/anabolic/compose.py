# anabolic: compose the 36 s six-scene edit from the traced figures.
# usage: python3 compose.py <dir with *.part from trace.py> <out.svg>
# Parts: mm (crab), ge (golden-era lat spread), up (front double biceps, upper body) plus
# veins (path data in up units), bk (back double biceps, symbol), dbl / sidechest / rearlat
# (lineup silhouettes, symbols). Each part = key pass + rim pass stacked and traced
# (black body, dark-red key planes, thin hot rim): see trace notes in body.py.
# The props (vials, syringe, tray, barbell) are drawn here by hand after props.py:
# luminance tracing lost the amber/garnet colours, flat vector reads cleaner.
import random
import sys

D = sys.argv[1]
P = {n: open(f"{D}/{n}.part").read() for n in ("mm", "ge", "up", "veins", "bk", "dbl", "sidechest", "rearlat")}
L = 36.0  # loop length, s


def pct(t):
    return f"{t / L * 100:.3f}".rstrip("0").rstrip(".") + "%"


def kf(name, pts, prop):
    """keyframes from (time s, value) points on the 36 s loop, wrapped and closed."""
    pts = sorted(((t % L), v) for t, v in pts)
    first, last = pts[0], pts[-1]
    if first[0] > 0 or last[0] < L:
        span = first[0] + L - last[0]
        f = (L - last[0]) / span if span else 0
        edge = last[1] if isinstance(last[1], str) else last[1] + (first[1] - last[1]) * f
        if isinstance(last[1], str):
            edge = last[1]
        pts = [(0, edge)] + pts + [(L, edge)]
    body = "".join(f"{pct(t)}{{{prop}:{v}}}" for t, v in pts)
    return f"@keyframes {name}{{{body}}}"


css = []
# scene opacity: fade in 1.2 s around the cut, hold, fade out
for n in range(1, 7):
    t0 = 6 * (n - 1)
    css.append(kf(f"o{n}", [(t0 - 0.6, 0), (t0 + 0.6, 1), (t0 + 5.4, 1), (t0 + 6.6, 0)], "opacity"))
    css.append(f".s{n}{{animation:o{n} 36s linear infinite}}")


def cam(n, a, b):
    """camera move for scene n from transform a to b over its window, holding outside it."""
    t0 = 6 * (n - 1)
    if n == 1:
        body = f"0%{{transform:{a}}}{pct(6.6)}{{transform:{b}}}{pct(6.7)},100%{{transform:{a}}}"
    elif n == 6:
        body = f"0%,{pct(29.4)}{{transform:{a}}}100%{{transform:{b}}}"
    else:
        body = f"0%,{pct(t0 - 0.6)}{{transform:{a}}}{pct(t0 + 6.6)}{{transform:{b}}}{pct(t0 + 6.7)},100%{{transform:{a}}}"
    css.append(f"@keyframes c{n}{{{body}}}.c{n}{{animation:c{n} 36s ease-in-out infinite}}")


cam(1, "scale(1)", "scale(1.08)")
cam(2, "translateY(40px)", "translateY(-20px) rotate(.6deg)")
cam(3, "translateX(60px)", "translateX(-20px)")
cam(5, "scale(1.12)", "scale(1)")
cam(6, "scale(1)", "scale(1.05)")

css.append("""
.c1{transform-origin:240px 360px}.c2{transform-origin:1340px 400px}.c4{transform-origin:250px 330px}
.c5{transform-origin:800px 420px}.c6{transform-origin:800px 400px}
.dust{animation:rise 9s linear infinite}@keyframes rise{to{transform:translateY(-160px)}}
.bulb{animation:br 5s ease-in-out infinite alternate}@keyframes br{to{opacity:.6}}
.breath{transform-origin:240px 640px;animation:bt 5s ease-in-out infinite alternate}@keyframes bt{to{transform:scale(1.015)}}
.redin{animation:ri 36s linear infinite}
.vein path{stroke-dasharray:420;animation:vd 36s ease-out infinite}
.peak{transform-origin:1340px 700px;animation:pk 36s ease-in-out infinite}
.fall{animation:fa 12s linear infinite}@keyframes fa{from{transform:translateY(-120px)}to{transform:translateY(120px)}}
.cloud{animation:cl 36s ease-in-out infinite}
.sweep{animation:sw 36s ease-in-out infinite}
.bead{transform-origin:1497px 523px;animation:bd 36s ease-out infinite}
.chr{animation:ch 36s ease-in-out infinite}
.wipe{animation:wp 36s ease-in-out infinite}
.haze{animation:hz 14s ease-in-out infinite alternate}@keyframes hz{to{transform:translate(60px,-40px)}}
.rim{animation:rm 8s ease-in-out infinite alternate}@keyframes rm{to{transform:translateX(260px)}}
.flex{transform-origin:250px 740px;animation:fx 4s ease-in-out infinite alternate}@keyframes fx{to{transform:scale(1.015)}}
.cyc{animation:cy 6s ease-in-out infinite alternate}@keyframes cy{to{opacity:.65}}
.hit{animation:ht 6s ease-in-out infinite}@keyframes ht{0%,45%,100%{transform:scale(1)}20%{transform:scale(1.02)}}
.h1{transform-origin:150px 640px}.h2{transform-origin:390px 640px;animation-delay:2s}.h3{transform-origin:1290px 640px;animation-delay:4s}
.lag{transform-origin:230px 560px;animation:bt 5s ease-in-out .3s infinite alternate}
.glint{animation:gl 7s ease-in-out infinite}@keyframes gl{0%,70%,100%{opacity:0}85%{opacity:.9}}
.grain{animation:gr 1s steps(1) infinite}@keyframes gr{50%{transform:translate(-37px,23px)}}
.leak{animation:lk 12s ease-in-out infinite alternate}@keyframes lk{from{transform:translateX(-500px)}to{transform:translateX(1500px)}}
""")
# scene 4 hero with one impact zoom on the "drop" (eased over 0.9 s, no cut, no flash)
css.append(kf("c4", [(17.4, "scale(1) translateY(30px)"), (18.6, "scale(1.02) translateY(24px)"),
                     (19.5, "scale(1.12) translateY(8px)"), (24.6, "scale(1.17)"), (24.7, "scale(1) translateY(30px)")], "transform"))
css.append(".c4{animation:c4 36s ease-in-out infinite}")
css.append(kf("ri", [(4.6, 0), (6.4, 1), (6.6, 0)], "opacity"))
css.append(kf("vd", [(6.4, 420), (8.6, 0), (12.6, 0), (12.7, 420)], "stroke-dashoffset"))
css.append(kf("pk", [(8, "scale(1)"), (9.5, "scale(1.03)"), (11, "scale(1)")], "transform"))
css.append(kf("cl", [(10.8, "translateX(1900px)"), (12.0, "translateX(700px)"), (13.4, "translateX(-700px)"),
                     (13.5, "translateX(1900px)")], "transform"))
css.append(kf("sw", [(12.8, "translateX(0)"), (15.8, "translateX(700px)"), (15.9, "translateX(0)")], "transform"))
css.append(kf("bd", [(13, "scale(.3)"), (15.5, "scale(1)"), (18.6, "scale(1)"), (18.7, "scale(.3)")], "transform"))
css.append(kf("ch", [(13, 0), (14.5, 0.5), (16, 0)], "opacity"))
css.append(kf("wp", [(17.3, "translateX(1900px)"), (18.4, "translateX(-400px)"), (18.5, "translateX(1900px)")], "transform"))
CSS = "".join(c.strip() for c in css)

# ---- grain pattern (static specks, shifted twice a second) ----
random.seed(7)
specks = "".join(f'<rect x="{random.randrange(160)}" y="{random.randrange(160)}" width="{random.choice((1, 2))}" height="1"/>'
                 for _ in range(70))

# ---- hand-drawn props after props.py ----
def vial(x, y, liquid, dark, lvl):
    """vial at x (left), y (top of cap), 86 wide, 210 tall body"""
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="20" y="22" width="46" height="20" rx="3" fill="url(#alu)"/>'           # crimp cap
            f'<rect x="26" y="14" width="34" height="9" rx="3" fill="#d9d6d2"/>'                # flip top
            f'<path d="M28 42h30v10c14 2 28 8 28 22v152q0 8-8 8H8q-8 0-8-8V74c0-14 14-20 28-22z" fill="#1a1012" fill-opacity=".55" stroke="#ffd9cf" stroke-opacity=".35"/>'
            f'<path d="M2 {lvl}h82v152q0 6-6 6H8q-6 0-6-6z" fill="url(#{liquid})"/>'           # liquid
            f'<ellipse cx="43" cy="{lvl}" rx="41" ry="4" fill="{dark}" stroke="#fff" stroke-opacity=".5"/>'  # meniscus
            f'<rect x="1" y="150" width="84" height="44" fill="#d8d0c8" fill-opacity=".85"/>'   # etched label
            f'<path d="M12 162h40M12 172h56M12 182h28" stroke="#5b5250" stroke-width="3"/>'
            f'<rect x="9" y="70" width="7" height="150" rx="3" fill="#fff" fill-opacity=".55"/>'  # highlight strips
            f'<rect x="70" y="80" width="3" height="130" fill="#fff" fill-opacity=".3"/></g>')


PROPS = (
    '<path d="M1080 560L1150 470H1560L1600 560z" fill="url(#tray)"/>'                   # chrome tray
    '<path d="M1080 560H1600v8H1080z" fill="#5b6068"/>'
    + vial(1190, 250, "amb", "#f0a63a", 110) + vial(1330, 280, "gar", "#9a1c2a", 130)
    + '<g transform="rotate(-4 1350 520)">'                                               # capped syringe
      '<rect x="1215" y="510" width="16" height="22" rx="2" fill="#e8e4e0"/>'
      '<rect x="1231" y="518" width="40" height="6" fill="#e8e4e0"/>'
      '<rect x="1271" y="506" width="5" height="30" rx="2" fill="#e8e4e0"/>'
      '<rect x="1276" y="510" width="150" height="22" rx="4" fill="#ffe9e4" fill-opacity=".25" stroke="#ffe9e4" stroke-opacity=".5"/>'
      '<rect x="1290" y="513" width="120" height="16" fill="#6e0f1c"/>'
      '<rect x="1280" y="513" width="140" height="4" fill="#fff" fill-opacity=".5"/>'
      '<path d="M1426 515h12v12h-12zM1438 517h55l4 4-4 4h-55z" fill="#e8e4e0"/></g>'
    '<circle class="bead" cx="1497" cy="523" r="4" fill="#b3121b" stroke="#ff8a7a" stroke-width="1"/>')


def plate(x, r, w):
    """an Olympic plate seen 3/4 from the front: thick ellipse with a bevel rim and a raised hub."""
    return (f'<ellipse cx="{x}" cy="300" rx="{w}" ry="{r}" fill="#111013"/>'
            f'<ellipse cx="{x - 6}" cy="300" rx="{w}" ry="{r}" fill="#1d1c21" stroke="#5b6068" stroke-width="3"/>'
            f'<ellipse cx="{x - 6}" cy="300" rx="{w * .7:.1f}" ry="{r * .8:.1f}" fill="none" stroke="#2c2b31" stroke-width="5"/>'
            f'<ellipse cx="{x - 7}" cy="300" rx="{w * .3:.1f}" ry="{r * .24:.1f}" fill="url(#alu)"/>')


IRON = ('<path d="M1120 180h18v380h-18zM1470 180h18v380h-18z" fill="#141317"/>'              # rack uprights
        '<path d="M1138 180h3v380h-3zM1488 180h3v380h-3z" fill="#5a1a1c"/>'
        '<path d="M1112 304h34v8h-34zM1462 304h34v8h-34z" fill="#8a8f98"/>'                 # J-hooks
        '<rect x="1050" y="297" width="560" height="6" fill="url(#bar)"/>'                  # the bar
        '<path d="M1180 297h250v6h-250z" fill="#ffffff" fill-opacity=".25" stroke="#fff" stroke-opacity=".4" stroke-dasharray="2 3"/>'  # chalked knurling
        + plate(1474, 118, 26) + plate(1500, 118, 26) + plate(1528, 92, 20)
        + plate(1102, 118, 26) + plate(1076, 118, 26) + plate(1054, 92, 20)
        + '<rect class="glint" x="1494" y="200" width="4" height="200" rx="2" fill="#fff" opacity="0"/>')

# lineup: three silhouettes, plus a floor reflection of each
LINE = ""
for cls, sym, x, w in (("h1", "rearlat", 40, 230), ("h2", "sidechest", 320, 150), ("h3", "dbl", 1180, 220)):
    hgt = 340
    LINE += (f'<g class="hit {cls}"><use href="#{sym}" x="{x}" y="300" width="{w}" height="{hgt}"/></g>'
             f'<use href="#{sym}" x="{x}" y="300" width="{w}" height="{hgt}" transform="matrix(1 0 0 -.45 0 931)" opacity=".18"/>')

SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>{CSS}</style>
<defs>
<radialGradient id="bulb" cx="150" cy="40" r="760" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#bdb5b0" stop-opacity=".45"/><stop offset=".4" stop-color="#2a2627" stop-opacity=".5"/><stop offset="1" stop-color="#0b0909" stop-opacity="0"/></radialGradient>
<radialGradient id="redbulb" cx="150" cy="40" r="760" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ff4a3d" stop-opacity=".5"/><stop offset="1" stop-color="#b3121b" stop-opacity="0"/></radialGradient>
<radialGradient id="side" cx="1700" cy="300" r="700" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#b3121b" stop-opacity=".55"/><stop offset="1" stop-color="#050404" stop-opacity="0"/></radialGradient>
<radialGradient id="back" cx="1360" cy="330" r="420" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#b3121b" stop-opacity=".7"/><stop offset="1" stop-color="#050404" stop-opacity="0"/></radialGradient>
<linearGradient id="spot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9e4" stop-opacity=".15"/><stop offset="1" stop-color="#ffe9e4" stop-opacity="0"/></linearGradient>
<radialGradient id="cycg" cx="800" cy="560" r="820" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#b3121b"/><stop offset=".55" stop-color="#4a0609"/><stop offset="1" stop-color="#050404"/></radialGradient>
<linearGradient id="amb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a4208"/><stop offset=".4" stop-color="#d98a1c"/><stop offset="1" stop-color="#5a2c04"/></linearGradient>
<linearGradient id="gar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a0810"/><stop offset=".4" stop-color="#8a1a2a"/><stop offset="1" stop-color="#2a050b"/></linearGradient>
<linearGradient id="alu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b6068"/><stop offset=".35" stop-color="#eef0f3"/><stop offset="1" stop-color="#5b6068"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef0f3"/><stop offset="1" stop-color="#3a3d44"/></linearGradient>
<linearGradient id="tray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2c31"/><stop offset=".5" stop-color="#c9ced5"/><stop offset="1" stop-color="#5b6068"/></linearGradient>
<linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="rimg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff4a3d" stop-opacity="0"/><stop offset=".5" stop-color="#ff6a55" stop-opacity=".35"/><stop offset="1" stop-color="#ff4a3d" stop-opacity="0"/></linearGradient>
<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050404" stop-opacity="0"/><stop offset="1" stop-color="#050404"/></linearGradient>
<linearGradient id="sleeve" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#050404"/><stop offset=".3" stop-color="#5b6068"/><stop offset=".45" stop-color="#c9ced5"/><stop offset=".7" stop-color="#2a2627"/><stop offset="1" stop-color="#050404"/></linearGradient>
<radialGradient id="puff"><stop offset="0" stop-color="#e8e2de" stop-opacity=".4"/><stop offset="1" stop-color="#e8e2de" stop-opacity="0"/></radialGradient>
<radialGradient id="exit" cx="1560" cy="60" r="360" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ff2a22" stop-opacity=".5"/><stop offset="1" stop-color="#ff2a22" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="800" cy="450" r="980" gradientUnits="userSpaceOnUse"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<linearGradient id="mirror" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3e3f"/><stop offset=".6" stop-color="#241c1d"/><stop offset="1" stop-color="#3a2e2f"/></linearGradient>
<radialGradient id="leakg"><stop offset="0" stop-color="#ff4a3d" stop-opacity=".16"/><stop offset="1" stop-color="#ff4a3d" stop-opacity="0"/></radialGradient>
<filter id="rf"><feColorMatrix values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0"/></filter><filter id="cf"><feColorMatrix values="0 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0"/></filter>
<pattern id="grainp" width="160" height="160" patternUnits="userSpaceOnUse"><g fill="#fff">{specks}</g></pattern>
{P["bk"]}{P["dbl"]}{P["sidechest"]}{P["rearlat"]}
<clipPath id="gec"><use href="#ge-0"/></clipPath>
<clipPath id="mmc"><use href="#mm-0"/></clipPath>
</defs>
<rect width="1600" height="900" fill="#050404"/>
<!-- scene 1: golden era dungeon, monochrome, lat spread -->
<g class="s1" opacity="0"><g class="c1">
<rect width="1600" height="900" fill="#0b0909"/>
<rect class="bulb" width="1600" height="900" fill="url(#bulb)"/>
<rect class="redin" width="1600" height="900" fill="url(#redbulb)" opacity="0"/>
<circle cx="150" cy="40" r="7" fill="#f3eeea"/>
<g fill="#151213"><path d="M1330 240h270v14h-270zM1330 420h270v14h-270zM1330 600h270v14h-270z"/>
<rect x="1350" y="196" width="40" height="44" rx="8"/><rect x="1420" y="200" width="40" height="40" rx="8"/><rect x="1490" y="192" width="44" height="48" rx="8"/>
<rect x="1350" y="372" width="44" height="48" rx="8"/><rect x="1428" y="380" width="38" height="40" rx="8"/><rect x="1500" y="368" width="48" height="52" rx="8"/>
<rect x="1346" y="548" width="50" height="52" rx="8"/><rect x="1430" y="552" width="46" height="48" rx="8"/></g>
<g class="breath"><g transform="translate(50 30)">{P["ge"]}<g clip-path="url(#gec)"><rect class="redin" width="420" height="660" fill="#b3121b" fill-opacity=".5" opacity="0"/></g></g></g>
<g class="dust" fill="#cfc6c0" opacity=".5"><circle cx="200" cy="300" r="1.5"/><circle cx="320" cy="420" r="1"/><circle cx="150" cy="520" r="1.2"/><circle cx="420" cy="260" r="1"/><circle cx="260" cy="610" r="1.4"/><circle cx="380" cy="700" r="1"/><circle cx="110" cy="380" r="1"/></g>
<rect y="640" width="1600" height="260" fill="url(#fog)"/>
</g></g>
<!-- scene 2: the pump, biceps close-up, side lit -->
<g class="s2" opacity="0"><g class="c2">
<rect width="1600" height="900" fill="url(#side)"/>
<g class="peak"><g transform="matrix(.9 0 0 .9 1052 70)">{P["up"]}
<g class="vein" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{P["veins"]}" stroke="#ff4a3d" stroke-width="9" opacity=".25"/><path d="{P["veins"]}" stroke="#ffb09c" stroke-width="3.4"/></g>
</g></g>
<g class="fall" fill="#e8e2de" opacity=".35"><circle cx="1180" cy="200" r="1.5"/><circle cx="1290" cy="120" r="1"/><circle cx="1420" cy="300" r="1.3"/><circle cx="1520" cy="160" r="1"/><circle cx="1240" cy="420" r="1.2"/><circle cx="1470" cy="480" r="1"/></g>
<rect y="470" width="1600" height="170" fill="url(#fog)"/><rect y="638" width="1600" height="262" fill="#050404"/>
</g>
<g class="cloud"><ellipse cx="0" cy="420" rx="700" ry="420" fill="url(#puff)"/></g></g>
<!-- scene 3: the glass -->
<g class="s3" opacity="0"><g class="c3">
<rect width="1600" height="900" fill="url(#back)"/>
<g class="chr" opacity="0"><use href="#props" x="-4" filter="url(#rf)"/><use href="#props" x="4" filter="url(#cf)"/></g>
<g id="props" transform="matrix(1.2 0 0 1.2 -216 -80)">{PROPS}</g>
<g transform="skewX(-14)"><rect class="sweep" x="1180" y="240" width="70" height="320" fill="url(#band)"/></g>
</g>
<rect class="wipe" x="0" y="0" width="300" height="900" fill="url(#sleeve)"/></g>
<!-- scene 4: mass monster stage, most muscular (the resting frame) -->
<g class="s4"><g class="c4">
<path d="M150 0h180l260 900H-160z" fill="url(#spot)"/>
<g class="flex"><g transform="translate(40 40)">{P["mm"]}<g clip-path="url(#mmc)"><g transform="skewX(-20)"><rect class="rim" x="-60" y="0" width="170" height="420" fill="url(#rimg)" opacity=".7"/></g></g></g></g>
<g class="haze" opacity=".35"><ellipse cx="260" cy="580" rx="420" ry="120" fill="url(#puff)"/><ellipse cx="430" cy="400" rx="300" ry="90" fill="url(#puff)"/></g>
<rect y="590" width="1600" height="160" fill="url(#fog)"/><rect y="748" width="1600" height="152" fill="#050404"/>
</g></g>
<!-- scene 5: lineup in silhouette against the cyc -->
<g class="s5" opacity="0"><g class="c5">
<rect class="cyc" width="1600" height="900" fill="url(#cycg)"/>
<rect y="640" width="1600" height="260" fill="#050404" opacity=".55"/>
{LINE}
<rect y="740" width="1600" height="160" fill="url(#fog)"/>
</g></g>
<!-- scene 6: the iron, back double biceps facing the mirror -->
<g class="s6" opacity="0"><g class="c6">
<rect width="1600" height="900" fill="#070506"/>
<rect width="1600" height="900" fill="url(#exit)"/><rect x="1500" y="40" width="90" height="34" rx="3" fill="#ff2a22" opacity=".75"/>
<rect x="150" y="60" width="380" height="540" fill="url(#mirror)" stroke="#2a2627" stroke-width="6"/>
<g class="lag" opacity=".7"><use href="#dbl" x="270" y="150" width="220" height="360"/></g>
<g class="breath" style="transform-origin:230px 640px"><use href="#bk" x="0" y="90" width="360" height="580"/></g>
{IRON}
<g class="fall" fill="#e8e2de" opacity=".3"><circle cx="1200" cy="300" r="1.4"/><circle cx="1260" cy="320" r="1"/><circle cx="1350" cy="310" r="1.2"/><circle cx="1400" cy="330" r="1"/></g>
<rect y="600" width="1600" height="300" fill="url(#fog)"/>
</g></g>
<!-- overlays: light leak, grain, vignette -->
<ellipse class="leak" cx="0" cy="300" rx="420" ry="520" fill="url(#leakg)"/>
<rect class="grain" x="-60" y="-60" width="1720" height="1020" fill="url(#grainp)" opacity=".05"/>
<rect width="1600" height="900" fill="url(#vig)"/>
</svg>
'''
open(sys.argv[2], "w").write(SVG)
print(len(SVG), "chars")
