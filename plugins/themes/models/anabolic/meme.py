# anabolic (meme edit): builds sketches/anabolic.svg from hand-written SVG paths.
# No Blender: every figure is drawn here as meme line art (ink outlines, flat fills,
# stubble/beard/hair as generated short strokes with a fixed seed).
# usage: python3 meme.py <out.svg>
# Story (36 s loop): chud at desk -> picks up a vial -> morph -> yes-chad profile ->
# bench + curl -> hospital bed -> fade to dark -> chud.
import math
import random
import sys

L = 36.0
INK = "#161414"


def pct(t):
    return f"{t / L * 100:.2f}".rstrip("0").rstrip(".") + "%"


def kf(name, pairs):
    """pairs: [(t_seconds or list, css)]"""
    out = []
    for ts, css in pairs:
        ts = ts if isinstance(ts, (list, tuple)) else [ts]
        out.append(",".join(pct(t) for t in ts) + "{" + css + "}")
    return f"@keyframes {name}{{{''.join(out)}}}"


def inpoly(x, y, poly):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def strokes(poly, n, ln, ang, seed, curl=0.0, avoid=None):
    """short hand strokes inside poly; ang(x,y)->deg; avoid(x,y)->bool skip"""
    r = random.Random(seed)
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    d = []
    k = 0
    while k < n:
        x = r.uniform(min(xs), max(xs))
        y = r.uniform(min(ys), max(ys))
        if not inpoly(x, y, poly) or (avoid and avoid(x, y)):
            continue
        a = math.radians(ang(x, y) + r.uniform(-18, 18))
        l = r.uniform(*ln)
        dx, dy = l * math.cos(a), l * math.sin(a)
        if not inpoly(x + dx, y + dy, poly):
            continue
        k += 1
        if curl:
            c = curl * l * r.uniform(0.3, 1)
            d.append(f"M{x:.0f} {y:.0f}q{dx / 2 - dy * c / l:.0f} {dy / 2 + dx * c / l:.0f} {dx:.0f} {dy:.0f}")
        else:
            d.append(f"M{x:.0f} {y:.0f}l{dx:.0f} {dy:.0f}")
    return "".join(d)


def bez(p0, p1, p2, t):
    return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))


# ---------------- CHUD (front view, origin = face centre) ----------------
SMILE = [bez((-74, 44), (-8, 92), (70, 42), i / 30) for i in range(31)]


def near_smile(x, y):
    return any(abs(x - a) < 9 and abs(y - b) < 9 for a, b in SMILE) or (abs(x) < 30 and -30 < y < 26)


CHUD_STUB = [(-156, 60), (-120, 34), (-80, 26), (-44, 24), (0, 30), (44, 24), (80, 26), (120, 34), (156, 60),
             (152, 110), (126, 144), (80, 166), (0, 174), (-80, 166), (-126, 144), (-152, 110)]
NECK_STUB = [(-100, 168), (0, 178), (100, 168), (96, 200), (0, 212), (-96, 200)]
stub = strokes(CHUD_STUB, 230, (4, 8), lambda x, y: 90 + x * 0.25, 7, avoid=near_smile) + \
    strokes(NECK_STUB, 50, (4, 7), lambda x, y: 95, 8)

CHUD_BEARD = [(-150, 12), (-90, 30), (0, 22), (90, 30), (150, 12), (152, 110), (104, 188), (0, 206), (-104, 188),
              (-152, 110)]
chbeard = strokes(CHUD_BEARD, 150, (10, 18), lambda x, y: 90 - x * 0.35, 3, curl=0.35, avoid=near_smile)

HEAD = "M0-218C-70-218-116-176-120-108C-124-50-160 10-158 80C-156 140-95 172 0 172C95 172 156 140 158 80C160 10 124-50 120-108C116-176 70-218 0-218Z"

chud = f"""
<path d="M-158 96C-196 180-262 196-318 236L-340 330H340L318 236C262 196 196 180 158 96Z" fill="#4c5361" class="f"/>
<path d="M-118 130C-110 186-80 206 0 210C80 206 110 186 118 130Z" fill="var(--ck)" class="f"/>
<path d="M-116 188Q0 246 116 188" class="k"/>
<path d="M-250 250C-300 270-320 300-330 330M250 250C300 270 320 300 330 330M-180 226Q-150 270-160 300M180 226Q150 270 160 300" class="t"/>
<g class="brth">
<path d="M-117-80C-148-88-154-28-124-16ZM117-80C148-88 154-28 124-16Z" fill="var(--ck)" class="f"/>
<g class="slim">
<path d="{HEAD}" fill="var(--ck)" class="f"/>
<path d="M-42-188Q0-198 42-188M-30-172Q0-180 30-172M-132-60C-140-50-138-36-130-30M132-60C140-50 138-36 130-30" class="t"/>
<path d="{stub}" stroke="#2c2a2a" stroke-width="2.2" stroke-linecap="round"/>
<path d="M-26-24C-42-8-40 16-22 20C-12 30 12 30 22 20C40 16 42-8 26-24" fill="var(--ck)" class="f"/>
<path d="M-12-42C-15-34-21-28-25-22M12-42C15-34 21-28 25-22M-46-4Q-62 22-66 40M46-4Q62 22 66 40M-26 82Q0 90 26 80M-46 148Q0 160 46 148" class="t"/>
<ellipse cx="-13" cy="12" rx="8" ry="6" transform="rotate(-20 -13 12)" fill="{INK}"/>
<ellipse cx="13" cy="12" rx="8" ry="6" transform="rotate(20 13 12)" fill="{INK}"/>
<path d="M-74 44Q-8 92 70 42M-80 36Q-76 44-68 48M76 34Q74 42 66 46" class="k"/>
<g class="eS">
<path d="M-92-94Q-62-104-32-95M32-100Q62-110 92-96" class="k"/>
<path d="M-70-57A10 10 0 0 0-50-57ZM-30-57A10 10 0 0 0-10-57Z" fill="{INK}" transform="translate(4 0)"/>
<path d="M62-57A10 10 0 0 0 82-57Z" fill="{INK}" transform="translate(-28 0)"/>
<path d="M-84-56Q-60-68-36-56M32-56Q56-68 80-56" class="k"/>
<path d="M-80-48Q-60-42-40-49M36-49Q56-42 76-48" class="t"/>
</g>
<g class="eW" opacity="0">
<path d="M-92-108Q-62-122-32-110M32-110Q62-122 92-108" class="k"/>
<circle cx="-60" cy="-58" r="17" fill="#fff" class="f"/><circle cx="56" cy="-58" r="17" fill="#fff" class="f"/>
<circle cx="-60" cy="-58" r="5" fill="{INK}"/><circle cx="56" cy="-58" r="5" fill="{INK}"/>
</g>
<g class="blk" opacity="0"><ellipse cx="-60" cy="-58" rx="24" ry="14" fill="var(--ck)"/><ellipse cx="56" cy="-58" rx="24" ry="14" fill="var(--ck)"/>
<path d="M-82-54Q-60-48-38-54M34-54Q56-48 78-54" class="k"/></g>
<g fill="#cfe0ef" fill-opacity=".22" class="f" stroke-width="3.5">
<rect x="-102" y="-80" width="84" height="44" rx="15"/><rect x="14" y="-81" width="84" height="44" rx="15"/></g>
<path d="M-18-62Q-2-72 14-62M-102-64L-122-60M98-64L121-62" class="k" stroke-width="3.5"/>
<path d="M-90-72L-80-62M26-73L36-63" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7"/>
<g class="hair"><path d="M-118-106C-124-196-64-236 6-236C86-236 128-192 120-106C104-150 62-176 0-180C-58-178-98-150-118-106Z" fill="#e6bf62" class="f"/>
<path d="M-100-140C-80-190-30-214 30-214M-80-160C-50-196 0-208 60-202M-40-176C0-196 50-196 96-170M10-182C50-190 90-170 108-140" stroke="#a37a2a" class="t"/></g>
<g class="brd"><path d="M-150 10C-154 110-100 206 0 210C100 206 154 110 150 10C130 30 110 34 90 30C60 24 30 14 0 22C-30 14-60 24-90 30C-112 34-132 30-150 10Z" fill="#dcb25a" class="f"/>
<path d="{chbeard}" stroke="#94701f" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M-74 44Q-8 92 70 42" class="k"/></g>
</g>
</g>
"""

# desk, keyboard, can, syringe (scene 1-3)
desk = f"""
<path d="M-380 282H380V306H-380Z" fill="#3a2f28" class="f"/><path d="M-380 306H380V420H-380Z" fill="#221c19"/>
<path d="M-246 224C-206 232-170 246-142 258L-150 284C-186 278-222 268-256 254Z" fill="var(--ck)" class="f"/>
<path d="M-150 256C-134 248-110 252-104 266C-100 280-118 290-140 286C-152 282-158 266-150 256Z" fill="var(--ck)" class="f"/>
<path d="M-128 262L-124 276M-116 260L-114 274" class="t"/>
<path d="M-150 266H86L98 284H-162Z" fill="#30333b" class="f" stroke-width="3"/>
<path d="M-140 272H80M-146 278H88" stroke="#4a4e58" stroke-width="2"/>
<g transform="translate(-300 0)"><rect x="0" y="222" width="38" height="60" rx="6" fill="#3d7a52" class="f"/><path d="M4 236H34M4 268H34" stroke="#bfe3a0" stroke-width="3"/></g>
<g transform="translate(130 0)"><path d="M0 271L-46 274L0 277Z" fill="#9aa0a8"/><path d="M0 266H20V282H0Z" fill="#e0a020" class="f" stroke-width="3"/>
<path d="M20 268H120V280H20Z" fill="#e8eef3" class="f" stroke-width="3"/><path d="M40 268V273M60 268V273M80 268V273M100 268V273" stroke="{INK}" stroke-width="1.6"/>
<path d="M120 262V286M120 274H150M150 266V282" class="k" stroke-width="3"/></g>
"""

vial = f"""
<g class="hand">
<path d="M146 330C148 250 150 170 150 100C152 70 160 48 172 40H206C222 50 224 80 218 110C212 170 210 250 210 330Z" fill="var(--ck)" class="f"/>
<path d="M158 112Q184 120 214 110M168 160l3 6M190 180l2 6M176 210l3 6M198 236l2 6" class="t"/>
<rect x="152" y="0" width="48" height="78" rx="9" fill="#d98a1c" class="f"/>
<path d="M156 24Q176 30 196 24" stroke="#7a3f08" stroke-width="2.5" fill="none"/>
<rect x="152" y="38" width="48" height="24" fill="#efe6d2" stroke="{INK}" stroke-width="2"/>
<path d="M160 46H190M160 54H180" stroke="#8a8174" stroke-width="2.5"/>
<path d="M161 8V30M161 66V72" stroke="#fff3d6" stroke-width="4" stroke-linecap="round" opacity=".8"/>
<rect x="160" y="-10" width="32" height="12" fill="#c9ced5" class="f" stroke-width="3"/>
<rect x="154" y="-34" width="44" height="26" rx="4" fill="#c9ced5" class="f" stroke-width="3"/>
<path d="M164-30V-12M176-30V-12M188-30V-12" stroke="#7d838c" stroke-width="2"/>
<rect x="160" y="-46" width="32" height="13" rx="4" fill="#b3121b" class="f" stroke-width="3"/>
<path d="M150 62C136 54 134 30 150 22C162 18 170 30 168 46Z" fill="var(--ck)" class="f"/>
<ellipse cx="204" cy="22" rx="16" ry="10" fill="var(--ck)" class="f"/>
<ellipse cx="206" cy="42" rx="16" ry="10" fill="var(--ck)" class="f"/>
<ellipse cx="204" cy="62" rx="15" ry="10" fill="var(--ck)" class="f"/>
</g>
"""

# ---------------- CHAD profile (facing left, origin = face) ----------------
BEARD_P = [(14, -40), (-70, -10), (-130, 20), (-152, 50), (-158, 100), (-146, 148), (-90, 180), (-40, 178),
           (30, 140), (42, -12)]
cbeard = strokes(BEARD_P, 210, (12, 22), lambda x, y: 100 + (x + 60) * 0.12, 11, curl=0.4)


def comb():
    a = [(-108, -206), (-60, -240), (60, -236), (146, -150)]
    b = [(-96, -150), (-40, -150), (60, -150), (140, -120)]
    r = random.Random(5)
    d = []
    for i in range(1, 9):
        t = i / 9
        p = [(a[k][0] * (1 - t) + b[k][0] * t + r.uniform(-4, 4), a[k][1] * (1 - t) + b[k][1] * t + r.uniform(-4, 4))
             for k in range(4)]
        d.append("M{:.0f} {:.0f}C{:.0f} {:.0f} {:.0f} {:.0f} {:.0f} {:.0f}".format(*[c for q in p for c in q]))
    return "".join(d)


SIDE_P = [(16, -110), (60, -142), (146, -128), (148, -80), (126, -32), (32, -32)]
side = strokes(SIDE_P, 70, (4, 7), lambda x, y: 60, 4)

chadhead = f"""
<path d="M-92-150C-112-125-124-98-126-76C-130-68-132-62-126-54C-130-44-140-30-150-14C-158-4-166 4-164 12C-162 20-150 22-140 18L-136 30L-120 140L-40 180L-40 216H136L124-40L60-150Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-96-148C-122-160-130-190-108-208C-80-234-10-242 50-230C112-218 152-172 150-108C149-70 140-44 124-28L30-28C20-50 14-80 12-112C-20-128-60-140-96-148Z" fill="var(--hr,#e9c46a)" class="f"/>
<path d="M12-112C40-140 100-150 146-128L150-108C149-70 140-44 124-28L30-28C20-50 14-80 12-112Z" fill="var(--hs,#efd896)"/>
<path d="{comb()}" stroke="#a47b2b" class="t"/>
<path d="{side}" stroke="#b8933f" stroke-width="2" stroke-linecap="round"/>
<path d="M-96-148C-122-160-130-190-108-208C-80-234-10-242 50-230C112-218 152-172 150-108C149-70 140-44 124-28" class="k"/>
<path d="M14-40C-10-28-40-16-70-10C-100-4-120 6-130 20C-146 22-156 34-152 50C-160 80-160 120-146 148C-130 172-90 184-40 178C-10 175 15 160 30 140C40 100 44 40 42-12L30-28Z" fill="var(--bd,#dcb25a)" class="f"/>
<path d="{cbeard}" stroke="#93701f" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M38-78C62-92 82-62 74-34C68-14 54-6 44-14" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M50-66C64-70 70-50 62-36M-146 6C-142 0-136 0-134 6M-82-40C-72-34-62-32-52-34" class="t"/>
<path d="M-152 40C-142 47-128 47-116 42" stroke="#93701f" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M124-28C128 40 132 120 136 250M-36 178L-36 250" class="k"/>
"""

calm_eye = f"""<path d="M-131-71C-118-78-100-78-84-71" stroke="#8c6720" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-120-56C-112-62-100-62-92-56" class="k"/><path d="M-117-48C-110-45-101-46-95-50" class="t"/>
<ellipse cx="-111" cy="-54" rx="4" ry="5.5" fill="#2c4a60"/>"""

sad_eye = f"""<path d="M-130-80C-118-80-104-74-88-64" stroke="#8c6720" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-121-53C-112-57-100-57-91-53" class="k" stroke-width="5"/><path d="M-115-52A5 4 0 0 0-105-52Z" fill="#2c4a60"/>
<path d="M-118-43C-110-38-100-39-93-44M-118-37C-110-33-101-34-95-38" class="t" stroke-width="2"/>
<path d="M-150 50C-140 44-128 46-118 56" class="k"/>"""

shirt = f"""<path d="M-160 300C-150 230-90 200-36 204C30 206 90 196 136 190C196 200 236 240 246 300Z" fill="#1d1d21" class="f"/>
<path d="M-36 206C10 226 84 218 132 196" stroke="#3c3c44" stroke-width="5" fill="none"/>"""

# ---------------- BENCH (side view, bench top y=0) ----------------
plate = f"""<circle r="80" fill="#2a2b31" class="f"/><circle r="62" fill="none" stroke="#45464f" stroke-width="5"/>
<circle r="16" fill="#9aa0a8" class="f" stroke-width="3"/><circle r="7" fill="#d5dae0"/>"""

bench = f"""
<path d="M180-360V150M196-360V150" stroke="#2c2e36" stroke-width="10"/><path d="M160-290H200" stroke="#3a3c46" stroke-width="10"/>
<rect x="-260" y="0" width="470" height="24" rx="9" fill="#33343b" class="f"/>
<path d="M-200 24V150M130 24V150" stroke="#2c2d33" stroke-width="18"/>
<path d="M-295-30C-312 20-314 90-306 140H-284C-280 90-274 30-268-10Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-312 134L-348 142V154H-278L-280 134Z" fill="#e8e8ea" class="f" stroke-width="3"/>
<use href="#ch" transform="translate(80 -72) rotate(90) scale(.48)"/>
<use href="#ce" transform="translate(80 -72) rotate(90) scale(.48)"/>
<path d="M34 0C38-36 26-68 6-86C-18-146-80-156-116-130C-134-116-140-96-154-88C-182-80-206-78-238-70L-242 0Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-222-70C-262-84-292-76-304-46C-312-24-306 4-290 8L-226 2Z" fill="#26324a" class="f"/>
<path d="M-24-112C-50-98-90-100-110-114M-60-80C-44-70-24-68-4-72M-158-86C-152-60-150-40-146-20M-176-64V-40M-204-62V-40M-60-70C-40-60-20-58 0-60" class="t"/>
<path d="M-50-120C-40-108-44-96-34-88" stroke="#6f8fb4" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<circle cx="-15" cy="-66" r="46" fill="var(--sk,#f2d4b4)" class="f"/>
<g transform="translate(-15 -66)"><g class="ua" transform="rotate(-8)">
<path d="M-34 0C-46-36-42-74-22-104H22C42-74 48-36 34 0Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-6-30C2-50-8-66 2-86" stroke="#6f8fb4" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<g transform="translate(0 -100)"><g class="fa" transform="rotate(16)">
<path d="M-24 4C-32-30-26-70-16-96H16C26-70 32-30 24 4Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-4-20C2-40-6-60 2-80" stroke="#6f8fb4" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<g transform="translate(0 -100)">{plate}</g></g></g></g></g>
<circle cx="-15" cy="-66" r="34" fill="var(--sk,#f2d4b4)"/>
<path d="M-49-66A34 34 0 0 1 19-66" class="k"/>
"""

# ---------------- CURL (standing side view, shoulder = 0,0) ----------------
hexdb = f"""<path d="M-24-42H24L48 0L24 42H-24L-48 0Z" fill="#2b2c32" class="f"/><path d="M-14-24H14L28 0L14 24H-14L-28 0Z" fill="none" stroke="#4a4b54" stroke-width="4"/><circle r="8" fill="#c9ced5"/>"""

curl = f"""
<use href="#ch" transform="translate(-12 -150) scale(.55)"/>
<use href="#ce" transform="translate(-12 -150) scale(.55)"/>
<path d="M-40-48C-92-22-132 30-124 82C-120 102-102 116-96 126C-90 170-80 220-72 300H76C86 220 106 150 100 92C104 30 104-22 60-74C30-80 0-70-40-48Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-74 262C-40 270 40 270 78 262L80 300H-76Z" fill="#26324a"/>
<path d="M-122 82C-102 108-60 112-30 96M-92 150C-80 154-70 152-62 146M-86 190C-74 194-64 192-56 186M96 100C82 150 78 200 76 240M20-60C40-40 60-30 90-30" class="t"/>
<g class="flx"><path d="M-46 4C-70 50-66 112-44 152L40 152C56 110 60 50 46 4Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-34 40C-46 70-32 100-40 132M-22 60C-12 80-22 96-14 112" stroke="#6f8fb4" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>
<circle cx="0" cy="0" r="54" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-30 30C-10 40 14 38 30 28" class="t"/>
<g transform="translate(0 148)"><g class="cu" transform="rotate(8)">
<path d="M-30 0C-38 40-30 90-18 122H18C30 90 34 40 28 0Z" fill="var(--sk,#f2d4b4)" class="f"/>
<path d="M-8 20C0 50-12 70-4 100" stroke="#6f8fb4" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<g transform="translate(0 128)">{hexdb}</g></g></g>
<circle cx="0" cy="148" r="26" fill="var(--sk,#f2d4b4)"/>
"""


def ecg():
    pts = []
    for b in range(5):
        x0 = 34 + b * 91
        y = -346
        seq = [(0, 0), (26, 0), (30, -5), (36, -5), (40, 0), (48, 0), (51, 4), (55, -38), (59, 12), (63, 0), (70, 0),
               (75, -9), (81, -9), (86, 0), (91, 0)]
        pts += [(x0 + dx, y + dy) for dx, dy in seq]
    return "M" + "L".join(f"{x} {y}" for x, y in pts)


hosp = f"""
<g transform="translate(-50 0)">
<path d="M-150 150V-340M-170-340H-130M-170 150H-130" stroke="#7f8890" stroke-width="7" stroke-linecap="round"/>
<path d="M-174-332H-126V-256C-126-244-138-238-150-238C-162-238-174-244-174-256Z" fill="#d6e6ec" fill-opacity=".8" class="f" stroke-width="3"/>
<path d="M-170-290H-130V-256C-130-246-140-242-150-242C-160-242-170-246-170-256Z" fill="#e7c64a" fill-opacity=".55"/>
<rect x="-157" y="-234" width="14" height="26" rx="4" fill="#d6e6ec" fill-opacity=".6" class="f" stroke-width="2.5"/>
<circle class="drip" cx="-150" cy="-226" r="3" fill="#e7c64a"/>
<path d="M-150-208C-152-150-40-90 14-70" stroke="#c9d8de" stroke-width="3" fill="none"/></g>
<g transform="translate(-140 0)">
<path d="M125-300V-470" stroke="#555c64" stroke-width="8"/>
<rect x="18" y="-420" width="214" height="134" rx="10" fill="#2a2f35" class="f"/>
<rect x="32" y="-406" width="186" height="106" rx="3" fill="#06130d"/>
<g clip-path="url(#scr)"><path class="ecg" d="{ecg()}" stroke="#4be08a" stroke-width="2.6" fill="none" stroke-linejoin="round"/></g>
<path d="M44-316H84M44-308H70" stroke="#2f7a50" stroke-width="4"/><path d="M190-322l6 6 6-6" stroke="#e05a5a" stroke-width="3" fill="none"/>
</g>
<rect x="234" y="-140" width="18" height="290" rx="6" fill="#9aa2aa" class="f" stroke-width="3"/>
<rect x="-306" y="-60" width="16" height="210" rx="6" fill="#9aa2aa" class="f" stroke-width="3"/>
<path d="M-290 40H236V64H-290Z" fill="#8a929b" class="f" stroke-width="3"/>
<path d="M-270 64V136M210 64V136" stroke="#6c737b" stroke-width="10"/>
<circle cx="-270" cy="142" r="10" fill="#33373d" class="f" stroke-width="3"/><circle cx="210" cy="142" r="10" fill="#33373d" class="f" stroke-width="3"/>
<path d="M-288 0H232V40H-288Z" fill="#dfe4e6" class="f"/>
<path d="M120 0L232 0L250-250C240-270 210-276 190-266Z" fill="#f1f3f3" class="f"/>
<use href="#ch" transform="translate(160 -200) rotate(16) scale(.6)" style="--sk:#e8dccb;--hr:#d9c07e;--hs:#e3d3a2;--bd:#cdb06a"/>
<use href="#cs" transform="translate(160 -200) rotate(16) scale(.6)"/>
<g transform="translate(160 -200) rotate(16) scale(.6)"><path class="tear" d="M-104-42C-110-32-110-24-104-22C-98-24-98-32-104-42Z" fill="#9fd0ec" stroke="#161414" stroke-width="3"/></g>
<path d="M50 0C40-50 60-100 110-118L214-112C230-70 226-30 216 0Z" fill="#a9d4dd" class="f"/>
<path d="M80-80l2 2M120-60l2 2M160-90l2 2M180-40l2 2M100-30l2 2M140-20l2 2" stroke="#5f8f9c" stroke-width="4" stroke-linecap="round"/>
<g class="blan"><path d="M200 12C212-30 204-62 180-72C120-84 40-78-40-62C-120-46-220-40-300-8V12Z" fill="#8fb1c2" class="f"/>
<path d="M-60-56C-50-30-60-10-50 8M-200-36C-190-20-200-6-190 8M80-74C90-40 80-20 92 8" stroke="#6f93a6" stroke-width="3" fill="none"/></g>
<path d="M120-112C100-100 60-84 20-78C-10-74-34-72-44-66C-52-58-46-48-34-50C0-54 50-58 90-66C120-72 140-84 150-96Z" fill="#e8dccb" class="f"/>
<rect x="-26" y="-74" width="18" height="18" fill="#f5f5f2" stroke="{INK}" stroke-width="2"/>
"""

# speed lines for the morph
r = random.Random(2)
sl = []
for i in range(54):
    a = i / 54 * 2 * math.pi + r.uniform(-0.04, 0.04)
    r1, r2, w = r.uniform(250, 320), r.uniform(440, 580), r.uniform(4, 9)
    ca, sa = math.cos(a), math.sin(a)
    sl.append(f"M{r1 * ca:.0f} {r1 * sa:.0f}L{r2 * ca - w * sa:.0f} {r2 * sa + w * ca:.0f}L{r2 * ca + w * sa:.0f} {r2 * sa - w * ca:.0f}Z")
speed = "".join(sl)

# ---------------- timing ----------------
css = [
    ".k{fill:none;stroke:#161414;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}",
    ".t{fill:none;stroke:#161414;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}",
    ".f{stroke:#161414;stroke-width:4.5;stroke-linejoin:round}",
    "svg{--ck:#efe9df}",
    ".A,.B,.C,.D,.S,.C1,.C2{animation:36s linear infinite}",
    ".A{animation-name:oA}.B{animation-name:oB}.C{animation-name:oC}.D{animation-name:oD}.S{animation-name:oS}",
    ".C1{animation-name:oC1}.C2{animation-name:oC2}",
    kf("oA", [([0, 36], "opacity:0"), (0.9, "opacity:1"), (14.2, "opacity:1"), (15, "opacity:0")]),
    kf("oB", [([0, 14.2, 36], "opacity:0"), (15, "opacity:1"), (20, "opacity:1"), (20.8, "opacity:0")]),
    kf("oC", [([0, 20, 36], "opacity:0"), (20.8, "opacity:1"), (27.7, "opacity:1"), (28.4, "opacity:0")]),
    kf("oD", [([0, 28.2, 36], "opacity:0"), (29.1, "opacity:1"), (34.4, "opacity:1"), (35.8, "opacity:0")]),
    kf("oS", [([0, 10.8, 36], "opacity:0"), (11.8, "opacity:.55"), (14.6, "opacity:.55"), (16.2, "opacity:0")]),
    kf("oC1", [([0, 24.2], "opacity:1"), ([24.8, 36], "opacity:0")]),
    kf("oC2", [([0, 24.2], "opacity:0"), ([24.8, 36], "opacity:1")]),
    # cameras (all 36 s, ease-in-out)
    ".cA,.cB,.cC,.cD,.cE,.hand,.eS,.eW,.blk,.slim,.hair,.brd,.aura,.blkB{animation:36s ease-in-out infinite}",
    ".cA{animation-name:cA}" + kf("cA", [([0, 36], "transform:scale(1)"), (6, "transform:scale(1.05)"),
                                         (11, "transform:scale(1.13) translate(-20px,10px)"),
                                         (15, "transform:scale(1.2) translate(-20px,10px)")]),
    ".cB{animation-name:cB}" + kf("cB", [([0, 14.2], "transform:scale(1.1)"), (15.4, "transform:scale(1)"),
                                         ([20.8, 36], "transform:scale(1.1)")]),
    ".cC{animation-name:cC}" + kf("cC", [([0, 20], "transform:scale(1)"), ([24.8, 36], "transform:scale(1.08)")]),
    ".cE{animation-name:cE}" + kf("cE", [([0, 24], "transform:scale(1.12)"), ([28.8, 36], "transform:scale(1)")]),
    ".cD{animation-name:cD}" + kf("cD", [([0, 28], "transform:scale(1)"), ([36], "transform:scale(1.08)")]),
    ".hand{animation-name:hd}" + kf("hd", [([0, 6, 36], "transform:translateY(300px);opacity:0"), (6.1, "opacity:1"), ([7.4, 14.2], "transform:translateY(0)"),
                                           ([15, 35.9], "transform:translateY(40px);opacity:1")]),
    ".eS{animation-name:eS}" + kf("eS", [([0, 7.6, 36], "opacity:1"), ([8, 35], "opacity:0")]),
    ".eW{animation-name:eW}" + kf("eW", [([0, 7.6, 36], "opacity:0"), ([8, 35], "opacity:1")]),
    ".blk{animation-name:bk;animation-timing-function:linear}" + kf("bk", [([0, 3, 3.25, 36], "opacity:0"), (3.1, "opacity:1")]),
    ".blkB{animation-name:bk2;animation-timing-function:linear}" + kf("bk2", [([0, 17.5, 17.75, 36], "opacity:0"), (17.6, "opacity:1")]),
    ".slim{animation-name:sl}" + kf("sl", [([0, 11.4, 36], "transform:scaleX(1)"), ([13.4, 35], "transform:scaleX(.88)")]),
    ".hair{transform-origin:0 -150px;animation-name:hr}" + kf("hr", [([0, 11.6, 36], "transform:scaleY(0);opacity:0"),
                                                                      (11.8, "transform:scaleY(.1);opacity:1"),
                                                                      ([13.4, 35], "transform:scaleY(1);opacity:1")]),
    ".brd{transform-origin:0 20px;animation-name:bd}" + kf("bd", [([0, 12, 36], "transform:scaleY(0);opacity:0"),
                                                                  (12.2, "transform:scaleY(.1);opacity:1"),
                                                                  ([14, 35], "transform:scaleY(1);opacity:1")]),
    ".aura{animation-name:au}" + kf("au", [([0, 10.8, 36], "opacity:0"), ([12, 35], "opacity:1")]),
    ".brth{animation:br 3s ease-in-out infinite alternate}@keyframes br{to{transform:translateY(4px)}}",
    ".spin{animation:sp 36s linear infinite}@keyframes sp{to{transform:rotate(60deg)}}",
    ".ua{animation:ua 2.2s ease-in-out infinite}@keyframes ua{50%{transform:rotate(-62deg)}0%,100%{transform:rotate(-8deg)}}",
    ".fa{animation:fa 2.2s ease-in-out infinite}@keyframes fa{50%{transform:rotate(124deg)}0%,100%{transform:rotate(16deg)}}",
    ".cu{animation:cu 2s ease-in-out infinite}@keyframes cu{50%{transform:rotate(138deg)}0%,100%{transform:rotate(8deg)}}",
    ".flx{transform-origin:0 150px;animation:fx 2s ease-in-out infinite}@keyframes fx{50%{transform:scale(1.05,.97)}}",
    ".sw{animation:sw 2.4s ease-in infinite}@keyframes sw{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(70px);opacity:0}}",
    ".ecg{animation:eg 2.8s linear infinite}@keyframes eg{to{transform:translateX(-182px)}}",
    ".drip{animation:dp 2.4s ease-in infinite}@keyframes dp{0%{opacity:0}30%{opacity:1;transform:none}100%{transform:translateY(16px);opacity:0}}",
    ".blan{animation:bl 4s ease-in-out infinite alternate}@keyframes bl{to{transform:translateY(-3px)}}",
    ".tear{animation:te 36s linear infinite}" + kf("te", [([0, 30], "opacity:0;transform:none"), (30.6, "opacity:1"), (33.5, "opacity:1"), ([34.5, 36], "opacity:0;transform:translateY(40px)")]),
    # placement: right third, phone = top centre
    ".pA,.pB,.pS{transform:translate(1290px,330px)}.pC{transform:translate(1350px,450px) scale(.95)}.pE{transform:translate(1330px,330px)}.pD{transform:translate(1300px,470px) scale(.95)}",
    "@media (max-aspect-ratio:3/2){.pA,.pB,.pS{transform:translate(1170px,330px) scale(.8)}.pC{transform:translate(1200px,450px) scale(.76)}.pE{transform:translate(1190px,330px) scale(.8)}.pD{transform:translate(1170px,470px) scale(.8)}}",
    "@media (max-aspect-ratio:4/3){.pA,.pB,.pS{transform:translate(1010px,320px) scale(.66)}.pC{transform:translate(1030px,420px) scale(.62)}.pE{transform:translate(1020px,320px) scale(.66)}.pD{transform:translate(1000px,440px) scale(.66)}}",
    "@media (max-aspect-ratio:3/4){.pA,.pB,.pS{transform:translate(800px,215px) scale(.56)}.pC{transform:translate(830px,250px) scale(.5)}.pE{transform:translate(812px,210px) scale(.55)}.pD{transform:translate(812px,300px) scale(.6)}}",
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}",
]

eyes_blink_chad = f"""<g class="blkB" opacity="0"><path d="M-124-62C-112-66-98-66-88-60V-48H-124Z" fill="var(--sk,#f2d4b4)"/><path d="M-121-52C-112-50-100-50-91-53" class="k"/></g>"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<!-- anabolic: meme edit, chud to yes-chad to the iron to the ward, 36 s loop -->
<style>{''.join(css)}</style>
<defs>
<radialGradient id="gA" cx="80%" cy="38%" r="45%"><stop offset="0" stop-color="#2b3a52"/><stop offset="1" stop-color="#121419"/></radialGradient>
<radialGradient id="gB" cx="80%" cy="36%" r="40%"><stop offset="0" stop-color="#3b5571"/><stop offset=".7" stop-color="#1d2733"/><stop offset="1" stop-color="#121419"/></radialGradient>
<radialGradient id="gC" cx="82%" cy="45%" r="45%"><stop offset="0" stop-color="#3a2a26"/><stop offset="1" stop-color="#121113"/></radialGradient>
<radialGradient id="gD" cx="80%" cy="40%" r="45%"><stop offset="0" stop-color="#243a3d"/><stop offset="1" stop-color="#0f1415"/></radialGradient>
<radialGradient id="gU"><stop offset="0" stop-color="#ffd25a" stop-opacity=".75"/><stop offset=".5" stop-color="#ffb52e" stop-opacity=".25"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient>
<radialGradient id="gV" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<clipPath id="scr"><rect x="32" y="-406" width="186" height="106"/></clipPath>
<g id="ch">{chadhead}</g>
<g id="ce">{calm_eye}</g>
<g id="cs">{sad_eye}</g>
</defs>
<rect width="1600" height="900" fill="#121419"/>
<!-- 1-3 chud at the desk, the vial, the morph -->
<g class="A" opacity="0"><rect width="1600" height="900" fill="url(#gA)"/>
<g class="pA"><g class="cA">
<g stroke="#262b36" stroke-width="3" fill="none"><rect x="-330" y="-300" width="150" height="200" rx="3"/><path d="M-320-120L-260-200L-220-150L-190-190"/><path d="M200-250H330M200-170H330"/></g>
<circle class="aura" cx="0" cy="-30" r="360" fill="url(#gU)"/>
{chud}{vial}{desk}
</g></g></g>
<!-- 4 yes-chad profile, resting frame -->
<g class="B"><rect width="1600" height="900" fill="url(#gB)"/>
<g class="pB"><g class="cB">
<circle cx="0" cy="-10" r="300" fill="#4a6581" opacity=".55"/><circle cx="0" cy="-10" r="300" fill="none" stroke="#6d89a6" stroke-width="3" opacity=".5"/>
<use href="#ch"/><use href="#ce"/>{eyes_blink_chad}{shirt}
</g></g></g>
<!-- morph speed lines over the cut -->
<g class="S" opacity="0"><g class="pS"><g class="spin"><path d="{speed}" fill="#f6e2a6"/></g></g></g>
<!-- 5 the iron: bench then curl -->
<g class="C" opacity="0"><rect width="1600" height="900" fill="url(#gC)"/>
<g class="C1"><g class="pC"><g class="cC">{bench}
<path class="sw" d="M60-140c-4 6-6 10-2 13c4-2 4-7 2-13z" fill="#bfe1f2" stroke="#161414" stroke-width="2"/></g></g></g>
<g class="C2" opacity="0"><g class="pE"><g class="cE">
<path d="M-260 300H300" stroke="#2c2a2e" stroke-width="6"/><path d="M200-300V300M240-300V300" stroke="#262429" stroke-width="12"/>
{curl}
<path class="sw" d="M-60-220c-4 6-6 10-2 13c4-2 4-7 2-13z" fill="#bfe1f2" stroke="#161414" stroke-width="2"/>
<path class="sw" style="animation-delay:-1.2s" d="M-118 60c-4 6-6 10-2 13c4-2 4-7 2-13z" fill="#bfe1f2" stroke="#161414" stroke-width="2"/>
</g></g></g></g>
<!-- 6 hospital bed -->
<g class="D" opacity="0"><rect width="1600" height="900" fill="url(#gD)"/>
<g class="pD"><g class="cD">{hosp}</g></g></g>
<rect width="1600" height="900" fill="url(#gV)"/>
</svg>
"""

open(sys.argv[1], "w").write(svg)
print(len(svg))
