# blackpill: hooded figure seated on a curb, seen 3/4 from behind (scene 2).
# The same render is reused (mirrored, faint) as the bus-window reflection (scene 4).
# Run: $PY tools/render.py figure.py --out r   (h = blhelp, bpy preloaded)
# Units ~ metres, seat at z=0.2, figure faces -Y, +X = figure's left.
import math

RES = (700, 800)
SAMPLES = 16


def limb(a, b, r0, r1, n=9):
    """blobs along a segment, radius r0 -> r1"""
    return [(tuple(a[i] + (b[i] - a[i]) * t / (n - 1) for i in range(3)), r0 + (r1 - r0) * t / (n - 1))
            for t in range(n)]


cloth = h.mat("hoodie", (0.035, 0.038, 0.045), rough=0.6, spec=0.4)  # matte: rims, no glossy spots
jeans = h.mat("jeans", (0.02, 0.025, 0.035), rough=0.5)

# torso: a hunched hoodie, back rounded, head bowed ~25 deg
core = [((0, 0.06, 0.24), 0.17, (1.25, 0.95, 0.7)),          # pelvis on the curb
        ((0, 0.04, 0.42), 0.15, (1.2, 0.85, 1.05)),           # lower back
        ((0, -0.06, 0.60), 0.19, (1.25, 0.9, 0.95)),          # upper back, leaning in
        ((0.23, -0.12, 0.62), 0.1), ((-0.23, -0.12, 0.62), 0.1),   # shoulders
        ((0, -0.10, 0.73), 0.10, (1.5, 1.0, 0.55))]           # bunched fabric at the neck
h.assign(h.metaballs(core, "body", resolution=0.012), cloth)
# hood: own object so it meets the shoulders in a crease; bowed forward, point at the back
hood = [((0, -0.24, 0.79), 0.15, (0.95, 1.1, 1.05), (-25, 0, 0)),
        ((0, -0.14, 0.87), 0.1, (0.85, 1.3, 0.9), (-35, 0, 0)),
        ((0, -0.07, 0.93), 0.04)]
h.assign(h.metaballs(hood, "hood", resolution=0.01), cloth)

for s in (1, -1):
    hip, knee, foot = (0.12 * s, 0.0, 0.22), (0.15 * s, -0.40, 0.50), (0.15 * s, -0.50, 0.05)
    h.assign(h.metaballs(limb(hip, knee, 0.085, 0.07), f"thigh{s}", resolution=0.012), jeans)
    h.assign(h.metaballs(limb(knee, foot, 0.065, 0.05) + [((0.15 * s, -0.58, 0.04), 0.05, (0.8, 1.8, 0.6))],
                         f"shin{s}", resolution=0.012), jeans)

# left arm (+X): elbow on the knee, forearm hangs between the knees
h.assign(h.metaballs(limb((0.23, -0.13, 0.64), (0.19, -0.37, 0.53), 0.055, 0.045)
                     + limb((0.19, -0.37, 0.53), (0.06, -0.52, 0.42), 0.042, 0.032), "armL", resolution=0.012), cloth)
# right arm (-X): elbow on the knee, forearm raised out to the side, hand by the hood
hand = (-0.33, -0.44, 0.80)
h.assign(h.metaballs(limb((-0.23, -0.13, 0.64), (-0.21, -0.37, 0.53), 0.055, 0.045)
                     + limb((-0.21, -0.37, 0.53), hand, 0.042, 0.034)
                     + [((-0.34, -0.46, 0.85), 0.032, (0.8, 0.9, 1.2))], "armR", resolution=0.012), cloth)
# cigarette: thin white stick angled up-out, glowing tip
cig = h.prim("cylinder", (-0.38, -0.47, 0.90), (0.006, 0.006, 0.045), rot=(0, -40, 0), name="cig")
h.assign(cig, h.mat("paper", (0.8, 0.78, 0.72), rough=0.5, emit=(1, 0.8, 0.6, 0.6)))
tip = h.prim("sphere", (-0.408, -0.47, 0.934), (0.009, 0.009, 0.009), name="tip")
h.assign(tip, h.mat("ember", (1, 0.3, 0.05), emit=(1, 0.35, 0.05, 30)))

# light: sodium lamp above and in front, a second orange edge from front-left,
# weak cool fill from below so the back keeps a tone
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("POINT", (0.4, -1.1, 2.3), (0, 0, 0.6), energy=220, color=(1, 0.55, 0.2), size=0.15, name="sodium")
h.light("AREA", (1.6, -0.6, 1.4), (0, -0.1, 0.7), energy=160, color=(1, 0.5, 0.15), size=0.4, name="edge")
h.light("AREA", (-1.5, -0.3, 1.2), (0, -0.1, 0.7), energy=90, color=(1, 0.55, 0.2), size=0.4, name="edge2")
h.light("AREA", (0.2, 1.8, -0.4), (0, 0, 0.5), energy=25, color=(0.23, 0.29, 0.37), size=3, name="cool")

# 3/4 from behind-right: hood against the sky, raised hand and cigarette clear of the body
h.camera((-1.9, 1.75, 1.1), (0, -0.2, 0.5), lens=45, name="back")
