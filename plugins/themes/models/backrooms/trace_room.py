# Trace an unlit palette render (flat_render.py) into stacked flat tones.
# The render holds a handful of exact surface colours; each becomes a tone. Tones are sorted
# dark -> light and stacked (layer i = every pixel at least that light), so there are no gaps.
# Uses tools/trace.py's compact path packer; low alphamax keeps wall corners sharp.
# usage: $PY trace_room.py in.png out.part ID [min_share] [turd] [--mask-dark N]
#   --mask-dark N: instead trace only pixels darker than N as one path (the figure).
import os
import sys

import numpy as np
import potrace
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from trace import path_d  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
png, out, ident = args[:3]
share = float(args[3]) if len(args) > 3 else 0.002
turd = int(args[4]) if len(args) > 4 else 6
img = Image.open(png).convert("RGB")
a = np.asarray(img).astype(int)
k = 900 / img.height
hx = lambda c: "#%02x%02x%02x" % tuple(int(v) for v in c)

if "--mask-dark" in sys.argv:
    n = float(sys.argv[sys.argv.index("--mask-dark") + 1])
    m = a.mean(axis=2) < n
    d = path_d(potrace.Bitmap(~m).trace(turdsize=1, alphamax=0.8, opttolerance=0.2), k)
    open(out, "w").write(f'<path id="{ident}" d="{d}"/>')
    print(ident, len(d), "chars")
    sys.exit()

a = np.asarray(img.filter(ImageFilter.ModeFilter(3))).astype(int)  # kill AA specks
cols, cnt = np.unique(a.reshape(-1, 3), axis=0, return_counts=True)
pal = cols[cnt > share * a.shape[0] * a.shape[1]]
lum = lambda c: 0.299 * c[..., 0] + 0.587 * c[..., 1] + 0.114 * c[..., 2]
pal = pal[np.argsort(lum(pal.astype(float)))]
# merge near-identical tones
keep = [pal[0]]
for c in pal[1:]:
    if np.abs(c - keep[-1]).sum() > 22:
        keep.append(c)
pal = np.array(keep)
dist = ((a[:, :, None, :] - pal[None, None]) ** 2).sum(-1)
idx = dist.argmin(-1)  # nearest tone per pixel; index order == luminance order
paths = [f'<path id="{ident}-0" fill="{hx(pal[0])}" d="M0 0h1600v900H0z"/>']
for i in range(1, len(pal)):
    m = idx >= i
    d = path_d(potrace.Bitmap(~m).trace(turdsize=turd, alphamax=0.5, opttolerance=0.5), k)
    if d:
        paths.append(f'<path id="{ident}-{i}" fill="{hx(pal[i])}" d="{d}"/>')
s = f'<g id="{ident}" fill-rule="evenodd">' + "".join(paths) + "</g>"
open(out, "w").write(s)
print(ident, len(s), "chars;", len(pal), "tones", [hx(c) for c in pal])
