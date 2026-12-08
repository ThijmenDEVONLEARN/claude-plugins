# Right hand, same lateral ortho camera and lights as head.py.
# POSE=A: "shh", index finger up against the lips, other fingers curled.
# POSE=B: index finger along the jawline, tip under the earlobe.
# Units cm in profile space (x forward, y up); camera on +Z.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile as P

POSE = os.environ.get("POSE", "A")
RES = (960, 960)  # 20 px/cm like head.py, wider frame: u -20..28, v -32..16
SAMPLES = 16
skin = h.mat("skin", (0.03, 0.035, 0.04), rough=0.28, spec=0.7, coat=0.6)


def finger(name, pts, radii):
    pts = [(u, v, z) for (u, v), z in zip(P.tilt([p[:2] for p in pts]), [p[2] for p in pts])]
    ob = h.skin_skeleton(pts, [(i, i + 1) for i in range(len(pts) - 1)], radii, name, subdiv=2)
    h.assign(ob, skin)
    return ob


def rot(p, c, deg):
    a = math.radians(deg)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a), *p[2:])


if POSE == "A":
    # fist below the chin, index straight up to the lips
    F = [(12.3, -6.0, 1.0), (12.5, -8.4, 1.0), (12.7, -10.8, 1.0), (13.0, -13.4, 1.0)]   # index tip -> knuckle
    fist_c, ang = (13.9, -15.8), 0
else:
    # index lies along the jaw border, tip just under the ear lobe, knuckle under the chin
    F = [(0.6, -7.4, 6.2), (3.2, -8.9, 6.0), (5.8, -10.3, 5.6), (8.4, -11.8, 5.0)]
    fist_c, ang = (10.6, -15.0), 30

finger("index", F, [1.5, 1.65, 1.8, 1.95])
# palm + curled middle/ring/little fingers + thumb, as one fused metaball fist
cx, cy = fist_c
blobs = [((cx, cy, 1.5), 3.4, (1.0, 1.25, 0.85)),                      # palm
         ((cx - 2.4, cy + 0.6, 1.8), 1.15, (1.1, 0.9, 1.0)),             # curled middle
         ((cx - 2.6, cy - 1.3, 1.6), 1.1, (1.1, 0.9, 1.0)),              # ring
         ((cx - 2.3, cy - 3.0, 1.3), 1.0, (1.1, 0.9, 1.0)),              # little
         ((cx - 1.0, cy + 2.2, 3.6), 1.0, (1.6, 0.8, 0.8), (0, 0, 35)),  # thumb over the fingers
         ((cx + 3.5, cy - 8.0, 1.0), 2.3, (1.0, 2.6, 0.9), (0, 0, 28)),  # wrist / forearm, out of frame
         ((cx + 6.5, cy - 15.0, 1.0), 2.8, (1.0, 2.6, 0.9), (0, 0, 28))]
if POSE == "B":
    blobs = [((*rot(b[0][:2], (cx, cy), ang)[:2], b[0][2] + 4.0), *b[1:3], (0, 0, (b[3][2] if len(b) > 3 else 0) + ang)) for b in blobs]
blobs = [((*P.tilt([b[0][:2]])[0], b[0][2]), *b[1:]) for b in blobs]
fist = h.metaballs(blobs, "fist", resolution=0.3)
h.assign(fist, skin)

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
ice = (0.85, 0.95, 1.0)
h.light("SUN", (30, 10, -16), (0, 0, 0), energy=7, color=ice, name="rim")
h.light("SUN", (12, -30, -12), (4, -8, 0), energy=6, color=ice, name="jawrim")
h.light("SUN", (-30, 8, 20), (0, 0, 0), energy=0.12, color=(0.7, 0.85, 1), name="fill")
h.camera((4, -8, 100), (4, -8, 0), name="hand" + POSE, ortho=48)
