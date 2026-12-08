# Flying car: low wedge sedan, no wheels, four ducted-fan pods, wraparound light bars,
# dark canopy glass. Two cameras: "car34" (3/4 front, banked, scene 3 hero) and
# "carside" (side profile, reused small for the canyon traffic streaks).
# Run: $PY ../../tools/render.py car.py --out r ; CARVIEW=side $PY ../../tools/render.py car.py --out r
import math

body = h.mat("body", (0.03, 0.03, 0.05), rough=0.15, metal=0.6, spec=0.9, coat=1.0)
glass = h.mat("glass", (0.01, 0.02, 0.04), rough=0.05, spec=1.0, coat=1.0)
pod = h.mat("pod", (0.02, 0.02, 0.03), rough=0.3, metal=0.5)
barC = h.mat("barC", (0.1, 0.9, 1.0), emit=(0.1, 0.9, 1.0, 14))   # front light bar, cyan
barM = h.mat("barM", (1.0, 0.1, 0.6), emit=(1.0, 0.1, 0.6, 10))   # tail bar, magenta
glow = h.mat("glow", (0.1, 0.8, 1.0), emit=(0.1, 0.8, 1.0, 12))   # fan under-glow

root = bpy.data.objects.new("car", None)
bpy.context.scene.collection.objects.link(root)

# hull: a wedge from a vertex list, nose at -Y, long axis Y, width X
L, W = 2.5, 0.85
V = [(-W * 0.7, -L, 0.3), (W * 0.7, -L, 0.3), (W, L, 0.3), (-W, L, 0.3),     # bottom, narrow nose
     (-W * 0.6, -L * 1.04, 0.42), (W * 0.6, -L * 1.04, 0.42),                  # nose top edge
     (W, L * 0.98, 0.78), (-W, L * 0.98, 0.78),                               # tail top
     (-W * 0.86, -L * 0.25, 0.7), (W * 0.86, -L * 0.25, 0.7)]                  # shoulder line
F = [(0, 1, 2, 3), (4, 5, 1, 0), (5, 9, 6, 2, 1), (4, 0, 3, 7, 8), (3, 2, 6, 7), (4, 8, 9, 5), (8, 7, 6, 9)]
me = bpy.data.meshes.new("hull")
me.from_pydata(V, [], F)
import bmesh
bm = bmesh.new()
bm.from_mesh(me)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me)
hull = bpy.data.objects.new("hull", me)
bpy.context.scene.collection.objects.link(hull)
bv = hull.modifiers.new("bev", "BEVEL")
bv.width, bv.segments = 0.08, 3
h.assign(hull, body)
hull.parent = root

cab = h.prim("sphere", (0, 0.35, 0.72), (0.62, 1.3, 0.24), name="canopy")
h.assign(cab, glass)
cab.parent = root
for x in (-1, 1):
    for y in (-1, 1):
        t = h.prim("torus", (x * 1.05, y * 1.55, 0.28), (0.32, 0.32, 0.6), name="fan")
        h.assign(t, pod)
        t.parent = root
        g = h.prim("cylinder", (x * 1.05, y * 1.55, 0.26), (0.3, 0.3, 0.02), name="fanglow")
        h.assign(g, glow)
        g.parent = root
        arm = h.prim("cube", (x * 0.95, y * 1.5, 0.33), (0.15, 0.06, 0.04), name="strut")
        h.assign(arm, pod)
        arm.parent = root
sp = h.prim("cube", (0, L * 0.95, 0.98), (W * 1.05, 0.18, 0.03), rot=(-12, 0, 0), name="spoiler")
h.assign(sp, body)
sp.parent = root
for x in (-1, 1):
    fin = h.prim("cube", (x * W * 0.85, L * 0.95, 0.88), (0.03, 0.15, 0.12), name="fin")
    h.assign(fin, body)
    fin.parent = root
fb = h.prim("cube", (0, -L * 1.03, 0.4), (W * 0.55, 0.02, 0.03), name="frontbar")
h.assign(fb, barC)
fb.parent = root
tb = h.prim("cube", (0, L * 1.0, 0.6), (W * 0.95, 0.02, 0.05), name="tailbar")
h.assign(tb, barM)
tb.parent = root

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.015, 0.05, 1)
h.light("AREA", (-3, 2, 4), (0, 0, 0.6), 3000, (0.1, 0.85, 1.0), 2.5, "rimC")    # cyan top rim
h.light("AREA", (4, 3, 2), (0, 0, 0.5), 2200, (1.0, 0.1, 0.8), 2.0, "rimM")      # magenta back rim
h.light("AREA", (2, -6, 5), (0, 0, 0.5), 500, (0.8, 0.85, 1.0), 3.0, "key")       # glossy key
h.light("AREA", (0, 0, -3), (0, 0, 0), 500, (0.1, 0.8, 1.0), 3.0, "under")       # under-glow bounce

import os
if os.environ.get("CARVIEW") == "side":   # CARVIEW=side: level side profile
    h.camera((9.5, 0, 1.2), (0, 0, 0.5), lens=50, name="carside")
else:
    root.rotation_euler = (0, math.radians(8), math.radians(-22))   # bank + yaw toward camera
    h.camera((-9.5, -5.5, -0.6), (0, 0, 0.5), lens=50, name="car34")
RES = (900, 560)
SAMPLES = 24
