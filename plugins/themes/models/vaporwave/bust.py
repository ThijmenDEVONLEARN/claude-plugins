# Generic classical marble bust (a Greek youth, not a copy of any museum piece).
# Run: $PY tools/render.py bust.py --out r   (h = blhelp, bpy preloaded)
# Built facing -Y, then turned 50 deg so it looks toward screen right (three-quarter).
import math
from mathutils import Euler


def E(co, r, s=None, rot=None):
    return (co, r, s, rot)


marble = h.mat("marble", (0.86, 0.80, 0.90), rough=0.45, spec=0.3)
parts = []


def part(name, blobs, res=0.008, th=0.6):
    ob = h.metaballs(blobs, name, resolution=res, threshold=th)
    h.assign(ob, marble)
    parts.append(ob)
    return ob


part("head", [E((0, 0.03, 1.63), 0.112, (0.86, 1.02, 1.0)),          # cranium
              E((0, -0.045, 1.555), 0.074, (0.82, 0.9, 1.15)),        # face mass
              E((0, -0.082, 1.485), 0.036, (1.1, 0.9, 0.9)),          # chin
              E((0, -0.096, 1.615), 0.024, (2.4, 0.7, 0.5)),          # brow ridge
              E((0, -0.112, 1.574), 0.016, (0.65, 0.9, 1.7), (-12, 0, 0)),  # straight nose
              E((0, -0.103, 1.522), 0.013, (1.9, 0.8, 0.6)),          # lips
              E((0.04, -0.112, 1.592), -0.019), E((-0.04, -0.112, 1.592), -0.019),  # empty eyes
              E((0.092, 0.01, 1.575), 0.022, (0.55, 1.0, 1.5)),
              E((-0.092, 0.01, 1.575), 0.022, (0.55, 1.0, 1.5))])     # ears
# curls: lumps over the crown in 3 interleaved objects, so neighbours meet in creases
curls = [[], [], []]
for i in range(40):
    a = i * 2.39996                       # golden-angle spiral over the upper/back skull
    z = 1.0 - (i + 0.5) / 40 * 1.45
    rr = math.sqrt(max(0.0, 1 - z * z))
    x, y = rr * math.cos(a), rr * math.sin(a)
    if y < -0.5 and z < 0.5:              # keep the forehead and face clear
        continue
    curls[i % 3].append(E((x * 0.112, 0.035 + y * 0.122, 1.64 + z * 0.11), 0.036 + 0.006 * (i % 2)))
for k, c in enumerate(curls):
    part(f"curls{k}", c)
chest = part("chest", [E((0, 0.0, 1.43), 0.062, (1.0, 1.0, 1.5), (-10, 0, 0)),   # neck, fused into the chest
                       E((0, 0.02, 1.28), 0.11, (1.4, 0.7, 1.05)),              # chest core
                       E((0.15, 0.02, 1.335), 0.07, (1.7, 0.9, 0.55), (0, 14, 0)),   # sloping shoulders
                       E((-0.15, 0.02, 1.335), 0.07, (1.7, 0.9, 0.55), (0, -14, 0)),
                       E((0.075, -0.05, 1.27), 0.07, (1.3, 0.7, 0.8)),          # pecs
                       E((-0.075, -0.05, 1.27), 0.07, (1.3, 0.7, 0.8))])
# classic U-shaped bust cut: keep only what lies inside a sphere, then a flat base
ball = h.prim("sphere", (0, 0, 1.44), (0.3, 0.3, 0.3), name="ucut")
h.boolean(chest, ball, "INTERSECT")
cut = h.prim("cube", (0, 0, 1.0), (0.6, 0.6, 0.19), name="cut")
h.boolean(chest, cut, "DIFFERENCE")
# round socle
s1 = h.assign(h.prim("cylinder", (0, 0.02, 1.16), (0.055, 0.055, 0.06)), marble)
s2 = h.assign(h.prim("cylinder", (0, 0.02, 1.095), (0.11, 0.11, 0.022)), marble)
s3 = h.assign(h.prim("cylinder", (0, 0.02, 1.06), (0.13, 0.13, 0.016)), marble)
parts += [s1, s2, s3]

root = bpy.data.objects.new("root", None)
bpy.context.scene.collection.objects.link(root)
for p in parts:
    p.parent = root
root.rotation_euler = Euler((0, 0, math.radians(50)))

w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.01, 0.04, 1)
T = (0, 0, 1.42)
h.light("AREA", (2.6, -1.6, 1.9), T, 260, (1.0, 0.28, 0.62), 1.2, "key_pink")    # low warm pink from the right
h.light("AREA", (-2.2, 2.4, 2.2), T, 1400, (0.2, 0.95, 1.0), 0.6, "rim_cyan")   # strong cyan rim back-left
h.light("AREA", (-1.2, -3, 1.5), T, 60, (0.7, 0.6, 1.0), 4, "fill_lav")         # weak lavender fill
h.camera((0, -4, 1.4), (0, 0, 1.4), name="bust", ortho=0.82)
RES = (480, 560)
SAMPLES = 24
