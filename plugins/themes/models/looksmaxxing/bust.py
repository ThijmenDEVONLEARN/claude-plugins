# looksmaxxing: anonymous classical plaster bust (no likeness), rendered per view.
# Run: VIEW=front|profile|tq|before $PY ../../tools/render.py bust.py --out r --samples 16
# The camera and lights stay fixed; the head turns (so the rim light reads the same in every view).
# Units ~ metres, head centre near the origin, face looks along -Y, +X = figure's left.
# Writes r/<VIEW>.json: 2D landmarks (0..1, y down) from the ortho camera for overlay lines.
import os, json, math
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view

VIEW = os.environ.get("VIEW", "front")
SOFT = VIEW == "before"           # "before" = soft jaw, rounder face, weak chin
TURN = {"front": 0, "before": 0, "profile": -90, "tq": -35}[VIEW]


def E(co, r, s=None, rot=None):
    return (co, r, s, rot)


def both(x, y, z, r, s=None, rot=None):
    m = rot and (rot[0], -rot[1], -rot[2])
    return [E((x, y, z), r, s, rot), E((-x, y, z), r, s, m)]


j = 0.4 if SOFT else 1.0           # jaw strength
skull = [E((0, 0.012, 0.03), 0.095, (0.84, 1.0, 0.84)),        # cranium
         E((0, -0.045, -0.03), 0.07, (1.0 + 0.06 * (1 - j), 0.8, 0.95)),  # face block
         E((0, -0.028, -0.078), 0.05, (1.1 + 0.15 * j, 1.05, 0.55)),  # mandible body (square)
         E((0, -0.082, 0.02), 0.018, (2.9, 0.75, 0.55)),       # low brow ridge
         E((0, -0.083, -0.1 + 0.008 * (1 - j)), 0.016 + 0.009 * j, (1.3, 0.8, 0.9)),  # chin
         E((0, 0.012, -0.13), 0.054, (1.12 + 0.08 * j, 1.0, 1.15)),  # neck (thick)
         E((0, 0.02, -0.22), 0.056, (1.2 + 0.1 * j, 1.0, 1.1)),
         ] \
    + both(0.04, -0.045, -0.092, 0.01 + 0.008 * j, (2.6, 1.0, 1.0), (0, 8, -122))  \
    + both(0.058, 0.0, -0.078, 0.008 + 0.01 * j)                           \
    + both(0.056, -0.054, -0.004, 0.019, (1.5, 1.0, 0.7))                  \
    + both(0.031, -0.094, 0.003, -0.014)                                    # eye sockets
if SOFT:
    skull += both(0.045, -0.06, -0.055, 0.028, (1.1, 1.0, 1.1))             # cheek fat
    skull += [E((0, -0.04, -0.1), 0.042, (1.35, 1.1, 0.8))]                 # soft submental
parts = {
    "skull": skull,
    "nose": [E((0, -0.096, -0.012), 0.011, (0.8, 1.0, 2.5), (-16, 0, 0)),
             E((0, -0.11, -0.037), 0.012, (1.1, 1.0, 0.85))]
            + both(0.011, -0.098, -0.042, 0.008),
    "lips": [E((0, -0.098, -0.062), 0.011, (2.0, 0.8, 0.5)),
             E((0, -0.094, -0.074), 0.0105, (1.8, 0.8, 0.6))],
    "eyeL": [E((0.031, -0.084, 0.003), 0.011, (1.35, 1.0, 0.6), (0, -8, 0))],
    "eyeR": [E((-0.031, -0.084, 0.003), 0.011, (1.35, 1.0, 0.6), (0, 8, 0))],
    "earL": [E((0.074, 0.025, -0.012), 0.02, (0.35, 0.8, 1.5))],
    "earR": [E((-0.074, 0.025, -0.012), 0.02, (0.35, 0.8, 1.5))],
}
plaster = h.mat("plaster", (0.4, 0.4, 0.42), rough=0.35, spec=0.7, coat=0.3)
obs = []
for n, b in parts.items():
    ob = h.metaballs(b, n, resolution=0.004, threshold=0.6)
    h.assign(ob, plaster)
    if n == "skull":
        h.smooth_mesh(ob, 0.6, 6)
    obs.append(ob)
# flat cut under the bust
cut = h.prim("cube", (0, 0, -0.445), (1, 1, 0.22), name="cut")
for ob in obs:
    if ob.name == "skull":
        h.boolean(ob, cut)

LM = {  # named landmarks on the surface (approx), for overlay lines
    "eyeL_out": (0.05, -0.086, 0.009), "eyeL_in": (0.015, -0.093, 0.002),
    "eyeR_out": (-0.05, -0.086, 0.009), "eyeR_in": (-0.015, -0.093, 0.002),
    "brow": (0, -0.1, 0.026), "nasion": (0, -0.097, 0.012), "subnasale": (0, -0.108, -0.047),
    "nose_tip": (0, -0.126, -0.035), "stomion": (0, -0.104, -0.067), "chin": (0, -0.104, -0.1),
    "menton": (0, -0.08, -0.123), "gonionL": (0.077, 0.0, -0.08), "gonionR": (-0.077, 0.0, -0.08),
    "zygL": (0.08, -0.05, 0.0), "zygR": (-0.08, -0.05, 0.0), "ear": (0.076, 0.022, -0.01),
    "hairline": (0, -0.085, 0.085), "top": (0, 0.01, 0.13),
}
rot = Euler((0, 0, math.radians(TURN)))
for ob in obs:
    ob.rotation_euler = rot

# lights: black world, hard cold rims from behind both sides, a weak key front-left
h.studio(world=(0, 0, 0), strength=0)
for l in list(bpy.data.objects):
    if l.type == "LIGHT":
        bpy.data.objects.remove(l)
h.light("AREA", (-1.2, 1.4, 0.5), (0, 0, 0), 1100, (0.87, 0.91, 1.0), 0.2, "rimL")
h.light("AREA", (1.3, 1.2, 0.35), (0, 0, 0), 700, (0.87, 0.91, 1.0), 0.2, "rimR")
h.light("AREA", (-1.6, -2.0, 1.1), (0, 0, 0), 45, (1.0, 0.96, 0.9), 1.5, "key")
cam = h.camera((0, -3, -0.07), (0, 0, -0.07), name=VIEW, ortho=0.56)
RES = (540, 720)

sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = RES
bpy.context.view_layer.update()
out = {}
for k, p in LM.items():
    v = rot.to_matrix() @ Vector(p)
    c = world_to_camera_view(sc, cam, v)
    out[k] = (round(c.x, 4), round(1 - c.y, 4))
od = os.environ.get("LMOUT")
if od:
    json.dump(out, open(os.path.join(od, VIEW + ".json"), "w"), indent=0)
