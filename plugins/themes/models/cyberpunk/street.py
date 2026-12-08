# Street level side alley (scenes 2-3): eye-level camera at 1.6 m looking down a narrow
# wet street. Left: three food stalls with sloped awnings and hanging lanterns (amber).
# Right: a wall with AC units, pipes and a blank vertical sign board (glyphs are added in
# the SVG at the printed corners). Cables sag across overhead.
# Run: $PY ../../tools/render.py street.py --out r
import math

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

wall = h.mat("wall", (0.03, 0.026, 0.05), rough=0.35, spec=0.6)
wet = h.mat("wet", (0.02, 0.02, 0.035), rough=0.06, spec=1.0, coat=1.0)
awn = h.mat("awn", (0.5, 0.18, 0.05), rough=0.5, emit=(1.0, 0.45, 0.1, 0.6))
lamp = h.mat("lamp", (1, 0.6, 0.2), emit=(1.0, 0.55, 0.15, 25))
dark = h.mat("dark", (0.015, 0.012, 0.025), rough=0.5)
W = 3.6  # half width wall to wall


def box(c, s, m, rot=(0, 0, 0)):
    o = h.prim("cube", c, (s[0] / 2, s[1] / 2, s[2] / 2), rot=rot)
    h.assign(o, m)
    return o


# walls: broken into blocks with different setbacks so the edges read
for side, depths in ((-1, (0, 0.6, 0.2, 0.9, 0.3, 0.7)), (1, (0.3, 0, 0.8, 0.2, 0.6, 0.1))):
    for i, d in enumerate(depths):
        y0 = 2 + i * 14
        box((side * (W + 2 + d), y0 + 7, 15), (4, 13.6, 30), wall)
        for z in range(4, 28, 4):  # floor ledges
            box((side * (W + d), y0 + 7, z), (0.3, 13.6, 0.25), wall)
box((0, 90, 20), (2 * W + 8, 2, 40), wall)  # far end block
box((0, 45, -0.05), (2 * W, 100, 0.1), wet)  # road

# stalls on the left
lamps = []
for k, y in enumerate((5.5, 11.5, 17.5)):
    x = -W + 0.8
    box((x, y, 0.5), (1.4, 4.2, 1.0), dark)                       # counter
    for dy in (-2, 2):
        box((x - 0.6, y + dy, 1.3), (0.1, 0.1, 2.6), dark)         # posts
    box((x + 0.3, y, 2.7), (2.2, 4.6, 0.08), awn, rot=(0, -18, 0))  # sloped awning
    box((x - 0.4, y, 3.4), (0.1, 3.8, 0.9), dark)                  # header board
    for j in range(4):
        ly = y - 1.6 + j * 1.05
        s = h.prim("sphere", (x + 1.1, ly, 2.05), (0.17, 0.17, 0.22))
        h.assign(s, lamp)
        lamps.append(s)
    h.light("POINT", (x + 0.6, y, 2.0), (x, y, 0), 220, (1.0, 0.55, 0.18), 0.3, "stall")

# right wall: AC units, pipes, sign board
for (y, z) in ((4, 3.2), (4, 5.6), (9, 4.4), (13, 7.5), (20, 3.6), (26, 6.2), (33, 4.8)):
    box((W - 0.35, y, z), (0.7, 1.1, 0.8), dark)
for y in (6.5, 16):
    box((W - 0.15, y, 10), (0.2, 0.2, 20), dark)
board = box((W - 0.9, 7.5, 5.8), (0.25, 1.4, 6.0), dark)

# cables sagging across the street
for (y, z, sag) in ((6, 6.2, 0.9), (9.5, 7.4, 1.2), (14, 5.6, 0.6), (22, 8.0, 1.0), (30, 6.5, 0.8)):
    cu = bpy.data.curves.new("cable", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 0.025
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(1)
    for i, x in enumerate((-W - 0.2, W + 0.2)):
        bp = sp.bezier_points[i]
        bp.co = (x, y, z)
        bp.handle_left = bp.handle_right = (x * 0.4, y, z - sag)
    o = bpy.data.objects.new("cable", cu)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(dark)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.0, 0.0, 0.0, 1)
h.light("AREA", (0, 80, 8), (0, 0, 3), 9.0e4, (0.1, 0.8, 1.0), 10, "far")       # cyan fog glow at the end
h.light("AREA", (W - 1.5, 7.5, 6), (-W, 7.5, 4), 1500, (1.0, 0.1, 0.8), 2, "sign")  # magenta sign spill
h.light("AREA", (0, -2, 12), (0, 20, 0), 2500, (0.3, 0.3, 0.8), 8, "sky")

cam = h.camera((0.4, -2.5, 1.7), (0.0, 40, 3.2), lens=22, name="street")
RES = (1280, 720)
SAMPLES = 16
bpy.context.view_layer.update()
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = RES
c = board.location
for nm, v in (("tl", (c.x - 0.13, c.y - 0.7, c.z + 3)), ("tr", (c.x - 0.13, c.y + 0.7, c.z + 3)),
              ("bl", (c.x - 0.13, c.y - 0.7, c.z - 3))):
    p = world_to_camera_view(sc, cam, Vector(v))
    print("LAMP board", nm, round(p.x * 1600), round((1 - p.y) * 900))
