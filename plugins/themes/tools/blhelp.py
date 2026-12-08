"""Helpers for building figures in a headless bpy scene (used by render.py).

Every function works on bpy.context.scene and returns the object it made.
Coordinates: Z up, the default front camera looks along +Y (figure faces -Y).
"""
import math
import bpy
import bmesh
from mathutils import Vector


def reset():
    """Empty the scene (objects, meshes, materials, lights)."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene


def _link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


# ---------- materials ----------

def mat(name, color=(0.8, 0.8, 0.8), rough=0.4, metal=0.0, spec=0.5, emit=None, coat=0.0):
    """Principled material. color is linear RGB 0..1. emit=(r,g,b,strength)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[:3], 1)
        b.inputs["Emission Strength"].default_value = emit[3]
    return m


def chrome():
    return mat("chrome", (0.9, 0.9, 0.92), rough=0.12, metal=1.0)


def skin(color=(0.55, 0.32, 0.22), oiled=True):
    """Bodybuilder skin: low roughness + coat so rim/key light gives hard highlights."""
    return mat("skin", color, rough=0.32 if oiled else 0.55, spec=0.6, coat=0.5 if oiled else 0.0)


def clay(color=(0.7, 0.7, 0.7)):
    return mat("clay", color, rough=0.6)


def assign(ob, m):
    ob.data.materials.clear()
    ob.data.materials.append(m)
    return ob


# ---------- lights / studio ----------

def light(kind="AREA", loc=(0, -4, 4), target=(0, 0, 1), energy=500, color=(1, 1, 1), size=1.0, name=None):
    """Point a light at target. kind: AREA, SPOT, POINT, SUN. energy in W (sun: strength)."""
    ld = bpy.data.lights.new(name or kind.lower(), kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.size = size
    if kind == "SPOT":
        ld.spot_size = math.radians(45)
        ld.shadow_soft_size = size
    ob = _link(bpy.data.objects.new(ld.name, ld))
    ob.location = loc
    aim(ob, target)
    return ob


def key(loc=(-2.5, -3.5, 3.5), target=(0, 0, 1.2), energy=600, color=(1, 0.97, 0.92), size=2.0):
    return light("AREA", loc, target, energy, color, size, "key")


def fill(loc=(3, -3, 1.5), target=(0, 0, 1.2), energy=120, color=(0.7, 0.8, 1.0), size=4.0):
    return light("AREA", loc, target, energy, color, size, "fill")


def rim(side=1, height=2.0, target=(0, 0, 1.2), energy=1500, color=(1, 0.15, 0.1), size=0.6):
    """Back light from behind-left (side=-1) or behind-right (side=1). The single best
    light for tracing: it draws a bright outline that survives posterizing."""
    return light("AREA", (2.2 * side, 2.8, height), target, energy, color, size, f"rim{side:+d}")


def studio(rim_color=(1, 0.15, 0.1), key_color=(1, 1, 1), world=(0.0, 0.0, 0.0), strength=1.0):
    """Classic 3-point setup: key front-left, cool fill right, two coloured rims behind."""
    w = bpy.context.scene.world or bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*world, 1)
    return [key(energy=600 * strength, color=key_color), fill(energy=100 * strength),
            rim(-1, energy=1500 * strength, color=rim_color), rim(1, energy=1500 * strength, color=rim_color)]


def aim(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return ob


def camera(loc=(0, -8, 1.2), target=(0, 0, 1.2), lens=50, name="front", ortho=None):
    """Add a camera. Every camera in the scene is rendered by render.py as <name>.png."""
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    if ortho:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho
    ob = _link(bpy.data.objects.new(name, cd))
    ob.location = loc
    aim(ob, target)
    if not bpy.context.scene.camera:
        bpy.context.scene.camera = ob
    return ob


def orbit_cameras(target=(0, 0, 1.2), dist=8, height=1.2, angles=(0, 30, -30), lens=50):
    """Cameras around the target; angle 0 = front (-Y). Names: cam0, cam30, cam-30 ..."""
    out = []
    for a in angles:
        r = math.radians(a)
        loc = (target[0] + dist * math.sin(r), target[1] - dist * math.cos(r), height)
        out.append(camera(loc, target, lens, f"cam{a}"))
    return out


# ---------- organic shapes ----------

def metaballs(balls, name="meta", resolution=0.04, threshold=0.6, to_mesh=True, smooth=True):
    """Fast organic figure: a list of blobs fused into one skin.

    balls: (co, radius) for a sphere, or (co, radius, (sx, sy, sz)) for an ellipsoid with
    half-axes radius*s, or (co, radius, (sx,sy,sz), rot_euler_deg) to tilt it.
    radius is the visible radius of a lone blob; nearby blobs fuse and swell a bit.
    Lower threshold = softer, fatter fusing; 0.6 keeps creases between muscles.
    A negative radius subtracts (carves a groove, e.g. between abs).
    Returns a mesh object (to_mesh=True) so you can add modifiers/materials.
    """
    mb = bpy.data.metaballs.new(name)
    mb.resolution = resolution
    mb.render_resolution = resolution
    mb.threshold = threshold
    k = math.sqrt(1 - (threshold / 2.0) ** (1 / 3))  # surface sits at k*radius (stiffness 2)
    for b in balls:
        co, r = b[0], b[1] / k
        el = mb.elements.new()
        el.co = co
        if r < 0:
            el.use_negative = True
            r = -r
        el.radius = r
        if len(b) > 2 and b[2]:
            el.type = "ELLIPSOID"
            sx, sy, sz = b[2]
            el.size_x, el.size_y, el.size_z = sx, sy, sz  # scales the radius
        if len(b) > 3 and b[3]:
            from mathutils import Euler
            el.rotation = Euler([math.radians(v) for v in b[3]]).to_quaternion()
    ob = _link(bpy.data.objects.new(name, mb))
    if not to_mesh:
        return ob
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.metaballs.remove(mb)
    mo = _link(bpy.data.objects.new(name, me))
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return mo


def skin_skeleton(verts, edges, radii, name="skin", subdiv=2, smooth=True):
    """Tube figure from a vertex skeleton: Skin modifier + subdivision.

    verts: list of (x,y,z); edges: list of (i,j); radii: per-vertex r or (rx, ry).
    Good for limbs, tails, tentacles, trees. Apply with apply_mods() if you want to sculpt.
    """
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, edges, [])
    ob = _link(bpy.data.objects.new(name, me))
    ob.modifiers.new("skin", "SKIN")
    for v, r in zip(me.skin_vertices[0].data, radii):
        v.radius = (r, r) if isinstance(r, (int, float)) else r
    me.skin_vertices[0].data[0].use_root = True
    if subdiv:
        sd = ob.modifiers.new("sub", "SUBSURF")
        sd.levels = sd.render_levels = subdiv
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return ob


def displace(ob, strength=0.05, size=0.3, kind="CLOUDS", subdiv=0):
    """Sculpt-like surface noise (veins, rock, bark). kind: CLOUDS, VORONOI, MUSGRAVE..."""
    if subdiv:
        sd = ob.modifiers.new("sub", "SUBSURF")
        sd.levels = sd.render_levels = subdiv
    tex = bpy.data.textures.new(ob.name + "_tex", kind)
    tex.noise_scale = size
    m = ob.modifiers.new("disp", "DISPLACE")
    m.texture = tex
    m.strength = strength
    return ob


def bulge(ob, center, radius, amount):
    """Push vertices along their normals inside a sphere (smooth falloff): a cheap
    sculpt 'inflate' brush. Negative amount carves. Mesh objects only (apply modifiers first)."""
    me = ob.data
    c = Vector(center)
    for v in me.vertices:
        d = (ob.matrix_world @ v.co - c).length
        if d < radius:
            t = 1 - d / radius
            v.co += v.normal * amount * t * t * (3 - 2 * t)
    me.update()
    return ob


def smooth_mesh(ob, factor=0.5, repeat=5):
    m = ob.modifiers.new("smooth", "SMOOTH")
    m.factor, m.iterations = factor, repeat
    return ob


def subdivide(ob, levels=1):
    sd = ob.modifiers.new("sub", "SUBSURF")
    sd.levels = sd.render_levels = levels
    return ob


def apply_mods(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.clear()
    old = ob.data
    ob.data = me
    bpy.data.meshes.remove(old)
    return ob


def prim(kind="sphere", loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), name=None, smooth=True):
    """Primitive: sphere, cube, cylinder, cone, torus, ico. rot in degrees."""
    ops = {"sphere": bpy.ops.mesh.primitive_uv_sphere_add, "cube": bpy.ops.mesh.primitive_cube_add,
           "cylinder": bpy.ops.mesh.primitive_cylinder_add, "cone": bpy.ops.mesh.primitive_cone_add,
           "torus": bpy.ops.mesh.primitive_torus_add, "ico": bpy.ops.mesh.primitive_ico_sphere_add}
    ops[kind](location=loc, rotation=[math.radians(r) for r in rot])
    ob = bpy.context.active_object
    ob.scale = scale
    if name:
        ob.name = name
    if smooth and kind != "cube":
        for p in ob.data.polygons:
            p.use_smooth = True
    return ob


def boolean(ob, cutter, op="DIFFERENCE", apply=True, hide_cutter=True):
    """op: DIFFERENCE, UNION, INTERSECT."""
    m = ob.modifiers.new("bool", "BOOLEAN")
    m.object, m.operation, m.solver = cutter, op, "EXACT"
    if apply:
        apply_mods(ob)
    if hide_cutter:
        cutter.hide_render = cutter.hide_viewport = True
    return ob


def floor(z=0, size=20, m=None):
    """A floor plane. Leave it out for clean silhouettes (render.py makes the bg transparent)."""
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    ob = bpy.context.active_object
    if m:
        assign(ob, m)
    return ob


def mirror_x(items):
    """Duplicate blob/vertex specs across X: [(co, r, ...)] -> left + right."""
    out = []
    for b in items:
        out.append(b)
        co = (-b[0][0], b[0][1], b[0][2])
        rest = list(b[2:])
        if len(rest) > 1 and rest[1]:
            rx, ry, rz = rest[1]
            rest[1] = (rx, -ry, -rz)
        out.append((co, b[1], *rest))
    return out
