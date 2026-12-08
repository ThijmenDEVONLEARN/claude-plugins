# blackpill: hooded figure seated on a curb, seen 3/4 from behind (scene 2).
# The same render is reused (mirrored, faint) as the bus-window reflection (scene 4).
# Run: $PY tools/render.py figure.py --out rf   (h = blhelp, bpy preloaded)
# Units ~ metres, feet on the road at z=0, seat (curb) at z=0.2, figure faces -Y,
# +X = figure's left. Only cool light here: the render gives the silhouette plus one
# dim blue-grey tone that separates the arm from the legs. The single orange rim along
# the hood and the lamp-side shoulder is drawn in the SVG (offset copy of the silhouette),
# because a rendered rim posterizes into blobs.
import math

RES = (700, 800)
SAMPLES = 16


def limb(a, b, r0, r1, n=9):
    """blobs along a segment, radius r0 -> r1"""
    return [(tuple(a[i] + (b[i] - a[i]) * t / (n - 1) for i in range(3)), r0 + (r1 - r0) * t / (n - 1))
            for t in range(n)]


cloth = h.mat("hoodie", (0.5, 0.52, 0.55), rough=0.8, spec=0.2)
jeans = h.mat("jeans", (0.45, 0.47, 0.5), rough=0.8, spec=0.2)

# torso: hunched, leaning ~35 deg forward over the knees
core = [((0, 0.04, 0.30), 0.16, (1.25, 0.95, 0.75)),          # pelvis on the curb
        ((0, -0.01, 0.48), 0.15, (1.2, 0.9, 1.0)),            # lower back
        ((0, -0.10, 0.66), 0.18, (1.3, 0.95, 0.9)),           # upper back, rounded
        ((0.2, -0.15, 0.75), 0.09), ((-0.2, -0.15, 0.75), 0.09)]   # shoulders
h.assign(h.metaballs(core, "body", resolution=0.012), cloth)
# hood: bowed head, brim reaching forward past the face, the hoodie point at the top back,
# and a fold where it drops onto the neck
hood = [((0, -0.27, 0.90), 0.14, (0.95, 1.15, 1.0), (-30, 0, 0)),   # skull
        ((0, -0.39, 0.86), 0.10, (1.05, 1.0, 0.95)),                # brim over the face
        ((0, -0.18, 1.00), 0.065, (0.7, 0.9, 1.5), (45, 0, 0)),     # pointed top-back of the hood
        ((0, -0.17, 0.81), 0.10, (1.5, 0.9, 0.6))]                  # fold at the neck
h.assign(h.metaballs(hood, "hood", resolution=0.008), cloth)

for s in (1, -1):
    hip, knee, ank = (0.12 * s, -0.02, 0.26), (0.15 * s, -0.36, 0.60), (0.15 * s, -0.46, 0.09)
    h.assign(h.metaballs(limb(hip, knee, 0.085, 0.07), f"thigh{s}", resolution=0.012), jeans)
    h.assign(h.metaballs(limb(knee, ank, 0.065, 0.05) + [((0.15 * s, -0.53, 0.05), 0.05, (0.9, 1.8, 0.6))],
                         f"shin{s}", resolution=0.012), jeans)

# arms: upper arm forward-down, elbow resting on the knee, bent
# left (+X, lamp side): forearm hangs down between the knees
h.assign(h.metaballs(limb((0.21, -0.16, 0.76), (0.19, -0.34, 0.70), 0.055, 0.048), "uarmL", resolution=0.01), cloth)
h.assign(h.metaballs(limb((0.19, -0.34, 0.70), (0.08, -0.50, 0.52), 0.045, 0.035)
                     + [((0.07, -0.52, 0.47), 0.035, (0.8, 1, 1.3))], "farmL", resolution=0.01), cloth)
# right (-X, camera side): elbow on the knee, forearm forward and a little up, short cigarette
h.assign(h.metaballs(limb((-0.21, -0.16, 0.76), (-0.19, -0.34, 0.70), 0.055, 0.048), "uarmR", resolution=0.01), cloth)
wrist = (-0.21, -0.60, 0.76)
h.assign(h.metaballs(limb((-0.19, -0.34, 0.70), wrist, 0.045, 0.035)
                     + [((-0.215, -0.65, 0.76), 0.036, (0.9, 1.2, 0.8))], "farmR", resolution=0.01), cloth)
cig = h.prim("cylinder", (-0.225, -0.70, 0.785), (0.006, 0.006, 0.022), rot=(-55, 0, 0), name="cig")
h.assign(cig, h.mat("paper", (0.8, 0.78, 0.72), rough=0.5))
tip = h.prim("sphere", (-0.225, -0.717, 0.798), (0.008, 0.008, 0.008), name="tip")
h.assign(tip, h.mat("ember", (1, 0.3, 0.05), emit=(1, 0.35, 0.05, 30)))

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
# weak cool light from behind-right/above: tops of arm, knee and hood a shade lighter
h.light("AREA", (-1.6, 1.4, 1.8), (0, -0.3, 0.5), energy=60, color=(0.6, 0.7, 0.85), size=1.5, name="cool")

# 3/4 from behind-right, a bit above: hood against the sky, forearm and hand clear of the body
h.camera((-1.7, 1.6, 1.25), (-0.05, -0.25, 0.5), lens=45, name="back")
for d in (60, 75):   # alternative angles, compared once
    t = math.radians(d)
    h.camera((-2.35 * math.sin(t), 2.35 * math.cos(t) - 0.25, 1.25), (-0.05, -0.25, 0.5), lens=45, name=f"a{d}")
