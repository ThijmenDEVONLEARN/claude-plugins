# stack key pass + rim pass into one grey tone image, then trace it with fixed cuts.
# usage: comb.py name pose height scale ramp(4 colours) [symbol] [kq1 kq2 rimt]
import json, subprocess, sys
import numpy as np
from PIL import Image
D = "/tmp/claude-0/s/043917509924/scratchpad/f-anabolic"
T = "/home/user/claude-plugins/plugins/themes/tools/trace.py"
name, pose, height, scale, ramp = sys.argv[1:6]
sym = len(sys.argv) > 6 and sys.argv[6] == "symbol"
kq1, kq2, rimt = (float(v) for v in (sys.argv[7:10] if len(sys.argv) > 9 else (0.55, 0.85, 70)))
k = Image.open(f"{D}/rk/{pose}.png").convert("RGBA")
r = Image.open(f"{D}/rr/{pose}.png").convert("RGBA")
a = np.asarray(k.getchannel("A")) > 127
kl = np.asarray(k.convert("L"), float)
rl = np.asarray(r.convert("L"), float)
q1, q2 = np.quantile(kl[a], kq1), np.quantile(kl[a], kq2)
g = np.zeros(kl.shape)
g[kl >= q1] = 90
g[kl >= q2] = 150
rim = np.where(rl >= rimt, 255, 0)
C = ramp.split(",")


def tr(img, tag, layers, th, rp):
    Image.fromarray(np.dstack([img, img, img, a * 255]).astype(np.uint8), "RGBA").save(f"{D}/s-{name}{tag}.png")
    o = f"{D}/parts/{name}{tag}.tmp"
    subprocess.run([sys.executable, T, f"{D}/s-{name}{tag}.png", "--layers", str(layers), "--thresholds", th,
                    "--ramp", rp, "--height", height, "--scale", scale, "--id", name, "--turd", "6", "--opttol", "0.5",
                    "--blur", "0.8", "--out", o] + (["--symbol"] if sym else []), check=True)
    return open(o).read()


# key tones and the rim are traced apart, so the long thin rim outline is paid for once
body = tr(g, "k", 3, "45,120", ",".join(C[:3]))
rimp = tr(rim, "r", 2, "128", f"{C[0]},{C[3]}")
rimp = rimp[rimp.index(f'<path id="{name}-1"'):rimp.rindex("</")].replace(f'id="{name}-1"', f'id="{name}-3"')
body = body[:body.rindex("</")] + rimp + body[body.rindex("</"):]
open(f"{D}/parts/{name}.part", "w").write(body)
open(f"{D}/s-{name}.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 840"><rect width="100%" height="100%" fill="#202028"/>' + body.replace("<symbol", "<g").replace("</symbol>", "</g>") + "</svg>")
if name == "up":  # veins: render px -> traced units (trace crops to the alpha bbox + 2 px pad)
    ys, xs = np.nonzero(a)
    x0, y0 = max(xs.min() - 2, 0), max(ys.min() - 2, 0)
    hh = min(ys.max() + 3, a.shape[0]) - y0
    u = float(height) / hh
    ps = json.load(open(f"{D}/veins.json"))
    import math
    f = lambda v: f"{v[0]:.0f} {v[1]:.0f}"
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)

    def smooth(q):  # quadratic through the midpoints
        return ("M" + f(q[0]) + "L" + f(mid(q[0], q[1]))
                + "".join("Q" + f(q[i]) + " " + f(mid(q[i], q[i + 1])) for i in range(1, len(q) - 1)) + "L" + f(q[-1]))

    d = ""
    for n, p in enumerate(ps):  # winding vein along the projected spine, plus two branches
        q = [((x - x0) * u, (y - y0) * u) for x, y in p]
        w = []
        for i, (x, y) in enumerate(q):
            a, b = q[max(i - 1, 0)], q[min(i + 1, len(q) - 1)]
            tx, ty = b[0] - a[0], b[1] - a[1]
            L = math.hypot(tx, ty) or 1
            o = 4.5 * math.sin(i * 1.4 + n)
            w.append((x - ty / L * o, y + tx / L * o))
        d += smooth(w)
        for i, sgn in ((3, 1), (6, -1)):  # short branch peeling off at about 40 deg
            a, b = w[i], w[i + 1]
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + sgn * 0.7
            br = [a] + [(a[0] + math.cos(ang + sgn * 0.25 * k) * 10 * k, a[1] + math.sin(ang + sgn * 0.25 * k) * 10 * k) for k in (1, 2, 3)]
            d += smooth(br)
    open(f"{D}/parts/veins.part", "w").write(d)
