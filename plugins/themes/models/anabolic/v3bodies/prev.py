# preview sheet: every parts/*.part as <use> in a grid (optionally composed pairs)
import glob, sys, re
sys.path.insert(0, ".")
from make import STYLE
parts = sorted(glob.glob("parts/*.part"))
defs = "".join(open(p).read() for p in parts)
extra = open("parts/extra.svgpart").read() if len(glob.glob("parts/extra.svgpart")) else ""
bg = sys.argv[1] if len(sys.argv) > 1 else "#1b1d26"
H = int(sys.argv[2]) if len(sys.argv) > 2 else 400
COLS = int(sys.argv[3]) if len(sys.argv) > 3 else 4
order = sys.argv[4].split(",") if len(sys.argv) > 4 else None
cells, i = "", 0
vb = {}
for p in parts:
    m = re.search(r'<symbol id="([^"]+)"[^>]*? viewBox="0 0 ([\d.]+) ([\d.]+)"', open(p).read())
    if m: vb[m.group(1)] = (float(m.group(2)), float(m.group(3)))
items = [o.split("+") for o in order] if order else [[k] for k in vb]
CW = H * 1.1
for grp in items:
    x, y = (i % COLS) * CW + 10, (i // COLS) * (H + 30) + 10
    w, h = vb[grp[0]]
    s = min(CW / w, H / h)
    for sid in grp:
        cells += f'<use href="#{sid}" x="{x:.0f}" y="{y:.0f}" width="{w*s:.0f}" height="{h*s:.0f}"/>'
    cells += f'<text x="{x:.0f}" y="{y+H+18:.0f}" fill="#889" font-size="14" font-family="sans-serif">{"+".join(grp)}</text>'
    i += 1
rows = (i + COLS - 1) // COLS
W, HH = COLS * CW + 20, rows * (H + 30) + 20
open("prev.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {HH:.0f}" width="{W:.0f}" height="{HH:.0f}"><style>{STYLE}</style><defs>{defs}</defs><rect width="100%" height="100%" fill="{bg}"/>{extra}{cells}</svg>')
print(f"{W:.0f} {HH:.0f}")
