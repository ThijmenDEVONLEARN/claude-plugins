# Trace a full-frame room render into stacked flat tones (architecture: sharp corners).
# Wraps tools/trace.py's path packer; differences: opaque frame (world seen through openings
# is filled with fog colour), median denoise, pinned thresholds, low alphamax for straight walls.
# usage: $PY trace_room.py in.png out.part ID "t1,t2,.." "#c0,#c1,.." [alphamax] [turd]
import os
import sys

import numpy as np
import potrace
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from trace import path_d  # noqa: E402

png, out, ident, th, ramp = sys.argv[1:6]
amax = float(sys.argv[6]) if len(sys.argv) > 6 else 0.55
turd = int(sys.argv[7]) if len(sys.argv) > 7 else 12
th = [float(t) for t in th.split(",")]
ramp = ramp.split(",")
img = Image.open(png).convert("RGBA")
bg = Image.new("RGBA", img.size, (230, 216, 128, 255))
img = Image.alpha_composite(bg, img).convert("L").filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
lum = np.asarray(img, dtype=float)
k = 900 / img.height
paths = [f'<path id="{ident}-0" fill="{ramp[0]}" d="M0 0h1600v900H0z"/>']
for i, t in enumerate(th, 1):
    m = lum >= t
    if not m.any():
        continue
    d = path_d(potrace.Bitmap(~m).trace(turdsize=turd, alphamax=amax, opttolerance=0.5), k)
    if d:
        paths.append(f'<path id="{ident}-{i}" fill="{ramp[i]}" d="{d}"/>')
s = f'<g id="{ident}" fill-rule="evenodd">' + "".join(paths) + "</g>"
open(out, "w").write(s)
print(ident, len(s), "chars; layer sizes", [len(p) for p in paths])
