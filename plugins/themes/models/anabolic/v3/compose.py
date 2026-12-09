# anabolic v3 edit: merges the A1 character library and the A2 body library into one
# 36 s seamless loop (7 scenes), CSS keyframes on opacity/transform only.
# usage: python3 compose.py [out.svg]
import re, sys
SC = '/tmp/claude-0/s/043917509924/scratchpad/'
T = 36.0

# ---------- libraries ----------
chars = open(SC + 'a3-chars/lib.svg').read()
bodies = open(SC + 'a3-bodies/lib.svg').read()
bstyle = re.search(r'<style>(.*?)</style>', bodies, re.S).group(1)
# variable defaults once on the root instead of in every var()
VD = dict(re.findall(r'var\((--[\w]+),(#[0-9a-fA-F]+)\)', bstyle))
bstyle = re.sub(r'var\((--[\w]+),#[0-9a-fA-F]+\)', r'var(\1)', bstyle)
bstyle = 'svg{' + ';'.join(f'{k}:{v}' for k, v in VD.items()) + ';--skd:#6b4234}' + bstyle
SY = {}
for src in (chars, bodies):
    for m in re.finditer(r'<symbol id="(\w+)".*?</symbol>', src, re.S):
        SY[m.group(1)] = m.group(0)
# unused here: the caption glyph for the shirt (the shirt has its own letters)
DROP = {'glyph_test_is_best', 'body_deadlift_up', 'barbell_up'}

# chad skin follows the body CSS variables, so heads, face and bodies share one palette
SKIN = {'#efe6dc': 'var(--sk1)', '#b9a697': 'var(--sk0)', '#6a5850': 'var(--skd)'}
def reskin(s):
    for a, b in SKIN.items():
        s = s.replace(f'fill="{a}"', f'fill="{b}"')
    return s
SY['chad_face'] = reskin(SY['chad_face'])
# head base: neck flare removed (the body's own neck stub and a separate neck column take over)
hb = SY['chad_head_base']
hb = re.sub(r'<path d="M36 104C36 118[^>]*/>\n?', '', hb)
hb = re.sub(r'<path d="M40 112L52 126[^>]*/>\n?', '', hb)
hb = reskin(hb)
# stubble and cheekbone shade for a more finished small head
hb = hb.replace('</symbol>',
    '<path d="M33 92Q44 112 60 118Q76 112 87 92L84 104L70 122Q60 128 50 122L36 104Z" fill="var(--skd)" opacity=".28"/>'
    '</symbol>')
SY['chad_head_base'] = hb
# neck column, drawn behind the body so the traps cover its foot
SY['hneck'] = ('<symbol id="hneck" viewBox="0 0 120 140"><path d="M38 84L40 140H80L82 84Z" fill="var(--sk0)" '
               'stroke="#0a0c14" stroke-width="3"/></symbol>')

def defs(ids):
    out = []
    for k in ids:
        out.append(re.sub(r'>\s+<', '><', SY[k]))
    return '\n'.join(out)

# ---------- keyframe helpers ----------
CSS = []
def pc(t):
    p = round(t / T * 100, 2)
    return ('%g' % p) + '%'
def kf(name, pts, fmt):
    """pts: list of (t, value). Equal t twice = hard cut. Ends wrap to 0/100."""
    pts = sorted(pts, key=lambda x: x[0])
    seen = {}
    body = []
    for i, (t, v) in enumerate(pts):
        if t in seen:
            t = t + 0.02
        seen[t] = 1
        body.append(f'{pc(t)}{{{fmt(v)}}}')
    if pts[0][0] > 0:
        body.insert(0, f'0%{{{fmt(pts[-1][1])}}}')
    if pts[-1][0] < T:
        body.append(f'100%{{{fmt(pts[-1][1])}}}')
    CSS.append(f'@keyframes {name}{{{"".join(body)}}}')
def OP(name, pts):
    kf(name, pts, lambda v: f'opacity:{v}')
def TR(name, pts):
    kf(name, pts, lambda v: f'transform:{v}')
ANIM = []
def anim(sel, name, extra=''):
    ANIM.append(f'{sel}{{animation-name:{name}}}')

def cut(t0, t1, fin=0.0, fout=0.0, peak=1):
    """opacity points for a shot visible t0..t1 with optional fades."""
    p = [(0, 0)] if t0 > 0 else []
    if fin:
        p += [(t0, 0), (t0 + fin, peak)]
    else:
        p += [(t0 - 0.001, 0), (t0, peak)] if t0 > 0 else [(0, peak)]
    if fout:
        p += [(t1 - fout, peak), (t1, 0)]
    else:
        p += [(t1 - 0.001, peak), (t1, 0)] if t1 < T else [(T, peak)]
    return p

def S(s, k=None, tx=0, ty=0):
    return f'scale({s})' if not (tx or ty) else f'translate({tx}px,{ty}px) scale({s})'

# ---------- placement helpers ----------
VB = {k: re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', v).groups() for k, v in SY.items()}
def U(i, x=0, y=0, s=1, extra=''):
    w, h = VB[i]
    w = float(w) * s; h = float(h) * s
    xy = (f' x="{x:g}"' if x else '') + (f' y="{y:g}"' if y else '')
    return f'<use href="#{i}"{xy} width="{w:g}" height="{h:g}"{extra}/>'

def chad(body, nb, k, dy=0, rot=0, head='chad_head_small', extra=''):
    """neck column behind the body, face in front. nb = body neck base (symbol units)."""
    hx, hy = nb[0] - 60 * k, nb[1] - 140 * k + dy
    tr = f' transform="rotate({rot} {nb[0]} {nb[1]})"' if rot else ''
    neck = f'<use href="#hneck" x="{hx:.1f}" y="{hy:.1f}" width="{120*k:.1f}" height="{140*k:.1f}"{tr}/>'
    face = f'<use href="#{head}" x="{hx:.1f}" y="{hy:.1f}" width="{120*k:.1f}" height="{140*k:.1f}"{tr}/>'
    return neck + U(body, extra=extra) + face

# ---------- palettes ----------
CHAD = '--sk1:#f0d2b4;--sk0:#b07a5e;--skd:#6b4234;--rim:#ffcf7a;--vein:#4a2119;--veinhi:#ffe0bd'
WARD = '--sk1:#dfe6e2;--sk0:#8e9b96;--skd:#5a6662;--rim:#fff;--vein:#4f5d58;--veinhi:#f4f8f6'

# ======================= SCENES =======================
G = []  # scene markup
# shared gradients and filters
GR = '''<radialGradient id="gRoom"><stop offset="0" stop-color="#2a3a5c" stop-opacity=".9"/><stop offset="1" stop-color="#2a3a5c" stop-opacity="0"/></radialGradient>
<radialGradient id="gPh"><stop offset="0" stop-color="#d8ecff" stop-opacity=".5"/><stop offset=".45" stop-color="#6d8fd0" stop-opacity=".22"/><stop offset="1" stop-color="#2a3a5c" stop-opacity="0"/></radialGradient>
<radialGradient id="gAmb"><stop offset="0" stop-color="#ffb347" stop-opacity=".75"/><stop offset=".4" stop-color="#d8342c" stop-opacity=".25"/><stop offset="1" stop-color="#d8342c" stop-opacity="0"/></radialGradient>
<radialGradient id="gVio"><stop offset="0" stop-color="#3a1670" stop-opacity=".95"/><stop offset="1" stop-color="#0a0612" stop-opacity="0"/></radialGradient>
<radialGradient id="gIce"><stop offset="0" stop-color="#dff6ff" stop-opacity=".55"/><stop offset=".5" stop-color="#7fd8ff" stop-opacity=".16"/><stop offset="1" stop-color="#7fd8ff" stop-opacity="0"/></radialGradient>
<radialGradient id="gGym"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".42"/><stop offset=".55" stop-color="#b3121b" stop-opacity=".2"/><stop offset="1" stop-color="#b3121b" stop-opacity="0"/></radialGradient>
<radialGradient id="gWard"><stop offset="0" stop-color="#cfe8de" stop-opacity=".5"/><stop offset="1" stop-color="#22403a" stop-opacity="0"/></radialGradient>
<linearGradient id="gWh"><stop offset="0" stop-color="#5f676d"/><stop offset=".3" stop-color="#7b848a"/><stop offset=".62" stop-color="#aeb7bd"/><stop offset=".76" stop-color="#f2f6f8"/><stop offset="1" stop-color="#fff"/></linearGradient>
<linearGradient id="gSpot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1d6" stop-opacity=".34"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></linearGradient>
<linearGradient id="gSw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff6e0" stop-opacity="0"/><stop offset=".5" stop-color="#fff6e0" stop-opacity=".55"/><stop offset="1" stop-color="#fff6e0" stop-opacity="0"/></linearGradient>
<linearGradient id="gBot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".92"/></linearGradient>
<linearGradient id="gMid" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".3" stop-color="#000" stop-opacity=".5"/><stop offset=".7" stop-color="#000" stop-opacity=".5"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>
<filter id="fB" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="cFdb"><use href="#body_fdb-s"/></clipPath>
<clipPath id="cMm"><use href="#body_mm-s"/></clipPath>
<clipPath id="cScr"><rect x="9" y="8" width="66" height="50" rx="3"/></clipPath>'''

def scene(cls, inner, op=None):
    o = '' if op is None else f' opacity="{op}"'
    G.append(f'<g class="{cls}"{o}>{inner}</g>')

def caption(cls, glyph, x, y, s, t0, t1):
    """bold caption with red/cyan split; top band only; opacity <= .85"""
    w, h = VB[glyph]; w = float(w) * s; h = float(h) * s
    u = lambda c, extra='': f'<use href="#{glyph}" x="{x}" y="{y}" width="{w:g}" height="{h:g}" fill="{c}"{extra}/>'
    G.append(f'<g class="R"><g class="{cls}" opacity="0"><g class="{cls}r">{u("#ff2a3c")}</g><g class="{cls}c">{u("#22e6ff")}</g>'
             f'{u("#f4f1ee", " stroke=\"#0a0c14\" stroke-width=\"2\"")}</g></g>')
    OP(cls, [(t0, 0), (t0 + .12, .85), (t1 - .25, .85), (t1, 0)])
    TR(cls + 'R', [(t0, 'translate(-6px,1px)'), (t0 + .5, 'translate(-2px,0)'), (t1, 'translate(-2px,0)'), (t1 + .01, 'translate(-6px,1px)')])
    TR(cls + 'C', [(t0, 'translate(6px,-1px)'), (t0 + .5, 'translate(2px,0)'), (t1, 'translate(2px,0)'), (t1 + .01, 'translate(6px,-1px)')])
    anim('.' + cls, cls); anim('.' + cls + 'r', cls + 'R'); anim('.' + cls + 'c', cls + 'C')

def punch(name, t0, t1, s0=1.0, s1=1.08, s2=1.11, o=(0, 0)):
    """punch-in: s0 -> s1 in .25 s, then a slow drift to s2 until the cut."""
    TR(name, [(0, f'scale({s0})'), (t0, f'scale({s0})'), (t0 + .25, f'scale({s1})'), (t1, f'scale({s2})'), (t1 + .01, f'scale({s0})')])

# ---- 1 HUIL 0-5 (+ fade in from black 0-.6) ----
window = ('<g opacity=".55"><rect x="150" y="80" width="250" height="250" fill="#16203a" stroke="#0a0c14" stroke-width="6"/>'
          '<rect x="162" y="92" width="226" height="226" fill="#22345a"/><circle cx="330" cy="150" r="26" fill="#b9cbe8" opacity=".5"/>'
          '<path d="M162 270L200 252L236 262L280 236L320 250L388 228V318H162Z" fill="#101829"/>'
          '<path d="M275 92V318M162 205H388" stroke="#0a0c14" stroke-width="6"/></g>')
blanket = ('<path d="M1040 900V600C1110 560 1200 548 1290 556C1380 564 1470 548 1600 520V900Z" fill="#141c30" stroke="#0a0c14" stroke-width="5"/>'
           '<path d="M1120 600C1180 620 1220 660 1240 720M1330 580C1350 640 1400 690 1460 720M1480 560C1500 600 1540 630 1600 640" fill="none" stroke="#2a3a5c" stroke-width="3" stroke-linecap="round"/>')
scene('s1', f'{window}<g class="R"><ellipse cx="1320" cy="330" rx="420" ry="380" fill="url(#gRoom)"/><g class="c1">{U("chud_cry", 1110, 110)}{blanket}</g></g>', 0)
OP('s1', [(0, 0), (.6, 1), (5.0, 1), (5.0, 0)])
TR('c1', [(0, 'scale(1)'), (5, 'scale(1.06)')])
anim('.s1', 's1'); anim('.c1', 'c1')

# ---- 2 FOTO 5-8: phone 5-7, cut (blur) to crying close-up 7-8, ITS OVER ----
phone = (f'<ellipse cx="1335" cy="330" rx="330" ry="360" fill="url(#gPh)"/>'
         f'<g class="c2a"><g class="k2">{U("phone_photo", 1180, 40, 1.55)}<g class="x2" opacity="0">{U("phone_crack", 1180, 40, 1.55)}</g></g></g>')
closeup = U('chud_closeup', 1100, 100, 1.1)
scene('s2', f'<g class="R"><g class="s2a">{phone}</g><g class="s2b" opacity="0"><ellipse cx="1320" cy="320" rx="360" ry="340" fill="url(#gRoom)"/>'
      f'<g class="c2b">{closeup}</g></g><g class="s2z" opacity="0" filter="url(#fB)">{closeup}</g></g>', 0)
OP('s2', [(0, 0), (4.99, 0), (5.0, 1), (8.0, 1), (8.0, 0)])
OP('s2a', [(0, 1), (7.0, 1), (7.0, 0)])
OP('s2b', [(0, 0), (6.9, 0), (7.15, 1), (8, 1)])
OP('s2z', [(0, 0), (6.85, 0), (6.95, 1), (7.3, 0)])
OP('x2', [(0, 0), (6.2, 0), (6.2, 1), (7.1, 1), (7.1, 0)])
punch('c2a', 5.0, 7.0, 1, 1.07, 1.1)
punch('c2b', 7.0, 8.0, 1, 1.08, 1.12)
# 2 px shake on the crack impact, 3 steps in 1 s
TR('k2', [(0, 'none'), (6.2, 'none'), (6.2, 'translate(3px,-2px)'), (6.53, 'translate(3px,-2px)'), (6.53, 'translate(-3px,2px)'),
          (6.86, 'translate(-3px,2px)'), (6.86, 'none')])
for c in ('s2', 's2a', 's2b', 's2z', 'x2', 'c2a', 'c2b', 'k2'):
    anim('.' + c, c)
caption('cap1', 'glyph_its_over', 1170, 26, .8, 7.05, 8.45)

# ---- 3 AANBOD 8-13: wide 8-10.2, close 10.2-12.2 (hand takes), face lit amber 12.2-13.7 ----
DX, DY = 1000, 110  # demon origin
vt = U('vial_test', DX + 414, DY + 326, 1.4)
vr = U('vial_tren', DX + 470, DY + 322, 1.4)
hand = U('chud_hand', DX + 436, DY + 270, .6)
demon = (f'<ellipse cx="{DX+300}" cy="{DY+330}" rx="420" ry="380" fill="url(#gVio)"/>'
         f'<g class="d3">{U("demon", DX, DY)}</g>'
         f'<g class="v3"><ellipse cx="{DX+468}" cy="{DY+390}" rx="170" ry="150" fill="url(#gAmb)"/></g>'
         f'<g class="t3">{vt}{vr}<g class="h3">{hand}</g></g>')
lit = (f'<ellipse cx="1320" cy="320" rx="360" ry="340" fill="url(#gVio)"/>{closeup}'
       f'<g class="v3b"><ellipse cx="1310" cy="560" rx="300" ry="230" fill="url(#gAmb)"/></g>')
scene('s3', f'<g class="R"><g class="s3a"><g class="c3">{demon}</g></g><g class="s3z" opacity="0" filter="url(#fB)">{U("demon", DX, DY)}</g>'
      f'<g class="s3b" opacity="0"><g class="c3b">{lit}</g></g></g>', 0)
OP('s3', [(0, 0), (7.95, 0), (8.0, 1), (13.75, 1), (13.75, 0)])
OP('s3a', [(0, 1), (12.2, 1), (12.2, 0)])
OP('s3z', [(0, 0), (10.1, 0), (10.18, .8), (10.5, 0)])
OP('s3b', [(0, 0), (12.2, 0), (12.2, 1), (14, 1)])
OP('d3', [(0, 0), (8.0, 0), (9.2, 1), (12.2, 1)])
TR('d3', [(0, 'translate(-70px,20px)'), (8.0, 'translate(-70px,20px)'), (9.6, 'none'), (12.2, 'none')])
# camera: slow dolly on the wide, cut to a 1.8x close-up on the palm at 10.2
TR('c3', [(0, 'translate(0,0) scale(1)'), (8.0, 'translate(0,0) scale(1)'), (10.2, 'translate(0,0) scale(1.06)'), (10.2, 'translate(-150px,-40px) scale(1.75)'), (10.45, 'translate(-150px,-40px) scale(1.85)'), (12.2, 'translate(-150px,-40px) scale(1.92)')])
# vials breathe (2.4 s period)
OP('v3', [(0, .5), (8, .5), (9.2, 1), (10.4, .55), (11.6, 1), (12.2, .6), (13, .5)])
OP('v3b', [(0, .6), (12.2, .6), (12.9, 1), (13.7, .8)])
# the hand reaches in 10.4-11.3, grabs, and takes the vials 11.6-12.2
TR('h3', [(0, 'translate(220px,-30px)'), (10.35, 'translate(220px,-30px)'), (11.3, 'none'), (36, 'none')])
TR('t3', [(0, 'none'), (11.6, 'none'), (12.2, 'translate(40px,-34px)'), (12.21, 'none')])
TR('c3b', [(0, 'scale(1)'), (12.2, 'scale(1)'), (12.45, 'scale(1.07)'), (13.75, 'scale(1.1)')])
for c in ('s3', 's3a', 's3z', 's3b', 'd3', 'c3', 'v3', 'v3b', 'h3', 't3', 'c3b'):
    anim('.' + c, c)

# ---- 4 TRANSFORMATIE 13-16: white fade (>= .6 s), push-in on chad face, icy eyes, ITS BEGUN ----
face = (f'<ellipse cx="1340" cy="300" rx="360" ry="360" fill="url(#gIce)"/>'
        f'<g class="c4">{U("chad_face", 1120, 90, 1.05)}<g class="e4" opacity="0">{U("chad_face_glow", 1120, 90, 1.05)}</g></g>')
scene('s4', f'<g class="R" style="{CHAD}">{face}</g>', 0)
OP('s4', [(0, 0), (13.8, 0), (13.8, 1), (15.7, 1), (16.15, 0)])
TR('c4', [(0, 'scale(1)'), (13.9, 'scale(1)'), (14.45, 'scale(1.1)'), (16.2, 'scale(1.14)')])
OP('e4', [(0, 0), (14.6, 0), (15.0, 1), (16.2, 1), (16.2, 0)])
anim('.s4', 's4'); anim('.c4', 'c4'); anim('.e4', 'e4')
caption('cap2', 'glyph_its_begun', 1140, 26, .72, 14.45, 15.9)

# ---- 5 POSE 16-24: shirt double biceps 16-19, shirt off 19-20.6, most muscular 20.6-24 ----
FDB = (72.5, 43.2); MM = (71.3, 29.6)
def sweep(clip, w, h, cls):
    return (f'<g clip-path="url(#{clip})"><g class="{cls}"><rect x="-60" y="-10" width="50" height="{h+20}" fill="url(#gSw)" transform="skewX(-18)"/></g></g>')
spot = ('<path d="M1250 0H1390L1600 720H1040Z" fill="url(#gSpot)"/>'
        '<g class="dust"><circle cx="1210" cy="200" r="2" fill="#ffe7b8"/><circle cx="1440" cy="150" r="1.6" fill="#ffe7b8"/>'
        '<circle cx="1330" cy="420" r="2.2" fill="#ffe7b8"/><circle cx="1500" cy="330" r="1.4" fill="#ffe7b8"/><circle cx="1180" cy="520" r="1.8" fill="#ffe7b8"/></g>')
FT = 'translate(1080 128) scale(3.1)'
fdb_shirt = f'<g transform="{FT}">{chad("body_fdb_shirt", FDB, .42, 4)}</g>'
fdb_bare = (f'<g transform="{FT}">{chad("body_fdb", FDB, .42, 4)}'
            f'<use href="#body_fdb-v" class="vh v5"/>{sweep("cFdb", 144.8, 138, "w5a")}</g>')
mm = (f'<g transform="translate(1085 150) scale(3.25)">{chad("body_mm", MM, .42, 6)}'
      f'<use href="#body_mm-v" class="vh v5b"/>{sweep("cMm", 139.5, 138.9, "w5b")}</g>')
scene('s5', f'<g class="R" style="{CHAD}"><ellipse cx="1320" cy="360" rx="380" ry="420" fill="url(#gGym)" opacity=".6"/>{spot}'
      f'<g class="c5"><g class="p5a">{fdb_shirt}</g><g class="p5b" opacity="0">{fdb_bare}</g>'
      f'<g class="p5c" opacity="0"><g class="k5">{mm}</g></g></g>'
      f'<g class="s5z" opacity="0" filter="url(#fB)"><g transform="{FT}">{U("body_fdb")}</g></g></g>')
OP('s5', [(0, 0), (15.6, 0), (16.2, 1), (24.0, 1), (24.0, 0)])
OP('p5a', [(0, 1), (19.0, 1), (19.0, 0), (35.99, 0), (36, 1)])
OP('p5b', [(0, 0), (19.0, 0), (19.0, 1), (20.6, 1), (20.6, 0)])
OP('p5c', [(0, 0), (20.6, 0), (20.6, 1), (24, 1)])
OP('s5z', [(0, 0), (18.9, 0), (18.98, .7), (19.3, 0), (20.5, 0), (20.58, .7), (20.9, 0)])
TR('c5', [(0, 'scale(1)'), (16.0, 'scale(1)'), (19.0, 'scale(1.05)'), (19.0, 'scale(1.03)'), (19.25, 'scale(1.1)'), (20.6, 'scale(1.12)'),
          (20.6, 'scale(1)'), (20.85, 'scale(1.08)'), (24, 'scale(1.13)')])
# impact shake when the most muscular hits (3 steps)
TR('k5', [(0, 'none'), (20.6, 'none'), (20.6, 'translate(0,3px)'), (20.93, 'translate(0,3px)'), (20.93, 'translate(2px,-2px)'),
          (21.26, 'translate(2px,-2px)'), (21.26, 'none')])
TR('w5a', [(0, 'none'), (19.1, 'none'), (20.4, 'translate(220px,0)'), (20.41, 'none')])
TR('w5b', [(0, 'none'), (21.6, 'none'), (23.2, 'translate(220px,0)'), (23.21, 'none')])
OP('v5', [(0, 0), (19.2, 0), (19.8, .9), (20.6, .3)])
OP('v5b', [(0, 0), (20.8, 0), (21.4, .95), (22.0, .35), (22.6, .95), (23.2, .35), (23.8, .9), (24, .9)])
TR('dust', [(0, 'none'), (16, 'none'), (24, 'translate(-30px,70px)'), (24.01, 'none')])
for c in ('s5', 'p5a', 'p5b', 'p5c', 's5z', 'c5', 'k5', 'w5a', 'w5b', 'v5', 'v5b', 'dust'):
    anim('.' + c, c)

# ---- 6 LIFT 24-30: deadlift reps 24-27.2 (1.4 s each), hard cut + blur to curl close-up 27.2-30 ----
DL = (47.5, 37.8)
dl_down = f'<g transform="translate(1075 175) scale(3.6)">{U("barbell_down")}{chad("body_deadlift", DL, .38, 5, -24)}</g>'
curl = (f'<g transform="translate(1180 40) scale(2.4)"><g class="a6">{U("body_curl")}<g class="v6">{U("veins_curl", extra=" class=\"vh\"")}</g></g></g>')
scene('s6', f'<g class="R" style="{CHAD}"><ellipse cx="1340" cy="380" rx="420" ry="420" fill="url(#gGym)"/>'
      f'<g class="s6a"><g class="c6"><g class="u6">{dl_down}</g></g></g>'
      f'<g class="s6b" opacity="0"><g class="c6b">{curl}</g></g>'
      f'<g class="s6z" opacity="0" filter="url(#fB)"><g transform="translate(1180 40) scale(2.4)">{U("body_curl")}</g></g></g>', 0)
OP('s6', [(0, 0), (23.99, 0), (24.0, 1), (30.0, 1), (30.4, 0)])
OP('s6a', [(0, 1), (27.2, 1), (27.2, 0)])
OP('s6b', [(0, 0), (27.2, 0), (27.2, 1), (36, 1)])
OP('s6z', [(0, 0), (27.1, 0), (27.18, .85), (27.5, 0)])
# rep without a second pose: the body and bar rise from the feet (stretch about the floor), 1.5 s per rep
TR('u6', [(0, 'scale(1)'), (24.3, 'scale(1)'), (25.0, 'scale(1.03,1.1)'), (25.4, 'scale(1.03,1.1)'), (25.9, 'scale(1)'), (26.2, 'scale(1)'),
          (26.9, 'scale(1.03,1.1)'), (27.2, 'scale(1.03,1.1)'), (27.21, 'scale(1)')])
TR('c6', [(0, 'scale(1)'), (24.0, 'scale(1)'), (24.25, 'scale(1.06)'), (27.2, 'scale(1.1)'), (27.21, 'scale(1)')])
TR('c6b', [(0, 'scale(1)'), (27.2, 'scale(1)'), (27.45, 'scale(1.08)'), (30.4, 'scale(1.12)')])
# curl rep: the arm rocks about the shoulder, 1.4 s per rep, veins pump on the squeeze
TR('a6', [(0, 'rotate(0)'), (27.2, 'rotate(0)'), (27.9, 'rotate(-5deg)'), (28.6, 'rotate(0)'), (29.3, 'rotate(-5deg)'), (30.0, 'rotate(0)')])
OP('v6', [(0, 0), (27.2, .2), (27.9, 1), (28.6, .3), (29.3, 1), (30.0, .3)])
for c in ('s6', 's6a', 's6b', 's6z', 'u6', 'c6', 'c6b', 'a6', 'v6'):
    anim('.' + c, c)

# ---- 7 ZIEKENHUIS 30-36: overhead bed, IV, monitor ECG slowing, zoom-out, desaturate, fade to black ----
BB = (84, 95.9)
ecg_pts = 'M9 38'
x = 9.0
for gap in (14, 15, 17, 19, 22, 26, 31, 38, 48):
    x += gap
    ecg_pts += f'H{x:g}l2-3 2 4 2-14 2 18 2-7 2 0'
    x += 12
ecg_pts += f'H{x+90:g}'
ecg = (f'<g clip-path="url(#cScr)"><g class="g7"><path d="{ecg_pts}" fill="none" stroke="#4be08a" stroke-width="1.4" stroke-linejoin="round"/></g></g>')
ward = (f'<ellipse cx="1360" cy="330" rx="400" ry="400" fill="url(#gWard)"/>'
        f'<g class="c7"><g transform="translate(1220 40) scale(1.95)">{U("bed")}{chad("body_bed", BB, .4, 4, 0, "chad_head_lying")}'
        f'{U("iv", 104, -6)}</g>'
        f'<g transform="translate(1056 70) scale(1.45)">{U("monitor")}{ecg}</g></g>')
scene('s7', f'<g class="R" style="{WARD}">{ward}</g>', 0)
OP('s7', [(0, 0), (29.8, 0), (30.4, 1), (34.6, 1), (35.8, 0)])
TR('c7', [(0, 'scale(1.12)'), (30, 'scale(1.12)'), (36, 'scale(1)')])
TR('g7', [(0, 'none'), (30, 'none'), (36, 'translate(-300px,0)')])
for c in ('s7', 'c7', 'g7'):
    anim('.' + c, c)

# white transition (fade >= .6 s, never a flash) and global dark overlays
G.append('<rect class="mid" x="380" width="840" height="900" fill="url(#gMid)"/><rect y="600" width="1600" height="300" fill="url(#gBot)"/>')
G.append('<rect class="wh" width="1600" height="900" fill="url(#gWh)" opacity="0"/>')
OP('wh', [(0, 0), (13.0, 0), (13.7, 1), (13.95, 1), (14.65, 0)])
anim('.wh', 'wh')

# ---------- origins for CSS transforms (user units) ----------
ORG = {'c1': (1320, 260), 'c2a': (1335, 250), 'c2b': (1320, 280), 'c3': (1468, 500), 'c3b': (1320, 300), 'c4': (1330, 300),
       'c5': (1320, 330), 'c6': (1300, 400), 'c6b': (1400, 220), 'c7': (1380, 330), 'a6': (131.9, 73), 'u6': (1290, 620)}
origin = ''.join(f'.{k}{{transform-origin:{x}px {y}px}}' for k, (x, y) in ORG.items())

USED = ['glyph_its_over', 'glyph_its_begun', 'glyph_test', 'glyph_tren', 'chud_face', 'chud_cry', 'chud_closeup', 'phone_photo',
        'phone_crack', 'vial_test', 'vial_tren', 'demon', 'chud_hand', 'chad_face', 'chad_face_glow', 'chad_head_base', 'chad_head_small',
        'chad_head_lying', 'hneck', 'body_fdb', 'body_fdb_shirt', 'body_mm', 'body_deadlift', 'barbell_down',
        'body_curl', 'veins_curl', 'body_bed', 'bed', 'iv', 'monitor']

# responsive: keep the subject in view on narrower boxes and on a phone
MQ = ('@media (max-aspect-ratio:8/5){.R{transform:translate(215px,30px) scale(.78)}}'
      '@media (max-aspect-ratio:4/3){.R{transform:translate(340px,40px) scale(.62)}}'
      '@media (max-aspect-ratio:3/4){.R{transform:translate(-266px,20px) scale(.8)}.mid{opacity:.6}}'
      '@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
style = (bstyle + '*{animation:36s linear infinite}.vh{fill:none;stroke:#fff1cf;stroke-width:1;stroke-linecap:round}'
         + origin + ''.join(ANIM) + ''.join(CSS) + MQ)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'
       f'<!-- anabolic v3: chud to chad, a 36 s edit -->'
       f'<defs><style>{style}</style>{GR}\n{defs(USED)}</defs>'
       f'<rect width="1600" height="900" fill="#05060a"/>' + ''.join(G) + '</svg>')
out = sys.argv[1] if len(sys.argv) > 1 else 'anabolic.svg'
open(out, 'w').write(svg)
assert '<image' not in svg and '<text' not in svg
for d in DROP:
    assert f'id="{d}"' not in svg
ids = re.findall(r'\bid="([^"]+)"', svg)
assert len(ids) == len(set(ids)), 'duplicate ids'
print(out, len(svg), 'chars')
