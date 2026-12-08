# Limitless: the fractal street tile, modelled as 3D boxes and projected straight to vector
# polygons (no raster trace: window grids, cornices and fire escapes stay clean rectangles).
# Run: python3 street.py [out.part]   -> <g id="st"> ... </g>
# Pinhole camera at origin looking down +depth; screen x = 1180 + X/d, y = 280 - Z/d, where d is
# depth in "tile units" (near slice d=1 fills the 1600x900 frame, far slice d=2.2). Everything
# constant along the street projects to lines through the vanishing point (1180, 280), so a copy
# scaled 1/2.2 about the VP continues the tile exactly: the nested fractal zoom has no seam.
# Golden-hour "Manhattanhenge": sun at the far end of the street; left facades catch raking warm
# light, right facades sit in shadow, iron and people are dark silhouettes with a gold rim.
import random, sys
random.seed(7)
F = 2400.0          # world depth units per tile unit (longer lens = denser blocks)
G = -400.0          # ground (camera 5 m up)
M = 80.0            # units per metre
XL, XR = -1180.0, 420.0      # wall planes
SWL, SWR = -900.0, 180.0     # kerbs
GAP = (1.55, 1.80)           # cross street


def P(X, d, Z):
    return 1180 + X / d, 280 - Z / d


def n(v):   # integers: nested copies only shrink, so rounding never shows
    return str(int(round(v))) if abs(v - round(v)) > 0.05 or True else ""


def poly(pts):
    s = ""
    for i, (x, y) in enumerate(pts):
        s += ("M" if i == 0 else "L") + n(x) + " " + n(y)
    return s.replace("L-", "L-").replace(" -", "-") + "z"


ops = []        # painter's order; consecutive ops of one tone merge into one <path>


def add(fill, pts):
    ops.append((("f", fill), poly(pts)))


def line(col, w, pts):
    s = ""
    for i, (x, y) in enumerate(pts):
        s += ("M" if i == 0 else "L") + n(x) + " " + n(y)
    ops.append((("s", col, round(w, 1)), s.replace(" -", "-")))


def wallq(X, d0, d1, z0, z1):
    return [P(X, d0, z0), P(X, d1, z0), P(X, d1, z1), P(X, d0, z1)]


def endq(d, x0, x1, z0, z1):
    return [P(x0, d, z0), P(x1, d, z0), P(x1, d, z1), P(x0, d, z1)]


def groundq(x0, x1, d0, d1, z=G):
    return [P(x0, d0, z), P(x1, d0, z), P(x1, d1, z), P(x0, d1, z)]


# ---------------- ground ----------------
add("#1d140d", groundq(-9000, 9000, 1.0, 2.2))
for (a, b) in ((1.0, GAP[0]), (GAP[1], 2.2)):
    add("#3a2a1c", groundq(XL, SWL, a, b, G + 12))
    add("#2e2116", groundq(SWR, XR, a, b, G + 12))
# warm sheen down the middle of the avenue (lines through the VP: scale invariant)
add("#5a3a1e", groundq(-520, -260, 1.0, 2.2))
# lane dashes
for x in (-620, -350, -80):
    d = 1.0
    while d < 2.15:
        if not (GAP[0] - .08 < d < GAP[1] + .02):
            add("#6a5034", groundq(x - 7, x + 7, d, d + 0.05))
        d += 0.1
# crosswalks either side of the intersection
for (c0, c1) in ((1.47, 1.535), (1.815, 1.88)):
    x = SWL + 20
    while x + 40 < SWR:
        add("#8f7550", groundq(x, x + 42, c0, c1))
        x += 84
# stop line
add("#8f7550", groundq(SWL, SWR, 1.44, 1.448))

# ---------------- buildings ----------------
FL = 264.0      # floor height (3.3 m)
GF = 336.0      # ground floor


def top(nf):
    return G + GF + FL * (nf - 1) + 60


LIT = {"lime": "#a87a4c", "brick": "#80402a", "brown": "#5e3624", "tan": "#b07440"}
SHD = {"lime": "#3c2a1c", "brick": "#33190f", "brown": "#2a160d", "tan": "#40281a"}
left = [(1.00, 1.24, 10, "lime", 3, False), (1.24, 1.55, 5, "brick", 4, True),
        (1.80, 2.00, 6, "brown", 3, True), (2.00, 2.20, 8, "tan", 3, False)]
right = [(1.00, 1.30, 6, "brick", 4, True), (1.30, 1.55, 12, "lime", 3, False),
         (1.80, 2.20, 5, "brick", 5, True)]


def building(side, d0, d1, nf, mat, bays, fe, prev_top):
    X = XL if side < 0 else XR
    zt = top(nf)
    deep = X - 1700 if side < 0 else X + 1700
    lit = side < 0
    col = (LIT if lit else SHD)[mat]
    # blank party wall facing us above the previous (lower) neighbour or from the ground at a corner
    if prev_top < zt:
        add("#2a1a10" if lit else "#1a0f08", endq(d0, deep, X, prev_top, zt) if side < 0 else endq(d0, X, deep, prev_top, zt))
    add(col, wallq(X, d0, d1, G, zt))
    # cornice: dark shadow band + rim-lit top edge
    add("#1c120a" if lit else "#120a06", wallq(X, d0, d1, zt - 70, zt - 30))
    line("#ffd890" if lit else "#c98a40", 2.2 if lit else 1.4, [P(X, d0, zt), P(X, d1, zt)])
    # storefronts: dark band, warm lit shop glass, awnings
    add("#140c07", wallq(X, d0, d1, G, G + GF - 40))
    w = (d1 - d0) / bays
    for b in range(bays):
        a0, a1 = d0 + b * w + w * 0.12, d0 + (b + 1) * w - w * 0.12
        if random.random() < 0.7:
            add("#c8782c" if lit else "#9a5a24", wallq(X, a0, a1, G + 20, G + 230))
        add("#4a1812", wallq(X + (60 if side < 0 else -60), a0, a1, G + 250, G + 290))
    # window grid
    for f in range(1, nf):
        z0 = G + GF + FL * (f - 1) + 60
        for b in range(bays):
            a0, a1 = d0 + b * w + w * 0.24, d0 + (b + 1) * w - w * 0.24
            r = random.random()
            if lit:
                c = "#ffd98a" if r < .1 else ("#e49a46" if r < .32 else "#22140b")
            else:
                c = "#c07a30" if r < .1 else "#0f0805"
            add(c, wallq(X, a0, a1, z0, z0 + 150))
            add("#d9a878" if lit else "#4a3222", wallq(X, a0 - w * .03, a1 + w * .03, z0 - 14, z0))
    # fire escape: slatted platforms each floor, rails, alternating ladders
    if fe:
        o = 110 if side < 0 else -110
        e0, e1 = d0 + w * 0.6, d1 - w * 0.6
        for f in range(2, nf + 1):
            z = G + GF + FL * (f - 2) + 40
            add("#120906", [P(X, e0, z), P(X, e1, z), P(X + o, e1, z), P(X + o, e0, z)])
            line("#120906", 1.6, [P(X + o, e0, z), P(X + o, e0, z + 95), P(X + o, e1, z + 95), P(X + o, e1, z)])
            if f < nf:
                a, b2 = (e0, e1) if f % 2 else (e1, e0)
                line("#120906", 1.6, [P(X + o * .5, a, z), P(X + o * .5, b2, z + FL)])
        line("#120906", 1.6, [P(X + o, e1, G + GF + 40), P(X + o, e1, G + GF - 120)])
    return zt


def water_tower(X, d, base):
    # barrel on stilts with a conical cap, silhouetted against the sky
    x, y = P(X, d, base)
    s = 1 / d
    add("#160d07", [(x - 150 * s, y - 150 * s), (x + 150 * s, y - 150 * s), (x + 150 * s, y - 420 * s),
                    (x, y - 520 * s), (x - 150 * s, y - 420 * s)])
    line("#160d07", 2, [(x - 130 * s, y), (x - 110 * s, y - 150 * s), (x + 110 * s, y - 150 * s), (x + 130 * s, y)])
    line("#ffcf70", 1.2, [(x + 150 * s, y - 150 * s), (x + 150 * s, y - 420 * s), (x, y - 520 * s)])


# far to near so nearer walls cover the cross-street faces behind them
add("#24160c", endq(GAP[1], -7000, XL - 1700, G, top(6)))
add("#1a0f08", endq(GAP[1], XR + 1700, 7000, G, top(5)))
for side, rows in ((-1, left), (1, right)):
    tops = [G] + [top(r[2]) for r in rows]
    for i in reversed(range(len(rows))):
        d0, d1, nf, mat, bays, fe = rows[i]
        building(side, d0, d1, nf, mat, bays, fe, G if d0 == GAP[1] else tops[i])
water_tower(XL - 500, 1.40, top(5))
water_tower(XR + 600, 2.05, top(5))

# ---------------- street furniture ----------------
def lamp(X, d, s):
    a = P(X, d, G)
    b = P(X, d, G + 680)
    c = P(X + s * 230, d, G + 720)
    line("#0e0805", 3.2 / d, [a, b, c])
    hx, hy = P(X + s * 270, d, G + 705)
    add("#fff0c8", [(hx - 18 / d, hy), (hx + 18 / d, hy), (hx + 12 / d, hy + 7 / d), (hx - 12 / d, hy + 7 / d)])


lamp(SWL - 40, 1.12, 1)
lamp(SWL - 40, 1.98, 1)
lamp(SWR + 60, 1.36, -1)
# traffic light mast at the near corner of the intersection
tx = SWR + 70
line("#0e0805", 3.4 / 1.53, [P(tx, 1.53, G), P(tx, 1.53, G + 520), P(-420, 1.53, G + 520)])
for X in (-90, -330):
    x, y = P(X, 1.53, G + 510)
    add("#0e0805", [(x - 9, y), (x + 9, y), (x + 9, y + 44), (x - 9, y + 44)])
    add("#ff8a2a", [(x - 5, y + 5), (x + 5, y + 5), (x + 5, y + 13), (x - 5, y + 13)])

# ---------------- cars and people, far to near ----------------
things = []
CAB = ("#f7bd0a", "#d49606", "#a86e04")
DARK = ("#3a2c22", "#261b14", "#1c140e")


def car(X0, d0, kind):
    things.append((d0, "car", X0, kind))


def person(X, d, pose):
    things.append((d, "ped", X, pose))


car(-20, 1.10, CAB)
car(-760, 1.28, DARK)
car(-440, 1.62, CAB)
car(-20, 1.74, DARK)
car(-620, 1.96, CAB)
car(-300, 2.02, DARK)
for X, d, p in ((-1060, 1.10, 0), (-980, 1.34, 1), (-1100, 1.92, 1), (-940, 2.1, 0),
                (300, 1.22, 1), (250, 2.05, 0), (-700, 1.50, 2), (-560, 1.505, 3), (-150, 1.51, 2),
                (60, 1.85, 3)):
    person(X, d, p)

ROOF = ("#f2d98a",)


def box(x0, x1, d0, d1, z0, z1, top_c, back_c, side_c):
    D0, D1 = d0, d1
    if z1 < 0:
        add(top_c, [P(x0, D0, z1), P(x1, D0, z1), P(x1, D1, z1), P(x0, D1, z1)])
    if x1 < 0:
        add(side_c, [P(x1, D0, z0), P(x1, D1, z0), P(x1, D1, z1), P(x1, D0, z1)])
    elif x0 > 0:
        add(side_c, [P(x0, D0, z0), P(x0, D1, z0), P(x0, D1, z1), P(x0, D0, z1)])
    add(back_c, [P(x0, D0, z0), P(x1, D0, z0), P(x1, D0, z1), P(x0, D0, z1)])


def draw_car(X0, d0, kind):
    L = 400 / F
    W = 156
    X1 = X0 + W
    d1 = d0 + L
    # gold rim behind the silhouette (sun at the far end)
    add("#ffcf70", [P(X0 - 4, d1, G + 132), P(X1 + 4, d1, G + 132), P(X1 - 18, d1 - L * .35, G + 186),
                    P(X0 + 18, d1 - L * .35, G + 186)])
    # wheels
    for x in (X0 + 6, X1 - 30):
        add("#0a0604", [P(x, d0 + .004, G), P(x + 24, d0 + .004, G), P(x + 24, d0 + .004, G + 38), P(x, d0 + .004, G + 38)])
    sx = X1 if X1 < 0 else (X0 if X0 > 0 else None)
    if sx is not None:
        for t in (0.18, 0.78):
            cx, cy = P(sx, d0 + L * t, G + 30)
            r = 30 / (d0 + L * t)
            add("#0a0604", [(cx - r * .45, cy - r), (cx + r * .45, cy - r), (cx + r * .45, cy + r * .2), (cx - r * .45, cy + r * .2)])
    box(X0, X1, d0, d1, G + 26, G + 110, kind[0], kind[1], kind[2])
    # cabin + rear window + side glass
    c0, c1 = d0 + L * .28, d0 + L * .72
    box(X0 + 14, X1 - 14, c0, c1, G + 110, G + 180, kind[0], kind[1], kind[2])
    add("#1a1210", [P(X0 + 24, c0, G + 116), P(X1 - 24, c0, G + 116), P(X1 - 28, c0, G + 172), P(X0 + 28, c0, G + 172)])
    add("#e8b060", [P(X0 + 30, c0, G + 150), P(X0 + 70, c0, G + 168), P(X0 + 50, c0, G + 168), P(X0 + 28, c0, G + 158)])
    # taillights + bumper
    add("#d2301c", [P(X0 + 4, d0, G + 80), P(X0 + 30, d0, G + 80), P(X0 + 30, d0, G + 100), P(X0 + 4, d0, G + 100)])
    add("#d2301c", [P(X1 - 30, d0, G + 80), P(X1 - 4, d0, G + 80), P(X1 - 4, d0, G + 100), P(X1 - 30, d0, G + 100)])
    add("#140c08", [P(X0, d0 - .002, G + 26), P(X1, d0 - .002, G + 26), P(X1, d0 - .002, G + 46), P(X0, d0 - .002, G + 46)])
    if kind is CAB:   # roof light box, no text
        box(X0 + 58, X1 - 58, d0 + L * .45, d0 + L * .55, G + 180, G + 200, "#fff2c0", "#f0d68a", "#c9a860")


# walking silhouette, 100 units tall, feet at origin; poses: 0/1 back view stride, 2/3 crossing (side)
PED = [
    [(-3, -86), (3, -86), (12, -81), (14, -68), (16, -50), (12, -48), (11, -60), (11, -44), (10, -22), (11, -1),
     (5, -1), (3, -24), (0, -42), (-3, -24), (-7, -2), (-12, -2), (-9, -24), (-11, -44), (-11, -60), (-12, -48),
     (-16, -50), (-14, -68), (-12, -81)],
    [(-3, -86), (3, -86), (12, -81), (15, -66), (14, -49), (10, -50), (11, -62), (10, -44), (8, -22), (7, -1),
     (2, -1), (2, -24), (0, -40), (-2, -24), (-4, -2), (-9, -3), (-8, -24), (-10, -44), (-11, -62), (-11, -50),
     (-15, -49), (-15, -66), (-12, -81)],
    [(-2, -86), (5, -84), (7, -76), (8, -60), (14, -46), (10, -44), (6, -54), (7, -44), (12, -24), (17, -3), (11, -2),
     (4, -22), (-1, -30), (-6, -14), (-12, -2), (-17, -4), (-9, -20), (-6, -44), (-8, -62), (-12, -48), (-15, -50),
     (-10, -70), (-6, -82)],
    [(2, -86), (-5, -84), (-7, -76), (-8, -60), (-14, -46), (-10, -44), (-6, -54), (-7, -44), (-12, -24), (-17, -3),
     (-11, -2), (-4, -22), (1, -30), (6, -14), (12, -2), (17, -4), (9, -20), (6, -44), (8, -62), (12, -48), (15, -50),
     (10, -70), (6, -82)],
]


def draw_ped(X, d, pose):
    fx, fy = P(X, d, G)
    s = 1.4 / d     # 1.75 m person
    pts = [(fx + x * s, fy + y * s) for x, y in PED[pose]]
    add("#ffcf70", [(x + 1.2, y - 1.6) for x, y in pts])
    add("#100a06", pts)
    hx, hy = fx, fy - 93 * s
    add("#ffcf70", [(hx - 6 * s + 1.2, hy - 1.6), (hx + 1.2, hy - 8 * s - 1.6), (hx + 6 * s + 1.2, hy - 1.6), (hx + 1.2, hy + 7 * s - 1.6)])
    add("#100a06", [(hx - 6 * s, hy), (hx - 4 * s, hy - 6 * s), (hx, hy - 8 * s), (hx + 4 * s, hy - 6 * s), (hx + 6 * s, hy),
                    (hx + 4 * s, hy + 6 * s), (hx, hy + 8 * s), (hx - 4 * s, hy + 6 * s)])


for d, kind, X, k in sorted(things, key=lambda t: -t[0]):
    (draw_car if kind == "car" else draw_ped)(X, d, k)

# ---------------- emit ----------------
out, cur, buf = [], None, ""
for key, d in ops + [(None, "")]:
    if key != cur and cur is not None:
        if cur[0] == "f":
            out.append(f'<path fill="{cur[1]}" d="{buf}"/>')
        else:
            out.append(f'<path fill="none" stroke="{cur[1]}" stroke-width="{n(cur[2])}" stroke-linejoin="round" d="{buf}"/>')
        buf = ""
    cur, buf = key, buf + d
svg = '<g id="st">' + "".join(out) + "</g>"
open(sys.argv[1] if len(sys.argv) > 1 else "st.part", "w").write(svg)
print(len(svg), "chars")
