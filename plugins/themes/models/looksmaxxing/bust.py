# looksmaxxing: anonymous classical plaster bust (no likeness), rendered per view.
# Run: VIEW=front|profile|tq|before|eyes LMOUT=<dir> $PY ../../tools/render.py bust.py --out r --samples 16
# The head is a signed distance field (numpy) projected onto a dense ico sphere from one centre
# (star-shaped), so jaw planes, chin and brow stay crisp where metaballs go soft.
# Units ~ metres, face looks along -Y, +X = figure's left, z up. The head turns, lights stay.
# Writes <LMOUT>/<VIEW>.json: 2D landmarks (0..1, y down) from the ortho camera for overlays.
import os, json, math
import numpy as np
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view

VIEW = os.environ.get("VIEW", "front")
SOFT = VIEW == "before"            # "before" = round soft jaw, weak chin, rounder face
TURN = {"front": 0, "before": 0, "eyes": 0, "profile": -90, "tq": -35}[VIEW]
TILT = -4 if SOFT else 9           # canthal tilt, deg (outer corner up when positive)


def ell(p, c, r):
    q = (p - c) / r
    k0 = np.linalg.norm(q, axis=1)
    k1 = np.linalg.norm(q / r, axis=1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)


def cap(p, a, b, r):
    a, b = np.array(a), np.array(b)
    pa, ba = p - a, b - a
    t = np.clip(pa @ ba / (ba @ ba), 0, 1)
    return np.linalg.norm(pa - t[:, None] * ba, axis=1) - r


def smin(a, b, k):
    hh = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * hh - k * hh * (1 - hh)


def smax(a, b, k):
    return -smin(-a, -b, k)


def plane3(p, a, b, c, inside):
    """Half-space through a,b,c, normal pointing away from `inside`."""
    a, b, c, inside = map(np.array, (a, b, c, inside))
    n = np.cross(b - a, c - a)
    n /= np.linalg.norm(n)
    if n @ (inside - a) > 0:
        n = -n
    return (p - a) @ n


def tilted(p, c, r, deg):
    """Ellipsoid in the front (x,z) plane rotated so its outer end rises (mirrored by |x|)."""
    q = p - c
    t = math.radians(deg)
    u, w = q[:, 0] * math.cos(t) + q[:, 2] * math.sin(t), -q[:, 0] * math.sin(t) + q[:, 2] * math.cos(t)
    return ell(np.stack([u, q[:, 1], w], 1), np.zeros(3), np.array(r))


A = lambda *v: np.array(v, float)
G = (0.066, 0.008, -0.074)        # gonion: sharp jaw corner under the ear
C = (0.021, -0.088, -0.104)       # chin corner
RT = (0.05, 0.026, -0.02)         # top of ramus, below the ear


def head(p):
    m = p.copy()
    m[:, 0] = np.abs(p[:, 0])                     # mirror: model the figure's left half
    d = ell(m, A(0, 0.014, 0.034), A(0.077, 0.096, 0.088))           # cranium
    d = smin(d, ell(m, A(0, -0.04, -0.012), A(0.068, 0.058, 0.068)), 0.035)  # face mass
    d = smin(d, ell(m, A(0, -0.065, -0.05), A(0.034, 0.036, 0.03)), 0.012)  # maxilla / muzzle
    q = m * A(1, 1, 0) - A(0, 0.022, 0) + A(0, 0.08, 0) * np.minimum(m[:, 2:3], 0)   # neck leans forward
    neck = ell(q / (1 - 0.6 * np.minimum(m[:, 2:3] + 0.1, 0)), A(0, 0, 0), A(0.05 if not SOFT else 0.047, 0.056, 1))
    neck = np.maximum(neck, m[:, 2] + 0.03 * 0 - 0.0)  # only below z=0
    d = smin(d, neck, 0.025)
    if not SOFT:
        d = smin(d, ell(m, A(0.06, -0.045, -0.01), A(0.016, 0.034, 0.011)), 0.012)   # high cheekbone
        d = smax(d, -ell(m, A(0.062, -0.052, -0.046), A(0.018, 0.034, 0.02)), 0.012)  # hollow below
        jaw = np.maximum.reduce([
            plane3(m, G, C, RT, (0, -0.03, -0.06)),                  # side plane
            plane3(m, G, C, (0, -0.086, -0.11), (0, -0.03, -0.05)),  # lower border
            plane3(m, C, (0, -0.095, -0.106), (0, -0.097, -0.07), (0, -0.03, -0.08)),  # flat chin front
            (m - A(*G)) @ (A(0, 0.95, -0.3) / np.linalg.norm([0, 0.95, -0.3])),       # ramus back
            m[:, 2] + 0.03])
        d = smin(d, jaw - 0.003, 0.008)
        d = smin(d, ell(m, A(0, -0.093, -0.095), A(0.022, 0.01, 0.011)), 0.004)    # mental point
        brow = [cap(m, (0, -0.093, 0.019), (0.042, -0.08, 0.021), 0.0105)]
    else:
        d = smin(d, ell(m, A(0, -0.035, -0.075), A(0.057, 0.058, 0.05)), 0.03)    # round jaw
        d = smin(d, ell(m, A(0, -0.07, -0.098), A(0.022, 0.016, 0.016)), 0.02)    # weak chin
        d = smin(d, ell(m, A(0, -0.04, -0.105), A(0.046, 0.044, 0.028)), 0.03)    # soft submental
        d = smin(d, ell(m, A(0.047, -0.066, -0.035), A(0.022, 0.022, 0.026)), 0.02)  # cheek fat
        brow = [cap(m, (0, -0.088, 0.024), (0.045, -0.076, 0.027), 0.007)]
    d = smin(d, brow[0], 0.012)
    # eyes: tilted almond socket, ball, upper lid
    d = smax(d, -tilted(m, A(0.031, -0.097, 0.004), (0.018, 0.019, 0.011), TILT), 0.008)   # shallow socket
    d = np.minimum(d, ell(m, A(0.031, -0.0745, 0.0), A(0.0125, 0.0125, 0.0125)))            # ball
    d = smin(d, tilted(m, A(0.031, -0.0835, 0.0088), (0.0168, 0.0065, 0.0042), TILT), 0.0015)  # upper lid
    d = smin(d, tilted(m, A(0.031, -0.0825, -0.0082), (0.0155, 0.0055, 0.003), TILT), 0.0015)  # lower lid
    # nose, lips, ears
    nose = cap(m, (0, -0.094, 0.011), (0, -0.113, -0.03), 0.0075)
    nose = smin(nose, ell(m, A(0, -0.109, -0.033), A(0.011, 0.01, 0.01)), 0.006)
    nose = smin(nose, ell(m, A(0.012, -0.096, -0.039), A(0.008, 0.008, 0.007)), 0.005)
    d = smin(d, nose, 0.006)
    d = smin(d, ell(m, A(0, -0.099, -0.059), A(0.021, 0.008, 0.0055)), 0.004)
    d = smin(d, ell(m, A(0, -0.097, -0.07), A(0.019, 0.008, 0.006)), 0.004)
    d = smax(d, -ell(m, A(0, -0.106, -0.0645), A(0.023, 0.012, 0.0011)), 0.001)
    d = smin(d, ell(m, A(0.07, 0.022, -0.01), A(0.007, 0.014, 0.025)), 0.005)
    return np.maximum(d, -(p[:, 2] + 0.25))        # flat cut under the bust


CEN = A(0, -0.005, -0.03)


def project(dirs):
    """Outermost surface point along each ray from CEN (inward sphere tracing)."""
    r = np.full(len(dirs), 0.3)
    for _ in range(220):
        d = head(CEN + dirs * r[:, None])
        r -= np.maximum(d * 0.45, 0.0001) * (d > 0.00005)
    return CEN + dirs * r[:, None]


def hairline(p):
    """True where the short crop sits: above a line that dips from forehead to nape."""
    y, z = p[:, 1], p[:, 2]
    e = z - np.interp(y, [-0.12, -0.07, -0.02, 0.03, 0.06, 0.12], [0.074, 0.07, 0.05, 0.014, -0.01, -0.035])
    ear = np.linalg.norm((p - A(0, 0.022, -0.01)) * A(0, 1, 0.7), axis=1)     # keep the ear and a band around it bare
    return np.clip(e / 0.002 + 0.5, 0, 1) * np.clip((ear - 0.026) / 0.003 + 0.5, 0, 1)


bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1)
ob = bpy.context.object
me = ob.data
n = len(me.vertices)
dirs = np.empty(n * 3)
me.vertices.foreach_get("co", dirs)
dirs = dirs.reshape(-1, 3)
dirs /= np.linalg.norm(dirs, axis=1)[:, None]
pts = project(dirs)
hw = hairline(pts)                                # 0..1 crop weight, soft over ~2 mm
pts += dirs * (0.004 * hw)[:, None]               # crop stands slightly proud: a visible hairline step
me.vertices.foreach_set("co", pts.ravel())
me.update()
h.smooth_mesh(ob, 0.5, 2)
for f in me.polygons:
    f.use_smooth = True
plaster = h.mat("plaster", (0.42, 0.415, 0.41), rough=0.85, spec=0.25)
nt = plaster.node_tree                             # crop colour from a smooth per-vertex weight (no jagged faces)
at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "crop"
mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
mx.inputs["A"].default_value = (0.42, 0.415, 0.41, 1); mx.inputs["B"].default_value = (0.11, 0.11, 0.115, 1)
nt.links.new(at.outputs["Fac"], mx.inputs["Factor"])
nt.links.new(mx.outputs["Result"], nt.nodes["Principled BSDF"].inputs["Base Color"])
me.materials.append(plaster)
wa = me.attributes.new("crop", "FLOAT", "POINT")
wa.data.foreach_set("value", hw.astype(np.float32))
mm = pts.copy(); mm[:, 0] = np.abs(mm[:, 0])
ew = np.clip(1 - ell(mm, A(0.031, -0.0745, 0.0), A(0.0125, 0.0125, 0.0125)) / 0.0008, 0, 1)  # exposed eyeball
me.attributes.new("eye", "FLOAT", "POINT").data.foreach_set("value", ew.astype(np.float32))
ae = nt.nodes.new("ShaderNodeAttribute"); ae.attribute_name = "eye"
m2 = nt.nodes.new("ShaderNodeMix"); m2.data_type = "RGBA"; m2.inputs["B"].default_value = (0.035, 0.035, 0.04, 1)
nt.links.new(mx.outputs["Result"], m2.inputs["A"]); nt.links.new(ae.outputs["Fac"], m2.inputs["Factor"])
nt.links.new(m2.outputs["Result"], nt.nodes["Principled BSDF"].inputs["Base Color"])
ob.rotation_euler = Euler((0, 0, math.radians(TURN)))

def snap(p):
    v = A(*p) - CEN
    return tuple(project((v / np.linalg.norm(v))[None])[0])


t = math.radians(TILT)
cos, sin = math.cos(t), math.sin(t)
eo = (0.031 + 0.0158 * cos, -0.09, 0.0 + 0.0158 * sin)
ei = (0.031 - 0.0158 * cos, -0.09, 0.0 - 0.0158 * sin)
LM = {
    "eyeL_out": eo, "eyeL_in": ei, "eyeR_out": (-eo[0], eo[1], eo[2]), "eyeR_in": (-ei[0], ei[1], ei[2]),
    "brow": (0, -0.1, 0.02), "nasion": (0, -0.1, 0.009), "subnasale": (0, -0.11, -0.046),
    "nose_tip": (0, -0.13, -0.034), "stomion": (0, -0.11, -0.064),
    "chin": (0, -0.11, -0.095) if not SOFT else (0, -0.1, -0.1), "menton": (0, -0.09, -0.114),
    "gonionL": G if not SOFT else (0.06, 0.0, -0.08), "gonionR": (-G[0], G[1], G[2]) if not SOFT else (-0.06, 0.0, -0.08),
    "zygL": (0.075, -0.05, 0.0), "zygR": (-0.075, -0.05, 0.0), "ear": (0.08, 0.02, -0.01),
    "hairline": (0, -0.09, 0.08), "top": (0, 0.01, 0.13),
}
LM = {k: snap(v) for k, v in LM.items()}
ax = np.array([cos, sin])                         # eye corners = ends of the dark almond along the tilt axis
for side, sx in (("L", 1), ("R", -1)):
    e = pts[(ew > 0.5) & (pts[:, 0] * sx > 0)]
    t = (e[:, 0] * sx) * ax[0] + e[:, 2] * ax[1]
    LM[f"eye{side}_out"], LM[f"eye{side}_in"] = tuple(e[t.argmax()]), tuple(e[t.argmin()])

# lights: black world, hard cold rims from behind both sides (one low for the jaw line), key front-left
h.studio(world=(0, 0, 0), strength=0)
for l in list(bpy.data.objects):
    if l.type == "LIGHT":
        bpy.data.objects.remove(l)
h.light("AREA", (-1.3, 1.4, 0.45), (0, 0, -0.02), 1100, (0.87, 0.91, 1.0), 0.25, "rimL")
h.light("AREA", (1.0, 1.7, -0.1), (0, 0, -0.06), 900, (0.87, 0.91, 1.0), 0.25, "rimR")
h.light("AREA", (-1.4, -2.0, 1.3), (0, 0, -0.03), 70, (1.0, 0.97, 0.92), 0.35, "key")
cam = h.camera((0, -3, -0.07), (0, 0, -0.07), name=VIEW, ortho=0.56 if VIEW != "eyes" else 0.17)
if VIEW == "eyes":
    cam.location = (0, -3, 0.0)
RES = (540, 720) if VIEW != "eyes" else (600, 300)

sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = RES
bpy.context.view_layer.update()
rot = Euler((0, 0, math.radians(TURN))).to_matrix()
out = {}
for k, p in LM.items():
    c = world_to_camera_view(sc, cam, rot @ Vector(p))
    out[k] = (round(c.x, 4), round(1 - c.y, 4))
od = os.environ.get("LMOUT")
if od:
    json.dump(out, open(os.path.join(od, VIEW + ".json"), "w"), indent=0)
