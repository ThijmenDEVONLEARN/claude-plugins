# Compose sketches/looksmaxxing.svg from the traced bust views.
# usage: python3 compose.py <workdir with r/<v>.png, <v>.part, <v>.json> <out.svg>
# Renders: VIEW=<v> LMOUT=<workdir> render.py bust.py --out <workdir>/r --samples 16   (v = front, profile, tq, before, eyes)
# Traces (5 tones, matte plaster): trace.py r/<v>.png --layers 5 --height 600 --scale .8 --id <v> --thresholds 40,90,128,228
#   --ramp "#0a0a0c,#25262a,#4f5056,#8a8984,#dfe3ea" (front, profile, tq; eyes without --height);
#   before: --layers 4 --scale .5 --thresholds 40,95,200 --ramp "#0b0b0d,#1d1e21,#3a3b3f,#66676a"
import json, math, sys
from PIL import Image

W = sys.argv[1]
part = lambda v: open(f"{W}/{v}.part").read()
VS = ("front", "profile", "tq", "eyes", "before")
LMS = {v: json.load(open(f"{W}/{v}.json")) for v in VS}
BB, SZ, UU = {}, {}, {}
for v in VS:
    im = Image.open(f"{W}/r/{v}.png")
    b = im.getchannel("A").point(lambda a: 255 if a > 127 else 0).getbbox()
    b = (max(b[0] - 2, 0), max(b[1] - 2, 0), min(b[2] + 2, im.width), min(b[3] + 2, im.height))
    BB[v], SZ[v] = b, im.size
    UU[v] = 1.0 if v == "eyes" else 600 / (b[3] - b[1])
for v in VS:                                   # mirror eye corners so both canthal lines match
    l = LMS[v]
    for a in ("out", "in"):
        L_, R_ = l[f"eyeL_{a}"], l[f"eyeR_{a}"]
        y, dx = (L_[1] + R_[1]) / 2, (L_[0] - R_[0]) / 2
        l[f"eyeL_{a}"], l[f"eyeR_{a}"] = [0.5 + dx, y], [0.5 - dx, y]


def L(v, k, ox=0, oy=0, s=1):
    x, y = LMS[v][k]
    w, h = SZ[v]
    return (round(ox + s * (x * w - BB[v][0]) * UU[v], 1), round(oy + s * (y * h - BB[v][1]) * UU[v], 1))


def P(*pts):
    return "M" + "L".join(f"{x} {y}" for x, y in pts)


G = "#e8d9a8"
mono = 'font-family="monospace"'


def T(x, y, s, size=13, anchor="start", cls="lb", extra=""):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" ' +
            (extra if "letter-spacing" in extra else 'letter-spacing="2" ' + extra) + f'>{s}</text>')


# ---------- scene 1: profile + gonial angle ----------
PX, PY = 1120, 70
me, go, ear = L("profile", "menton", PX, PY), L("profile", "gonionR" if LMS["profile"]["gonionR"][0] > LMS["profile"]["gonionL"][0] else "gonionL", PX, PY), L("profile", "ear", PX, PY)
go = (go[0], go[1])
ramus_top = (go[0] + (ear[0] - go[0]) * 1.1, go[1] + (ear[1] - go[1]) * 1.1)
a1 = math.degrees(math.atan2(me[1] - go[1], me[0] - go[0]))
a2 = math.degrees(math.atan2(ramus_top[1] - go[1], ramus_top[0] - go[0]))
r = 34
arc = (f"M{go[0] + r * math.cos(math.radians(a1)):.1f} {go[1] + r * math.sin(math.radians(a1)):.1f}"
       f"A{r} {r} 0 0 1 {go[0] + r * math.cos(math.radians(a2)):.1f} {go[1] + r * math.sin(math.radians(a2)):.1f}")
s1 = f'''<g id="s1" class="sc" style="--d:0s"><g class="R"><g class="cam" style="transform-origin:{go[0]}px {go[1]}px;animation-name:p1">
<g mask="url(#fb)"><use href="#profile" x="{PX}" y="{PY}"/></g>
<g fill="none" stroke="{G}" stroke-width="1.6"><path class="dr" pathLength="1" d="{P(me, go, ramus_top)}"/>
<path class="lb" d="{arc}" style="animation-delay:calc(var(--d) + .6s)"/></g>
<g fill="{G}"><circle cx="{me[0]}" cy="{me[1]}" r="3"/><circle cx="{go[0]}" cy="{go[1]}" r="3.5"/><circle cx="{ramus_top[0]:.1f}" cy="{ramus_top[1]:.1f}" r="3"/></g>
<g class="g1"><path d="M{go[0] + 30} {go[1] + 6}l36 54h120" fill="none" stroke="{G}" stroke-opacity=".5" class="lb ld"/>
{T(go[0] + 70, go[1] + 54, "GONIAL ANGLE 118&#176;", 13)}
{T(go[0] + 70, go[1] + 74, "RAMUS / MANDIBLE", 10, extra='opacity=".6"')}</g>
</g></g></g>'''

# ---------- scene 2: front scan ----------
FX, FY = 1180, 70
lm = LMS["front"]
dots = []
names = list(lm)
for k in names:
    dots.append(L("front", k, FX, FY))
# extra contour / mesh points between landmarks (68-point feel)
F = lambda k: L("front", k, FX, FY)
for a, b, n in (("zygR", "gonionR", 3), ("gonionR", "menton", 3), ("menton", "gonionL", 3), ("gonionL", "zygL", 3),
                ("eyeR_out", "eyeR_in", 2), ("eyeL_in", "eyeL_out", 2), ("hairline", "brow", 2), ("zygR", "hairline", 3),
                ("hairline", "zygL", 3), ("nasion", "subnasale", 2)):
    pa, pb = F(a), F(b)
    for i in range(1, n + 1):
        t = i / (n + 1)
        dots.append((round(pa[0] + (pb[0] - pa[0]) * t, 1), round(pa[1] + (pb[1] - pa[1]) * t, 1)))
ytop = min(y for _, y in dots)
dot_svg = "".join(f'<circle cx="{x}" cy="{y}" r="2.4" style="animation-delay:calc(var(--d) + {(y - ytop) / 400 * 4.2:.1f}s)"/>' for x, y in dots)
mesh = [("eyeR_out", "eyeR_in", "nasion", "eyeL_in", "eyeL_out"), ("zygR", "eyeR_out", "brow", "eyeL_out", "zygL"),
        ("zygR", "nose_tip", "zygL"), ("gonionR", "stomion", "gonionL"), ("gonionR", "chin", "gonionL"),
        ("brow", "nasion", "nose_tip", "subnasale", "stomion", "chin", "menton"), ("zygR", "gonionR", "menton", "gonionL", "zygL"),
        ("eyeR_in", "nose_tip", "eyeL_in"), ("zygR", "stomion", "zygL"), ("hairline", "eyeR_out"), ("hairline", "eyeL_out")]
mesh_d = "".join(P(*[F(k) for k in m]) for m in mesh)
cx = F("nasion")[0]
s2 = f'''<g id="s2" class="sc" opacity="0" style="--d:-30s"><g class="R"><g class="cam" style="animation-name:p2">
<g fill="none" stroke="{G}" stroke-opacity=".14" stroke-dasharray="2 9"><circle cx="{cx}" cy="330" r="200"/><circle cx="{cx}" cy="330" r="290"/></g>
<g mask="url(#fb)"><use href="#front" x="{FX}" y="{FY}"/></g>
<path class="ms" d="{mesh_d}" fill="none" stroke="#a9c4e6" stroke-opacity=".45" stroke-width=".8"/>
<g class="dt" fill="#a9c4e6">{dot_svg}</g>
<g class="sb"><rect x="{FX - 60}" y="40" width="390" height="70" fill="url(#scan)"/><path d="M{FX - 60} 110h390" stroke="#cfe0f5" stroke-width="1.2"/></g>
{T(FX + 335, 150, "FACE SCAN", 12, "end")}{T(FX + 335, 170, str(len(dots)) + " PTS", 10, "end", extra='opacity=".6"')}
</g></g></g>'''

# ---------- scene 3: eye macro / canthal tilt (own close render, left third) ----------
S = 1.5
ox = round(80 - (LMS["eyes"]["eyeR_out"][0] * SZ["eyes"][0] - BB["eyes"][0]) * S, 1)
oy = 27
E3 = lambda k: L("eyes", k, ox, oy, S)


def ext(a, b, k=0.8, ki=0.15):
    return ((round(a[0] - (b[0] - a[0]) * ki, 1), round(a[1] - (b[1] - a[1]) * ki, 1)),
            (round(b[0] + (b[0] - a[0]) * k, 1), round(b[1] + (b[1] - a[1]) * k, 1)))


lr, ll = ext(E3("eyeR_in"), E3("eyeR_out")), ext(E3("eyeL_in"), E3("eyeL_out"))
mpt = lambda a, b: ((E3(a)[0] + E3(b)[0]) / 2, (E3(a)[1] + E3(b)[1]) / 2 + 1)
irisR, irisL = mpt("eyeR_in", "eyeR_out"), mpt("eyeL_in", "eyeL_out")
hz = E3("eyeR_in")[1]
cnr = "".join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for x, y in (E3("eyeR_in"), E3("eyeR_out"), E3("eyeL_in"), E3("eyeL_out")))
s3 = f'''<g id="s3" class="sc sw" opacity="0" style="--d:-24s" clip-path="url(#w3)"><g class="L3"><g class="cam" style="animation-name:p3">
<g mask="url(#fadeR)"><g mask="url(#em)"><g class="cg"><g filter="url(#red)" transform="translate({ox - 6} {oy}) scale({S})"><use href="#eyes"/></g><g filter="url(#cyn)" transform="translate({ox + 6} {oy}) scale({S})"><use href="#eyes"/></g></g>
<g transform="translate({ox} {oy}) scale({S})"><use href="#eyes"/></g></g></g>
<g class="gl"><circle cx="{irisR[0]:.1f}" cy="{irisR[1]:.1f}" r="30" fill="url(#iris)"/><circle cx="{irisL[0]:.1f}" cy="{irisL[1]:.1f}" r="30" fill="url(#iris)"/></g>
<path d="M{lr[1][0] - 40} {hz}H{ll[1][0] + 40}" stroke="{G}" stroke-opacity=".4" stroke-dasharray="4 6"/>
<g stroke="#d0503f" stroke-width="2.2" fill="none"><path class="dr" pathLength="1" d="{P(*lr)}"/><path class="dr" pathLength="1" d="{P(*ll)}"/></g>
<g fill="#f0e6c8">{cnr}</g>
</g>
<path d="M80 108h262v90H80z" fill="#0a0a0b" fill-opacity=".72" stroke="{G}" stroke-opacity=".35"/>{T(96, 140, "+9&#176; CANTHAL TILT", 15)}{T(96, 164, "HUNTER EYES", 11, extra='opacity=".7"')}{T(96, 184, "IPD 63 MM / ESR .46", 10, extra='opacity=".5"')}
</g></g>'''

# ---------- scene 4: ratios ----------
R = lambda k: F(k)
xl, xr = R("zygR")[0] - 30, R("zygL")[0] + 30
thirds = "".join(f"M{xl} {R(k)[1]}H{xr}" for k in ("hairline", "brow", "subnasale", "menton"))
fw = (R("zygR")[0], R("brow")[1], R("zygL")[0] - R("zygR")[0], R("stomion")[1] - R("brow")[1])
mid = (R("eyeL_out")[0] + 26, R("eyeL_out")[1], R("stomion")[1])
sp_s = 0.26  # golden spiral from the old sketch, scaled over cheek->jaw
sp = ("M0 556.2A556.2 556.2 0 0 1 556.2 0A343.8 343.8 0 0 1 900 343.8A212.5 212.5 0 0 1 687.5 556.2"
      "A131.3 131.3 0 0 1 556.2 425A81.2 81.2 0 0 1 637.5 343.8A50.1 50.1 0 0 1 687.5 393.8A31.1 31.1 0 0 1 656.4 425")
ticks = "".join(f"M{1600 - (14 if i % 5 == 0 else 7)} {60 + i * 12}h{14 if i % 5 == 0 else 7}" for i in range(48))
s4 = f'''<g id="s4" class="sc" opacity="0" style="--d:-18s"><g class="R"><g class="cam" style="transform-origin:{cx}px 330px;animation-name:p4">
<g mask="url(#fb)"><use href="#front" x="{FX}" y="{FY}"/></g>
<g fill="none" stroke="{G}" stroke-width="1"><path d="{thirds}" stroke-opacity=".75" stroke-dasharray="6 5"/>
<rect class="lb" x="{fw[0]}" y="{fw[1]}" width="{fw[2]:.1f}" height="{fw[3]:.1f}" stroke-opacity=".8"/>
<path class="lb" style="animation-delay:calc(var(--d) + .8s)" d="M{mid[0] - 6} {mid[1]}h6V{mid[2]}h-6"/>
<path class="dr" pathLength="1" stroke-opacity=".7" stroke-width="2.4" transform="translate({R('zygR')[0] - 10} {R('brow')[1] - 30}) scale({sp_s})" d="{sp}"/></g>
<g {mono} fill="{G}" font-size="10" letter-spacing="1.5">{"".join(f'<text x="{xl - 8}" y="{(R(a)[1] + R(b)[1]) / 2 + 4:.0f}" text-anchor="end">1/3</text>' for a, b in (("hairline", "brow"), ("brow", "subnasale"), ("subnasale", "menton")))}</g>
</g>
<path d="{ticks}" stroke="{G}" stroke-opacity=".5"/>
{T(1540, 150, "FWHR 2.0", 13, "end")}{T(1540, 170, "MIDFACE 1.0", 10, "end", extra='opacity=".7"')}{T(1540, 188, "THIRDS 1:1:1", 10, "end", extra='opacity=".7"')}
</g></g>'''

# ---------- scene 5: rating card ----------
QX, QY = 1160, 70
bars = [("JAWLINE", .86), ("EYES", .78), ("SYMMETRY", .82), ("MIDFACE", .71), ("HARMONY", .8)]
rows = "".join(
    f'{T(92, 168 + i * 34, n, 10, extra='opacity=".75"')}<path d="M92 {176 + i * 34}h240" stroke="{G}" stroke-opacity=".2" stroke-width="3"/>'
    f'<path class="bar" style="animation-delay:calc(var(--d) + {i * .35:.2f}s)" d="M92 {176 + i * 34}h{240 * v:.0f}" stroke="{G}" stroke-width="3"/>'
    f'{T(332, 168 + i * 34, int(v * 100), 10, "end")}'
    for i, (n, v) in enumerate(bars))
psl = "".join(f'<text class="ps{i}" x="230" y="112" font-size="40" text-anchor="end" letter-spacing="1"{" opacity=\"0\"" if i < 2 else ""}>{v}</text>'
              for i, v in enumerate(("5.5", "6.5", "7.5")))
s5 = f'''<g id="s5" class="sc" opacity="0" style="--d:-12s"><g class="R"><g class="cam" style="transform-origin:1290px 330px;animation-name:p2">
<g mask="url(#fb)"><use href="#tq" x="{QX}" y="{QY}"/></g></g></g>
<g class="Lc" fill="{G}" {mono}><path d="M70 60h290v290H70z" fill="#0a0a0b" fill-opacity=".55" stroke="{G}" stroke-opacity=".5"/>
<path d="M70 72V60h12M348 60h12v12M360 338v12h-12M82 350H70v-12" stroke="{G}" fill="none" stroke-width="2"/>
{T(92, 88, "RATING", 10, extra='opacity=".6"')}{T(92, 112, "PSL", 14)}{psl}{T(338, 112, "/8", 12, "end", extra='opacity=".5"')}
{T(338, 88, "TOP 4%", 10, "end", extra='opacity=".6"')}{rows}</g>
</g>'''

# ---------- scene 6: before / after ----------
s6 = f'''<g id="s6" class="sc sw" opacity="0" style="--d:-6s" clip-path="url(#w6)">
<g class="B6"><g opacity=".65"><g mask="url(#fb)"><use href="#before" x="150" y="{FY}"/></g></g>{T(279, 60, "BEFORE", 13, "middle", extra='opacity=".6"')}</g>
<g class="A6"><g class="cam" style="transform-origin:{cx}px 300px;animation-name:p1"><g mask="url(#fb)"><use href="#front" x="{FX}" y="{FY}"/></g></g>
{T(cx, 60, "AFTER", 13, "middle")}{T(cx, 640, "ASCENDED", 18, "middle", "lb", 'letter-spacing="6"')}</g>
<path class="dv" d="M800 70v50" stroke="{G}" stroke-opacity=".5"/>
</g>'''

wipe = lambda i: f'<clipPath id="w{i}"><rect class="wr" style="--d:{-36 + 6 * (i - 1)}s" width="1600" height="900"/></clipPath>'
css = f'''text{{font-family:monospace;fill:{G}}}
.sc,.cam,.dr,.lb,.dt circle,.ms,.sb,.gl,.cg,.bar,.ps0,.ps1,.ps2,.wr{{animation:36s ease-in-out infinite;animation-delay:var(--d)}}
.sc{{animation-name:f}}.sw{{animation-name:fw}}.wr{{animation-name:wr;animation-timing-function:linear}}
@keyframes f{{0%,16.7%{{opacity:1}}18.9%,97.8%{{opacity:0}}100%{{opacity:1}}}}
@keyframes fw{{0%,16.7%{{opacity:1}}18.9%,96.6%{{opacity:0}}96.7%,100%{{opacity:1}}}}
@keyframes wr{{0%,90%{{transform:none}}90.1%,96.7%{{transform:translateX(-1600px)}}100%{{transform:none}}}}
@keyframes p1{{0%{{transform:none}}18.9%{{transform:scale(1.08)}}25%,100%{{transform:none}}}}
@keyframes p2{{0%{{transform:none}}18.9%{{transform:translate(0,-12px) scale(1.02)}}25%,100%{{transform:none}}}}
@keyframes p3{{0%{{transform:none}}18.9%{{transform:translate(-40px,0)}}25%,100%{{transform:none}}}}
@keyframes p4{{0%{{transform:scale(1.15)}}16%,18.9%{{transform:none}}25%,100%{{transform:scale(1.15)}}}}
.dr{{stroke-dasharray:1;animation-name:dr}}
@keyframes dr{{0%,2%{{stroke-dashoffset:1}}9%,100%{{stroke-dashoffset:0}}}}
.lb{{animation-name:lb}}@keyframes lb{{0%,6%{{opacity:0}}10%,100%{{opacity:1}}}}
.dt circle{{animation-name:dt}}@keyframes dt{{0%{{opacity:0}}2%,100%{{opacity:1}}}}
.ms{{animation-name:ms}}@keyframes ms{{0%,8%{{opacity:0}}14%,100%{{opacity:1}}}}
.sb{{animation-name:sb;animation-timing-function:linear}}@keyframes sb{{0%{{transform:none;opacity:1}}15%{{transform:translateY(520px);opacity:1}}16.7%,100%{{transform:translateY(520px);opacity:0}}}}
.gl{{animation-name:gl}}@keyframes gl{{0%,3%{{opacity:0}}8%{{opacity:1}}14%,100%{{opacity:.15}}}}
.cg{{animation-name:cg}}@keyframes cg{{0%,13%{{opacity:0}}15%,100%{{opacity:.35}}}}
.bar{{animation-name:bar}}@keyframes bar{{0%,2%{{stroke-dasharray:0 400}}14%,100%{{stroke-dasharray:400 0}}}}
.ps0{{animation-name:q0}}.ps1{{animation-name:q1}}.ps2{{animation-name:q2}}
@keyframes q0{{0%,5.5%{{opacity:1}}5.6%,100%{{opacity:0}}}}
@keyframes q1{{0%,5.5%{{opacity:0}}5.6%,11%{{opacity:1}}11.1%,100%{{opacity:0}}}}
@keyframes q2{{0%,11%{{opacity:0}}11.1%,100%{{opacity:1}}}}
#profile-4,#front-4,#tq-4{{animation:rim 6s ease-in-out infinite}}@keyframes rim{{0%,100%{{opacity:.85}}50%{{opacity:1}}}}
@media (max-aspect-ratio:3/4){{.R{{transform:translateX(-430px)}}.L3{{transform:translateX(510px)}}.Lc{{transform:translate(560px,10px) scale(.8)}}.B6{{transform:translate(481px,68px) scale(.75)}}.A6{{transform:translate(-72px,68px) scale(.75)}}.dv{{display:none}}.g1{{transform:translate(-300px,170px)}}.ld{{display:none}}}}
#sw{{animation:sw 6s ease-in-out infinite}}@keyframes sw{{0%{{transform:translateX(1300px)}}70%,100%{{transform:translateX(2200px)}}}}'''
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>{css}</style>
<defs>
<radialGradient id="bg" cx="1290" cy="360" r="900" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#15171b"/><stop offset=".45" stop-color="#0b0c0e"/><stop offset="1" stop-color="#050506"/></radialGradient>
<radialGradient id="vg" cx="800" cy="450" r="950" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<radialGradient id="iris"><stop offset="0" stop-color="#cfe0f5" stop-opacity=".8"/><stop offset=".35" stop-color="#a9c4e6" stop-opacity=".35"/><stop offset="1" stop-color="#a9c4e6" stop-opacity="0"/></radialGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9c4e6" stop-opacity="0"/><stop offset="1" stop-color="#a9c4e6" stop-opacity=".28"/></linearGradient>
<linearGradient id="swg" x1="0" x2="1"><stop offset="0" stop-color="#dfe8ff" stop-opacity="0"/><stop offset=".5" stop-color="#dfe8ff" stop-opacity=".07"/><stop offset="1" stop-color="#dfe8ff" stop-opacity="0"/></linearGradient>
<linearGradient id="fr" x1="0" x2="1"><stop offset=".3" stop-color="#fff"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="fbg" x1="0" y1="0" x2="0" y2="900" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#fff"/><stop offset=".72" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="fb" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="url(#fbg)"/></mask>
<radialGradient id="eg" cx="280" cy="330" r="390" gradientUnits="userSpaceOnUse" gradientTransform="translate(0 125) scale(1 .62)"><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="em" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="url(#eg)"/></mask>
<mask id="fadeR" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900"><rect width="1600" height="900" fill="url(#fr)"/></mask>
<filter id="red"><feFlood flood-color="#c0473a"/><feComposite in2="SourceAlpha" operator="in"/></filter>
<filter id="cyn"><feFlood flood-color="#4fa3b8"/><feComposite in2="SourceAlpha" operator="in"/></filter>
<filter id="gr" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="1" seed="7"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0"/></filter>
{wipe(3)}{wipe(6)}
{part("profile")}{part("front")}{part("tq")}{part("before")}{part("eyes")}
</defs>
<rect width="1600" height="900" fill="url(#bg)"/>
{s1}{s2}{s3}{s4}{s5}{s6}
<g transform="skewX(-20)"><rect id="sw" x="-300" y="0" width="260" height="900" fill="url(#swg)"/></g>
<rect width="1600" height="900" fill="url(#vg)"/>
<rect width="1600" height="900" filter="url(#gr)" opacity=".035"/>
<g fill="{G}" opacity=".55">{T(800, 46, "FACE SCAN // ASCENSION", 11, "middle", "", 'letter-spacing="5"')}</g>
<path d="M640 58h320" stroke="{G}" stroke-opacity=".25" stroke-dasharray="1 7"/>
</svg>'''
open(sys.argv[2], "w").write(svg)
print(len(svg), "chars")
