# Low-poly cat sitting on a rock, seen from behind, head turned 3/4 toward the moon
# (moon is upper-left on screen). Cat faces +Y, camera sits behind it at -Y.
# Run twice: PART=body (default, cat + rock) and PART=tail (tail alone, same camera),
# so the tail traces to its own path and can sway in the SVG.
#   PART=tail $PY tools/render.py models/rice/cat.py --out rt --samples 16
import os
import math

PART = os.environ.get("PART", "body")
fur = h.mat("fur", (0.05, 0.045, 0.08), rough=0.35, spec=0.7, coat=0.4)
stone = h.mat("stone", (0.06, 0.055, 0.09), rough=0.6, spec=0.4)


def lowpoly(ob, ratio):
    d = ob.modifiers.new("dec", "DECIMATE")
    d.ratio = ratio
    h.apply_mods(ob)
    for p in ob.data.polygons:
        p.use_smooth = False
    return ob


if PART == "body":
    body = h.metaballs([((0, 0, 0.17), 0.2, (1.3, 1.0, 0.85)),         # haunches
                        ((0.17, 0.0, 0.14), 0.12, (0.8, 1.2, 1.0)),      # right thigh
                        ((-0.17, 0.0, 0.14), 0.12, (0.8, 1.2, 1.0)),     # left thigh
                        ((0, 0.05, 0.36), 0.13, (0.95, 0.9, 1.35)),     # back / chest
                        ((-0.01, 0.08, 0.53), 0.075),                    # neck
                        ((-0.05, 0.1, 0.64), 0.105, (1.05, 0.95, 0.88)),  # head
                        ((-0.14, 0.15, 0.61), 0.05, (1.0, 1.0, 0.8)),    # muzzle, turned left
                        ((-0.12, 0.11, 0.59), 0.055)],                   # cheek
                       "cat", resolution=0.02)
    h.assign(lowpoly(body, 0.08), fur)
    for loc, rot in [((-0.12, 0.1, 0.735), (8, -22, 0)), ((0.03, 0.09, 0.75), (0, 14, 0))]:
        ear = h.prim("cone", loc, (0.05, 0.03, 0.075), rot, smooth=False)
        h.assign(ear, fur)
    rock = h.prim("ico", (0.08, 0.05, -0.2), (0.62, 0.4, 0.24), (0, 6, 0), smooth=False)
    h.displace(rock, 0.12, 0.25)
    h.apply_mods(rock)
    rock2 = h.prim("ico", (-0.42, 0.0, -0.3), (0.28, 0.3, 0.2), smooth=False)
    h.assign(rock2, stone)
    h.apply_mods(rock)
    h.assign(rock, stone)
else:
    tail = h.skin_skeleton([(0.12, -0.1, 0.05), (0.26, -0.16, 0.04), (0.38, -0.12, 0.06),
                            (0.45, -0.02, 0.12), (0.47, 0.02, 0.24), (0.43, 0.0, 0.32)],
                           [(i, i + 1) for i in range(5)],
                           [0.045, 0.043, 0.04, 0.037, 0.034, 0.028], subdiv=2)
    h.apply_mods(tail)
    h.assign(lowpoly(tail, 0.35), fur)

# mauve rim from the moon (in front of the cat, upper left), soft warm key behind the camera
h.light("AREA", (-1.3, 2.6, 1.5), (0, 0, 0.35), 2600, (0.77, 0.62, 1.0), 1.2, "moonrim")
h.light("AREA", (1.4, 2.4, 0.7), (0, 0, 0.25), 1200, (0.55, 0.7, 1.0), 0.8, "bluerim")
h.light("AREA", (-1.0, -2.5, 2.0), (0, 0, 0.3), 60, (1.0, 0.85, 0.75), 2.0, "key")
h.camera((0.05, -3.2, 0.55), (0.05, 0, 0.25), lens=60, name=PART)
RES = (600, 600)
SAMPLES = 16
