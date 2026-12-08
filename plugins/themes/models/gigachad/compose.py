# Compose sketches/gigachad.svg from the traced parts.
# usage: python3 compose.py <dir with hq.part hp.part ht.part> <out.svg>
# hq = 3/4 head (head.py VIEW=q), hp = profile (VIEW=p, cropped to head+neck), ht = torso.py
import math, re, sys

D, OUT = sys.argv[1], sys.argv[2]
rd = lambda n: open(f"{D}/{n}.part").read()
# hq tones come from CSS so the same paths serve the photo (scenes 1, 5) and the marble bust (3)
hq = re.sub(r' fill="#[0-9a-f]{6}"', "", rd("hq"))
hp, ht = rd("hp"), rd("ht")
# symbol sizes from the traced viewBoxes, so a re-trace needs no edits here
VB = {k: re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', rd(k)).groups() for k in ("hq", "hp", "ht")}
U = lambda k: f'width="{VB[k][0]}" height="{VB[k][1]}"'

# laurel: two sprigs of 9 leaves along an arc over the ear (symbol units of hq)
def sprig(x0, y0, x1, y1, bend, n=9):
    out = []
    for i in range(n):
        t = i / (n - 1)
        x = x0 + (x1 - x0) * t + bend * math.sin(math.pi * t) * 0.6
        y = y0 + (y1 - y0) * t - bend * math.sin(math.pi * t)
        dx = (x1 - x0) + bend * 0.6 * math.pi * math.cos(math.pi * t)
        dy = (y1 - y0) - bend * math.pi * math.cos(math.pi * t)
        a = math.degrees(math.atan2(dy, dx)) + (38 if i % 2 else -38)
        s = 1 - 0.35 * t
        out.append(f'<use href="#lf" transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})"/>')
    return "".join(out)

LAUREL = sprig(402, 150, 192, 92, 12, 11)  # a band along the hairline, from behind the ear to the brow

P = lambda s: f"{s / 36 * 100:.1f}%"  # seconds -> keyframe percent of the 36 s loop

css = f"""
.a{{animation:36s linear infinite}}
#s1{{animation-name:o1}}#s2{{animation-name:o2}}#s3{{animation-name:o3}}#s4{{animation-name:o4}}#halo{{animation-name:oh}}
@keyframes o1{{0%,{P(8)}{{opacity:1}}{P(8.6)}{{opacity:.2}}{P(9.2)},{P(30)}{{opacity:0}}{P(31)},100%{{opacity:1}}}}
@keyframes o2{{0%,{P(8)}{{opacity:0}}{P(8.6)}{{opacity:.2}}{P(9.2)},{P(16)}{{opacity:1}}{P(16.1)},100%{{opacity:0}}}}
@keyframes o3{{0%,{P(14.9)}{{opacity:0}}{P(15)},{P(23)}{{opacity:1}}{P(24.5)},100%{{opacity:0}}}}
@keyframes oh{{0%,{P(14.9)}{{opacity:0}}{P(15)},{P(24)}{{opacity:1}}{P(25)},100%{{opacity:0}}}}
@keyframes o4{{0%,{P(23)}{{opacity:0}}{P(24.5)},{P(29.6)}{{opacity:1}}{P(30)},100%{{opacity:0}}}}
#c1{{transform-origin:1320px 520px;animation-name:c1;animation-timing-function:ease-in-out}}
@keyframes c1{{0%{{transform:none}}{P(9.2)},{P(29)}{{transform:scale(1.08)}}{P(29.5)},100%{{transform:none}}}}
#c5{{transform-origin:1340px 290px;animation-name:c5;animation-timing-function:ease-in-out}}
@keyframes c5{{0%,{P(29.5)}{{transform:none}}{P(30)}{{transform:scale(1.6)}}100%{{transform:none}}}}
#c2{{transform-origin:300px 450px;animation-name:c2}}
@keyframes c2{{0%,{P(8)}{{transform:scale(1.04)}}{P(16)},100%{{transform:translate(-40px,0) scale(1.1)}}}}
#c3{{transform-origin:1290px 480px;animation-name:c3;animation-timing-function:ease-out}}
@keyframes c3{{0%,{P(15)}{{transform:scale(1.12)}}{P(24.5)},100%{{transform:none}}}}
#c4{{transform-origin:1320px 400px;animation-name:c4}}
@keyframes c4{{0%,{P(23)}{{transform:translate(0,60px)}}{P(30)},100%{{transform:scale(1.05)}}}}
#w1{{animation-name:w1;animation-timing-function:ease-in-out}}
@keyframes w1{{0%,{P(2)}{{transform:none;opacity:0}}{P(4)}{{opacity:1}}{P(6)},100%{{transform:translate(700px,0);opacity:0}}}}
#w4{{animation-name:w4;animation-timing-function:ease-in-out}}
@keyframes w4{{0%,{P(25)}{{transform:none;opacity:0}}{P(27)}{{opacity:1}}{P(29)},100%{{transform:translate(0,-800px);opacity:0}}}}
.r,.k{{mix-blend-mode:screen;opacity:0}}
#r2,#k2{{animation-name:x2}}#r5,#k5{{animation-name:x5}}
#r2,#r5{{animation-direction:normal}}
@keyframes x2{{0%,{P(10)}{{opacity:0;transform:none}}{P(11)}{{opacity:.35;transform:translate(var(--d),0)}}{P(12)},100%{{opacity:0;transform:none}}}}
@keyframes x5{{0%,{P(31)}{{opacity:0;transform:none}}{P(32)}{{opacity:.35;transform:translate(var(--d),0)}}{P(33)},100%{{opacity:0;transform:none}}}}
#bar,#wc{{animation-name:bar;animation-timing-function:ease-in-out}}
@keyframes bar{{0%,{P(15)}{{transform:none}}{P(16)},100%{{transform:translate(2200px,0)}}}}
#iris{{opacity:0;transform-origin:1300px 420px;animation-name:iris;animation-timing-function:ease-in}}
@keyframes iris{{0%,{P(28.5)}{{opacity:0;transform:scale(5)}}{P(28.6)}{{opacity:1;transform:scale(5)}}{P(30)}{{opacity:1;transform:scale(.05)}}{P(30.05)},100%{{opacity:0;transform:scale(.05)}}}}
#lr{{transform-origin:290px 140px;animation-name:lr;animation-timing-function:ease-in-out}}
@keyframes lr{{0%,{P(15)}{{transform:none}}{P(18)}{{transform:rotate(2deg)}}{P(21)}{{transform:rotate(-2deg)}}{P(24)},100%{{transform:none}}}}
.m{{animation-name:m;animation-timing-function:linear}}
@keyframes m{{0%{{transform:none;opacity:0}}10%,85%{{opacity:1}}100%{{transform:translate(12px,-320px);opacity:0}}}}
#hq-0{{fill:var(--a,#0b0a09)}}#hq-1{{fill:var(--b,#3a3733)}}#hq-2{{fill:var(--c,#8d8a83)}}#hq-3{{fill:var(--e,#c9c3b6)}}#hq-4{{fill:var(--f,#efeadf)}}
#ph{{opacity:0}}
@media (max-aspect-ratio:3/4){{.pr{{transform:translate(-300px,90px) scale(.8)}}#p2{{transform:translate(560px,0)}}#ph{{opacity:.38}}}}
.mb{{--a:#2a2825;--b:#77736b;--c:#a9a397;--e:#d3cdc1;--f:#f6f2e9}}
"""
css = re.sub(r"\n", "", css)

# dust motes: 24, in three staggered groups of one 36 s drift (seamless)
import random
random.seed(7)
def motes(n):
    c = []
    for _ in range(n):
        x = random.choice([random.uniform(20, 520), random.uniform(1060, 1590)])
        y = random.uniform(300, 900)
        r = random.choice([1.2, 1.6, 2.2])
        col = random.choice(["#f2d27a", "#c9992e", "#e9e4d8"])
        c.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}"/>')
    return "".join(c)
dust = "".join(f'<g class="a m" style="animation-delay:-{d}s" opacity=".7">{motes(8)}</g>' for d in (0, 12, 24))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>{css}</style>
<defs>{hq}{hp}{ht}
<path id="lf" d="M0 0c7-7 19-8 28-2-8 6-20 6-28 2z" fill="url(#gd)"/>
<linearGradient id="gd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6516"/><stop offset=".6" stop-color="#c9992e"/><stop offset="1" stop-color="#f2d27a"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#6b665d" stop-opacity=".55"/><stop offset="1" stop-color="#6b665d" stop-opacity="0"/></radialGradient>
<radialGradient id="bg" cx="0" cy="0" r="1.3"><stop offset="0" stop-color="#1a1816"/><stop offset="1" stop-color="#050505"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2825"/><stop offset=".7" stop-color="#0d0c0b"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<linearGradient id="foot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050505" stop-opacity="0"/><stop offset=".75" stop-color="#050505"/></linearGradient>
<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="swv" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3733"/><stop offset=".35" stop-color="#1c1a18"/><stop offset="1" stop-color="#060606"/></linearGradient>
<pattern id="fl" width="18" height="10" patternUnits="userSpaceOnUse"><path d="M3 0v10" stroke="#000" stroke-opacity=".55" stroke-width="3"/><path d="M7 0v10" stroke="#8d8a83" stroke-opacity=".22" stroke-width="1.5"/></pattern>
<clipPath id="ch"><use href="#hq-0"/></clipPath>
<clipPath id="ct"><use href="#ht-0"/></clipPath>
<clipPath id="cw"><rect id="wc" class="a" width="1600" height="900"/></clipPath>
<filter id="gr" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="3"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 1.4 -.4"/></filter>
</defs>
<rect width="1600" height="900" fill="url(#bg)"/>
<!-- scene 4: the marble torso -->
<g id="s4" class="a" opacity="0"><g class="pr"><g id="c4" class="a"><g transform="translate(1040 -100) scale(1.3)"><use href="#ht" {U("ht")}/>
<g clip-path="url(#ct)"><rect id="w4" class="a" x="-50" y="620" width="620" height="240" fill="url(#swv)"/></g></g></g></g></g>
<!-- scene 3: marble bust, halo, laurel, columns -->
<g id="halo" class="a" opacity="0"><g class="pr"><circle cx="1292" cy="300" r="260" fill="none" stroke="#c9992e" stroke-width="1.5" opacity=".8"/><circle cx="1292" cy="300" r="246" fill="none" stroke="#c9992e" stroke-width=".6" opacity=".35"/></g></g>
<g id="s3" class="a" opacity="0"><g id="c3" class="a">
<g><rect x="40" y="0" width="120" height="900" fill="url(#col)"/><rect x="40" y="0" width="120" height="900" fill="url(#fl)"/>
<rect x="215" y="0" width="90" height="900" fill="url(#col)" opacity=".55"/><rect x="215" y="0" width="90" height="900" fill="url(#fl)" opacity=".5"/><rect x="0" y="0" width="340" height="900" fill="url(#foot)" opacity=".6"/></g>
<g class="pr"><rect x="1150" y="718" width="330" height="34" fill="#8d8a83"/><rect x="1150" y="718" width="330" height="5" fill="#d6d0c4"/><rect x="1128" y="752" width="374" height="70" fill="#3a3733"/><rect x="1128" y="752" width="374" height="4" fill="#8d8a83"/>
<g class="mb" transform="translate(1090 175) scale(.85)"><use href="#hq" {U("hq")}/>
<g clip-path="url(#ch)" fill="none" stroke="#e9e4d8" stroke-opacity=".15" stroke-width="1.2"><path d="M60 640c40-90 20-150 90-210s40-120 110-160M300 640c-20-60 30-110 10-170s50-90 40-140M420 640c10-50-30-90 0-150"/></g>
<g id="lr" class="a">{LAUREL}</g></g></g></g></g>
<!-- scene 2: the profile, wiped out by a black bar -->
<g id="s2" class="a" opacity="0" clip-path="url(#cw)"><rect width="1600" height="900" fill="url(#sky)"/><g id="p2"><g id="c2" class="a"><ellipse cx="330" cy="360" rx="320" ry="300" fill="url(#gl)"/><g transform="translate(130 120) scale(1.1)"><use href="#hp" {U("hp")}/>
<use id="r2" class="a r" href="#hp-3" fill="#ff3b30" style="--d:-2px"/><use id="k2" class="a k" href="#hp-3" fill="#20d4ff" style="--d:2px"/></g></g></g></g>
<rect id="bar" class="a" x="-600" width="600" height="900" fill="#050505"/>
<!-- scene 1 and 5: the portrait; scene 5 is the same art pushed in on the eye -->
<g id="s1" class="a"><g class="pr"><g id="c5" class="a"><g id="c1" class="a"><g transform="translate(1040 110) scale(1.2)"><use href="#hq" {U("hq")}/>
<g clip-path="url(#ch)"><g transform="skewX(-20)"><rect id="w1" class="a" x="-200" y="-40" width="200" height="760" fill="url(#sw)" opacity="0"/></g></g>
<use id="r5" class="a r" href="#hq-4" fill="#ff3b30" style="--d:-2px;--f:#ff3b30"/><use id="k5" class="a k" href="#hq-4" fill="#20d4ff" style="--d:2px;--f:#20d4ff"/></g></g></g></g></g>
<!-- iris close into scene 5 -->
<circle id="iris" class="a" cx="1300" cy="420" r="1700" fill="none" stroke="#050505" stroke-width="2800"/>
<!-- global: foot fade, vignette, dust, grain -->
<rect id="ph" width="1600" height="900" fill="#050505"/>
<rect y="520" width="1600" height="380" fill="url(#foot)"/>
<rect width="1600" height="900" fill="url(#vig)"/>
{dust}
<rect width="1600" height="900" filter="url(#gr)" opacity=".06"/>
</svg>
'''
open(OUT, "w").write(svg)
print(len(svg), "chars")
