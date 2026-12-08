# Generic wedge supercar, low 3/4 front view at night. No real make: long low nose,
# cab-forward canopy, wide rear haunches, plain 5-spoke wheels.
# Front of the car points to -X. Headlights are emissive strips plus warm spots.
import math
from mathutils import Vector
RES = (760, 400)
SAMPLES = 14

paint = h.mat("paint", (0.02, 0.022, 0.026), rough=0.18, spec=0.8, coat=1.0)
glass = h.mat("glass", (0.004, 0.005, 0.007), rough=0.05, spec=1.0)
tyre = h.mat("tyre", (0.01, 0.01, 0.01), rough=0.8)
rim = h.mat("rim", (0.5, 0.52, 0.55), rough=0.25, metal=1.0)
lamp = h.mat("lamp", (1, 1, 1), emit=(1.0, 0.85, 0.6, 30))

def extrude(name, prof, half_w, m):
    """Side profile (x, z) extruded across Y, then beveled and smoothed."""
    me = bpy.data.meshes.new(name)
    n = len(prof)
    verts = [(x, -half_w, z) for x, z in prof] + [(x, half_w, z) for x, z in prof]
    faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
    faces += [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    me.from_pydata(verts, [], faces)
    me.validate()
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm.to_mesh(me); bm.free(); me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bv = ob.modifiers.new("bev", "BEVEL"); bv.width = 0.08; bv.segments = 3; bv.limit_method = "ANGLE"
    h.subdivide(ob, 1)
    for p in me.polygons:
        p.use_smooth = True
    return h.assign(ob, m)

# body to the belt line: low nose, long rising hood, high rear deck
extrude("body", [(-2.3, 0.2), (2.3, 0.22), (2.32, 0.68), (1.9, 0.76), (1.4, 0.8), (0.9, 0.72), (-0.7, 0.62), (-1.45, 0.7), (-2.0, 0.56), (-2.4, 0.42)], 0.95, paint)
# canopy: narrower, raked screen, short roof, long fastback
extrude("cab", [(-0.85, 0.58), (1.85, 0.7), (0.75, 1.02), (0.15, 1.03)], 0.68, glass)
for x in (-1.45, 1.4):
    for y in (-0.98, 0.98):
        t = h.prim("cylinder", (x, y * 0.86, 0.34), (0.34, 0.34, 0.14), (90, 0, 0), "tyre")
        h.assign(t, tyre)
        r = h.prim("cylinder", (x, y * 0.86 + (-0.03 if y < 0 else 0.03), 0.34), (0.22, 0.22, 0.12), (90, 0, 0), "rim")
        h.assign(r, rim)
# headlights: thin slanted strips on the nose corners
for y in (-0.62, 0.62):
    hl = h.prim("cube", (-2.24, y, 0.47), (0.1, 0.18, 0.016), (0, -14, 12 if y < 0 else -12), "headlight")
    h.assign(hl, lamp)
    s = h.light("SPOT", (-2.3, y, 0.47), (-6, y * 2, 0.0), 300, (1, 0.85, 0.6), 0.05, "beam")

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.005, 0.007, 1)
h.light("AREA", (3.5, 3.0, 2.2), (0, 0, 0.5), 6000, (0.55, 0.7, 1.0), 2.0, "street")   # cool rim behind
h.light("AREA", (-2.0, 3.5, 1.8), (-1, 0, 0.5), 3000, (0.6, 0.72, 1.0), 2.0, "street2")
h.light("AREA", (-1.0, -3.5, 3.0), (0, 0, 0.6), 500, (1.0, 0.8, 0.5), 4.0, "key")     # warm top line
h.light("AREA", (0, 0, 4), (0, 0, 0), 250, (0.7, 0.8, 1.0), 6, "sky")
h.camera((-5.6, -4.4, 0.75), (-0.2, 0, 0.42), lens=42, name="car")
