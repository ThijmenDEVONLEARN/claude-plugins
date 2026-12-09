# hand-built vector parts: TEST IS BEST shirt (over body_fdb), hospital sheet, bed, IV pole, monitor
import math
import numpy as np
from make import P, blurm, erode, dilate, region, num, ink_strokes, borders

G = {"T": [[(0, 0), (5, 0), (5, 1.8), (3.4, 1.8), (3.4, 7), (1.6, 7), (1.6, 1.8), (0, 1.8)]],
     "E": [[(0, 0), (5, 0), (5, 1.7), (1.9, 1.7), (1.9, 2.7), (4.4, 2.7), (4.4, 4.3), (1.9, 4.3), (1.9, 5.3), (5, 5.3), (5, 7), (0, 7)]],
     "S": [[(5, 0), (5, 1.7), (1.9, 1.7), (1.9, 2.7), (5, 2.7), (5, 7), (0, 7), (0, 5.3), (3.1, 5.3), (3.1, 4.3), (0, 4.3), (0, 0)]],
     "I": [[(0, 0), (1.9, 0), (1.9, 7), (0, 7)]],
     "B": [[(0, 0), (4.1, 0), (5, .9), (5, 2.6), (4.4, 3.4), (5, 4.1), (5, 6.1), (4.1, 7), (0, 7)],
           [(1.9, 1.5), (3.2, 1.5), (3.2, 2.7), (1.9, 2.7)], [(1.9, 4.2), (3.2, 4.2), (3.2, 5.5), (1.9, 5.5)]]}
GW = {"T": 5, "E": 5, "S": 5, "I": 1.9, "B": 5}


def poly(pts):
    """absolute M + relative l, closed."""
    r = [(round(x, 1), round(y, 1)) for x, y in pts]
    s = f"M{num(r[0][0])} {num(r[0][1])}l"
    cx, cy = r[0]
    vals = []
    for x, y in r[1:]:
        vals += [num(round(x - cx, 1)), num(round(y - cy, 1))]
        cx, cy = x, y
    return (s + " ".join(vals) + "z").replace(" -", "-")


def text_path(txt, cx, cy, size, bend=0.0):
    """block letters as paths, centred at cx, baseline-centre cy; bend follows a chest curve."""
    k = size / 7
    adv = [GW[c] + 0.9 if c != " " else 2.6 for c in txt]
    total = (sum(adv) - 0.9) * k
    x = cx - total / 2
    d = ""
    for c, a in zip(txt, adv):
        if c != " ":
            mx = x + GW[c] * k / 2 - cx
            dy = bend * mx * mx
            ang = math.atan(2 * bend * mx)
            ca, sa = math.cos(ang), math.sin(ang)
            for ring in G[c]:
                pts = []
                for gx, gy in ring:
                    px, py = (gx - GW[c] / 2) * k, (gy - 3.5) * k
                    pts.append((x + GW[c] * k / 2 + px * ca - py * sa, cy + dy + px * sa + py * ca))
                d += poly(pts)
        x += a * k
    return d


def shirt(d, fr, an):
    """tight black tee: round neckline, matte cloth, stretch folds, sleeves torn at the biceps, TEST IS BEST."""
    from make import smooth_d
    skin = d["a"] & (d["kind"] == 0)
    torso = region(d, ["core", "ab", "trap", "lat", "pec", "serr", "delt"]) & skin
    H, W = skin.shape
    yy, xx = np.mgrid[0:H, 0:W]
    out_m = np.zeros_like(skin)
    for s, sh in ((1, an["shoulder_l"]), (-1, an["shoulder_r"])):
        bi = region(d, [f"bi{s}"]) & skin
        dx, dy = xx - sh[0], yy - sh[1]
        ang = np.arctan2(dy, dx)
        lim = 70 + 9 * np.abs(((ang * 7) % 2) - 1)  # ragged tear line
        out_m |= bi & (np.hypot(dx, dy) < lim)
    m = torso | out_m
    nb, nt = an["neck_base"], an["neck_top"]
    neck = region(d, ["neck"])
    ys, xs = np.nonzero(neck)
    rx = abs(an["shoulder_l"][0] - an["shoulder_r"][0]) * 0.3
    ry = rx * 0.75
    cyn = nb[1] + ry * 0.12 - ry
    m &= ~(((xx - nb[0]) / rx) ** 2 + ((yy - cyn) / ry) ** 2 < 1) & ~(yy < cyn) & ~neck  # wide round neckline
    m &= yy < an["waist"][1] - 18
    m = blurm(m, 1.5)
    lum = d["lum"]
    hi = blurm(blurm(erode(m, 5) & (lum >= np.quantile(lum[m], 0.82)), 4), 3)  # matte: a few soft sheens only
    o = f'<use href="#body_fdb_shirt-s" class="tsh" transform="translate(1.2 1.4)"/><g class="ts"><path id="body_fdb_shirt-s" d="{fr.path(m, turd=20, opttol=1.0)}"/></g>'
    o += P("ts1", fr.path(hi, turd=60, opttol=1.4, alphamax=1.3))
    o += ink_strokes(d, erode(m, 4), fr, minlen=40).replace('class="l', 'class="tl')
    # collar rib: arc under the neck
    c = fr.pt((nb[0], cyn))
    rxu, ryu = rx * fr.sc, ry * fr.sc
    arc = [(c[0] + rxu * math.cos(t), c[1] + ryu * math.sin(t)) for t in np.linspace(0.15, math.pi - 0.15, 7)]
    o += f'<path class="tc" d="{smooth_d(arc, every=1)}"/>'
    # stretch folds: pulled from the armpits toward the sternum, strain lines across the belly
    sl, sr, wa = fr.pt(an["shoulder_l"]), fr.pt(an["shoulder_r"]), fr.pt(an["waist"])
    cx = fr.pt(nb)[0]
    f = ""
    for sgn, sp in ((1, sl), (-1, sr)):
        for k, (dy, bend) in enumerate(((6, 3), (12, 5), (19, 4))):
            p0 = (sp[0] - sgn * 4, sp[1] + dy)
            p2 = (cx + sgn * (6 + 4 * k), sp[1] + dy + 10 + 3 * k)
            p1 = ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2 - bend)
            f += smooth_d([p0, p1, p2], every=1)
    for k in range(2):
        y = wa[1] - 10 - 9 * k
        f += smooth_d([(cx - 18 + 2 * k, y), (cx, y + 2.5), (cx + 17 - 2 * k, y - 1)], every=1)
    o += f'<path class="tf" d="{f}"/>'
    # letters: two big lines across the chest
    chest = abs(sl[0] - sr[0])
    size = chest / 5.0
    pec = region(d, ["pec"]) & skin
    ys, xs = np.nonzero(pec)
    y0 = fr.pt((0, np.quantile(ys, 0.3)))[1] + size * 0.3
    o += P("tx", text_path("TEST IS", cx, y0, size, 0.003) + text_path("BEST", cx, y0 + size * 1.45, size * 1.25, 0.003))
    return o


def _jag(cx, cy, w, h, n, seed):
    import random
    rng = random.Random(seed)
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 if i % 2 == 0 else rng.uniform(0.55, 0.8)
        pts.append((cx + w / 2 * r * math.cos(t), cy + h / 2 * r * math.sin(t)))
    return poly(pts)


SHREDS_VB = "0 0 80 40"
SHREDS = ('<symbol id="shirt_shreds" viewBox="0 0 80 40">'
          + "".join(f'<path id="shred{i}" class="ts" d="{_jag(cx, cy, w, h, n, i)}"/>'
                    for i, (cx, cy, w, h, n) in enumerate(((12, 12, 20, 11, 9), (34, 22, 15, 20, 11), (56, 12, 22, 10, 9), (70, 30, 12, 13, 7))))
          + "</symbol>")


def sheet_and_frame(d, fr, an):
    """hospital sheet from the waist over the (absent) legs; grows the frame to the bed."""
    nb, wa = an["neck_base"], an["waist"]
    ppm = (wa[1] - nb[1]) / 0.68 * fr.sc  # units per metre
    cx = fr.pt(nb)[0]
    top = fr.pt(wa)[1] - 0.05 * ppm
    bot = top + 1.0 * ppm
    hw = 0.4 * ppm
    # outline: wavy top fold edge, draped sides, bottom past the feet
    pts = []
    for i in range(9):
        t = i / 8
        pts.append((cx - hw + 2 * hw * t, top + 3 * math.sin(t * 9) + (2 if i % 2 else -1)))
    side = [(cx + hw + 4 * math.sin(k), top + (bot - top) * k / 6) for k in range(1, 7)]
    bottom = [(cx + hw * 0.9, bot), (cx - hw * 0.9, bot)]
    lside = [(cx - hw - 4 * math.sin(k + 1), bot - (bot - top) * k / 6) for k in range(1, 6)]
    from make import smooth_d
    outline = pts + side + bottom + lside + [pts[0]]
    dd = smooth_d(outline, every=1) + "z"
    o = f'<path class="bs" d="{dd}"/>'
    # folds: long soft strokes down the legs, a shadow valley between them
    folds = ""
    for x0, x1, a in ((-0.02, -0.05, 6), (0.03, 0.02, -5), (-0.2, -0.22, 4), (0.2, 0.23, -4), (-0.1, -0.13, 3)):
        p = [(cx + x0 * ppm + a * math.sin(k * 0.9), top + 8 + (bot - top - 16) * k / 6) for k in range(7)]
        p = [(x + (x1 - x0) * ppm * k / 6, y) for k, (x, y) in enumerate(p)]
        folds += smooth_d(p, every=1)
    o += f'<path class="bf" d="{folds}"/>'
    # shading that shows the legs under the cloth: valley between them, both outer flanks, knee folds
    sh = ""
    for x0, w_ in ((0.0, 0.05), (-0.31, 0.06), (0.31, 0.06)):
        xc = cx + x0 * ppm
        sh += poly([(xc, top + 14), (xc + w_ * ppm, top + (bot - top) * 0.45), (xc + w_ * 0.3 * ppm, bot - 6),
                    (xc - w_ * 0.3 * ppm, bot - 6), (xc - w_ * ppm, top + (bot - top) * 0.45)])
    o = o.replace('<path class="bf"', f'<path class="bsh" d="{sh}"/><path class="bf"', 1)
    kn = top + (bot - top) * 0.5
    kf = ""
    for sgn in (1, -1):
        xk = cx + sgn * 0.15 * ppm
        kf += smooth_d([(xk - 0.09 * ppm, kn - 4), (xk, kn + 4), (xk + 0.09 * ppm, kn - 3)], every=1)
        kf += smooth_d([(xk - 0.07 * ppm, kn + 7), (xk, kn + 12), (xk + 0.06 * ppm, kn + 8)], every=1)
    o += f'<path class="bf" d="{kf}"/>'
    # turned-down hem band
    hem = [(cx - hw + 3, top + 7), (cx, top + 10), (cx + hw - 3, top + 7)]
    o += f'<path class="bf" d="{smooth_d(hem, every=1)}"/>'
    return o, bot, fr.y0 + (top + 6) / fr.sc


def bed(ox, bw, h, cx, neck_y):
    """overhead hospital bed, x from ox, width bw, in the body_bed frame."""
    o = f'<rect class="bdf" x="{num(ox)}" y="2" width="{num(bw)}" height="{num(h-4)}" rx="9"/>'
    o += f'<rect class="bdm" x="{num(ox+6)}" y="12" width="{num(bw-12)}" height="{num(h-22)}" rx="7"/>'
    for x in (ox + 1, ox + bw - 7):  # side rails
        o += f'<rect class="bdr" x="{num(x)}" y="{num(h*0.16)}" width="6" height="{num(h*0.42)}" rx="3"/>'
    o += f'<rect class="bdr" x="{num(ox+4)}" y="3" width="{num(bw-8)}" height="7" rx="3.5"/>'  # head board
    pw = min(80, bw * 0.5)
    o += f'<path class="bdp" d="M{num(cx-pw/2)} {num(neck_y-40)}q{num(pw/2)} -9 {num(pw)} 0q4 16 0 34q{num(-pw/2)} 8 {num(-pw)} 0q-4 -17 0 -34z"/>'
    o += f'<path class="bf" d="M{num(cx-pw/2+8)} {num(neck_y-30)}q8 4 6 14M{num(cx+pw/2-8)} {num(neck_y-28)}q-9 5-5 13"/>'
    return o


def iv(ivw, top, a):
    """IV stand left of the bed (side view reads in the overhead shot), tube taped to the near forearm."""
    from make import smooth_d
    x = ivw * 0.45
    yb = top + 175  # base of the pole
    o = f'<path class="ivp" d="M{num(x)} {num(top-30)}V{num(yb)}M{num(x-9)} {num(top-30)}h18M{num(x-12)} {num(yb)}h24"/>'
    o += "".join(f'<circle class="bdr" cx="{num(x+dx)}" cy="{num(yb+3)}" r="3"/>' for dx in (-12, 0, 12))
    o += f'<rect class="ivb" x="{num(x-17)}" y="{num(top-27)}" width="15" height="24" rx="5"/><rect class="ivf" x="{num(x-15)}" y="{num(top-17)}" width="11" height="12" rx="3"/>'
    e_, w_ = a["elbow_r"], a["wrist_r"]
    t = ((e_[0] * 0.45 + w_[0] * 0.55), (e_[1] * 0.45 + w_[1] * 0.55))
    p0 = (x - 9.5, top - 3)
    o += f'<path class="ivt" d="{smooth_d([p0, (p0[0] - 2, top + 30), (t[0] - 18, t[1] - 25), t], every=1)}"/>'
    o += f'<rect class="ivtp" x="{num(t[0]-4)}" y="{num(t[1]-3)}" width="8" height="6" rx="1.5" transform="rotate(20 {num(t[0])} {num(t[1])})"/>'
    return o


IV = ('<symbol id="iv" fill-rule="evenodd" viewBox="0 0 60 70">'
      '<path class="bdr" d="M30 35 8 27m22 8 22-9m-22 9-14 18m14-18 15 17m-15-17-1 24" style="fill:none;stroke-width:3"/>'
      '<g class="bdr"><circle cx="8" cy="27" r="3"/><circle cx="52" cy="26" r="3"/><circle cx="16" cy="53" r="3"/><circle cx="45" cy="52" r="3"/><circle cx="29" cy="59" r="3"/></g>'
      '<circle class="bdr" cx="30" cy="35" r="3.5"/>'
      '<path class="bdr" d="M30 35 30 12M20 12h20" style="fill:none;stroke-width:2"/>'
      '<rect class="ivb" x="14" y="2" width="14" height="19" rx="4"/><rect class="ivf" x="16" y="9" width="10" height="10" rx="2.5"/>'
      '<path class="ivt" d="M21 21q2 14 13 22t24 8"/></symbol>')
MON = ('<symbol id="monitor" fill-rule="evenodd" viewBox="0 0 96 82">'
       '<path class="bdr" d="M44 64h8v12h-8zM30 76h36v4H30z"/>'
       '<rect class="mnb" x="2" y="2" width="92" height="64" rx="7"/>'
       '<rect class="mns" x="9" y="8" width="66" height="50" rx="3"/>'
       '<g class="mnk"><circle cx="85" cy="16" r="3"/><circle cx="85" cy="27" r="3"/><rect x="81" y="38" width="8" height="16" rx="2"/></g>'
       '<path class="mnl" d="M10 9.5h64" /></symbol>')
