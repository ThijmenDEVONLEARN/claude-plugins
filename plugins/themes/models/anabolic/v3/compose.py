# anabolic v3 edit (round 2): merges the A1 character library and the A2 body library into one
# 36 s seamless loop (7 scenes). CSS keyframes on opacity/transform only.
# usage: python3 compose.py [out.svg]
import re, sys
sys.path.insert(0, __import__('os').path.dirname(__file__) or '.')
from pathrel import shrink
SC = '/tmp/claude-0/s/043917509924/scratchpad/'
T = 36.0

# ---------- libraries ----------
chars = open(SC + 'a3-chars/lib.svg').read()
bodies = open(SC + 'a3-bodies/lib.svg').read()
bstyle = re.search(r'<style>(.*?)</style>', bodies, re.S).group(1)
LIBCLS = set(re.findall(r'\.([a-zA-Z][\w-]*)', bstyle))
SY = {}
for src in (chars, bodies):
    for m in re.finditer(r'<symbol id="(\w+)".*?</symbol>', src, re.S):
        SY[m.group(1)] = m.group(0)
# variable defaults once on the root instead of in every var()
VD = dict(re.findall(r'var\((--[\w]+),(#[0-9a-fA-F]+)\)', bstyle))
bstyle = re.sub(r'var\((--[\w]+),#[0-9a-fA-F]+\)', r'var(\1)', bstyle)

# chad skin follows the body CSS variables, so the face, the heads and the bodies share one palette
SKIN = {'#efe6dc': 'var(--sk1)', '#b9a697': 'var(--sk0)', '#6a5850': 'var(--skd)'}
def reskin(s):
    for a, b in SKIN.items():
        s = s.replace(f'"{a}"', f'"{b}"')
    return s
SY['chad_face'] = reskin(SY['chad_face'])
hb = reskin(SY['chad_head_base'])
# the neck/trap flap is open flesh: no stroke on its bottom and outer edges, ink only on the neck sides
hb = hb.replace('<path d="M58 140C62 162 56 178 40 186C26 194 12 198 0 202V220H200V202C188 198 174 194 160 186C144 178 138 162 142 140Z" fill="var(--sk1)" stroke="#0b0d15" stroke-width="3.5"/>',
                '<path d="M58 140C62 162 56 178 40 186C26 194 12 198 0 202V220H200V202C188 198 174 194 160 186C144 178 138 162 142 140Z" fill="var(--sk1)"/>'
                '<path d="M58 140C62 162 56 178 40 186C30 192 22 195 14 197M142 140C138 162 144 178 160 186C170 192 178 195 186 197" fill="none" stroke="#0b0d15" stroke-width="3.5"/>')
assert 'C30 192' in hb
SY['chad_head_base'] = hb
# shirt as its own layer (body underneath stays the same element, so the rip leaves no ghost)
SY['body_fdb_shirt'] = SY['body_fdb_shirt'].replace('<use href="#body_fdb"/>', '')

def defs(ids):
    o = shrink(''.join(re.sub(r'>\s+<', '><', SY[k]) for k in ids))
    # round caps and joins are set once on the root (inherited), not on every symbol
    return o.replace(' stroke-linecap="round" stroke-linejoin="round"', '').replace(' stroke-linejoin="round"', '').replace(' stroke-linecap="round"', '')

# ---------- keyframes (one set per name, properties merged) ----------
KF = {}
def kf(name, prop, pts):
    pts = sorted(pts, key=lambda x: x[0])
    out, last = [], None
    for t, v in pts:
        if last is not None and t <= last:
            # same time twice = hard cut: the old value ends 20 ms early, so the new one holds at t
            pt, pv = out[-1]
            if len(out) > 1 and out[-2][0] >= t - .02:
                t = last + .02
            else:
                out[-1] = (t - .03, pv)
                t = t - .01
        out.append((t, v)); last = t
    if out[0][0] > 0:
        out.insert(0, (0, out[-1][1]))
    if out[-1][0] < T:
        out.append((T, out[-1][1]))
    # drop holds: a point equal to both neighbours adds nothing
    out = [p for i, p in enumerate(out) if i in (0, len(out) - 1) or not (out[i - 1][1] == p[1] == out[i + 1][1])]
    d = KF.setdefault(name, {})
    pcs = [t / T * 100 for t, _ in out]
    prev = -1
    for i, (t, v) in enumerate(out):
        q = round(pcs[i], 1)
        near = [pcs[j] for j in (i - 1, i + 1) if 0 <= j < len(pcs)]
        if any(abs(x - pcs[i]) < .3 for x in near):
            q = round(pcs[i], 2)
        if i and q <= prev:
            q = round(prev + .01, 2)  # never let a hard cut collapse onto its neighbour
        prev = q
        d.setdefault(('%g' % q) + '%', []).append(f'{prop}:{v}')
def OP(n, pts): kf(n, 'opacity', pts)
def TR(n, pts): kf(n, 'transform', pts)
def css_kf():
    o = []
    for n, d in KF.items():
        # an end keyframe equal to the base value (transform none) is implied
        for p in ('0%', '100%'):
            if p in d:
                d[p] = [x for x in d[p] if x != 'transform:none']
                if not d[p]:
                    del d[p]
        o.append(f'@keyframes {n}{{' + ''.join(f'{p}{{{";".join(v)}}}' for p, v in sorted(d.items(), key=lambda x: float(x[0][:-1]))) + '}')
    return ''.join(o)

# ---------- placement ----------
VB = {k: tuple(map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', v).groups())) for k, v in SY.items() if 'viewBox' in v[:120]}
def U(i, x=0, y=0, s=1, extra=''):
    w, h = VB[i]
    xy = (f' x="{x:g}"' if x else '') + (f' y="{y:g}"' if y else '')
    return f'<use href="#{i}"{xy} width="{w*s:g}" height="{h*s:g}"{extra}/>'
def head(nb, k, dy=0, rot=0, h='chad_head_small'):
    """head neck-to-trap point (100,186) onto the body neck base; drawn over the body (open flesh at the bottom)."""
    x, y = nb[0] - 100 * k, nb[1] - 186 * k + dy
    tr = f' transform="rotate({rot} {nb[0]} {nb[1]})"' if rot else ''
    return f'<use href="#{h}" x="{x:.1f}" y="{y:.1f}" width="{200*k:.1f}" height="{220*k:.1f}"{tr}/>'
def G_(tr, inner, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<g{c} transform="{tr}">{inner}</g>'

CHAD = '--sk1:#eac29c;--sk0:#a96f52;--skd:#6b4234;--rim:#ffcf7a'
WARD = '--sk1:#dfe6e2;--sk0:#8e9b96;--skd:#5a6662;--rim:#fff;--vein:#4f5d58;--veinhi:#f4f8f6'

GR = ('<radialGradient id="gRoom"><stop offset="0" stop-color="#2a3a5c" stop-opacity=".9"/><stop offset="1" stop-color="#2a3a5c" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gPh"><stop offset="0" stop-color="#d8ecff" stop-opacity=".5"/><stop offset=".45" stop-color="#6d8fd0" stop-opacity=".22"/><stop offset="1" stop-color="#2a3a5c" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gAmb"><stop offset="0" stop-color="#ffb347" stop-opacity=".75"/><stop offset=".4" stop-color="#d8342c" stop-opacity=".25"/><stop offset="1" stop-color="#d8342c" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gVio"><stop offset="0" stop-color="#3a1670" stop-opacity=".95"/><stop offset="1" stop-color="#0a0612" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gEye"><stop offset="0" stop-color="#effcff"/><stop offset=".25" stop-color="#7fd8ff" stop-opacity=".85"/><stop offset="1" stop-color="#7fd8ff" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gIce"><stop offset="0" stop-color="#dff6ff" stop-opacity=".55"/><stop offset=".5" stop-color="#7fd8ff" stop-opacity=".16"/><stop offset="1" stop-color="#7fd8ff" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gGym"><stop offset="0" stop-color="#ff9a3c" stop-opacity=".42"/><stop offset=".55" stop-color="#b3121b" stop-opacity=".2"/><stop offset="1" stop-color="#b3121b" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gWard"><stop offset="0" stop-color="#cfe8de" stop-opacity=".45"/><stop offset="1" stop-color="#22403a" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="gWh"><stop offset=".55" stop-color="#fff"/><stop offset=".8" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      '<linearGradient id="gSpot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1d6" stop-opacity=".34"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></linearGradient>'
      '<linearGradient id="gSw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff6e0" stop-opacity="0"/><stop offset=".5" stop-color="#fff6e0" stop-opacity=".5"/><stop offset="1" stop-color="#fff6e0" stop-opacity="0"/></linearGradient>'
      '<linearGradient id="gBot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".92"/></linearGradient>'
      '<linearGradient id="gMid" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".3" stop-color="#000" stop-opacity=".5"/><stop offset=".7" stop-color="#000" stop-opacity=".5"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
      '<filter id="fB" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter>'
      '<clipPath id="cFdb"><use href="#body_fdb-s"/></clipPath><clipPath id="cMm"><use href="#body_mm-s"/></clipPath>'
      '<linearGradient id="gMk" x1="1050" x2="1150" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#05060a"/><stop offset="1" stop-color="#05060a" stop-opacity="0"/></linearGradient>'
      '<clipPath id="cScr"><rect x="9" y="8" width="66" height="50" rx="3"/></clipPath>')

def hexa(m):
    c, o = m.group(1), float(m.group(2))
    if len(c) == 4: c = '#' + ''.join(ch * 2 for ch in c[1:])
    return f'stop-color="{c}{round(o * 255):02x}"'
GR = re.sub(r'stop-color="(#[0-9a-f]+)" stop-opacity="([\d.]+)"', hexa, GR)  # 8-digit hex instead of stop-opacity
G = []
def sc(cls, inner, op=0):
    G.append(f'<g class="{cls}"' + (' opacity="0"' if op == 0 else '') + f'>{inner}</g>')
def hid(cls, inner):
    return f'<g class="{cls}" opacity="0">{inner}</g>'
def g(cls, inner):
    return f'<g class="{cls}">{inner}</g>'
def blurcopy(cls, inner):
    """fixed blurred copy of the INCOMING shot, faded out on top of it (blur on the cut, no ghost of the old shot)."""
    return f'<g class="{cls}" opacity="0" filter="url(#fB)">{inner}</g>'
def blurpts(t):
    return [(0, 0), (t, 0), (t, .75), (t + .32, 0)]
ORG = {}
SHORT = {}  # classes with their own short looping animation

def caption(cls, glyph, x, y, s, t0, t1):
    w, h = VB[glyph]; w *= s; h *= s
    u = lambda c, e='': f'<use href="#{glyph}" x="{x}" y="{y}" width="{w:g}" height="{h:g}" fill="{c}"{e}/>'
    G.append(f'<g class="R"><g class="{cls}" opacity="0"><g transform="translate(-2.5 .5)">{u("#ff2a3c")}</g><g transform="translate(2.5 -.5)">{u("#22e6ff")}</g>'
             + u('#f4f1ee', ' stroke="#0a0c14" stroke-width="2"') + '</g></g>')
    OP(cls, [(0, 0), (t0, 0), (t0 + .1, .85), (t1 - .2, .85), (t1, 0)])

def shot(t0, t1, fin=0, fout=0):
    p = [(0, 0)]
    p += [(t0, 0), (t0 + fin, 1)] if fin else [(t0, 0), (t0, 1)]
    p += [(t1 - fout, 1), (t1, 0)] if fout else [(t1, 1), (t1, 0)]
    return p
def push(n, t0, t1, a, b, extra=None, punch=0):
    """camera on a shot: punch (scale +punch in .25 s) then a slow push a->b; reset after the shot."""
    A = 'none' if a == 1 else f'scale({a})'
    p = [(0, A), (t0, A)]
    if punch:
        p.append((t0 + .25, f'scale({a+punch:g})'))
    p += [(t1, f'scale({b})'), (t1 + .01, A)]
    TR(n, extra or p)

# ======================= 1 HUIL 0-5 =======================
window = ('<g class="wn" opacity=".55"><rect x="150" y="80" width="250" height="250" fill="#16203a" stroke="#0a0c14" stroke-width="6"/>'
          '<rect x="162" y="92" width="226" height="226" fill="#22345a"/><circle cx="330" cy="150" r="26" fill="#b9cbe8" opacity=".5"/>'
          '<path d="M162 270L200 252L236 262L280 236L320 250L388 228V318H162Z" fill="#101829"/>'
          '<path d="M275 92V318M162 205H388" stroke="#0a0c14" stroke-width="6"/></g>')
blanket = ('<g class="bk"><path d="M1040 900V600C1110 560 1200 548 1290 556C1380 564 1470 548 1600 520V900Z" fill="#141c30" stroke="#0a0c14" stroke-width="5"/>'
           '<path d="M1120 600C1180 620 1220 660 1240 720M1330 580C1350 640 1400 690 1460 720M1480 560C1500 600 1540 630 1600 640" fill="none" stroke="#2a3a5c" stroke-width="3" stroke-linecap="round"/></g>')
DROP = 'M0 0Q-5 9 0 13Q5 9 0 0Z'
def tears(pts, cls):
    return ''.join(f'<g transform="translate({x} {y})"><g class="{cls} {cls}{i}" opacity="0"><path d="{DROP}" fill="#a9dcff" stroke="#0a0c14" stroke-width="1.5"/></g></g>'
                   for i, (x, y) in enumerate(pts))
sc('sc1', window + '<g class="R"><ellipse cx="1320" cy="330" rx="420" ry="380" fill="url(#gRoom)"/>'
   '<g class="c1"><g class="ph1"><ellipse cx="1320" cy="470" rx="150" ry="120" fill="url(#gPh)"/></g>'
   + U('chud_cry', 1110, 110) + tears([(1262, 384), (1378, 384)], 'td') + '</g>' + blanket + '</g>')
OP('sc1', [(0, 0), (.6, 1), (5.0, 1), (5.0, 0)])
TR('c1', [(0, 'none'), (5, 'translate(-6px,4px) scale(1.09)')]); ORG['c1'] = (1320, 260)
TR('wn', [(0, 'none'), (5, 'translate(10px,0)')])
TR('bk', [(0, 'none'), (5, 'translate(-14px,6px)')])
OP('ph1', [(0, .6), (1.5, 1), (3, .65), (4.5, 1), (5, .9)])
SHORT['td'] = 'td 1.3s ease-in infinite'

# ======================= 2 FOTO 5-8 =======================
closeup = U('chud_closeup', 1100, 100, 1.1)
phone = (f'<ellipse cx="1335" cy="330" rx="330" ry="360" fill="url(#gPh)"/>'
         f'<g class="c2a"><g class="k2">{U("phone_photo", 1180, 40, 1.55)}' + hid('x2', U('phone_crack', 1180, 40, 1.55)) + '</g></g>')
sc('sc2', '<g class="R">' + g('p2a', phone)
   + hid('p2b', '<ellipse cx="1320" cy="320" rx="360" ry="340" fill="url(#gRoom)"/>' + g('c2b', closeup + tears([(1243, 456), (1397, 456)], 'td')))
   + blurcopy('z2', closeup) + '</g>')
OP('sc2', shot(5.0, 8.0))
OP('p2a', [(0, 1), (7.0, 1), (7.0, 0)])
OP('p2b', [(0, 0), (7.0, 0), (7.0, 1)])
OP('z2', blurpts(7.0))
OP('x2', [(0, 0), (6.2, 0), (6.2, 1), (7.1, 1), (7.1, 0)])
push('c2a', 5.0, 7.0, 1, 1.12, punch=.07); ORG['c2a'] = (1335, 250)
push('c2b', 7.0, 8.0, 1, 1.13, punch=.08); ORG['c2b'] = (1320, 280)
TR('k2', [(0, 'none'), (6.2, 'translate(3px,-2px)'), (6.53, 'translate(-3px,2px)'), (6.86, 'none')])  # step-end: 3 steps in 1 s
caption('cap1', 'glyph_its_over', 1170, 26, .8, 7.05, 7.9)

# demon: a bg-coloured fade rect (not a mask; mask cost ~25 fps) keeps x<1050 clear
# ======================= 3 AANBOD 8-13.9 =======================
DX, DY = 980, 110
VT = U('vial_test', DX + 440, DY + 317, .75); VR = U('vial_tren', DX + 474, DY + 313, .75)
claw = U('demon_claw_front', DX, DY)
hand = U('chud_hand', DX + 470, DY + 250, .5)
demon = (f'<ellipse cx="{DX+300}" cy="{DY+330}" rx="420" ry="380" fill="url(#gVio)"/>'
         + g('d3', U('demon', DX, DY))
         + g('v3', f'<ellipse cx="{DX+487}" cy="{DY+370}" rx="150" ry="130" fill="url(#gAmb)"/>')
         + g('t3', VT + VR + g('h3', hand)) + claw)
lit = ('<ellipse cx="1320" cy="320" rx="360" ry="340" fill="url(#gVio)"/>' + closeup
       + g('v3b', U('chud_amber_light', 1122, 93.4, 1.32) + '<ellipse cx="1240" cy="600" rx="260" ry="200" fill="url(#gAmb)"/>'))
sc('sc3', '<g class="R">' + g('p3a', g('c3', demon) + '<rect x="-400" width="1550" height="900" fill="url(#gMk)"/>') + hid('p3b', g('c3b', lit)) + '</g>')
OP('sc3', shot(8.0, 13.9))
OP('p3a', [(0, 1), (12.0, 1), (12.0, 0)])
OP('p3b', [(0, 0), (12.0, 0), (12.0, 1)])
# demon crawls out of the dark (one merged keyframe set), dims in the close-up so the centre stays quiet
kf('d3', 'opacity', [(0, 0), (8.0, 0), (9.2, 1), (12.0, 1), (12.01, 0)])
TR('d3', [(0, 'translate(-70px,20px)'), (8.0, 'translate(-70px,20px)'), (9.6, 'none'), (36, 'none')])
TR('c3', [(0, 'none'), (8.0, 'none'), (10.2, 'scale(1.06)'), (10.2, 'translate(-80px,-20px) scale(1.5)'), (10.45, 'translate(-80px,-20px) scale(1.57)'),
          (12.0, 'translate(-84px,-20px) scale(1.63)'), (12.01, 'none')]); ORG['c3'] = (DX + 470, DY + 400)
OP('v3', [(0, .5), (8, .5), (9.2, 1), (10.4, .55), (11.6, 1), (12, .8)])
OP('v3b', [(0, .5), (12.0, .5), (12.6, 1), (13.2, .6), (13.9, 1)])
TR('h3', [(0, 'translate(220px,-30px)'), (10.35, 'translate(220px,-30px)'), (11.2, 'none')])
TR('t3', [(0, 'none'), (11.5, 'none'), (12.0, 'translate(46px,-40px)'), (12.01, 'none')])
push('c3b', 12.0, 13.9, 1, 1.1, punch=.06); ORG['c3b'] = (1320, 300)

# ======================= 4 TRANSFORMATIE 13-16.4: white bloom from the right =======================
face = ('<ellipse cx="1340" cy="300" rx="360" ry="360" fill="url(#gIce)"/>'
        + g('c4', U('chad_face', 1120, 90, 1.05) + hid('e4', '<circle cx="1355" cy="315" r="36" fill="url(#gEye)"/><circle cx="1276" cy="314" r="20" fill="url(#gEye)"/><path d="M1315 315h84m-104-1h40" stroke="#effcff" stroke-width="1.7" opacity=".9"/>')))
sc('sc4', f'<g class="R" style="{CHAD}">{face}</g>')
OP('sc4', shot(13.9, 16.4))
TR('c4', [(0, 'scale(1.25)'), (13.9, 'scale(1.25)'), (15.0, 'scale(1)'), (16.4, 'scale(1.05)')]); ORG['c4'] = (1330, 300)
OP('e4', [(0, 0), (15.0, 0), (15.3, 1), (16.4, 1), (16.4, 0)])
caption('cap2', 'glyph_its_begun', 1140, 26, .72, 15.0, 16.3)

# ======================= 5 POSE 16.4-24 =======================
FDB = (67.9, 40.5); MM = (66.7, 27.7)
def podium(w, y):
    return (f'<path d="M-12 {y}H{w+12}V{y+40}H-12Z" fill="#0f0c0c"/><ellipse cx="{w/2}" cy="{y}" rx="{w/2+12}" ry="7" fill="#1d1616" stroke="#ffcf7a" stroke-width=".8"/>')
def sweep(clip, h, cls):
    return f'<g clip-path="url(#{clip})"><g class="{cls}"><rect x="-60" y="-10" width="45" height="{h+20}" fill="url(#gSw)" transform="skewX(-18)"/></g></g>'
spot = ('<path d="M1250 0H1390L1600 720H1040Z" fill="url(#gSpot)"/>'
        '<g class="du"><circle cx="1210" cy="200" r="2" fill="#ffe7b8"/><circle cx="1440" cy="150" r="1.6" fill="#ffe7b8"/>'
        '<circle cx="1330" cy="420" r="2.2" fill="#ffe7b8"/><circle cx="1500" cy="330" r="1.4" fill="#ffe7b8"/><circle cx="1180" cy="520" r="1.8" fill="#ffe7b8"/></g>')
# shreds: centre of each piece in the 80x40 sheet, and where it starts on the shirt (body units)
SHR = [((13, 13), (36, 44)), ((34, 22), (68, 64)), ((57, 12), (100, 44)), ((70, 31), (90, 84))]
shreds = ''.join(f'<g class="sr{i}"><use href="#shred{i}" x="{bx-cx}" y="{by-cy}" width="80" height="40"/></g>'
                 for i, ((cx, cy), (bx, by)) in enumerate(SHR))
fdb = (podium(135.4, 151) + U('body_fdb') + head(FDB, .24, 2) + hid('v5', '<use href="#body_fdb-v" class="vh"/>')
       + g('st5', U('body_fdb_shirt')) + hid('sh5', shreds) + sweep('cFdb', 151.4, 'w5a'))
mm = (podium(130.5, 155) + U('body_mm') + head(MM, .24, 3) + g('v5b', '<use href="#body_mm-v" class="vh"/>') + sweep('cMm', 155.7, 'w5b'))
FT, MT = 'translate(1112 128) scale(2.9)', 'translate(1120 158) scale(2.9)'
sc('sc5', f'<g class="R" style="{CHAD}"><ellipse cx="1320" cy="360" rx="380" ry="420" fill="url(#gGym)" opacity=".6"/>{spot}'
   + g('c5', g('k5', g('p5a', G_(FT, fdb)) + hid('p5c', G_(MT, mm)))) + blurcopy('z5', G_(MT, U('body_mm') + head(MM, .24, 3))) + '</g>', op=1)
OP('sc5', [(0, 0), (16.4, 0), (16.4, 1), (24.0, 1), (24.0, 0), (36, 0)])
OP('p5a', [(0, 1), (20.6, 1), (20.6, 0), (35.99, 0), (36, 1)])
OP('p5c', [(0, 0), (20.6, 0), (20.6, 1), (24, 1), (24.01, 0)])
OP('z5', blurpts(20.6))
# the rip: shirt goes at 19.0, four shreds fly out over .8 s
OP('st5', [(0, 1), (19.0, 1), (19.0, 0), (35.99, 0), (36, 1)])
OP('sh5', [(0, 0), (19.0, 0), (19.0, 1), (19.5, 1), (19.8, 0)])
for i, (dx, dy, r) in enumerate([(-60, -30, -160), (-10, 70, 120), (60, -34, 170), (55, 40, -140)]):
    TR(f'sr{i}', [(0, 'none'), (19.0, 'none'), (19.8, f'translate({dx}px,{dy}px) rotate({r}deg)'), (19.81, 'none')])
    ORG[f'sr{i}'] = SHR[i][1]
OP('v5', [(0, 0), (19.1, 0), (19.6, 1), (20.1, .4), (20.6, 1)])
OP('v5b', [(0, .4), (20.6, .4), (21.3, 1), (22.0, .35), (22.7, 1), (23.4, .35), (24, .9)])
# camera: slow push with a drift (orbit feel), punch on the rip and on the most-muscular cut
TR('c5', [(0, 'none'), (16.4, 'none'), (16.65, 'scale(1.04)'), (19.0, 'translate(-10px,0) scale(1.07)'), (19.25, 'translate(-10px,0) scale(1.12)'),
          (20.6, 'translate(-14px,0) scale(1.14)'), (20.6, 'none'), (20.85, 'scale(1.05)'), (24, 'translate(12px,0) scale(1.1)'), (24.01, 'none')])
ORG['c5'] = (1320, 330)
TR('k5', [(0, 'none'), (19.0, 'translate(0,3px)'), (19.33, 'translate(2px,-2px)'), (19.66, 'none'), (20.6, 'translate(0,3px)'), (20.93, 'translate(-2px,-2px)'), (21.26, 'none')])
TR('w5a', [(0, 'none'), (17.4, 'none'), (18.8, 'translate(210px,0)'), (18.81, 'none'), (19.3, 'none'), (20.5, 'translate(210px,0)'), (20.51, 'none')])
TR('w5b', [(0, 'none'), (21.6, 'none'), (23.2, 'translate(210px,0)'), (23.21, 'none')])
TR('du', [(0, 'none'), (16.4, 'none'), (24, 'translate(-30px,70px)'), (24.01, 'none')])

# ======================= 6 LIFT 24-30 =======================
DL, DLU = (57.6, 32.9), (66.2, 13.0)
BCU = (61.8, 59.7)
floor = '<ellipse cx="65" cy="107" rx="70" ry="5" fill="#000" opacity=".55"/>'
dl_down = U('barbell_down') + U('body_deadlift') + head(DL, .11, 1, -12)
dl_up = U('body_deadlift_up') + head(DLU, .11, 1) + g('bb6', U('barbell_up'))
DT = 'translate(1045 150) scale(4.3)'
curl = (U('curl_upper') + hid('v6a', '<use href="#curl_upper-v" class="vh"/>')
        + g('a6', U('curl_forearm') + hid('v6', '<use href="#curl_forearm-v" class="vh"/>')))
CT = 'translate(1150 10) scale(2.5)'
sc('sc6', f'<g class="R" style="{CHAD}"><ellipse cx="1340" cy="380" rx="420" ry="420" fill="url(#gGym)"/>'
   + g('p6a', g('c6', G_(DT, floor + g('d6', dl_down) + hid('u6', dl_up))))
   + hid('p6b', g('c6b', G_(CT, curl))) + blurcopy('z6', G_(CT, U('curl_upper') + U('curl_forearm'))) + '</g>')
OP('sc6', shot(24.0, 30.0, fout=.4))
OP('p6a', [(0, 1), (27.4, 1), (27.4, 0)])
OP('p6b', [(0, 0), (27.4, 0), (27.4, 1)])
OP('z6', blurpts(27.4))
# two reps: dip .3 s, rise .7 s (bottom pose lifts and hands over to the lockout), hold with the bar bending, lower
R1, R2 = 24.3, 25.95
def rep_pts(down):
    p = [(0, (1 if down else 0, 'none'))]
    for r in (R1, R2):
        p += [(r, (1 if down else 0, 'none' if down else 'translate(0,9px)')), (r + .3, (1 if down else 0, 'translate(0,2px)' if down else 'translate(0,9px)')),
              (r + .55, (1 if down else 0, 'translate(0,-6px)' if down else 'translate(0,7px)')),
              (r + .7, (0 if down else 1, 'translate(0,-8px)' if down else 'translate(0,3px)')), (r + 1.0, (0 if down else 1, 'none')),
              (r + 1.35, (0 if down else 1, 'none')), (r + 1.5, (1 if down else 0, 'none'))]
    return p
for n, dn in (('d6', True), ('u6', False)):
    pts = rep_pts(dn)
    OP(n, [(t, v[0]) for t, v in pts if t <= 27.4] + [(27.4, 1 if dn else 0)])
    TR(n, [(t, v[1]) for t, v in pts if t <= 27.4])
# the bar bends at the top of each rep
TR('bb6', [(0, 'none'), (R1 + .7, 'none'), (R1 + 1.0, 'scale(1,1.06)'), (R1 + 1.35, 'none'), (R2 + .7, 'none'), (R2 + 1.0, 'scale(1,1.06)'), (R2 + 1.45, 'none')])
ORG['bb6'] = BCU
TR('c6', [(0, 'none'), (24.0, 'none'), (24.25, 'scale(1.05)'), (R1 + 1.0, 'scale(1.06)'), (R1 + 1.2, 'scale(1.1)'), (R2 + 1.0, 'scale(1.1)'), (R2 + 1.2, 'scale(1.14)'), (27.4, 'scale(1.15)'), (27.41, 'none')])
ORG['c6'] = (1310, 420)
push('c6b', 27.4, 30.4, 1, 1.08, punch=.06); ORG['c6b'] = (1300, 250)
# curl: 2 reps, 0 -> -100 deg about the elbow, vein pulse at the top
CU = [(27.4, 0), (28.05, -100), (28.35, -100), (28.95, -5), (29.55, -100), (30.0, -100)]
TR('a6', [(0, 'none')] + [(t, f'rotate({a}deg)') for t, a in CU] + [(30.4, 'none')])
ORG['a6'] = (51, 123.9)
OP('v6', [(0, 0), (27.4, 0), (28.05, .3), (28.2, 1), (28.6, .2), (29.55, .3), (29.7, 1), (30.4, .6)])
OP('v6a', [(0, 0), (27.4, 0), (28.05, .3), (28.2, 1), (28.6, .2), (29.55, .3), (29.7, 1), (30.4, .6)])

# ======================= 7 ZIEKENHUIS 30-36 =======================
BB = (131.4, 71.7)
# ECG: beats further and further apart, flat from about 34 s (scroll 40 units/s, enters at the right edge x=75)
V = 60
beats = [29.6, 30.2, 30.9, 31.8, 32.9]  # the last beat leaves the screen just before 34 s
d = 'M9 38'
for te in beats:
    x = 75 + V * (te - 30)
    d += f'H{x:g}l2-3 2 4 2-14 2 18 2-7 2 0'
d += f'H{75 + V * 6:g}'
ecg = f'<g clip-path="url(#cScr)"><g class="g7"><path d="{d}" fill="none" stroke="#4be08a" stroke-width="1.4" stroke-linejoin="round"/></g></g>'
bed = U('bed') + g('b7', U('body_bed') + head(BB, .2, 2, 0, 'chad_head_lying')) + U('iv')
BT = 'translate(1090 66) scale(2.05)'
ORG['b7'] = (131.4, 150)
sc('sc7', f'<g class="R" style="{WARD}"><ellipse cx="1330" cy="340" rx="400" ry="400" fill="url(#gWard)"/>'
   + g('c7', G_(BT, bed) + G_('translate(1430 30) scale(1.1)', U('monitor') + ecg)) + '</g>')
OP('sc7', [(0, 0), (30.0, 0), (30.4, 1), (34.6, 1), (35.8, 0)])
TR('c7', [(0, 'scale(1.1)'), (30, 'scale(1.1) rotate(-1.5deg)'), (36, 'none')]); ORG['c7'] = (1330, 330)
TR('g7', [(0, 'none'), (30, 'none'), (36, f'translate({-V*6}px,0)')])
TR('b7', [(0, 'none'), (30, 'none'), (31.6, 'scale(1.012,1.02)'), (33.2, 'none'), (35, 'scale(1.008,1.012)'), (36, 'none')])

# ======================= white bloom (from the right) and global dark overlays =======================
G.append('<rect class="mid" x="380" width="840" height="900" fill="url(#gMid)"/><rect y="600" width="1600" height="300" fill="url(#gBot)"/>')
G.append('<g class="R"><ellipse class="wh" cx="1480" cy="300" rx="420" ry="440" fill="url(#gWh)" opacity="0"/></g>')
OP('wh', [(0, 0), (13.0, 0), (13.7, 1), (14.3, 1), (15.0, 0)])

# ---------- CSS ----------
for c in KF:
    assert c not in LIBCLS, c  # no clash with the body library classes
CAM = ['c1', 'c2a', 'c2b', 'c3b', 'c4', 'c5', 'c6', 'c6b', 'c7']
for k in CAM: ORG.pop(k, None)
origin = ','.join('.' + k for k in CAM) + '{transform-box:fill-box;transform-origin:center}' + ''.join(f'.{k}{{transform-origin:{x:g}px {y:g}px}}' for k, (x, y) in ORG.items())
names = ''.join(f'.{n}{{animation-name:{n}}}' for n in KF)
short = ''.join(f'.{k}{{animation:{v}}}' for k, v in SHORT.items()) + '.td1{animation-delay:-.65s}@keyframes td{0%{opacity:0;transform:none}15%{opacity:1}100%{opacity:0;transform:translateY(70px)}}'
MQ = ('@media (max-aspect-ratio:8/5){.R{transform:translate(215px,30px) scale(.78)}}'
      '@media (max-aspect-ratio:4/3){.R{transform:translate(340px,40px) scale(.62)}}'
      '@media (max-aspect-ratio:3/4){.R{transform:translate(-266px,20px) scale(.8)}.mid{opacity:.6}}'
      '@media (min-aspect-ratio:2/1){.R{transform:translate(232px,112px) scale(.85)}}'
      '@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
style = ('svg{stroke-linecap:round;stroke-linejoin:round;' + ';'.join(f'{k}:{v}' for k, v in VD.items()) + ';--skd:#6b4234}' + bstyle
         + '*{animation:36s linear infinite}.k2,.k5{animation-timing-function:step-end}.vh{fill:none;stroke:#ffe2c4;stroke-width:.8;stroke-linecap:round}'
         + origin + names + short + css_kf() + MQ)

USED = ['glyph_its_over', 'glyph_its_begun', 'glyph_test', 'glyph_tren', 'chud_face', 'chud_cry', 'chud_closeup', 'chud_amber_light',
        'phone_photo', 'phone_crack', 'vial_test', 'vial_tren', 'demon', 'demon_claw_front', 'chud_hand', 'chad_face',
        'chad_head_base', 'chad_head_small', 'chad_head_lying', 'body_fdb', 'body_fdb_shirt', 'shirt_shreds', 'body_mm',
        'body_deadlift', 'barbell_down', 'body_deadlift_up', 'barbell_up', 'curl_upper', 'curl_forearm', 'body_bed', 'bed', 'iv', 'monitor']
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'
       f'<defs><style>{style}</style>{GR}{defs(USED)}</defs>'
       '<rect width="1600" height="900" fill="#05060a"/>' + ''.join(G) + '</svg>')
out = sys.argv[1] if len(sys.argv) > 1 else 'anabolic.svg'
open(out, 'w').write(svg)
assert '<image' not in svg and '<text' not in svg
ids = re.findall(r'\bid="([^"]+)"', svg)
assert len(ids) == len(set(ids)), 'duplicate ids'
assert not re.search(r'<use [^>]*href="#(?!body_fdb-s|body_mm-s|body_fdb-v|body_mm-v|curl_\w+-v|shred\d)[^"]*"(?![^>]*width=)[^>]*>', svg.split('</defs>')[1]), 'use without size'
print(out, len(svg), 'chars; css', len(style))
