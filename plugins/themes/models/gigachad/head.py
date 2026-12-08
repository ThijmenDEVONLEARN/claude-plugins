# CHAD HEAD: original archetype from primitives and convex hulls (no likeness).
# Run: $PY tools/render.py head.py --out r     (h = blhelp, bpy preloaded)
# VIEW env: "q" = 3/4 facing left (default), "p" = true profile facing left,
#           "m" = marble bust (chisel displace, cut at chest, plinth).
# Faceted hulls (flat shading) give carved planes with hard terminator lines.
import os, math, bmesh
from mathutils import Matrix

VIEW = os.environ.get("VIEW", "q")
MARBLE = VIEW == "m"
Z = 1.70  # head centre height


def hull(pts, name, m, bevel=0.004, smooth=False):
    """Convex hull of mirrored points (x>=0 given, mirrored to -x): a carved block."""
    allp = []
    for x, y, z in pts:
        allp.append((x, y, z))
        if x:
            allp.append((-x, y, z))
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    for p in allp:
        bm.verts.new(p)
    bmesh.ops.convex_hull(bm, input=bm.verts)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if bevel:
        b = ob.modifiers.new("bev", "BEVEL")
        b.width, b.segments = bevel, 2
    for p in me.polygons:
        p.use_smooth = smooth
    h.assign(ob, m)
    return ob


if MARBLE:
    stone = h.mat("marble", (0.72, 0.70, 0.66), rough=0.35, spec=0.5)
    hairm = stone
else:
    stone = h.mat("skin", (0.42, 0.42, 0.42), rough=0.38, spec=0.6, coat=0.3)
    hairm = h.mat("hair", (0.03, 0.03, 0.03), rough=0.6)

parts = []


def ring_head(name):
    """Head lofted from superellipse rings (z, half-width, y front, y back, squareness),
    plus radial bumps for brow, sockets, cheekbones, mouth. Few rings + flat shading =
    carved planes. Faces above the hairline get the dark buzz-cut material."""
    R = [(0.150, 0.040, -0.035, 0.045, 2.2),
         (0.140, 0.066, -0.060, 0.075, 2.4),
         (0.120, 0.083, -0.083, 0.098, 2.6),
         (0.090, 0.090, -0.097, 0.108, 2.6),
         (0.060, 0.092, -0.103, 0.108, 2.6),
         (0.038, 0.095, -0.123, 0.104, 2.8),   # brow shelf
         (0.020, 0.094, -0.106, 0.100, 2.8),
         (0.000, 0.095, -0.100, 0.096, 3.0),   # eyes
         (-0.020, 0.098, -0.104, 0.090, 3.2),  # cheekbones
         (-0.050, 0.104, -0.104, 0.082, 3.6),
         (-0.080, 0.113, -0.106, 0.072, 4.5),
         (-0.110, 0.120, -0.110, 0.058, 6.0),  # gonial angle: square
         (-0.135, 0.104, -0.116, 0.010, 6.0),
         (-0.155, 0.060, -0.114, -0.050, 5.0),  # chin underside
         (-0.162, 0.040, -0.108, -0.070, 4.0)]
    bumps = [  # (theta deg, z, d theta, dz, amount); theta -90 = front
        (-90 + 30, 0.006, 14, 0.016, -0.03), (-90 - 30, 0.006, 14, 0.016, -0.03),   # eye sockets
        (-90 + 50, -0.018, 14, 0.02, 0.008), (-90 - 50, -0.018, 14, 0.02, 0.008),     # cheekbones
        (-90, -0.088, 22, 0.005, -0.009),                                             # mouth line
        (-90, -0.072, 18, 0.012, 0.006),                                              # upper lip
        (-90, -0.14, 4, 0.012, -0.006)]                                               # cleft
    N = 28
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for z, a, yf, yb, n in R:
        ring = []
        for i in range(N):
            t = 2 * math.pi * i / N - math.pi / 2  # i=0 at the front
            c, sn = math.cos(t), math.sin(t)
            x = a * math.copysign(abs(c) ** (2 / n), c)
            cy = (yf + yb) / 2
            hy = (yb - yf) / 2
            y = cy + hy * math.copysign(abs(sn) ** (2 / n), sn)
            th = math.degrees(math.atan2(y - cy, x)) if (x or y - cy) else 0
            rx, ry = x, y - cy
            L = math.hypot(rx, ry) or 1
            d = 0
            for bt, bz, dt, dz, amt in bumps:
                dd = (th - bt + 180) % 360 - 180
                d += amt * math.exp(-(dd / dt) ** 2 - ((z - bz) / dz) ** 2)
            ring.append(bm.verts.new((x + rx / L * d, y + ry / L * d, Z + z)))
        rings.append(ring)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(N):
            bm.faces.new((r0[i], r0[(i + 1) % N], r1[(i + 1) % N], r1[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(stone)
    ob.data.materials.append(hairm)
    for p in me.polygons:
        p.use_smooth = False
        c = p.center
        th = math.atan2(c.y, c.x)            # -pi/2 front, +pi/2 back
        front = max(0.0, -math.sin(th))      # 1 at the front, 0 at sides and back
        if c.z - Z > 0.02 + 0.058 * front ** 0.6 and c.z - Z < 0.149:
            p.material_index = 1
    return ob


parts.append(ring_head("face"))
# nose: short and straight, a carved wedge
parts.append(hull([(0.0, -0.118, Z + 0.025), (0.012, -0.108, Z + 0.02),
                   (0.0, -0.138, Z - 0.035), (0.018, -0.112, Z - 0.04),
                   (0.0, -0.126, Z - 0.05), (0.024, -0.1, Z - 0.05)], "nose", stone))
# ears
for s in (1, -1):
    ear = h.metaballs([((s * 0.105, 0.035, Z - 0.0), 0.024, (0.45, 0.8, 1.35))], "ear", resolution=0.004)
    h.assign(ear, stone)
    parts.append(ear)
# neck as wide as the jaw, traps sloping like a roof, delts, upper chest: one fused mass
bod = [((0, 0.03, Z - 0.13), 0.1, (1.0, 0.95, 1.0)), ((0, 0.04, Z - 0.24), 0.11, (1.05, 0.95, 1.0)),
       ((0, 0.02, Z - 0.43), 0.15, (1.45, 0.72, 0.8)), ((0, -0.02, Z - 0.5), 0.13, (1.3, 0.7, 0.7))]
for s_ in (1, -1):
    bod += [((s_ * 0.12, 0.05, Z - 0.25), 0.075, (1.5, 0.8, 0.55), (0, s_ * -24, 0)),   # trap
            ((s_ * 0.21, 0.04, Z - 0.3), 0.07, (1.3, 0.85, 0.6), (0, s_ * -24, 0)),
            ((s_ * 0.27, 0.02, Z - 0.38), 0.08, (0.95, 1.0, 1.15)),                     # delt
            ((s_ * 0.1, -0.07, Z - 0.44), 0.085, (1.3, 0.6, 0.72), (0, s_ * -8, 0))]    # pec
body = h.metaballs(bod, "traps", resolution=0.008, threshold=0.6)
dm = body.modifiers.new("dec", "DECIMATE"); dm.ratio = 0.25
h.apply_mods(body)
for p in body.data.polygons:
    p.use_smooth = False
h.assign(body, stone); parts.append(body)

if MARBLE:
    for p in parts:
        if p.type == "MESH" and p.name.startswith("traps"):
            h.displace(p, strength=0.004, size=0.02, kind="VORONOI")
    # cut flat at mid chest, square plinth
    for p in parts:
        if p.name.startswith("traps"):
            h.apply_mods(p)
            h.boolean(p, h.prim("cube", (0, 0, Z - 0.73), (1, 1, 0.2)))
    pl = h.prim("cube", (0, 0.03, Z - 0.57), (0.2, 0.15, 0.04)); h.assign(pl, stone)
    pl2 = h.prim("cube", (0, 0.03, Z - 0.64), (0.24, 0.19, 0.03)); h.assign(pl2, stone)
    parts += [pl, pl2]

# turn the figure: 3/4 or profile, facing screen left
rot = {"q": -35, "m": -35, "p": -90}[VIEW]
R = Matrix.Translation((0, 0, Z)) @ Matrix.Rotation(math.radians(rot), 4, "Z") @ Matrix.Translation((0, 0, -Z))
for ob in bpy.context.scene.objects:
    if ob.type == "MESH":
        ob.matrix_world = R @ ob.matrix_world

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
T = (0, 0, Z - 0.05)
if VIEW == "p":
    # profile: everything a silhouette, rims draw brow, nose, lips, chin and the jaw line
    h.light("AREA", (-1.6, 1.2, Z + 0.4), T, 220, size=0.25, name="rimface")
    h.light("AREA", (-1.2, 0.6, Z - 0.9), (0, -0.05, Z - 0.12), 160, size=0.2, name="rimjaw")
    h.light("AREA", (1.2, 1.4, Z + 0.3), T, 60, size=0.3, name="rimback")
else:
    k = h.light("SPOT", (-2.6, -1.1, Z + 2.0), (0, -0.05, Z - 0.02), 2600, size=0.05, name="key")  # hard key upper left
    k.data.spot_size, k.data.spot_blend = math.radians(9), 0.6    # pool on the face, body falls off
    h.light("AREA", (1.0, 1.9, Z + 0.4), T, 200, size=0.25, name="rim")        # edge on jaw/shoulder
    h.light("AREA", (-1.4, -0.8, Z - 0.9), (0, 0, Z - 0.13), 25, size=0.3, name="jawlift")
h.camera((0, -2.0, Z - 0.08), (0, 0, Z - 0.13), lens=85, name=VIEW)
RES = (640, 800)
