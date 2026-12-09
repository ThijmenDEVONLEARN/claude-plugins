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


def shirt_mask(d, an):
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
    return blurm(m, 1.5), cyn, rx, ry


def shirt(d, fr, an):
    """tight black tee: round neckline, matte cloth, pull folds, sleeves torn at the biceps, TEST IS BEST."""
    from make import smooth_d
    skin = d["a"] & (d["kind"] == 0)
    m, cyn, rx, ry = shirt_mask(d, an)
    nb = an["neck_base"]
    o = f'<use href="#body_fdb_shirt-s" class="tsh" transform="translate(1.2 1.4)"/><g class="ts"><path id="body_fdb_shirt-s" d="{fr.path(m, turd=20, opttol=1.0)}"/></g>'
    o += ink_strokes(d, erode(m, 4), fr, minlen=110).replace('class="l', 'class="tl')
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
    o += '<path id="shtx" class="tx" d="%s"/>' % (text_path("TEST IS", cx, y0, size, 0.003) + text_path("BEST", cx, y0 + size * 1.45, size * 1.25, 0.003))
    return o


FLY = {}


def shreds(d, fr, an):
    """the shirt torn into 5 long ragged strips (same frame as body_fdb_shirt), each a <g id=shredN> with its print."""
    m = shirt_mask(d, an)[0]
    pec = region(d, ["pec"])
    ys, xs = np.nonzero(pec)
    c = (an["neck_base"][0], np.quantile(ys, 0.6))
    H, W = m.shape
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot(xx - c[0], yy - c[1])
    ang = np.degrees(np.arctan2(yy - c[1], xx - c[0]))
    ang = (ang + 100) % 360  # 0 = straight up-left of the collar seam
    cuts = [0, 75, 150, 210, 285, 360]  # strip borders, degrees from the collar
    o = ""
    for i in range(5):
        jag = 9 * np.sin(r / 9 + i) + 6 * np.sign(np.sin(r / 4.5 + 2 * i))  # ragged tear line
        lo = cuts[i] + (jag if i else 0)
        hi = cuts[i + 1] + (9 * np.sin(r / 9 + i + 1) + 6 * np.sign(np.sin(r / 4.5 + 2 * i + 2)) if i < 4 else 0)
        sm = m & (ang >= lo) & (ang < hi)
        o += (f'<g id="shred{i}"><path id="shp{i}" class="ts" d="{fr.path(sm, turd=20, opttol=1.6, alphamax=0.9)}"/>'
              f'<clipPath id="shc{i}"><use href="#shp{i}"/></clipPath><use href="#shtx" clip-path="url(#shc{i})"/></g>')
        a = math.radians((cuts[i] + cuts[i + 1]) / 2 - 100)
        sy, sx = np.nonzero(sm)
        FLY[f"shred{i}"] = {"from": fr.pt((sx.mean(), sy.mean())), "fly": [round(140 * math.cos(a)), round(140 * math.sin(a) - 40)],
                            "spin": (-1) ** i * (25 + 10 * i)}
    return o


PODIUM_VB = "0 0 240 70"
PODIUM = ('<symbol id="podium" fill-rule="evenodd" viewBox="0 0 240 70">'
          '<path class="pdt" d="M10 3H230L240 16H0z"/><path class="pdf" d="M0 16H240V70H0z"/>'
          '<path class="pdl" d="M4 21H236M60 16V70M180 16V70"/></symbol>')


def dl_rig(a, ppu):
    """keyframes for the deadlift rig, symbol units. a: dl_torso anchors, ppu: units per metre."""
    hip, ank, sh, kn, bar = (np.array(a[k], float) for k in ("hip", "ankle", "shoulder_mid", "knee", "bar_centre"))
    face = -1 if a["front"][0] < hip[0] else 1  # image direction the figure faces

    def rot(p, deg, c):
        t = math.radians(deg)
        v = p - c
        return c + np.array([v[0] * math.cos(t) - v[1] * math.sin(t), v[0] * math.sin(t) + v[1] * math.cos(t)])

    def pose(th):
        legs = -face * th * 0.3  # legs lean so the hips travel back
        tor = face * th  # torso hinges forward (svg degrees, + = clockwise)
        h2 = rot(hip, legs, ank)
        s2 = h2 + rot(sh, tor, hip) - hip
        return legs, tor, h2 - hip, s2 - sh, rot(kn, legs, ank)
    # bottom: bar just below the knees
    th = next(t for t in np.arange(10, 90, 0.5) if bar[1] + pose(t)[3][1] > pose(t)[4][1] - 0.02 * ppu)  # bar at the knees
    keys = []
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        legs, tor, dh, ds, _ = pose(th * t)
        keys.append({"t": t, "dl_legs": f"rotate({legs:.1f} {num(ank[0])} {num(ank[1])})",
                     "dl_torso": f"translate({dh[0]:.1f} {dh[1]:.1f}) rotate({tor:.1f} {num(hip[0])} {num(hip[1])})",
                     "dl_arms+dl_bar+dl_bar_far": f"translate({ds[0]:.1f} {ds[1]:.1f})",
                     "head_counter_rotate": round(-tor * 0.7, 1)})
    return {"hip_pivot": [round(hip[0], 1), round(hip[1], 1)], "ankle_pivot": [round(ank[0], 1), round(ank[1], 1)],
            "lockout_deg": 0, "bottom_torso_deg": round(face * th, 1), "bottom_legs_deg": round(-face * th * 0.3, 1),
            "layers": ["dl_bar_far", "dl_legs", "dl_torso", "head (inside the torso transform)", "dl_bar", "dl_arms"],
            "keys": keys}


def fist_lines(d, fr):
    """finger creases + thumb on the curl fist (side view), in the forearm frame."""
    from make import smooth_d
    an = d["anch"]
    g, w = np.array(an["grip_r"]), np.array(an["wrist_r"])
    u = (g - w) / np.linalg.norm(g - w)
    f = np.array([-u[1], u[0]]) * (1 if an["front"][0] > an["hip"][0] else -1)
    if np.dot(f, [1 if an["front"][0] > an["hip"][0] else -1, 0]) < 0:
        f = -f
    rr = 0.08 * an["ppm"]
    P_ = lambda a_, b_: fr.pt(g + u * a_ * rr + f * b_ * rr)
    o = "".join(smooth_d([P_(k, 0.95), P_(k + 0.08, 0.62), P_(k * 0.7, 0.3)], every=1) for k in (-0.3, 0.12, 0.5))
    o += smooth_d([P_(-0.75, 0.7), P_(-0.3, 0.55), P_(-0.05, 0.15)], every=1)  # thumb over the index finger
    return f'<path class="l2" d="{o}"/>'


def hands(d, fr, an):
    """open hands palm-down on the sheet at the grip anchors (overhead hospital view)."""
    from make import smooth_d
    ppm = an["ppm"]
    out = ""
    for gk, wk in (("grip_l", "wrist_l"), ("grip_r", "wrist_r")):
        w, g = np.array(an[wk]), np.array(an[gk])
        u = (g - w) / np.linalg.norm(g - w)
        v = np.array([-u[1], u[0]])
        if np.dot(v, np.array(an["neck_base"]) - w) < 0:
            v = -v  # v points to the body: the thumb side
        L = lambda x, y: fr.pt(w + u * x * ppm + v * y * ppm)
        palm = [(-.01, -.042), (.05, -.05), (.1, -.048), (.112, -.03), (.115, -.008), (.113, .014), (.108, .034), (.095, .047),
                (.05, .05), (-.01, .043)]
        thumb = [(.015, .04), (.06, .075), (.085, .085), (.092, .074), (.07, .05), (.05, .035)]
        fingers = ""
        for k, (y0, ln) in enumerate(((-.036, .065), (-.014, .08), (.008, .078), (.028, .066))):
            fingers += smooth_d([L(.09, y0), L(.09 + ln * .5, y0 - .002 * k), L(.09 + ln, y0 - .003)], every=1)
        fingers += smooth_d([L(*p) for p in thumb[:4]], every=1)
        k_ = ppm * fr.sc
        out += (f'<g class="hdf" style="stroke-width:{k_ * .026:.1f}"><path id="hf{gk}" d="{fingers}"/></g>'
                f'<use href="#hf{gk}" class="hdi" style="stroke-width:{k_ * .026 - 2.2:.1f}"/>'
                f'<path class="sb" d="{smooth_d([L(*p) for p in palm], every=1)}z"/>'
                f'<path class="l1" d="{smooth_d([L(.03, .03), L(.06, .012), L(.08, -.01)], every=1)}"/>')
    return out




def sheet_and_frame(d, fr, an):
    """hospital sheet from the waist over the (absent) legs; grows the frame to the bed."""
    nb, wa = an["neck_base"], an["waist"]
    ppm = (wa[1] - nb[1]) / 0.68 * fr.sc  # units per metre
    cx = fr.pt(nb)[0]
    top = fr.pt(wa)[1] - 0.1 * ppm  # over the hips: hides the cut where the body ends
    bot = top + 1.0 * ppm
    hw = 0.36 * ppm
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
