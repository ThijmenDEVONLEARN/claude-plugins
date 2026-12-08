# Mewing head, pure side profile. Each part (skull, hair, jaw, neck, ear) is a 2D outline
# from profile.py, inflated into a "pillow" height field (round edge of radius R, flat
# top) and stacked by depth: the jaw stands proud of the neck, so its lower border is a
# real edge that the low rim light catches. One grid mesh, orthographic lateral camera.
# Run: VARIANT=after|before $PY tools/render.py head.py --out r
# World: profile in the XY plane (x forward, face to the right; y up), camera on +Z.
# "Behind the subject" = -Z. Lights: hard ice rim behind/front/above, low rim under the
# jaw, a ~3% cool fill so hair separates from black.
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile as P

V = os.environ.get("VARIANT", "after")
RES = (640, 640)
SAMPLES = 16
CELL = 0.1                      # cm per grid cell
U0, U1, V0, V1 = -16, 16, -18, 14


def grid():
    us = np.arange(U0, U1 + 1e-6, CELL)
    vs = np.arange(V0, V1 + 1e-6, CELL)
    return np.meshgrid(us, vs)


GU, GV = grid()


def inside_dist(pts):
    """mask of grid points inside the closed outline, and their distance to it"""
    poly = np.array(P.sample(P.tilt(pts)))
    x, y = GU.ravel(), GV.ravel()
    ins = np.zeros(x.shape, bool)
    d = np.full(x.shape, 1e9)
    a, b = poly, np.roll(poly, -1, 0)
    for (ax, ay), (bx, by) in zip(a, b):
        cond = (ay > y) != (by > y)
        xi = ax + (y - ay) * (bx - ax) / ((by - ay) if by != ay else 1e-9)
        ins ^= cond & (x < xi)
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy or 1e-9
        t = np.clip(((x - ax) * dx + (y - ay) * dy) / L, 0, 1)
        d = np.minimum(d, np.hypot(x - ax - t * dx, y - ay - t * dy))
    return ins.reshape(GU.shape), d.reshape(GU.shape)


def pillow(pts, R, base):
    ins, d = inside_dist(pts)
    dd = np.minimum(d, R)
    z = base + np.sqrt(np.maximum(R * R - (R - dd) ** 2, 0))
    return np.where(ins, z, -1e9)


def ellipse(cu, cv, ru, rv, rot=0, n=24):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cu + ru * math.cos(t) * c - rv * math.sin(t) * s, cv + ru * math.cos(t) * s + rv * math.sin(t) * c, 0)
            for t in [2 * math.pi * i / n for i in range(n)]]


jaw = P.JAW_AFTER if V == "after" else P.JAW_BEFORE
neck = P.NECK_AFTER if V == "after" else P.NECK_BEFORE
layers = {
    "neck": pillow(neck, 4.0, 0.0),
    "skull": pillow(P.SKULL, 5.0, 2.0),
    "jaw": pillow(jaw, 3.2, 2.6),
    "hair": pillow(P.HAIR, 5.0, 2.3),
}
ear = pillow(ellipse(-1.4, 0.4, 1.8, 3.1, -12), 1.2, 6.4)
ear_in = pillow(ellipse(-1.2, 0.5, 1.0, 2.0, -12), 0.8, 6.4)
H = np.maximum.reduce(list(layers.values()))
H = np.maximum(H, np.where(ear_in > -1e8, ear - 0.9 * (ear_in - 6.4), ear))
# cheekbone and chin bumps (soft gaussians) so the face is not a flat plate
for cu, cv, r, a in [(7.6, -0.6, 2.4, 0.8), (9.0, 3.6, 1.6, 0.5)]:
    cu, cv = P.tilt([(cu, cv)])[0]
    bump = a * np.exp(-((GU - cu) ** 2 + (GV - cv) ** 2) / (r * r))
    H = np.where(H > -1e8, H + bump, H)
hairmask = (layers["hair"] >= H - 1e-6) & (layers["hair"] > -1e8)

ny, nx = H.shape
ok = H > -1e8
idx = -np.ones(H.shape, int)
idx[ok] = np.arange(ok.sum())
verts = np.stack([GU[ok], GV[ok], H[ok]], 1)
q = ok[:-1, :-1] & ok[1:, :-1] & ok[1:, 1:] & ok[:-1, 1:]
a, b, c, e = idx[:-1, :-1][q], idx[:-1, 1:][q], idx[1:, 1:][q], idx[1:, :-1][q]
faces = np.stack([a, b, c, e], 1)
me = bpy.data.meshes.new("head")
me.from_pydata(verts.tolist(), [], faces.tolist())
for p in me.polygons:
    p.use_smooth = True
skin = h.mat("skin", (0.03, 0.035, 0.04), rough=0.28, spec=0.7, coat=0.6)
hair = h.mat("hair", (0.06, 0.065, 0.07), rough=0.75, spec=0.3)
me.materials.append(skin)
me.materials.append(hair)
hm = hairmask[:-1, :-1][q]
for p, isn in zip(me.polygons, hm):
    p.material_index = int(isn)
ob = bpy.data.objects.new("head", me)
bpy.context.scene.collection.objects.link(ob)

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
ice = (0.85, 0.95, 1.0)
h.light("SUN", (30, 10, -16), (0, 0, 0), energy=7, color=ice, name="rim")       # behind, toward the face, above
h.light("SUN", (12, -30, -12), (4, -8, 0), energy=6, color=ice, name="jawrim")  # behind, below: jaw border
h.light("SUN", (-30, 8, 20), (0, 0, 0), energy=0.12, color=(0.7, 0.85, 1), name="fill")
h.camera((0, -2, 100), (0, -2, 0), name=V, ortho=32)
