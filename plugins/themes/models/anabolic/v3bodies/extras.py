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
    """tight black tee over the fdb torso; sleeves torn open at the biceps; TEST IS BEST."""
    names = d["names"]
    skin = d["a"] & (d["kind"] == 0)
    torso = region(d, ["core", "ab", "trap", "lat", "pec", "serr", "delt"]) & skin
    H, W = skin.shape
    yy, xx = np.mgrid[0:H, 0:W]
    out_m = np.zeros_like(skin)
    for s, sh in ((1, an["shoulder_l"]), (-1, an["shoulder_r"])):
        bi = region(d, [f"bi{s}"]) & skin
        dx, dy = xx - sh[0], yy - sh[1]
        ang = np.arctan2(dy, dx)
        rr = np.hypot(dx, dy)
        lim = 70 + 9 * np.abs(((ang * 7) % 2) - 1)  # ragged tear line
        out_m |= bi & (rr < lim)
    m = (torso | out_m)
    nb = an["neck_base"]
    m &= ~dilate(region(d, ["neck"]), 7)  # crew neck around the stub
    m &= yy < an["waist"][1] - 18
    m = blurm(m, 1.5)
    lum = d["lum"]
    hi = blurm(erode(m, 4) & (lum >= np.quantile(lum[m], 0.72)), 3)
    o = f'<use href="#body_fdb_shirt-s" class="tsh" transform="translate(1.2 1.4)"/><g class="ts"><path id="body_fdb_shirt-s" d="{fr.path(m, turd=20, opttol=1.0)}"/></g>'
    o += P("ts1", fr.path(hi, turd=40, opttol=1.3, alphamax=1.3))
    # seams/stretch: the label borders under the cloth, drawn faint
    o += ink_strokes(d, erode(m, 3), fr, minlen=34).replace('class="l', 'class="tl')
    # letters across the chest
    pec = region(d, ["pec"]) & skin
    ys, xs = np.nonzero(pec)
    cx = fr.pt((nb[0], 0))[0]
    y0 = fr.pt((0, np.quantile(ys, 0.35)))[1]
    y1 = fr.pt((0, np.quantile(ys, 0.8)))[1]
    size = (y1 - y0) * 0.68
    o += P("tx", text_path("TEST IS", cx, y0, size, 0.004) + text_path("BEST", cx, y1, size * 1.15, 0.004))
    return o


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
    # turned-down hem band
    hem = [(cx - hw + 3, top + 7), (cx, top + 10), (cx + hw - 3, top + 7)]
    o += f'<path class="bf" d="{smooth_d(hem, every=1)}"/>'
    return o, bot, fr.y0 + (top + 6) / fr.sc


def bed(w, h, cx, neck_y):
    """overhead hospital bed in the body_bed frame."""
    o = f'<rect class="bdf" x="2" y="2" width="{num(w-4)}" height="{num(h-4)}" rx="9"/>'
    o += f'<rect class="bdm" x="9" y="13" width="{num(w-18)}" height="{num(h-24)}" rx="7"/>'
    for x in (4, w - 10):  # side rails
        o += f'<rect class="bdr" x="{num(x)}" y="{num(h*0.18)}" width="6" height="{num(h*0.5)}" rx="3"/>'
    o += f'<rect class="bdr" x="6" y="3" width="{num(w-12)}" height="7" rx="3.5"/>'  # head board
    pw = min(90, w * 0.55)
    o += f'<path class="bdp" d="M{num(cx-pw/2)} {num(neck_y-42)}q{num(pw/2)} -9 {num(pw)} 0q4 16 0 34q{num(-pw/2)} 8 {num(-pw)} 0q-4 -17 0 -34z"/>'
    o += f'<path class="bf" d="M{num(cx-pw/2+8)} {num(neck_y-32)}q8 4 6 14M{num(cx+pw/2-8)} {num(neck_y-30)}q-9 5-5 13"/>'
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
