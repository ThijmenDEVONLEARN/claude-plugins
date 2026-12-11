# anabolic v3 edit (round 3): merges the A1 character library and the A2 body library into one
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
bstyle = re.sub(r';?stroke-line(cap|join):round', '', bstyle).replace('{;', '{')  # round caps/joins inherit from the root
bstyle = bstyle.replace('.tl1,.tl2,.tl3{', '.tl1{').replace('.ts1{fill:var(--shirthi,#2c2933)}', '').replace('.ts1{fill:var(--shirthi)}', '')  # unused classes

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
                '<path d="M58 140C62 162 56 178 40 186C26 194 12 198 0 202C40 216 160 216 200 202C188 198 174 194 160 186C144 178 138 162 142 140Z" fill="var(--sk1)"/>'
                '<path d="M58 140C62 162 56 178 40 186C30 192 22 195 14 197M142 140C138 162 144 178 160 186C170 192 178 195 186 197" fill="none" stroke="#0b0d15" stroke-width="3.5"/>')
assert 'C30 192' in hb
SY['chad_head_base'] = hb
# round 4: no straight light edges on the shoulders: the head flap ends in a curve and the neck caps taper to points
for k, old, new in (('neck_mm', 'M22.6 34.8H111.7V43Q67.2 50.8 22.6 43z', 'M22.6 34.8Q67.2 33 111.7 34.8Q67.2 54 22.6 34.8z'),
                    ('neck_fdb', 'M29 46.6H106.4V53.8Q67.7 60.6 29 53.8z', 'M29 46.6Q67.7 45 106.4 46.6Q67.7 64 29 46.6z')):
    assert old in SY[k], k
    SY[k] = SY[k].replace(old, new)
# shirt as its own layer (body underneath stays the same element, so the rip leaves no ghost)
SY['body_fdb_shirt'] = SY['body_fdb_shirt'].replace('<use href="#body_fdb"/>', '')

def defs(ids):
    o = shrink(''.join(re.sub(r'>\s+<', '><', SY[k]) for k in ids))
    # round caps and joins are set once on the root (inherited), not on every symbol
    o = o.replace(' fill-rule="evenodd"', '')  # set once per body scene in CSS (.sc5-.sc7)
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
    # transforms: 0%/100% are left implied (none); every transform is scene-local, so its value outside the scene is never seen
    if out[0][0] > 0 and prop != 'transform':
        out.insert(0, (0, out[-1][1]))
    if out[-1][0] < T and prop != 'transform':
        out.append((T, out[-1][1]))
    # drop holds: a point equal to both neighbours adds nothing
    out = [p for i, p in enumerate(out) if i in (0, len(out) - 1) or not (out[i - 1][1] == p[1] == out[i + 1][1])]
    def mini(v):
        v = v if isinstance(v, str) else '%g' % v
        v = re.sub(r'(?<![\d.])0\.', '.', v).replace('-0deg', '0deg').replace('translate(0px,0px) rotate(0deg)', 'none')
        return re.sub(r'translate\(([-\d.]+px),0\)', r'translate(\1)', v)
    out = [(t, mini(v)) for t, v in out]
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
def css_kf(BODY):
    o = []
    for n, d in KF.items():
        # an end keyframe equal to the base value (transform none) is implied
        # an end keyframe equal to the element's own opacity (opacity="0" attribute or the default 1) is implied too
        base = 'opacity:0' if re.search(f'class="{n}"[^>]* opacity="0"', BODY) else 'opacity:1'
        for p in ('0%', '100%'):
            if p in d:
                d[p] = [x for x in d[p] if x not in ('transform:none', base)]
                if not d[p]:
                    del d[p]
        o.append(f'@keyframes {n}{{' + ''.join(f'{p}{{{";".join(v)}}}' for p, v in sorted(d.items(), key=lambda x: float(x[0][:-1]))) + '}')
    return ''.join(o)

# ---------- placement ----------
VB = {k: tuple(map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', v).groups())) for k, v in SY.items() if 'viewBox' in v[:120]}
def U(i, x=0, y=0, s=1, extra=''):
    w, h = VB[i]
    r = lambda v: '%g' % round(v, 2)
    xy = (f' x="{r(x)}"' if x else '') + (f' y="{r(y)}"' if y else '')
    return f'<use href="#{i}"{xy} width="{r(w*s)}" height="{r(h*s)}"{extra}/>'
def G_(tr, inner, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<g{c} transform="{tr}">{inner}</g>'

CHAD = '--sk1:#eac29c;--sk0:#a96f52;--rim:#ffcf7a'  # --skd is the root default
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
      '<radialGradient id="gNf"><stop offset=".4" stop-color="#05060a"/><stop offset="1" stop-color="#05060a" stop-opacity="0"/></radialGradient>'
      '<linearGradient id="gCr" x1="36" x2="59" gradientUnits="userSpaceOnUse"><stop stop-color="#05060a" stop-opacity="0"/><stop offset="1" stop-color="#05060a"/></linearGradient>'
      '<linearGradient id="gCt" x2="0" y1="18" y2="0" gradientUnits="userSpaceOnUse"><stop stop-color="#05060a" stop-opacity="0"/><stop offset="1" stop-color="#05060a"/></linearGradient>'
      '<path id="tD" d="M0 0Q-11 20 0 29Q11 20 0 0Z" fill="#a9dcff" stroke="#0a0c14" stroke-width="2"/>'
      '<clipPath id="cScr"><rect x="9" y="8" width="66" height="50" rx="3"/></clipPath>')

def hexa(m):
    c, o = m.group(1), float(m.group(2))
    if len(c) == 4: c = '#' + ''.join(ch * 2 for ch in c[1:])
    return f'stop-color="{c}{round(o * 255):02x}"'
GR = re.sub(r'stop-color="(#[0-9a-f]+)" stop-opacity="([\d.]+)"', hexa, GR)  # 8-digit hex instead of stop-opacity
# SVG defaults: stop offset 0, gradient x1/y1 0, x2 100%, y2 0
GR = GR.replace(' offset="0"', '').replace(' x1="0" y1="0" x2="1" y2="0"', '').replace(' x1="0" y1="0"', '')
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

CAPD = []
GR_EXTRA = []
def caption(cls, glyph, x, y, s, t0, t1):
    w, h = VB[glyph]; w *= s; h *= s
    # the placed glyph is defined once; the red/cyan split copies reference it (fill inherits through the use)
    CAPD.append(f'<use id="q{cls}" href="#{glyph}" x="{x}" y="{y}" width="{w:g}" height="{h:g}"/>')
    u = lambda c, e='': f'<use href="#q{cls}" fill="{c}"{e}/>'
    G.append(f'<g class="R"><g class="{cls}" opacity="0">{u("#ff2a3c", " x=\"-2.5\" y=\".5\"")}{u("#22e6ff", " x=\"2.5\" y=\"-.5\"")}'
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
def tears(pts, cls):
    return ''.join(f'<g class="{cls}{" td1" * i}"><use href="#tD" x="{x}" y="{y}"/></g>' for x, y in pts for i in (0, 1))
sc('sc1', window + '<g class="R"><ellipse cx="1320" cy="330" rx="420" ry="380" fill="url(#gRoom)"/>'
   '<g class="c1"><g class="ph1"><ellipse cx="1320" cy="470" rx="150" ry="120" fill="url(#gPh)"/></g>'
   + U('chud_cry', 1110, 110) + tears([(1262, 384), (1378, 384)], 'td') + '</g>' + blanket + '</g>')
OP('sc1', [(0, 0), (.6, 1), (5.0, 1), (5.0, 0)])
TR('c1', [(0, 'none'), (5, 'translate(-8px,6px) scale(1.16)')]); ORG['c1'] = (1320, 260)
TR('wn', [(0, 'none'), (5, 'translate(10px,0)')])
TR('bk', [(0, 'none'), (5, 'translate(-14px,6px)')])
OP('ph1', [(0, .7), (1.2, 1), (1.6, 1), (1.68, .35), (1.82, 1), (2.9, .8), (2.98, .3), (3.2, 1), (4.3, .9), (4.38, .4), (4.55, 1), (5, .9)])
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

# perf: the violet glow sits outside the zooming camera (a scaled full-frame gradient cost ~15 fps)
# demon: a bg-coloured fade rect (not a mask; mask cost ~25 fps) keeps x<1050 clear
# ======================= 3 AANBOD 8-13.9 =======================
DX, DY = 980, 110
VT = U('vial_test', DX + 440, DY + 317, .75); VR = U('vial_tren', DX + 484, DY + 313, .75)  # clear of the claw finger
claw = U('demon_claw_front', DX, DY)
hand = U('chud_hand', DX + 470, DY + 250, .5)
demon = (g('d3', U('demon', DX, DY))
         + g('v3', f'<ellipse cx="{DX+487}" cy="{DY+370}" rx="150" ry="130" fill="url(#gAmb)"/>')
         + g('t3', VT + VR + g('h3', hand)) + claw)
lit = ('<ellipse cx="1320" cy="320" rx="360" ry="340" fill="url(#gVio)"/>' + closeup
       + g('v3b', U('chud_amber_light', 1122, 93.4, 1.32) + '<ellipse cx="1240" cy="600" rx="260" ry="200" fill="url(#gAmb)"/>'))
sc('sc3', '<g class="R">' + g('p3a', f'<ellipse cx="{DX+300}" cy="{DY+330}" rx="380" ry="360" fill="url(#gVio)"/>' + g('c3', demon) + '<rect x="480" width="670" height="900" fill="url(#gMk)"/>') + hid('p3b', g('c3b', lit)) + '</g>')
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
        + g('c4', U('chad_face', 1120, 90, 1.05) + '<ellipse cx="1440" cy="562" rx="200" ry="52" fill="url(#gNf)"/>' + hid('e4', '<circle cx="1355" cy="315" r="36" fill="url(#gEye)"/><circle cx="1276" cy="314" r="20" fill="url(#gEye)"/><path d="M1315 315h84m-104-1h40" stroke="#effcff" stroke-width="1.7" opacity=".9"/>')))
sc('sc4', f'<g class="R ch">{face}</g>')
OP('sc4', shot(13.9, 16.4))
TR('c4', [(0, 'scale(1.25)'), (13.9, 'scale(1.25)'), (15.0, 'scale(1)'), (16.4, 'scale(1.05)')]); ORG['c4'] = (1330, 300)
OP('e4', [(0, 0), (15.0, 0), (15.3, 1), (16.4, 1), (16.4, 0)])
caption('cap2', 'glyph_its_begun', 1140, 26, .72, 15.0, 16.3)

# ======================= 5 POSE 16.4-24 =======================
import json, math
ANC = json.load(open(SC + 'a3-bodies/anchors.json'))
def hbox(body, h='chad_head_small'):
    """head placed by the body's head_box (A2), so its neck matches the body neck width."""
    x, y, w, hh = ANC[body]['head_box']
    return f'<use href="#{h}" x="{x:g}" y="{y:g}" width="{w:g}" height="{hh:g}"/>'
def podium(body):
    """A2 podium: 1.15 x body width, front top edge (y=16) 6 units above the knee crop."""
    w, h = VB[body]; k = 1.15 * w / 240
    return U('podium', -.075 * w, h - 6 - 16 * k, k)
def sweep(clip, h, cls):
    return f'<g clip-path="url(#{clip})"><g class="{cls}"><rect x="-60" y="-10" width="45" height="{h+20}" fill="url(#gSw)" transform="skewX(-18)"/></g></g>'
spot = ('<path d="M1250 0H1390L1600 720H1040Z" fill="url(#gSpot)"/>'
        '<g class="du"><circle cx="1210" cy="200" r="2" fill="#ffe7b8"/><circle cx="1440" cy="150" r="1.6" fill="#ffe7b8"/>'
        '<circle cx="1330" cy="420" r="2.2" fill="#ffe7b8"/><circle cx="1500" cy="330" r="1.4" fill="#ffe7b8"/><circle cx="1180" cy="520" r="1.8" fill="#ffe7b8"/></g>')
FLY = ANC['shirt_shreds']['fly']
shreds = ''.join(f'<g class="sr{i}"><use href="#shred{i}"/></g>' for i in range(5))
fdb = (U('body_fdb') + hbox('body_fdb') + U('neck_fdb') + hid('v5', '<use href="#body_fdb-v" class="vh"/>')
       + g('st5', U('body_fdb_shirt')) + hid('sh5', shreds) + podium('body_fdb') + sweep('cFdb', 151.4, 'w5a'))
mm = (U('body_mm') + hbox('body_mm') + U('neck_mm') + g('v5b', '<use href="#body_mm-v" class="vh"/>') + podium('body_mm') + sweep('cMm', 155.7, 'w5b'))
FT, MT = 'translate(1112 128) scale(2.9)', 'translate(1120 158) scale(2.9)'
sc('sc5', f'<g class="R ch"><ellipse cx="1320" cy="360" rx="380" ry="420" fill="url(#gGym)" opacity=".6"/>{spot}'
   + g('c5', g('k5', g('p5a', G_(FT, fdb)) + hid('p5c', G_(MT, mm)))) + '</g>', op=1)
OP('sc5', [(0, 0), (16.4, 0), (16.4, 1), (24.0, 1), (24.0, 0), (36, 0)])
# hard cut (no dissolve, no blur copy) to most muscular at 19.8
OP('p5a', [(0, 1), (19.8, 1), (19.8, 0), (35.99, 0), (36, 1)])
OP('p5c', [(0, 0), (19.8, 0), (19.8, 1), (24, 1), (24.01, 0)])
# the rip: at 19.0 the shirt is swapped for five strips that fly out along A2's vectors in .45 s, spinning and fading
OP('st5', [(0, 1), (19.0, 1), (19.0, 0), (35.99, 0), (36, 1)])
OP('sh5', [(0, 0), (19.0, 0), (19.0, 1), (19.2, 1), (19.45, 0)])
for i in range(5):
    f = FLY[f'shred{i}']
    TR(f'sr{i}', [(0, 'none'), (19.0, 'none'), (19.45, f'translate({f["fly"][0]}px,{f["fly"][1]}px) rotate({f["spin"]}deg)'), (19.46, 'none')])
    ORG[f'sr{i}'] = tuple(f['from'])
OP('v5', [(0, 0), (19.1, 0), (19.5, 1)])
OP('v5b', [(0, .4), (19.8, .4), (20.5, 1), (21.2, .35), (22.0, 1), (22.8, .35), (23.5, 1), (24, .9)])
# camera: slow push with a drift, punch on the rip, hard cut + punch-in 1.08 on most muscular
TR('c5', [(0, 'none'), (16.4, 'none'), (16.65, 'scale(1.04)'), (19.0, 'translate(-10px,0) scale(1.07)'), (19.25, 'translate(-10px,0) scale(1.12)'),
          (19.8, 'translate(-12px,0) scale(1.13)'), (19.8, 'none'), (20.0, 'scale(1.08)'), (24, 'translate(12px,0) scale(1.12)'), (24.01, 'none')])
ORG['c5'] = (1320, 380)
# shake: 3 px steps every .33 s (3 steps/s) on the rip and on the cut
TR('k5', [(0, 'none'), (19.0, 'translate(0,3px)'), (19.33, 'translate(2px,-2px)'), (19.66, 'none'), (20.0, 'translate(0,3px)'), (20.33, 'translate(-2px,-2px)'), (20.66, 'none')])
TR('w5a', [(0, 'none'), (17.2, 'none'), (18.7, 'translate(210px,0)'), (18.71, 'none')])
TR('w5b', [(0, 'none'), (21.4, 'none'), (23.0, 'translate(210px,0)'), (23.01, 'none')])
TR('du', [(0, 'none'), (16.4, 'none'), (24, 'translate(-30px,70px)'), (24.01, 'none')])

# (round 4: A2 head_clip replaces the column clip)
# ======================= 6 LIFT 24-30 =======================
# deadlift: A2's 5-piece rig, one continuous pose (no crossfade). theta = torso angle, 0 lockout .. -60.5 bottom.
DA = ANC['dl_torso']
HIP, ANK, SHM, HN, BC = (tuple(DA[k]) for k in ('hip', 'ankle', 'shoulder_mid', 'head_neck', 'bar_centre'))
def rot(p, deg, c):
    t = math.radians(deg); vx, vy = p[0] - c[0], p[1] - c[1]
    return (c[0] + vx * math.cos(t) - vy * math.sin(t), c[1] + vx * math.sin(t) + vy * math.cos(t))
def rig(th):
    legs = -.3 * th
    h2 = rot(HIP, legs, ANK)
    s0 = rot(SHM, th, HIP)
    s2 = (h2[0] + s0[0] - HIP[0], h2[1] + s0[1] - HIP[1])
    return legs, (h2[0] - HIP[0], h2[1] - HIP[1]), (s2[0] - SHM[0], s2[1] - SHM[1])
_l, _dh, _ds = rig(-60.5)  # self-check against A2's table (bottom row)
assert abs(_l - 18.15) < .1 and abs(_dh[0] - 25.6) < .2 and abs(_ds[0] + 20.9) < .2 and abs(_ds[1] - 30.6) < .2, (_l, _dh, _ds)
BOT = -60.5
# (t, theta) knots; each move is eased (smoothstep), sampled every quarter
DLK = [(24.0, BOT), (25.2, 0), (25.55, 0), (26.35, BOT), (26.45, BOT), (27.65, 0), (27.85, 0)]
TH = []
for (t0, a0), (t1, a1) in zip(DLK, DLK[1:]):
    n = 3 if a0 != a1 else 1
    for j in range(n):
        u = j / n; TH.append((t0 + (t1 - t0) * u, a0 + (a1 - a0) * u * u * (3 - 2 * u)))
TH.append(DLK[-1])
f1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
L, Tq, A, Hd = [], [], [], []
for t, th in TH:
    legs, dh, ds = rig(th)
    L.append((t, f'rotate({f1(legs)}deg)'))
    Tq.append((t, f'translate({f1(dh[0])}px,{f1(dh[1])}px) rotate({f1(th)}deg)'))
    A.append((t, f'translate({f1(ds[0])}px,{f1(ds[1])}px)'))
    Hd.append((t, f'rotate({f1(-.7 * th)}deg)'))
for n, pts in (('dlL', L), ('dlT', Tq), ('dlA', A), ('dlH', Hd)):
    TR(n, [(0, pts[0][1])] + pts)
ORG['dlL'] = ANK; ORG['dlT'] = HIP; ORG['dlH'] = HN; ORG['dlB'] = BC
# the bar bends at each lockout
TR('dlB', [(0, 'none'), (25.2, 'none'), (25.35, 'scale(1,1.1)'), (25.55, 'none'), (27.65, 'none'), (27.8, 'scale(1,1.1)')])
OP('v6d', [(0, .2), (24.0, .2), (25.2, 1), (25.9, .3), (27.65, 1)])
GR_EXTRA.append(f'<clipPath id="cHd"><path d="{ANC["dl_torso"]["head_clip"]}"/></clipPath>')  # A2: clip edges lie on the head's ink
dl = (g('dlA', U('dl_bar_far')) + g('dlL', U('dl_legs'))
      + g('dlT', U('dl_torso') + g('dlH', '<g clip-path="url(#cHd)">' + hbox('dl_torso') + '</g>') + hid('v6d', '<use href="#dl_torso-v" class="vh"/>'))
      + g('dlA', g('dlB', U('dl_bar')) + U('dl_arms')))
floor = '<ellipse cx="66" cy="171" rx="80" ry="6" fill="#000" opacity=".55"/>'
DT = 'translate(1088 160) scale(4.1)'
# curl: forearm rotates about the elbow; the dumbbell rides along and counter-rotates about the grip, so it only translates
CE = tuple(ANC['curl_upper']['elbow_r']); CG = (22.3, 96.8)
# the upper piece is cropped open at its top and right: both crop edges dissolve into the dark (under the forearm and weight)
curl = (U('curl_upper') + hid('v6', '<use href="#curl_upper-v" class="vh"/>')
        + '<rect x="36" y="-300" width="300" height="700" fill="url(#gCr)"/><rect x="-300" y="-300" width="600" height="318" fill="url(#gCt)"/>'
        + g('a6', g('a6r', U('curl_db')) + U('curl_forearm') + hid('v6', '<use href="#curl_forearm-v" class="vh"/>')))
CT = 'translate(1200 80) scale(4.75)'  # whole arm and weight in the right third (x 1200-1500, y 80-650)
sc('sc6', '<g class="R ch">'
   + g('p6a', '<ellipse cx="1330" cy="380" rx="420" ry="420" fill="url(#gGym)"/>' + g('c6', G_(DT, floor + dl)))
   + hid('p6b', '<ellipse cx="1290" cy="360" rx="250" ry="380" fill="url(#gGym)"/>' + g('c6b', G_(CT, curl))) + '</g>')
OP('sc6', shot(24.0, 30.0, fout=.4))
CUT6 = 27.85
OP('p6a', [(0, 1), (CUT6, 1), (CUT6, 0)])
OP('p6b', [(0, 0), (CUT6, 0), (CUT6, 1)])
TR('c6', [(0, 'none'), (24.0, 'none'), (25.2, 'scale(1.04)'), (25.35, 'scale(1.07)'), (27.65, 'scale(1.1)'), (27.8, 'scale(1.13)'), (CUT6, 'none')])
ORG['c6'] = (1320, 520)
push('c6b', CUT6, 30.4, 1, 1.05, punch=.04); ORG['c6b'] = (1320, 380)
# curl: two full reps 0 -> -120 deg (to the shoulder), vein pulse at the top
CU = [(CUT6, 0), (28.45, -120), (28.6, -120), (29.1, -5), (29.6, -120)]
TR('a6', [(0, 'none')] + [(t, f'rotate({a}deg)') for t, a in CU] + [(30.4, 'none')])
TR('a6r', [(0, 'none')] + [(t, f'rotate({-a}deg)') for t, a in CU] + [(30.4, 'none')])
ORG['a6'] = CE; ORG['a6r'] = CG
for n in ('v6',):  # one class on both vein overlays
    OP(n, [(0, 0), (CUT6, 0), (28.45, .3), (28.6, 1), (29.0, .2), (29.6, .3), (29.75, 1), (30.4, .6)])

# ======================= 7 ZIEKENHUIS 30-36 =======================
# ECG: beats further and further apart, flat from about 34 s (scroll 40 units/s, enters at the right edge x=75)
V = 60
beats = [29.6, 30.2, 30.9, 31.8, 32.9]  # the last beat leaves the screen just before 34 s
d = 'M9 38'
for te in beats:
    x = 75 + V * (te - 30)
    d += f'H{x:g}l2-3 2 4 2-14 2 18 2-7 2 0'
d += f'H{75 + V * 6:g}'
ecg = f'<g clip-path="url(#cScr)"><g class="g7"><path d="{d}" fill="none" stroke="#4be08a" stroke-width="1.4" stroke-linejoin="round"/></g></g>'
bed = U('bed') + g('b7', U('body_bed') + hbox('body_bed', 'chad_head_lying') + U('neck_bed')) + U('iv')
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
CAM = ['c1', 'c2a', 'c2b', 'c3b', 'c4', 'c7']  # fixed-content groups only (fill-box would drift with moving parts)
for k in CAM: ORG.pop(k, None)
origin = ','.join('.' + k for k in CAM) + '{transform-box:fill-box;transform-origin:center}'
names = ''.join(f'.{n}{{animation-name:{n}' + (f';transform-origin:{ORG[n][0]:g}px {ORG[n][1]:g}px' if n in ORG else '') + '}' for n in KF)
assert set(ORG) <= set(KF)
short = ''.join(f'.{k}{{animation:{v}}}' for k, v in SHORT.items()) + '.td1{animation-delay:-.65s}@keyframes td{0%{opacity:0;transform:none}15%{opacity:1}100%{opacity:0;transform:translateY(120px)}}'
MQ = ('@media (max-aspect-ratio:8/5){.R{transform:translate(215px,30px) scale(.78)}}'
      '@media (max-aspect-ratio:4/3){.R{transform:translate(340px,40px) scale(.62)}}'
      '@media (max-aspect-ratio:3/4){.R{transform:translate(-266px,20px) scale(.8)}.mid{opacity:.6}}'
      '@media (min-aspect-ratio:2/1){.R{transform:translate(232px,112px) scale(.85)}.sc6 .R{transform:translate(378px,110px) scale(.74)}}'  # the lift's feet stay in frame
      '@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
style = ('svg{stroke-linecap:round;stroke-linejoin:round;' + ';'.join(f'{k}:{v}' for k, v in VD.items()) + ';--skd:#6b4234}' + bstyle
         + '.sc5,.sc6,.sc7{fill-rule:evenodd}symbol[id^=dl_]{overflow:visible}.ch{' + CHAD + '}*{animation:36s linear infinite}.k2,.k5{animation-timing-function:step-end}.vh{fill:none;stroke:#ffe2c4;stroke-width:.8}'
         + origin + names + short + css_kf(''.join(G)) + MQ)

USED = ['glyph_its_over', 'glyph_its_begun', 'glyph_test', 'glyph_tren', 'chud_face', 'chud_cry', 'chud_closeup', 'chud_amber_light',
        'phone_photo', 'phone_crack', 'vial_test', 'vial_tren', 'demon', 'demon_claw_front', 'chud_hand', 'chad_face',
        'chad_head_base', 'chad_head_small', 'chad_head_lying', 'body_fdb', 'body_fdb_shirt', 'shirt_shreds', 'body_mm', 'podium',
        'neck_fdb', 'neck_mm', 'neck_bed', 'dl_bar_far', 'dl_legs', 'dl_torso', 'dl_bar', 'dl_arms',
        'curl_upper', 'curl_db', 'curl_forearm', 'body_bed', 'bed', 'iv', 'monitor']
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">'
       f'<defs><style>{style}</style>{GR}{"".join(CAPD + GR_EXTRA)}{defs(USED)}</defs>'
       '<rect width="1600" height="900" fill="#05060a"/>' + ''.join(G) + '</svg>')
out = sys.argv[1] if len(sys.argv) > 1 else 'anabolic.svg'
open(out, 'w').write(svg)
assert '<image' not in svg and '<text' not in svg
ids = re.findall(r'\bid="([^"]+)"', svg)
assert len(ids) == len(set(ids)), 'duplicate ids'
assert not re.search(r'<use [^>]*href="#(?!\w+-[sv]"|shred\d|tD|qcap\d)[^"]*"(?![^>]*width=)[^>]*>', svg.split('</defs>')[1]), 'use without size'
# short ids: every id (except the dl_ rig symbols, matched by CSS) becomes z<n>, most-referenced first; lossless
_ids = re.findall(r'\bid="([^"]+)"', svg)
_ids = sorted((i for i in _ids if not i.startswith('dl_')), key=lambda i: -svg.count('#' + i))
_b36 = lambda n: (_b36(n // 36) if n >= 36 else '') + '0123456789abcdefghijklmnopqrstuvwxyz'[n % 36]
_map = {old: 'z' + _b36(n) for n, old in enumerate(_ids)}
svg = re.sub(r'(\bid="|#)([\w-]+)(?=["\)])', lambda m: m.group(1) + _map.get(m.group(2), m.group(2)) if m.group(2) in _map else m.group(0), svg)
assert not set(_map.values()) & set(_ids), set(_map.values()) & set(_ids)
open(out, 'w').write(svg)
print(out, len(svg), 'chars; css', len(style))
