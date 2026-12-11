# renders (r/POSE.png shade + r/POSE-id.png labels/depth) -> inked, cel-shaded <symbol>s.
# usage: $PY make.py   -> parts/*.part, anchors.json
import json, math, os, random, sys
import numpy as np
import potrace
from PIL import Image, ImageFilter
sys.path.insert(0, "/home/user/claude-plugins/plugins/themes/tools")
from trace import path_d, num  # noqa: E402
from lines import thin, chains, rdp  # noqa: E402

R = "r"
os.makedirs("parts", exist_ok=True)
SC = 0.34  # render px -> symbol units


def srgb8(v):
    return round(255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))


def load(pose):
    sh = Image.open(f"{R}/{pose}.png").convert("RGBA")
    idi = np.asarray(Image.open(f"{R}/{pose}-id.png").convert("RGBA")).astype(int)
    names = json.load(open(f"{R}/{pose}.names"))
    a = np.asarray(sh.getchannel("A")) > 127
    codes = np.array([srgb8((i + 1) * 4 / 255) for i in range(len(names))])
    r = idi[..., 0]
    lab = np.full(r.shape, -1)
    inside = idi[..., 3] > 127
    nearest = np.abs(r[..., None] - codes[None, None, :]).argmin(-1)
    lab[inside] = nearest[inside]
    kind = np.where(idi[..., 2] > 230, 2, np.where(idi[..., 2] > 60, 1, 0))  # body / trunks / prop
    kind[~inside] = -1
    depth = idi[..., 1].astype(float)
    lum = np.asarray(sh.convert("RGB").filter(ImageFilter.GaussianBlur(1.2)).convert("L"), float)
    return dict(vfile=f"{R}/{pose}-veins.json", a=a & inside, lab=lab, kind=kind, depth=depth, lum=lum, names=names,
                anch=json.load(open(f"{R}/{pose}.json")))


def mimg(m):
    return Image.fromarray((m * 255).astype(np.uint8))


def erode(m, r):
    return np.asarray(mimg(m).filter(ImageFilter.MinFilter(2 * r + 1))) > 127 if r else m


def dilate(m, r):
    return np.asarray(mimg(m).filter(ImageFilter.MaxFilter(2 * r + 1))) > 127 if r else m


def blurm(m, r):
    return np.asarray(mimg(m).filter(ImageFilter.GaussianBlur(r))) > 127


class Frame:
    """crop box + scale shared by the symbols of one pose (or of a deadlift pair)."""

    def __init__(self, mask, pad=8, ymax=None, sc=None, xmax=None):
        self.sc = sc or SC
        if ymax or xmax:
            mask = mask.copy()
            if ymax:
                mask[int(ymax):] = False
            if xmax:
                mask[:, int(xmax):] = False
        ys, xs = np.nonzero(mask)
        self.x0, self.y0 = max(xs.min() - pad, 0), max(ys.min() - pad, 0)
        self.x1, self.y1 = min(xs.max() + pad, mask.shape[1]), min(ys.max() + pad, mask.shape[0])
        if ymax:
            self.y1 = int(ymax)
        if xmax:
            self.x1 = int(xmax)
        self.w, self.h = round((self.x1 - self.x0) * self.sc, 1), round((self.y1 - self.y0) * self.sc, 1)
        self.w, self.h = round((self.x1 - self.x0) * self.sc, 1), round((self.y1 - self.y0) * self.sc, 1)

    def pt(self, p):
        return [round((p[0] - self.x0) * self.sc, 1), round((p[1] - self.y0) * self.sc, 1)]

    def path(self, m, turd=6, opttol=0.6, alphamax=1.0, ss=None):
        """potrace a full-res mask at symbol scale (ss: supersample for thin lines)."""
        ss = self.sc * (ss / SC) if ss else self.sc
        c = mimg(m[self.y0:self.y1, self.x0:self.x1 + getattr(self, "bleed", 0)])  # bleed: crop line falls outside the viewBox
        c = c.resize((max(1, round(c.width * ss)), max(1, round(c.height * ss))), Image.LANCZOS)
        b = np.asarray(c) > 127
        if not b.any():
            return ""
        curves = potrace.Bitmap(~b).trace(turdsize=turd, alphamax=alphamax, opttolerance=opttol)
        return path_d(curves, self.sc / ss)


def borders(d, keep):
    """label borders inside the figure with a depth-jump based weight 1..3."""
    lab, dep = d["lab"], d["depth"]
    out = np.zeros(lab.shape, int)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        A = lab[dy:, max(dx, 0): lab.shape[1] + min(dx, 0)]
        B = lab[:lab.shape[0] - dy, max(-dx, 0): lab.shape[1] - max(dx, 0)]
        DA = dep[dy:, max(dx, 0): lab.shape[1] + min(dx, 0)]
        DB = dep[:lab.shape[0] - dy, max(-dx, 0): lab.shape[1] - max(dx, 0)]
        e = (A != B) & (A >= 0) & (B >= 0) & keep[dy:, max(dx, 0): lab.shape[1] + min(dx, 0)]
        j = np.abs(DA - DB)
        wgt = np.where(j > 9, 3, np.where(j > 3, 2, 1)) * e
        sl = out[dy:, max(dx, 0): lab.shape[1] + min(dx, 0)]
        np.maximum(sl, wgt, out=sl)
    return out


def ink_strokes(d, keep, frame, minlen=12):
    """border centerlines as 3 stroked paths by weight (thin crease .. occluding edge)."""
    w = borders(d, keep)
    sk = thin(dilate(w > 0, 1))
    wd = np.asarray(Image.fromarray((w * 60).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) // 60
    out = {1: "", 2: "", 3: ""}
    for ch in chains(sk, 3):
        ws = sorted(int(wd[y, x]) for x, y in ch)
        lvl = max(1, ws[int(len(ws) * 0.7)])
        if len(ch) < (minlen if lvl == 1 else 3):
            continue
        q = rdp(ch, 2.3)
        out[lvl] += smooth_d([frame.pt(p) for p in q], every=1)
    return "".join(f'<path class="l{k}" d="{v}"/>' for k, v in out.items() if v)


def ink_lines(d, keep, widths=(1, 2, 3)):
    w = borders(d, keep)
    m = np.zeros(w.shape, bool)
    for lvl, r in zip((1, 2, 3), widths):
        m |= dilate(w >= lvl, r) if lvl > 1 else dilate(w == 1, r)
    return m & dilate(d["a"], 0)


def tones(d, skin, frame, q=(0.6, 0.97)):
    """light tone and rim highlight inside the skin (the shadow tone is the silhouette fill)."""
    lum = d["lum"]
    v = lum[skin]
    ql, qr = (np.quantile(v, x) for x in q)
    inner = erode(skin, 3)
    light = blurm(blurm(inner & (lum >= ql), 5), 3.5)
    rim = blurm(inner & (lum >= qr), 1.5)
    return [("s1", frame.path(light, turd=140, opttol=1.6, alphamax=1.33)),
            ("s2", frame.path(rim, turd=25, opttol=1.3, alphamax=1.3))]


# ---------------- veins ----------------
def smooth_d(pts, every=2):
    """relative quadratic chain through midpoints, every 2nd sample (1 decimal)."""
    if every == 2:
        pts = pts[::2] + ([pts[-1]] if len(pts) % 2 == 0 else [])
    r = lambda v: round(v, 1)
    cx, cy = r(pts[0][0]), r(pts[0][1])
    s = f"M{num(cx)} {num(cy)}"
    if len(pts) < 3:
        return s + f"l{num(r(pts[-1][0] - cx))} {num(r(pts[-1][1] - cy))}"
    s += "q"
    for i in range(1, len(pts) - 1):
        c = pts[i]
        e = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        vals = [r(c[0] - cx), r(c[1] - cy), r(e[0] - cx), r(e[1] - cy)]
        s += ("" if i == 1 else " ") + " ".join(num(v) for v in vals)
        cx, cy = cx + vals[2], cy + vals[3]
    return s.replace(" -", "-")


def veins_in(region, frame, rng, n_main=1, branches=2, span=(0.12, 0.92), side=0.0, wig=4.0, step=6):
    """organic branching veins along the long axis of a region (render px), returned as path d."""
    inner = erode(region, 4)
    ys, xs = np.nonzero(inner)
    if len(xs) < 50:
        return ""
    c = np.array([xs.mean(), ys.mean()])
    cov = np.cov(np.stack([xs - c[0], ys - c[1]]))
    ev, evec = np.linalg.eigh(cov)
    ax, pr = evec[:, 1], evec[:, 0]
    t = (xs - c[0]) * ax[0] + (ys - c[1]) * ax[1]
    u = (xs - c[0]) * pr[0] + (ys - c[1]) * pr[1]
    tmin, tmax = t.min(), t.max()
    wid = 2 * math.sqrt(ev[0])
    H, Wd = inner.shape

    def ok(p):
        x, y = int(round(p[0])), int(round(p[1]))
        return 0 <= x < Wd and 0 <= y < H and inner[y, x]

    def walk(p, ang, length, wg, ph):
        """serpentine: heading swings around ang (not cumulative), so the vein winds but keeps going."""
        pts, L = [p], 0
        lam = rng.uniform(9, 14)
        while L < length:
            a2 = ang + 0.5 * math.sin(L / lam + ph) * wg / 4
            q = (pts[-1][0] + math.cos(a2) * step, pts[-1][1] + math.sin(a2) * step)
            if not ok(q):
                break
            pts.append(q)
            L += step
        return pts

    out = ""
    for k in range(n_main):
        off = (side + rng.uniform(-0.25, 0.25) + (k - (n_main - 1) / 2) * 0.6) * wid
        t0 = tmin + (tmax - tmin) * span[0]
        band = np.abs(t - t0) < 6
        if not band.any():
            continue
        i0 = np.argmin(np.abs(u[band] - off))
        p = np.array([xs[band][i0], ys[band][i0]], float)
        ang = math.atan2(ax[1], ax[0])
        main = walk((p[0], p[1]), ang, (tmax - tmin) * (span[1] - span[0]), wig, rng.uniform(0, 6))
        if len(main) < 3:
            continue
        out += smooth_d([frame.pt(q) for q in main])
        for b in range(branches):
            i = rng.randint(1, max(1, len(main) // 2))
            sgn = rng.choice((-1, 1))
            br = walk(main[i], ang + sgn * rng.uniform(0.3, 0.55), (tmax - tmin) * rng.uniform(0.3, 0.5), wig, rng.uniform(0, 6))
            if len(br) >= 3:
                out += smooth_d([frame.pt(q) for q in br])
                if rng.random() < 0.5 and len(br) > 4:  # second-order twig
                    j = rng.randint(1, len(br) - 2)
                    tw = walk(br[j], ang - sgn * 0.5, (tmax - tmin) * 0.2, wig, 1)
                    if len(tw) >= 2:
                        out += smooth_d([frame.pt(q) for q in tw])
    return out


def veins_json(d, frame, skin, sides=(1, -1)):
    """vein guide curves from body3.py, kept only where they lie on their own muscle (visible)."""
    out = ""
    names = d["names"]
    for v in json.load(open(d["vfile"])):
        ids = [i for i, n in enumerate(names) if any(n == t or (t in ("core", "ab") and n.startswith(t)) for t in v["on"])]
        if not any(t.endswith(str(s)) or t in ("core", "ab") for t in v["on"] for s in sides):
            continue
        ok = erode(np.isin(d["lab"], ids) & skin, 3)
        run = []
        pts = v["pts"]
        dense = []
        for a, b in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 4))
            dense += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
        dense.append(tuple(pts[-1]))
        for p in dense + [None]:
            good = p is not None and 0 <= int(p[1]) < ok.shape[0] and 0 <= int(p[0]) < ok.shape[1] and ok[int(p[1]), int(p[0])]
            if good:
                run.append(p)
            else:
                if len(run) >= 5:
                    out += smooth_d([frame.pt(q) for q in run[::2]])
                run = []
    return out


def region(d, prefixes):
    ids = [i for i, n in enumerate(d["names"]) if any(n == p or n.startswith(p) for p in prefixes)]
    return np.isin(d["lab"], ids)


def symbol(sid, frame, body):
    return f'<symbol id="{sid}" fill-rule="evenodd" viewBox="0 0 {num(frame.w)} {num(frame.h)}">{body}</symbol>'


def P(cls, dd):
    return f'<path class="{cls}" d="{dd}"/>' if dd else ""


def vein_use(vid, dd):
    """vein drawn once as a path, shown twice: dark tube then a thin light core (the rim)."""
    return f'<g class="vo"><path id="{vid}" d="{dd}"/></g><use href="#{vid}" class="vi" transform="translate(-.35 -.35)"/>'


ANCH = {}
NECKC = {}


def sil(sid, dd):
    """silhouette once: an offset ink copy behind (heavier contour bottom-right) + the shadow-tone fill."""
    return f'<use href="#{sid}-s" class="sh" transform="translate(1.3 1.6)"/><g class="sb"><path id="{sid}-s" d="{dd}"/></g>'


def body_symbol(sid, d, frame, vein_spec, seed=1, line_keep=None, lines=True, minlen=12, neck=False):
    rng = random.Random(seed)
    a = d["a"]
    fig = a & (d["kind"] >= 0) & (d["kind"] < 2)
    skin = fig & (d["kind"] == 0)
    out = sil(sid, frame.path(blurm(fig, 1.2), turd=20, opttol=1.2))
    tr = fig & (d["kind"] == 1)
    if tr.any():
        out += P("ik", frame.path(blurm(tr, 1), turd=8, opttol=1.0))
    for cls, dd in tones(d, skin, frame):
        out += P(cls, dd)
    if tr.any():  # trunks gloss
        out += P("s2", frame.path(erode(tr, 3) & (d["lum"] > np.quantile(d["lum"][tr], 0.85)), turd=6))
    keep = fig if line_keep is None else (fig & line_keep)
    if lines:
        out += ink_strokes(d, keep, frame, minlen)
    vd = veins_json(d, frame, skin) if vein_spec == "json" else ""
    for prefixes, kw in ([] if vein_spec == "json" else vein_spec):
        for nm in d["names"]:
            if any(nm.startswith(p) for p in prefixes):
                vd += veins_in(region(d, [nm]) & skin, frame, rng, **kw)
    if vd:
        out += vein_use(f"{sid}-v", vd)
    if neck:
        out += neck_patch(sid, d, frame, cap=neck != "anch")
    return out, vd


def neck_patch(sid, d, fr, cap=True):
    """open the neck stub for A1's chad_head_small (neck 84 wide at y150, open flesh band y202..220, traps out at (0,202)).
    Head scale k = neck_w/84 so the necks line up; head_box = <use x y width height> for it. A flat cap (no top edge) hides
    the stub's rounded top and a soft lens of light flesh sits under the head's flat bottom band, so no seam shows when the
    head's skin is the body's --sk1."""
    a, nt, nb = d["a"], d["anch"]["neck_top"], d["anch"]["neck_base"]
    cx = int(round(nt[0]))
    ytop = int(np.nonzero(a[:, cx])[0].min())
    ym = int(ytop + 0.35 * (nb[1] - ytop))
    row = a[ym]
    xl = xr = cx
    while row[xl - 1]:
        xl -= 1
    while row[xr + 1]:
        xr += 1
    (xL, yT), (xR, yM) = fr.pt((xl, ytop)), fr.pt((xr, ym))
    w = xR - xL
    c = (xL + xR) / 2
    k = w / 84
    x0, y0 = c - 100 * k, yM - 150 * k
    Y = lambda v: num(round(y0 + v * k, 1))
    X = lambda v: num(round(x0 + v * k, 1))
    o = (f'<path class="nk" d="M{num(round(xL - .7, 1))} {num(yT - 3)}H{num(round(xR + 3, 1))}V{num(yM)}H{num(round(xL - .7, 1))}z'
         f'M{X(-2)} {Y(222)}L{X(40)} {Y(184)}H{X(160)}L{X(202)} {Y(222)}Q{X(100)} {Y(262)} {X(-2)} {Y(222)}z"/>')
    # cover drawn AFTER the head: hides the stroked bottom band of chad_head_base (y202..220) in body flesh
    NECKC[sid] = (f'<path class="nk" d="M{X(-3)} {Y(203)}H{X(203)}V{Y(222)}Q{X(100)} {Y(240)} {X(-3)} {Y(222)}z"/>'
                  f'<path class="l1" d="M{X(85)} {Y(201)}L{X(94)} {Y(214)}M{X(115)} {Y(201)}L{X(106)} {Y(214)}"/>')
    ANCH.setdefault("_neck", {})[sid] = {"head_neck": [round(c, 1), yM], "neck_w": round(w, 1),
                                         "head_box": [round(x0, 1), round(y0, 1), round(200 * k, 1), round(220 * k, 1)]}
    if not cap:  # rotating head (deadlift): clip the head to face + a V of neck between the SCM lines, edges on its own ink
        pts = [(20, -20), (180, -20), (180, 140), (142, 150), (136, 168), (106, 214), (94, 214), (64, 168), (58, 150), (20, 140)]
        ANCH["_neck"][sid]["head_clip"] = "M" + "L".join(f"{X(x)} {Y(y)}" for x, y in pts) + "Z"
        return ""
    return o


def anchors(sid, d, frame, keys):
    pts = {k: frame.pt(d["anch"][k]) for k in keys if k in d["anch"]}
    ANCH[sid] = ({"viewBox": f"0 0 {num(frame.w)} {num(frame.h)}"} | {k: p for k, p in pts.items() if 0 <= p[0] <= frame.w and 0 <= p[1] <= frame.h}
                 | ANCH.get("_neck", {}).get(sid, {}))



STYLE = (".ik,.sh{fill:var(--ink,#0d0a0a)}.sh{stroke:var(--ink,#0d0a0a);stroke-width:2.6;stroke-linejoin:round}"
         ".sb.sa{fill:var(--skarm,#a5704f)}.ao{fill:none;stroke:var(--ink,#0d0a0a);stroke-width:1.5}"
         ".nk{fill:var(--sk1,#e2b391)}.sb{fill:var(--sk0,#8c5a45);stroke:var(--ink,#0d0a0a);stroke-width:1.2}.s1{fill:var(--sk1,#e2b391)}.s2{fill:var(--rim,#ffd27a)}"
         ".l1,.l2,.l3,.vo,.vi{fill:none;stroke-linecap:round;stroke-linejoin:round}.l1,.l2,.l3{stroke:var(--ink,#0d0a0a)}.l1{stroke-width:1.1}.l2{stroke-width:1.8}.l3{stroke-width:2.6}"
         ".vo{stroke:var(--vein,#2b0f1e);stroke-width:1}.vi{stroke:var(--veinhi,#ffcbb8);stroke-width:.35}"
         ".ts{fill:var(--shirt,#17151c);stroke:var(--ink,#0d0a0a);stroke-width:1}.tsh{fill:var(--ink,#0d0a0a);stroke:var(--ink,#0d0a0a);stroke-width:2.2}"
         ".ts1{fill:var(--shirthi,#2c2933)}.tl1,.tl2,.tl3{fill:none;stroke:var(--shirtln,#08070a);stroke-width:.9;stroke-linecap:round}"
         ".tx{fill:var(--print,#efe6da);stroke:var(--ink,#0d0a0a);stroke-width:.5}"
         ".bs{fill:var(--sheet,#e4ebe7);stroke:var(--ink,#0d0a0a);stroke-width:1.6}.bf{fill:none;stroke:var(--sheetln,#8fa39c);stroke-width:1.3;stroke-linecap:round}"
         ".bdf{fill:var(--bedframe,#59646a);stroke:var(--ink,#0d0a0a);stroke-width:1.6}.bdm{fill:var(--mattress,#c9d4cf);stroke:var(--ink,#0d0a0a);stroke-width:1.2}"
         ".bdr{fill:var(--metal,#9aa6ad);stroke:var(--ink,#0d0a0a);stroke-width:1}.bdp{fill:var(--sheet,#e4ebe7);stroke:var(--ink,#0d0a0a);stroke-width:1.3}"
         ".ivb{fill:var(--ivbag,#dfeef0);stroke:var(--ink,#0d0a0a);stroke-width:1.2;fill-opacity:.85}.ivf{fill:var(--ivfluid,#9fd8e0)}"
         ".tc{fill:none;stroke:var(--shirthi,#3b3744);stroke-width:1.4}.tf{fill:none;stroke:var(--shirthi,#3b3744);stroke-width:.8;stroke-linecap:round}"
         ".bsh{fill:var(--sheetsh,#b8c6c0)}.ivp{fill:none;stroke:var(--metal,#9aa6ad);stroke-width:2.2;stroke-linecap:round}.ivtp{fill:var(--sheet,#e4ebe7);stroke:var(--ink,#0d0a0a);stroke-width:.6}"
         ".ivt{fill:none;stroke:var(--ivtube,#b8d6da);stroke-width:1.3}"
         ".mnb{fill:var(--monitor,#2c3236);stroke:var(--ink,#0d0a0a);stroke-width:1.6}.mns{fill:var(--screen,#05110b);stroke:var(--ink,#0d0a0a);stroke-width:1}"
         ".mnk{fill:var(--metal,#9aa6ad)}.mnl{stroke:var(--screenhi,#1d3a2a);stroke-width:1}"
         ".hdf,.hdi{fill:none;stroke-linecap:round}.hdf{stroke:var(--ink,#0d0a0a)}.hdi{stroke:var(--sk0,#8c5a45)}"
         ".pdt{fill:var(--podtop,#3a332c);stroke:var(--ink,#0d0a0a);stroke-width:1.6}.pdf{fill:var(--pod,#211c18);stroke:var(--ink,#0d0a0a);stroke-width:1.6}"
         ".pdl{fill:none;stroke:var(--podhi,#5e5244);stroke-width:1.2}"
         ".pb{fill:var(--iron,#2a2c33);stroke:var(--ink,#0d0a0a);stroke-width:1.2;stroke-linejoin:round}.m1{fill:var(--ironhi,#8d96a3)}")


def prop_symbol(d, frame):
    """props (bar, plates, dumbbell): ink silhouette, iron tone, highlight."""
    pm = d["a"] & (d["kind"] == 2)
    lum = d["lum"]
    v = lum[pm]
    out = P("pb", frame.path(blurm(pm, 0.6), turd=6, opttol=1.0))
    out += P("m1", frame.path(blurm(erode(pm, 2) & (lum >= np.quantile(v, 0.8)), 1.0), turd=14, opttol=1.2, alphamax=1.2))
    out += ink_strokes(d, pm, frame, minlen=6)
    return out


RAW = []


def write(syms, only):
    for k, (fr, body) in syms.items():
        open(f"parts/{k}.part", "w").write(symbol(k, fr, body))
    for r in RAW:
        k = r.split('"')[1]
        open(f"parts/{k}.part", "w").write(r)
    ANCH.pop("_neck", None)
    json.dump(ANCH, open(f"parts/anchors-{'_'.join(only)}.json", "w"), indent=1)


if __name__ == "__main__":
    import extras
    syms = {}
    only = sys.argv[1:] or ["dbl", "crab", "dl", "curl", "bed"]
    AK = ["neck_base", "neck_top", "grip_l", "grip_r", "shoulder_l", "shoulder_r", "waist", "knee"]
    if "dbl" in only:
        d = load("dbl")
        fr = Frame(d["a"], ymax=d["anch"]["knee"][1], sc=0.29)
        syms["body_fdb"] = (fr, body_symbol("body_fdb", d, fr, "json", neck=True, minlen=22)[0])
        anchors("body_fdb", d, fr, AK)
        ANCH["body_fdb_shirt"] = dict(ANCH["body_fdb"], note="body_fdb + shirt overlay, same frame")
        syms["body_fdb_shirt"] = (fr, '<use href="#body_fdb"/>' + extras.shirt(d, fr, d["anch"]))
        syms["shirt_shreds"] = (fr, extras.shreds(d, fr, d["anch"]))
        ANCH["shirt_shreds"] = {"viewBox": ANCH["body_fdb"]["viewBox"], "note": "same frame as body_fdb_shirt; strips #shred0..4 together cover the shirt",
                                "fly": extras.FLY}
        RAW.append(extras.PODIUM)
        ANCH["podium"] = {"viewBox": extras.PODIUM_VB, "top_front": [[0, 16], [240, 16]],
                          "note": "scale to 1.15x body width, put y=16 about 6 units above the body's bottom edge, draw after the body"}
    if "crab" in only:
        d = load("crab")
        fr = Frame(d["a"], ymax=d["anch"]["knee"][1], sc=0.29)
        syms["body_mm"] = (fr, body_symbol("body_mm", d, fr, "json", seed=2, neck=True, minlen=22)[0])
        anchors("body_mm", d, fr, AK)
    if "dl" in only:  # one rig: legs / torso (+head) / arms / bar near + far, all in one frame
        P5 = {"dlF": "dl_bar_far", "dlL": "dl_legs", "dlT": "dl_torso", "dlB": "dl_bar", "dlA": "dl_arms"}
        dd = {p: load(p) for p in P5}
        fr = Frame(np.any([v["a"] for v in dd.values()], 0), sc=0.26)
        t0 = load("dlT0")["a"]
        dd["dlT"]["a"] &= dilate(t0, 1)  # shorts kept only where they lie on that piece's own flesh: no flag when it hinges
        dd["dlL"]["a"] &= dilate(load("dlL0")["a"], 1)
        for p, sid in P5.items():
            if p in ("dlF", "dlB"):
                syms[sid] = (fr, prop_symbol(dd[p], fr))
            else:
                b = body_symbol(sid, dd[p], fr, "json", seed=3, minlen=45, neck="anch" if p == "dlT" else False)[0]
                if p == "dlA":  # own tone + a full contour so the forearms read apart from the chest
                    b = b.replace('<g class="sb">', '<g class="sb sa">') + f'<use href="#{sid}-s" class="ao"/>'
                syms[sid] = (fr, b)
            anchors(sid, dd[p], fr, ["hip", "ankle", "knee", "shoulder_l", "shoulder_mid", "grip_l", "grip_r", "bar_centre", "neck_top", "crown", "front"])
        ANCH["dl_rig"] = extras.dl_rig(ANCH["dl_torso"], fr.sc * dd["dlT"]["anch"]["ppm"])
    if "curl" in only:  # side view, arm hanging = bottom of the curl; forearm and dumbbell are separate pieces
        du, df, db = load("curlU"), load("curlF"), load("curlD")
        el = du["anch"]["elbow_r"]
        L = math.hypot(*(np.array(df["anch"]["grip_r"]) - el)) + 70  # forearm sweep radius (render px)
        fwd = 1 if du["anch"]["front"][0] > du["anch"]["hip"][0] else -1
        yy, xx = np.mgrid[0:du["a"].shape[0], 0:du["a"].shape[1]]
        sweep = (np.hypot(xx - el[0], yy - el[1]) < L) & ((xx - el[0]) * fwd > -30)
        top = du["anch"]["neck_top"][1]
        xm = du["anch"]["neck_top"][0] + 0.1 * du["anch"]["ppm"] * (1 if el[0] < du["anch"]["neck_top"][0] else -1)
        # shortcut: assumes the working arm is on the image left (xmax crop); true for the current camera
        fr = Frame((du["a"] | df["a"] | db["a"] | sweep) & (yy > top) & (yy < el[1] + L), sc=0.3, xmax=xm)
        fr.bleed = 16
        syms["curl_upper"] = (fr, body_symbol("curl_upper", du, fr, "json", seed=4, minlen=40)[0])
        syms["curl_forearm"] = (fr, body_symbol("curl_forearm", df, fr, "json", seed=6, minlen=20)[0] + extras.fist_lines(df, fr))
        syms["curl_db"] = (fr, prop_symbol(db, fr))
        anchors("curl_upper", du, fr, ["elbow_r", "shoulder_r", "neck_top"])
        anchors("curl_forearm", df, fr, ["elbow_r", "grip_r"])
        anchors("curl_db", db, fr, ["bar_centre"])
        sg = -fwd
        ANCH["curl_forearm"]["note"] = (f"rotate(a, elbow_r): a=0 arm hangs (bottom), a={-105 * fwd} forearm level/at the chest, "
                                         f"a={-130 * fwd} dumbbell at the shoulder (full curl). Range 0..{-130 * fwd}")
        ANCH["curl_db"]["note"] = ("never rotate: translate by (R(a)*(bar_centre-elbow_r) - (bar_centre-elbow_r)) so it stays level in the fist; "
                                   "layer order curl_upper, curl_db, curl_forearm")
    if "bed" in only:
        d = load("bed")
        fr = Frame(d["a"], pad=10)
        sh, bot, cut = extras.sheet_and_frame(d, fr, d["anch"])
        arms = region(d, ["bi", "tri", "fore"])
        d["a"][int(cut):] &= arms[int(cut):]  # cut edge sits under the sheet, which is drawn on top
        d["a"] &= ~region(d, ["fist"])  # the stump-hands: replaced by drawn open hands
        body = body_symbol("body_bed", d, fr, "json", seed=5, neck=True, minlen=22)[0] + sh + extras.hands(d, fr, d["anch"])
        top, ivw = 46, 44  # room for the pillow/head, and for the IV stand left of the bed
        bw = fr.w / 0.82
        ox = ivw + (bw - fr.w) / 2
        anchors("body_bed", d, fr, AK + ["elbow_r", "wrist_r", "wrist_l"])
        for k, v in ANCH["body_bed"].items():
            if isinstance(v, list):
                v[0], v[1] = round(v[0] + ox, 1), round(v[1] + top, 1)
        fr.w, fr.h = round(ivw + bw + 4, 1), round(top + bot + 12, 1)
        ANCH["body_bed"]["viewBox"] = f"0 0 {num(fr.w)} {num(fr.h)}"
        syms["body_bed"] = (fr, f'<g transform="translate({num(round(ox, 1))} {top})">' + body + "</g>")
        a = ANCH["body_bed"]
        syms["bed"] = (fr, extras.bed(ivw, bw, fr.h, a["neck_base"][0], a["neck_base"][1]))
        syms["iv"] = (fr, extras.iv(ivw, top, a))
        ANCH["bed"] = {"viewBox": a["viewBox"], "note": "same frame as body_bed and iv: stack bed, body_bed, iv"}
        ANCH["iv"] = {"viewBox": a["viewBox"], "note": "IV stand beside the bed, tube taped to the right forearm; same frame as bed"}
        RAW.append(extras.MON)
        ANCH["monitor"] = {"viewBox": "0 0 96 82", "screen": [9, 8, 66, 50]}
    for sid, nid in (("body_fdb", "neck_fdb"), ("body_mm", "neck_mm"), ("body_bed", "neck_bed")):
        if sid in NECKC:
            fr_ = syms[sid][0]
            g = NECKC[sid]
            if sid == "body_bed":
                g = syms[sid][1][:syms[sid][1].index(">") + 1] + g + "</g>"  # same translate as the body
            syms[nid] = (fr_, g)
            ANCH[nid] = {"viewBox": ANCH[sid]["viewBox"], "note": f"same frame as {sid}; draw right after the head"}
    write(syms, only)
    for k, (fr, v) in syms.items():
        print(k, len(v), fr.w, fr.h)
