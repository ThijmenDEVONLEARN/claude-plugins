# "Locked In" S3: upper face strip, eyes open and fixed on the screen. Neutral, no identity.
# Run twice:  $PY ../../tools/render.py eyes.py --out r             (open)
#             LIDS=closed $PY ../../tools/render.py eyes.py --out rc (blink pose)
# Real scale in metres; face looks along -Y at the camera (the monitor sits just under it).
import os

CYAN = (0.37, 0.89, 0.9)
CLOSED = os.environ.get("LIDS") == "closed"

skin = h.mat("skin", (0.2, 0.13, 0.1), rough=0.45, spec=0.5)
sclera = h.mat("sclera", (0.32, 0.36, 0.36), rough=0.5, spec=0.3)
iris = h.mat("iris", (0.006, 0.03, 0.032), rough=0.7, spec=0.2)
pupil = h.mat("pupil", (0.0, 0.0, 0.0), rough=0.8, spec=0.1)

face = h.metaballs([
    ((0, 0.07, 0.015), 0.085, (1.0, 1.05, 1.15)),             # skull/forehead mass
    ((0, -0.02, 0.026), 0.02, (3.0, 0.9, 0.55)),               # brow ridge
    ((0, -0.03, -0.022), 0.012, (1.1, 1.0, 1.9)),             # nose bridge
    ((0.055, 0.0, -0.03), 0.03, (1.1, 1.0, 1.0)),              # cheekbones
    ((-0.055, 0.0, -0.03), 0.03, (1.1, 1.0, 1.0)),
    ((0.031, -0.03, 0.0), -0.019, (1.25, 1.0, 0.85)),          # eye sockets
    ((-0.031, -0.03, 0.0), -0.019, (1.25, 1.0, 0.85)),
], "face", resolution=0.003)
h.assign(face, skin)

for s in (1, -1):
    x = s * 0.031
    h.assign(h.prim("sphere", (x, -0.011, 0), (0.0125,) * 3, name=f"eye{s}"), sclera)
    # iris and pupil (matte: the corneal glints are SVG rects): front caps of slightly bigger spheres, tilted a touch down (at the screen)
    for nm, r, keep, m in (("iris", 0.01262, 0.0267, iris), ("pupil", 0.01268, 0.0279, pupil)):
        cap = h.prim("sphere", (x, -0.011, 0), (r,) * 3, name=f"{nm}{s}")
        cut = h.prim("cube", (x, -0.011 + 0.05 - keep + 0.016, -0.004), (0.05, 0.05, 0.05), (-8, 0, 0), name="c")
        h.boolean(cap, cut)
        h.assign(cap, m)
    # lids: shells over the eyeball, cut at the lid line
    top = -0.006 if CLOSED else 0.0035
    lid = h.prim("sphere", (x, -0.0105, 0.0005), (0.0135, 0.0135, 0.0135), name=f"lid{s}")
    h.boolean(lid, h.prim("cube", (x, -0.02, top - 0.05), (0.05, 0.05, 0.05), name="c"))
    h.assign(lid, skin)
    low = h.prim("sphere", (x, -0.0105, -0.0005), (0.0133,) * 3, name=f"low{s}")
    h.boolean(low, h.prim("cube", (x, -0.02, -0.0075 + 0.05), (0.05, 0.05, 0.05), name="c"))
    h.assign(low, skin)

# the monitor: a wide cyan area light just under the camera, nothing else
h.light("AREA", (0, -0.45, -0.07), (0, 0, 0.0), energy=5, color=CYAN, size=0.35, name="mon")

cam = h.camera((0, -0.7, 0.006), (0, 0, 0.006), lens=85, name="eyes")
cam.data.shift_x = -0.275
RES = (800, 110)
SAMPLES = 24
PROBE = [("eyeR", (0.031, -0.0235, 0)), ("eyeL", (-0.031, -0.0235, 0)), ("top", (0.031, -0.0235, 0.0125))]
