# Backrooms Level 0: one module set, five cameras (one per traced shot).
# Run: $PY tools/render.py models/backrooms/level0.py --out r --samples 16
#   ENTITY=1 renders only the far figure (room objects become holdouts) for a separate layer.
#   PROJ=out.json also writes projected wallpaper/ceiling lines for the vector overlay.
# Units m, Z up, floor z=0, ceiling 2.7, drop-ceiling tiles 0.6 x 1.2, panels every 2.4 m.
import json
import math
import os
import random

random.seed(7)
H, T = 2.7, 0.15
RES = (int(os.environ.get("W", 800)), int(os.environ.get("W", 800)) * 9 // 16)
SAMPLES = 16
ENTITY = os.environ.get("ENTITY") == "1"
FLAT = os.environ.get("FLAT") == "1"
S = bpy.context.scene
S.render.resolution_x, S.render.resolution_y = RES


def lin(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


FOG = lin("#e6d880")


def M(name, hexc, rough=0.9, emit=0.0, grid=None, fog=True):
    """Matte material; far camera rays fade into flat fog colour (the endless read)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(hexc), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.1
    if emit:
        b.inputs["Emission Color"].default_value = (*lin(hexc), 1)
        b.inputs["Emission Strength"].default_value = emit
    if grid:  # ceiling tile seams: dark lines every grid[0] x grid[1] m
        geo = N.new("ShaderNodeNewGeometry")
        sep = N.new("ShaderNodeSeparateXYZ")
        L.new(geo.outputs["Position"], sep.inputs[0])
        acc = None
        for ax, step in (("X", grid[0]), ("Y", grid[1])):
            d = N.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = step
            L.new(sep.outputs[ax], d.inputs[0])
            f = N.new("ShaderNodeMath"); f.operation = "PINGPONG"; f.inputs[1].default_value = 0.5
            L.new(d.outputs[0], f.inputs[0])
            lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.014
            L.new(f.outputs[0], lt.inputs[0])
            if acc is None:
                acc = lt
            else:
                mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
                L.new(acc.outputs[0], mx.inputs[0]); L.new(lt.outputs[0], mx.inputs[1]); acc = mx
        mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
        mix.inputs[6].default_value = (*lin(hexc), 1)
        mix.inputs[7].default_value = (*lin("#a59c6c"), 1)
        L.new(acc.outputs[0], mix.inputs[0])
        L.new(mix.outputs[2], b.inputs["Base Color"])
    if fog:
        out = N["Material Output"]
        lp = N.new("ShaderNodeLightPath")
        mr = N.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 5.0
        mr.inputs["From Max"].default_value = 34.0
        mr.inputs["To Max"].default_value = 0.85
        L.new(lp.outputs["Ray Length"], mr.inputs["Value"])
        k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"
        L.new(mr.outputs[0], k.inputs[0]); L.new(lp.outputs["Is Camera Ray"], k.inputs[1])
        em = N.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*FOG, 1)
        em.inputs["Strength"].default_value = 1.05
        ms = N.new("ShaderNodeMixShader")
        L.new(k.outputs[0], ms.inputs[0])
        L.new(b.outputs[0], ms.inputs[1]); L.new(em.outputs[0], ms.inputs[2])
        L.new(ms.outputs[0], out.inputs["Surface"])
    if FLAT:
        flat(m, hexc, b, name != "entity")  # panels fog too: no white specks far away
    return m


def flat(m, hexc, b, fog):
    """FLAT=1: unlit palette colour per surface (walls by facing, far bands toward fog), so the
    trace gets clean architectural planes instead of noisy light gradients."""
    N, L = m.node_tree.nodes, m.node_tree.links
    col = N.new("ShaderNodeRGB"); col.outputs[0].default_value = (*lin(hexc), 1)
    sock = col.outputs[0]  # no ceiling seams here: PROJ draws them as vector lines
    if m.name == "wall":  # X-facing planes in shade
        geo = N.new("ShaderNodeNewGeometry"); sep = N.new("ShaderNodeSeparateXYZ")
        L.new(geo.outputs["Normal"], sep.inputs[0])
        ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; L.new(sep.outputs["X"], ab.inputs[0])
        gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5
        L.new(ab.outputs[0], gt.inputs[0])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"
        L.new(sock, mx.inputs[6]); mx.inputs[7].default_value = (*lin("#a8953c"), 1)
        L.new(gt.outputs[0], mx.inputs[0]); sock = mx.outputs[2]
    if fog:  # two hard distance bands
        lp = N.new("ShaderNodeLightPath")
        acc = None
        for d0, w in ((11.0, 0.45), (22.0, 0.4)):
            g = N.new("ShaderNodeMath"); g.operation = "GREATER_THAN"; g.inputs[1].default_value = d0
            L.new(lp.outputs["Ray Length"], g.inputs[0])
            k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = w
            L.new(g.outputs[0], k.inputs[0])
            if acc is None:
                acc = k
            else:
                a = N.new("ShaderNodeMath"); a.operation = "ADD"
                L.new(acc.outputs[0], a.inputs[0]); L.new(k.outputs[0], a.inputs[1]); acc = a
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"
        L.new(sock, mx.inputs[6]); mx.inputs[7].default_value = (*FOG, 1)
        L.new(acc.outputs[0], mx.inputs[0]); sock = mx.outputs[2]
    em = N.new("ShaderNodeEmission"); L.new(sock, em.inputs["Color"])
    L.new(em.outputs[0], N["Material Output"].inputs["Surface"])


WALL = M("wall", "#c9b552")
CARPET = M("carpet", "#8a7b38", rough=1.0)
STAIN = M("stain", "#5a4e1e", rough=1.0)
CEIL = M("ceil", "#d8d0a0", emit=0.25, grid=(0.6, 1.2))
PANEL = M("panel", "#fff6c8", emit=7.0, fog=False)
DEAD = M("dead", "#d9d2a8", emit=0.6, fog=False)
ENT = M("entity", "#1d1a0c", rough=1.0, fog=False)

room = []
GEO = {}  # material -> (verts, faces): every cuboid of one material goes into one mesh (fast)


def box(c, s, m, name="b"):
    v, f = GEO.setdefault(m.name, ([], []))
    n = len(v)
    for dx in (-.5, .5):
        for dy in (-.5, .5):
            for dz in (-.5, .5):
                v.append((c[0] + dx * s[0], c[1] + dy * s[1], c[2] + dz * s[2]))
    f += [(n + a, n + b, n + c_, n + d) for a, b, c_, d in
          ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]


def build():
    for mn, (v, f) in GEO.items():
        me = bpy.data.meshes.new(mn)
        me.from_pydata(v, [], f)
        ob = bpy.data.objects.new(mn, me)
        S.collection.objects.link(ob)
        h.assign(ob, bpy.data.materials[mn])
        room.append(ob)


def wall(a, b, gaps=(), m=WALL):
    """Axis-aligned wall a->b (x,y). gaps: (offset from a, width, height) empty openings."""
    ax = 0 if a[1] == b[1] else 1
    L = abs(b[ax] - a[ax])
    sgn = 1 if b[ax] > a[ax] else -1
    cuts, pos = [], 0.0
    for off, w, gh in sorted(gaps):
        cuts.append((pos, off, H, 0)); cuts.append((off, off + w, H - gh, gh)); pos = off + w
    cuts.append((pos, L, H, 0))
    for s0, s1, hh, z0 in cuts:
        if s1 - s0 < 0.01 or hh <= 0:
            continue
        mid = a[ax] + sgn * (s0 + s1) / 2
        c = [a[0], a[1], z0 + hh / 2]
        c[ax] = mid
        size = [T, T, hh]
        size[ax] = s1 - s0
        box(c, size, m, "wall")


# floor, ceiling
box((0, 14, -0.05), (90, 90, 0.1), CARPET, "floor")
box((0, 14, H + 0.05), (90, 90, 0.1), CEIL, "ceil")
# 2x4 panels every 2.4 m, flush in the grid
for i in range(-17, 18):
    for j in range(-14, 24):
        x, y = 1.2 + 2.4 * i, 2.4 * j + 0.6
        dead = abs(x - 1.2) < 0.01 and abs(y - 3.0) < 0.01
        if dead:  # one tube dead: darker half
            box((x, y + 0.3, H - 0.005), (0.6, 0.6, 0.01), PANEL)
            box((x, y - 0.3, H - 0.005), (0.6, 0.6, 0.01), DEAD)
        else:
            box((x, y, H - 0.005), (0.6, 1.2, 0.01), PANEL)

# --- area A (shots 1, 3, 6): wall left, opening right, more rooms behind
wall((-1.4, 0.3), (-1.4, 4.6))
wall((3.8, -2.0), (3.8, 2.8))
wall((-7, 7.0), (7, 7.0), gaps=[(2.6, 1.6, 2.1), (8.4, 1.2, 2.1)])
wall((-3.6, 7.0), (-3.6, 11.5))
wall((1.0, 12.4), (9, 12.4), gaps=[(2.2, 1.2, 2.1)])
wall((6.2, 7.0), (6.2, 10.0))
wall((-7, 15.5), (4, 15.5), gaps=[(3.0, 1.4, 2.1)])
wall((-4.8, 2.0), (-4.8, 7.0))

# --- area B (shot 2): short corridor, opening right wall mid-distance
wall((10.9, -2), (10.9, 10.5), gaps=[(7.0, 1.2, 2.1)])
wall((13.1, -2), (13.1, 12.0), gaps=[(5.2, 1.2, 2.1)])
wall((10.9, 10.5), (8.0, 10.5))
wall((9.0, 13.2), (16, 13.2), gaps=[(3.2, 1.2, 2.1)])
wall((14.6, 6.4), (17, 6.4))
wall((15.2, 8.5), (15.2, 13.2))

# --- area D (shots 4, 5): through a wide empty opening, rooms stacked into haze.
# Openings in each cross wall sit on two sight lines from the camera: tan .43 to the right
# (full-height gaps, ending at the figure, y 30.5) and tan -.16 to the left, so the eye falls through.
X0 = -30.0
CY = -0.6  # shot 4 camera y
wall((X0 - 6, 1.2), (X0 + 9, 1.2), gaps=[(5.4, 2.0, 2.1)])
for yy in (6.5, 12.5, 18.5, 24.5, 30.5):
    r, l = (yy - CY) * 0.43, (yy - CY) * -0.16
    wall((X0 - 14, yy), (X0 + 22, yy), gaps=[(14 + r - 0.6, 1.2, H), (14 + l - 0.6, 1.2, 2.1)])
for xx, y0, y1 in [(X0 - 2.6, 1.2, 5.0), (X0 + 3.6, 2.6, 6.5), (X0 + 6.5, 7.5, 12.5), (X0 - 3.6, 13.5, 18.5),
                   (X0 + 12.5, 19.0, 24.5), (X0 + 4.4, 20.0, 24.5), (X0 - 1.2, 25.5, 30.5)]:
    wall((xx, y0), (xx, y1))
build()
for sx, sy, rx, ry in [(0.5, 3.2, 0.75, 0.42), (1.0, 3.35, 0.5, 0.28), (0.1, 3.05, 0.42, 0.25), (0.75, 2.95, 0.4, 0.18)]:
    st = h.prim("cylinder", (X0 + sx, sy, 0.003), (rx, ry, 0.003), name="stain")  # damp patch: fused blots
    h.assign(st, STAIN)
    room.append(st)

# entity: tall thin capsule figure, long arms, no face. Stands in the far opening (y 30.5).
ex, ey = X0 + (30.5 - CY) * 0.43 + 0.05, 30.7
ent = []
ent.append(h.prim("cylinder", (ex, ey, 1.8), (0.15, 0.1, 0.55), name="torso"))
ent.append(h.prim("cylinder", (ex, ey, 2.45), (0.035, 0.035, 0.12), name="neck"))
ent.append(h.prim("sphere", (ex, ey, 2.66), (0.1, 0.1, 0.14), name="head"))
for sx in (-1, 1):
    ent.append(h.prim("cylinder", (ex + sx * 0.23, ey, 1.6), (0.04, 0.04, 0.72), rot=(0, -sx * 7, 0), name="arm"))
    ent.append(h.prim("cylinder", (ex + sx * 0.08, ey, 0.64), (0.055, 0.055, 0.64), rot=(0, -sx * 3, 0), name="leg"))
for o in ent:
    h.assign(o, ENT)
    o.hide_render = not ENTITY

w = bpy.data.worlds.new("w")
S.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (*lin("#d6c56a"), 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.3

LENS = 20
CAMS = {
    "s1": ((0.0, 0.0, 1.55), (1.05, 8.0, 1.45)),
    "s2": ((12.0, -1.0, 1.15), (12.25, 9.0, 1.55)),
    "s3": ((-0.6, 0.6, 1.55), (0.5, 3.6, 3.5)),
    "s4": ((X0, CY, 1.55), (X0, 8.0, 1.6)),
    "s5": ((X0 - 0.3, CY + 0.3, 1.45), (X0 + 1.4, 6.0, 0.2)),
}
only = os.environ.get("CAMS")
for n, (loc, tgt) in CAMS.items():
    if only and n not in only.split(","):
        continue
    h.camera(loc, tgt, lens=LENS, name=n)

# ---- PROJ: wallpaper on the nearest wall per shot, projected to 1600x900 SVG units.
# Vertical lines every 8 cm and a column of small upward chevrons (markers) every 12 cm
# between them; both stop where the pattern would shrink to mush (it dissolves to flat yellow).
if os.environ.get("PROJ"):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    o = X0
    NEAR = {  # shot: list of (fixed axis, value, s0, s1, gaps[(s0, s1)]) wall faces
        "s1": [("x", -1.4 + T / 2, 0.3, 4.6, [])],
        "s2": [("x", 10.9 + T / 2, -1.0, 10.5, [(5.0, 6.2)]), ("x", 13.1 - T / 2, -1.0, 12.0, [(3.2, 4.4)])],
        "s3": [("x", -1.4 + T / 2, 0.3, 4.6, [])],
        "s4": [("y", 1.2 - T / 2, o - 6, o + 9, [(o - 0.6, o + 1.4)])],
        "s5": [("y", 1.2 - T / 2, o - 6, o + 9, [(o - 0.6, o + 1.4)])],
    }
    bpy.context.view_layer.update()
    res = {}
    for n, faces in NEAR.items():
        cam = bpy.data.objects.get(n)
        if not cam:
            continue
        def P(x, y, z):
            u = w2c(S, cam, Vector((x, y, z)))
            return u.x * 1600, (1 - u.y) * 900, u.z
        fx, fy, _ = P(cam.location.x, cam.location.y + 500, cam.location.z)  # +Y vanishing point
        lines, cols = [], {}
        for axis, val, s0, s1, gaps in faces:
            k = 0
            while s0 + k * 0.08 <= s1:
                s = s0 + k * 0.08
                k += 1
                xy = (val, s) if axis == "x" else (s, val)
                a, b = P(*xy, 0.0), P(*xy, H)
                nxt = P(*((val, s + 0.08) if axis == "x" else (s + 0.08, val)), H)
                gap = abs(nxt[0] - b[0])
                if a[2] < 0.3 or gap < 4 or not (-200 < a[0] < 1800):
                    continue
                ingap = any(g0 <= s <= g1 for g0, g1 in gaps)
                ztop = 2.1 if ingap else H
                if ingap:
                    b = P(*xy, H); a = P(*xy, 2.1)
                lines.append(f"M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}")
                if gap >= 12 and k % 2 and not ingap and s + 0.04 <= s1:  # every other column: char budget
                    cx = (val, s + 0.04) if axis == "x" else (s + 0.04, val)
                    p0, p1 = P(*cx, 0.06), P(*cx, ztop - 0.06)
                    nstep = int((ztop - 0.12) / 0.12)
                    dy = (p1[1] - p0[1]) / nstep
                    dx = (p1[0] - p0[0]) / nstep
                    sw = max(1, min(4, round(gap / 12)))
                    cols.setdefault(sw, []).append(f"M{p0[0]:.0f} {p0[1]:.0f}" + "l" + " ".join([f"{dx:.1f} {dy:.1f}".replace(".0 ", " ").replace("-0.", "-.").replace(" 0.", " .")] * nstep))
        # ceiling seams every 0.6 (x) and 1.2 (y) m within 16 m, clipped to the near plane
        inv = cam.matrix_world.inverted()
        def seg(p, q):
            a, b = inv @ Vector(p), inv @ Vector(q)
            if a.z > -0.15 and b.z > -0.15:
                return ""
            if a.z > -0.15:
                a = a + (b - a) * ((a.z + 0.15) / (a.z - b.z))
            if b.z > -0.15:
                b = b + (a - b) * ((b.z + 0.15) / (b.z - a.z))
            A, B = P(*(cam.matrix_world @ a)), P(*(cam.matrix_world @ b))
            return f"M{A[0]:.0f} {A[1]:.0f}L{B[0]:.0f} {B[1]:.0f}"
        cx, cy = cam.location.x, cam.location.y
        x0, y0 = round(cx / 0.6) * 0.6, round(cy / 1.2) * 1.2
        far = {"s1": 7.0, "s2": 10.5, "s3": 10.0, "s4": 7.0, "s5": 7.0}[n]  # stop at the first cross wall
        grid = [seg((x0 + i * 0.6, cy - 3, H), (x0 + i * 0.6, cy + far, H)) for i in range(-16, 17)]
        grid += [seg((cx - 10, y0 + j * 1.2, H), (cx + 10, y0 + j * 1.2, H)) for j in range(-2, 9) if y0 + j * 1.2 <= cy + far]
        res[n] = {"grid": "".join(grid), "vp": [round(fx), round(fy)], "wp": "".join(lines), "cv": {k: "".join(v) for k, v in cols.items()}}
    json.dump(res, open(os.environ["PROJ"], "w"))
