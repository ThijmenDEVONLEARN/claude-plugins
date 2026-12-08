# City canyon: two facing rows of towers along +Y with setbacks, balcony slabs, fins,
# walkway bridges and rooftop clutter. Camera high in the canyon, pitched ~10 deg down,
# so the street converges to a vanishing point near (800, 260) of a 1600x900 frame.
# Flat emission shading (flat.py): facets by orientation + depth fog, windows pure white.
# Run: $PY ../../tools/render.py canyon.py --out r   (prints the sign panel corners)
import math
import os
import random

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

random.seed(7)
rw = random.Random(3)  # windows have their own stream so the block layout stays put
exec(open(os.path.join(os.path.dirname(__file__), "flat.py")).read())
wall = flatmat("wall", side=0.2, front=0.08, top=0.3, fog=0.5, near=30, far=420)
winm = flatmat("win", glow=1.0)
signm = flatmat("sign", glow=0.02)
road = flatmat("road", side=0.02, front=0.02, top=0.02, fog=0.3, near=60, far=500)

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
        ht = random.uniform(45, 135) + max(0, 60 - y) * 0.6
        dp = random.uniform(14, 22)
        x0 = side * (ST + dp / 2)
        box((x0, y + wy / 2, ht / 2), (dp, wy - 1.5, ht), wall)
        # setback crown
        box((x0 + side * 2, y + wy / 2, ht + 6), (dp - 4, wy - 5, 12), wall)
        if random.random() < 0.6:  # antenna mast
            box((x0 + side * 3, y + wy / 2, ht + 20), (0.5, 0.5, 22), wall)
        fx = side * ST
        # balcony slabs every few floors on the street face
        for z in (range(8, int(ht) - 4, 16) if y < 160 else ()):
            box((fx, y + wy / 2, z), (0.6, wy - 2.5, 0.5), wall)
        # lit window band per floor: thin emissive strips set into the face
        if y < 160:
            for z in range(5, int(ht) - 4, 3):
                if rw.random() < 0.4:
                    a = rw.uniform(0, wy * 0.5)
                    l = rw.uniform(1.5, 5)
                    box((fx - side * 0.7, y + 1 + a + l / 2, z), (0.1, l, 1.0), winm, "w")
        # vertical fins
        for k in ((1,) if y < 200 else ()):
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
box((0, 200, -0.5), (2 * ST, 500, 1), road)

flat_render()
cam = h.camera((0, -18, 92), (0, 100, 92 - 100 * math.tan(math.radians(20))), lens=24, name="canyon")
RES = (1280, 720)
SAMPLES = 4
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
