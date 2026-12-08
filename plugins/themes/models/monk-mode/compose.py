# Compose sketches/monk-mode.svg from the traced parts (mk.part, sm.part, jn.part, rg.part). Run from the scratch folder holding them.
import random
random.seed(47)
D = 36.0
def P(t): return f"{t / D * 100:.2f}".rstrip("0").rstrip(".") + "%"
def kf(name, pts):
    # pts: [(sec, css)] ; same css at several times are merged
    by = {}
    for t, v in pts:
        by.setdefault(v, []).append(P(t))
    body = "".join(f"{','.join(ts)}{{{v}}}" for v, ts in by.items())
    return f"@keyframes {name}{{{body}}}"
def op(name, pts): return kf(name, [(t, f"opacity:{v}") for t, v in pts])
def tf(name, pts): return kf(name, [(t, f"transform:{v}") for t, v in pts])

mk = open("mk.part").read(); sm = open("sm.part").read(); jn = open("jn.part").read(); rg = open("rg.part").read()

css = []
A = lambda cls, name, dur=36, ease="linear", extra="": css.append(f".{cls}{{animation:{name} {dur}s {ease} infinite{extra}}}")
# scene envelopes (S1 rest = visible, others 0 in markup)
css.append(op("o1", [(0, 1), (7, 1), (8, 0), (35, 0), (36, 1)])); A("s1", "o1")
css.append(op("o2", [(0, 0), (7, 0), (8, 1), (15.2, 1), (16, 0), (36, 0)])); A("s2", "o2")
css.append(op("o3", [(0, 0), (15.2, 0), (16, 1), (22, 1), (22.6, 0), (36, 0)])); A("s3", "o3")
css.append(op("o3a", [(0, 1), (19, 1), (20, 0), (36, 0)])); A("s3a", "o3a")
css.append(op("o3b", [(0, 0), (19, 0), (20, 1), (36, 1)])); A("s3b", "o3b")
css.append(op("o4", [(0, 0), (23, 0), (23.8, 1), (30.2, 1), (31, 0), (36, 0)])); A("s4", "o4")
css.append(op("o5", [(0, 0), (31, 0), (31.8, 1), (35, 1), (36, 0)])); A("s5", "o5")
css.append(op("ok", [(0, 0), (1.5, 1), (34.9, 1), (35, 0), (36, 0)])); A("ck", "ok")
css.append(op("ob", [(0, 0), (30.2, 0), (30.8, 1), (31.4, 1), (32, 0), (36, 0)])); A("brown", "ob")
# cameras
css.append(tf("c1", [(0, "scale(1)"), (8, "scale(1.08)"), (8.1, "scale(1)"), (36, "scale(1)")])); A("c1", "c1", extra=";transform-origin:1340px 420px")
css.append(tf("c2", [(0, "translateX(0) scale(1.04)"), (7, "translateX(0) scale(1.04)"), (16, "translateX(-30px) scale(1.1)"), (16.1, "translateX(0) scale(1.04)"), (36, "translateX(0) scale(1.04)")])); A("c2", "c2", extra=";transform-origin:290px 520px")
css.append(tf("c3", [(0, "scale(1.1)"), (15, "scale(1.1)"), (23, "scale(1.16)"), (23.1, "scale(1.1)"), (36, "scale(1.1)")])); A("c3", "c3", extra=";transform-origin:1300px 420px")
css.append(tf("c4", [(0, "translateY(0) scale(1)"), (23, "translateY(0) scale(1.18)"), (31, "translateY(24px) scale(1)"), (36, "translateY(0) scale(1)")])); A("c4", "c4", extra=";transform-origin:1255px 640px")
css.append(tf("c5", [(0, "scale(1)"), (32, "scale(1)"), (36, "scale(1.12)")])); A("c5", "c5", extra=";transform-origin:345px 240px")
# S4 details: sun rises and brightens a little before the dip; one chroma beat on entry
css.append(tf("sun", [(0, "translateY(20px)"), (23, "translateY(20px)"), (31, "translateY(0)"), (36, "translateY(20px)")])); A("sun", "sun")
css.append(op("sg", [(0, .7), (29, .7), (30.5, 1), (31, .7), (36, .7)])); A("sg", "sg")
css.append(op("ch", [(0, 0), (23.2, 0), (23.7, .55), (24.4, 0), (36, 0)])); A("ch", "ch")
# transitions: smoke wipe S1->S2, light sweep S2->S3
css.append(kf("vl", [(0, "opacity:0;transform:translateX(500px)"), (6.4, "opacity:0;transform:translateX(500px)"), (7.5, "opacity:.6;transform:translateX(-300px)"), (8.8, "opacity:0;transform:translateX(-1100px)"), (36, "opacity:0;transform:translateX(-1100px)")])); A("veil", "vl")
css.append(kf("sw", [(0, "opacity:0;transform:translateX(-700px) skewX(-14deg)"), (14.8, "opacity:0;transform:translateX(-700px) skewX(-14deg)"), (15, "opacity:1;transform:translateX(-600px) skewX(-14deg)"), (16.2, "opacity:1;transform:translateX(1800px) skewX(-14deg)"), (16.3, "opacity:0;transform:translateX(1800px) skewX(-14deg)"), (36, "opacity:0;transform:translateX(1800px) skewX(-14deg)")])); A("sweep", "sw")
# journal writing appears left to right
css.append(kf("wr", [(0, "stroke-dashoffset:300"), (16.3, "stroke-dashoffset:300"), (19.3, "stroke-dashoffset:0"), (36, "stroke-dashoffset:0")])); A("wr", "wr")
# ambient loops (own short periods)
css.append(".b{transform-box:fill-box;transform-origin:center}")
css.append("@keyframes br{0%,100%{opacity:.7}50%{opacity:1}}.br{animation:br 9s ease-in-out infinite}")
css.append(".fl{animation:fl 5s ease-in-out infinite;transform-origin:1340px 446px}@keyframes fl{0%,100%{transform:none}30%{transform:scale(.96,1.05) skewX(2deg)}65%{transform:scale(1.03,.97) skewX(-2deg)}}")
css.append(".sk{animation:sk 14s ease-out infinite;opacity:.3}@keyframes sk{0%{opacity:0;transform:translate(0,30px) scale(.8,1)}25%{opacity:.55}100%{opacity:0;transform:translate(-30px,-90px) scale(1.4,1.1)}}")
css.append(".bt{animation:bt 6s ease-in-out infinite;transform-origin:290px 718px}@keyframes bt{50%{transform:scale(1.012)}}")
css.append(".wt{animation:wt 2s linear infinite}@keyframes wt{to{stroke-dashoffset:-150}}")
css.append(".co{animation:co 4s ease-in-out infinite}@keyframes co{50%{opacity:.35}}")
css.append(".nm{animation:br 6s ease-in-out infinite}")
css.append(".gr{animation:gr 36s linear infinite}@keyframes gr{to{transform:translate(-160px,-80px)}}")
# phone: pull the outer-third subjects toward the visible middle
css.append("@media (max-aspect-ratio:1/1){.pl{transform:translateX(560px)}.pr{transform:translateX(-450px)}.pm{transform:translateX(-330px)}}")

def seg(digit, x, y):
    S = {"a": "M3 0H25", "b": "M28 3V23", "c": "M28 29V49", "d": "M3 52H25", "e": "M0 29V49", "f": "M0 3V23", "g": "M3 26H25"}
    return "".join(_mv(S[s], x, y) for s in {"0": "abcdef", "4": "bcfg", "3": "abcdg"}[digit])
def _mv(p, x, y):
    # 'M3 0H25' style: absolute M then H or V
    m, rest = p[1:].split("H") if "H" in p else p[1:].split("V")
    mx, my = map(float, m.split())
    if "H" in p: return f"M{mx + x:g} {my + y:g}H{float(rest) + x:g}"
    return f"M{mx + x:g} {my + y:g}V{float(rest) + y:g}"
clock = seg("0", 110, 120) + seg("4", 150, 120) + seg("3", 210, 120) + seg("0", 250, 120)

# tally: 47 scratched marks, rows of 5 groups; the 47th is the ember one
tally, x0, y0, n = [], 90, 130, 0
for row, groups in ((0, 5), (1, 5)):
    for gi in range(groups):
        for k in range(5):
            if n == 46: break
            gx, gy = x0 + gi * 62, y0 + row * 80
            j = lambda: random.uniform(-1.5, 1.5)
            if k < 4: tally.append(f"M{gx + k * 10 + j():.0f} {gy + j():.0f}L{gx + k * 10 + j():.0f} {gy + 50 + j():.0f}")
            else: tally.append(f"M{gx - 6:.0f} {gy + 42 + j():.0f}L{gx + 38:.0f} {gy + 10 + j():.0f}")
            n += 1
# 46 grey marks (9 groups + 1); the 47th, the ember one, is the second mark of the last group
lx = x0 + 4 * 62 + 10; ly = y0 + 80
day = "M0 0V36M0 0H8Q22 0 22 18Q22 36 8 36H0M34 36L45 0L56 36M39 24H51M68 0L79 17L90 0M79 17V36M138 36V0L122 25H144M156 0H178L164 36"

veil = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#smk)"/>' for cx, cy, rx, ry in ((1200, 380, 520, 260), (1600, 560, 460, 220), (900, 640, 380, 180)))
grain = "".join(f'<rect x="{random.randint(0, 159)}" y="{random.randint(0, 159)}" width="1" height="1"/>' for _ in range(70))
smoke = "".join(f'<path class="b sk" d="{d}" stroke-width="{w}" style="animation-delay:{dl}s;animation-duration:{du}s"/>' for d, w, dl, du in (
    ("M1340 400C1310 330 1385 280 1345 210C1305 140 1380 90 1350 10", 6, 0, 13),
    ("M1342 400C1380 350 1300 300 1340 240C1385 180 1310 110 1345 50", 4.5, -5, 15),
    ("M1338 400C1325 340 1370 310 1352 260C1330 205 1380 150 1355 100", 3, -9, 17)))
# writing lines on the journal's left page (render px -> trace units)
k = 260 / 294
def J(x, y): return ((x - 68) * k, (y - 93) * k)
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
TL, TR, BR, BL = (100, 150), (280, 122), (330, 318), (100, 350)
lines = ""
for i in range(7):
    t = 0.12 + i * 0.1
    a, b = J(*lerp(TL, BL, t)), J(*lerp(TR, BR, t))
    b = lerp(a, b, 0.85 - 0.25 * (i == 6))
    lines += f"M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}"
water = "".join(f'<path class="wt" d="M{x} -20V{random.randint(380, 470)}" stroke-dasharray="{random.randint(20, 60)} {random.randint(40, 90)}" style="animation-delay:-{random.random() * 2:.2f}s"/>' for x in range(1290, 1520, 11))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>{"".join(css)}</style>
<defs>
<radialGradient id="amb" cx="1340" cy="420" r="760" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ff6a1a" stop-opacity=".34"/><stop offset=".35" stop-color="#c2410c" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="core" cx="1340" cy="425" r="150" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffb066" stop-opacity=".7"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="cool" cx="1360" cy="120" r="700" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#8fa3ad" stop-opacity=".22"/><stop offset="1" stop-color="#8fa3ad" stop-opacity="0"/></radialGradient>
<linearGradient id="tbl" x1="0" x2="1"><stop offset="0" stop-color="#0a0807"/><stop offset=".4" stop-color="#16110d"/></linearGradient>
<radialGradient id="warm" cx="640" cy="520" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ff6a1a" stop-opacity=".22"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient>
<linearGradient id="wax" x1="0" x2="1"><stop offset="0" stop-color="#1d1713"/><stop offset=".55" stop-color="#4a382b"/><stop offset="1" stop-color="#241b15"/></linearGradient>
<linearGradient id="flg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a12"/><stop offset=".6" stop-color="#ffa13d"/><stop offset="1" stop-color="#fff0c8"/></linearGradient>
<linearGradient id="sm" gradientUnits="userSpaceOnUse" x1="0" y1="400" x2="0" y2="0"><stop offset="0" stop-color="#c9b5a3" stop-opacity=".9"/><stop offset="1" stop-color="#6d5f55" stop-opacity="0"/></linearGradient>
<radialGradient id="smk"><stop offset="0" stop-color="#6b5e55" stop-opacity=".8"/><stop offset="1" stop-color="#6b5e55" stop-opacity="0"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0807"/><stop offset=".35" stop-color="#1f1412"/><stop offset=".55" stop-color="#5a3029"/><stop offset=".68" stop-color="#c46a4a"/><stop offset=".76" stop-color="#e8a27a"/></linearGradient>
<radialGradient id="sunr" cx="1180" cy="560" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffd2a0" stop-opacity=".75"/><stop offset=".3" stop-color="#e8a27a" stop-opacity=".3"/><stop offset="1" stop-color="#e8a27a" stop-opacity="0"/></radialGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7468" stop-opacity="0"/><stop offset=".5" stop-color="#8a7468" stop-opacity=".3"/><stop offset="1" stop-color="#8a7468" stop-opacity="0"/></linearGradient>
<linearGradient id="swg" x1="0" x2="1"><stop offset="0" stop-color="#ffd9b0" stop-opacity="0"/><stop offset=".5" stop-color="#ffd9b0" stop-opacity=".15"/><stop offset="1" stop-color="#ff8a3d" stop-opacity="0"/></linearGradient>
<radialGradient id="vig" cx="800" cy="450" r="920" gradientUnits="userSpaceOnUse"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
<pattern id="grn" width="160" height="160" patternUnits="userSpaceOnUse"><g fill="#fff">{grain}</g></pattern>
{mk}{sm}
</defs>
<rect width="1600" height="900" fill="#0a0807"/>
<!-- scene 1: 04:30, the candle -->
<g class="s1"><g class="c1">
<rect width="1600" height="900" fill="url(#amb)" class="br"/>
<g class="pl" stroke-linecap="round" fill="none"><g class="ck"><path d="{clock}" stroke="#ff7a2a" stroke-width="7" opacity=".35" filter="url(#glow)"/><path d="{clock}" stroke="#c8662a" stroke-width="4.5"/><g class="co" fill="#c8662a"><circle cx="191" cy="136" r="3"/><circle cx="191" cy="156" r="3"/></g></g></g>
<g class="pr">
<path d="M1040 648L1100 612H1600V648Z" fill="#1a1512"/><path d="M1040 648H1600V720H1040Z" fill="#120e0c"/><path d="M1040 648H1600" stroke="#5a3a26" stroke-width="1.5"/>
<path d="M1150 640L1170 622H1262L1244 640Z" fill="#050404"/><path d="M1172 623H1258" stroke="#6b5243" stroke-width="1.2" opacity=".8"/>
<g stroke-linecap="round" fill="none" stroke="url(#sm)">{smoke}</g>
<path d="M1322 460H1358V648H1322Z" fill="url(#wax)"/><ellipse cx="1340" cy="460" rx="18" ry="5" fill="#5a4535"/><ellipse cx="1340" cy="460" rx="12" ry="3" fill="#2a1d15"/><path d="M1322 510Q1316 530 1322 550" fill="none" stroke="#5a4535" stroke-width="2" opacity=".6"/><rect x="1339" y="438" width="2" height="22" fill="#120d0a"/>
<circle class="br" cx="1340" cy="425" r="150" fill="url(#core)"/>
<g class="fl"><path d="M1340 376C1350 396 1360 408 1360 424C1360 438 1352 446 1340 446C1328 446 1320 438 1320 424C1320 408 1332 400 1340 376Z" fill="url(#flg)"/><path d="M1340 406C1345 416 1350 422 1350 430C1350 438 1346 442 1340 442C1334 442 1330 438 1330 430C1330 422 1336 416 1340 406Z" fill="#fff4d6" opacity=".9"/></g>
</g></g></g>
<!-- scene 2: stillness -->
<g class="s2" opacity="0"><g class="pl"><g class="c2">
<rect width="1600" height="900" fill="url(#warm)" class="br"/>
<path d="M0 716H760" stroke="#2a1d15" stroke-width="2"/>
<g class="bt"><use href="#mk" x="115" y="300" width="349" height="418"/></g>
<path d="M556 600V706" stroke="#6b4a33" stroke-width="2"/><circle cx="556" cy="600" r="2.5" fill="#ff7a2a" class="br"/>
<path d="M538 704H574L568 716H544Z" fill="#2e231c"/>
<path class="sk" d="M556 598C546 560 572 530 558 490C544 450 574 420 560 370C552 340 566 310 560 280" fill="none" stroke="url(#sm)" stroke-width="2" style="animation-duration:9s"/>
</g></g></g>
<!-- scene 3: the ritual, journal then cold water -->
<g class="s3" opacity="0"><g class="pr"><g class="c3">
<g class="s3a"><rect width="1600" height="900" fill="url(#amb)"/><path d="M940 480L1600 420V740H940Z" fill="url(#tbl)"/>
<g transform="translate(1050 340)">{jn}<path class="wr" d="{lines}" fill="none" stroke="#3a2416" stroke-width="2" stroke-dasharray="300" opacity=".85"/></g></g>
<g class="s3b" opacity="0"><rect width="1600" height="900" fill="#0b0d0e"/><rect width="1600" height="900" fill="url(#cool)"/>
<g transform="translate(890 130) scale(2)"><use href="#mk" width="349" height="418"/></g>
<g fill="none" stroke="#8fa3ad" stroke-width="1.6" opacity=".4">{water}</g></g>
</g></g></g>
<!-- scene 4: dawn on the mountain -->
<g class="s4" opacity="0"><g class="pm"><g class="c4">
<rect y="-60" width="1700" height="1020" fill="url(#sky)"/>
<g class="sun"><rect class="sg" width="1600" height="900" fill="url(#sunr)"/><circle cx="1180" cy="560" r="34" fill="#ffd2a0" opacity=".9"/></g>
<g class="ch"><use href="#rg-0" x="-3" y="446" fill="#ff6a1a"/><use href="#rg-0" x="3" y="446" fill="#6fa0c0"/></g>
<g transform="translate(0 446)">{rg}</g>
<rect y="520" width="1600" height="60" fill="url(#mist)"/><rect y="600" width="1600" height="50" fill="url(#mist)" opacity=".7"/>
<use href="#st" x="1238" y="584" width="35" height="100"/>
</g></g></g>
<!-- scene 5: day 47 -->
<g class="s5" opacity="0"><g class="c5">
<rect width="1600" height="900" fill="#100c0a"/><rect width="1600" height="900" fill="url(#amb)" class="br"/>
<path d="M60 380C180 372 260 396 420 386M700 120L760 210L742 300" fill="none" stroke="#1c1511" stroke-width="2"/>
<g class="pl" fill="none" stroke-linecap="round">
<path d="{"".join(tally)}" stroke="#7a5640" stroke-width="3"/>
<path d="M{lx} {ly}L{lx + 1} {ly + 50}" stroke="#ff7a2a" stroke-width="7" filter="url(#glow)" class="nm"/><path d="M{lx} {ly}L{lx + 1} {ly + 50}" stroke="#ffa15a" stroke-width="3.5"/>
<path d="{day}" transform="translate(92 300)" stroke="#c8743a" stroke-width="3"/>
</g></g></g>
<!-- transitions and overlays -->
<rect class="brown" width="1600" height="900" fill="#1e120b" opacity="0"/>
<g class="veil" opacity="0">{veil}</g>
<g class="sweep" opacity="0"><rect x="0" y="-100" width="420" height="1100" fill="url(#swg)"/></g>
<rect class="gr" width="1800" height="1000" fill="url(#grn)" opacity=".05"/>
<rect width="1600" height="900" fill="url(#vig)"/>
</svg>
'''
open("/home/user/claude-plugins/plugins/themes/sketches/monk-mode.svg", "w").write(svg)
print(len(svg))
