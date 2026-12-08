# City canyon: two facing rows of towers along +Y with setbacks, balcony slabs, fins,
# walkway bridges and rooftop clutter. Camera high in the canyon, pitched ~10 deg down,
# so the street converges to a vanishing point near (800, 260) of a 1600x900 frame.
# Passes (env CANYON): "geo" (default) = lit facades for the tone trace,
# "win" = only the lit window bands (buildings held out), "sign" = only the sign panels.
# Run: CANYON=geo $PY ../../tools/render.py canyon.py --out r   (then win, sign)
import math
import os
import random

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

PASS = os.environ.get("CANYON", "geo")
random.seed(7)


def holdout():
    m = bpy.data.materials.new("hold")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    hn = nt.nodes.new("ShaderNodeHoldout")
    nt.links.new(hn.outputs[0], o.inputs[0])
    return m


HOLD = holdout()
wall = h.mat("wall", (0.035, 0.03, 0.06), rough=0.35, spec=0.6) if PASS == "geo" else HOLD
winm = h.mat("win", (1, 0.8, 0.5), emit=(1, 0.85, 0.6, 3)) if PASS == "win" else HOLD
signm = h.mat("sign", (1, 1, 1), emit=(1, 1, 1, 4)) if PASS == "sign" else HOLD
if PASS != "geo":
    winm = winm if PASS == "win" else HOLD

ST = 14.0  # half street width


def box(c, s, m, name="b"):
    o = h.prim("cube", c, (s[0] / 2, s[1] / 2, s[2] / 2), name=name)
    h.assign(o, m)
    return o


signs = []
for side in (-1, 1):
    y = -20.0
    while y < 420:
        wy = random.uniform(14, 26)
        ht = random.uniform(60, 150)
        dp = random.uniform(14, 22)
        x0 = side * (ST + dp / 2)
        box((x0, y + wy / 2, ht / 2), (dp, wy - 1.5, ht), wall)
        # setback crown
        box((x0 + side * 2, y + wy / 2, ht + 6), (dp - 4, wy - 5, 12), wall)
        if random.random() < 0.6:  # antenna mast
            box((x0 + side * 3, y + wy / 2, ht + 20), (0.5, 0.5, 22), wall)
        fx = side * ST
        # balcony slabs every few floors on the street face
        for z in range(8, int(ht) - 4, 9):
            box((fx - side * 0.0, y + wy / 2, z), (1.6, wy - 2.5, 0.6), wall)
        # lit window band per floor: thin emissive strips set into the face
        if PASS == "win":
            for z in range(5, int(ht) - 4, 3):
                if random.random() < 0.45:
                    a = random.uniform(0, wy * 0.5)
                    l = random.uniform(2, wy * 0.6)
                    box((fx + side * 0.1, y + 1 + a + l / 2, z), (0.1, l, 1.0), winm, "w")
        # vertical fins
        for k in range(1, 3):
            box((fx - side * 0.6, y + k * wy / 3, ht / 2), (1.2, 0.5, ht), wall)
        # sign panels: a few tall vertical boards hung off the faces
        if random.random() < 0.5 and y < 200:
            sz = random.uniform(20, 50)
            sh = random.uniform(10, 22)
            sp = box((fx - side * 3.2, y + wy / 2, sz), (0.4, 3.0, sh), signm, "sign")
            signs.append(sp)
        y += wy
# walkway bridges crossing the street
for yb, zb in ((60, 34), (130, 52), (210, 26), (300, 70)):
    box((0, yb, zb), (2 * ST + 2, 3.0, 2.2), wall)
    box((0, yb, zb + 2.4), (2 * ST + 2, 3.0, 0.3), wall)
# street
box((0, 200, -0.5), (2 * ST, 500, 1), h.mat("road", (0.01, 0.01, 0.015), rough=0.9) if PASS == "geo" else HOLD)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.0, 0.0, 0.0, 1)
if PASS == "geo":
    # glow at the end of the canyon back-lights every edge facing it
    h.light("AREA", (0, 440, 110), (0, 0, 70), 2.5e6, (0.55, 0.3, 1.0), 120, "far")
    h.light("AREA", (-ST + 1, 120, 40), (ST, 120, 40), 4.0e5, (0.05, 0.85, 1.0), 40, "cyanL")
    h.light("AREA", (ST - 1, 90, 30), (-ST, 90, 30), 3.0e5, (1.0, 0.1, 0.75), 40, "magR")
    h.light("AREA", (0, -10, 80), (0, 60, 0), 2.0e4, (0.3, 0.3, 0.7), 40, "sky")

cam = h.camera((0, -18, 72), (0, 100, 72 - 100 * math.tan(math.radians(10))), lens=24, name="canyon")
RES = (1280, 720)
SAMPLES = 16
bpy.context.view_layer.update()
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = RES
for sp in signs:  # print projected corners (1600x900 units) of each sign face for the SVG
    pts = []
    for dy, dz in ((-1.5, 1), (1.5, 1), (-1.5, -1)):
        v = sp.location + Vector((0, dy, dz * sp.scale[2]))
        p = world_to_camera_view(sc, cam, v)
        pts.append((round(p.x * 1600), round((1 - p.y) * 900)))
    print("SIGN", pts)
