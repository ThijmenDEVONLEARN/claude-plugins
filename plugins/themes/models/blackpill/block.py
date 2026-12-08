# blackpill: 9-storey concrete panel block from a low angle, 18 mm (scene 1).
# Only the mass, balconies and roof antenna are traced; the 12x9 window grid is
# projected through the camera and written to block_windows.json (pixel quads in
# the render) so the composer can draw each window as its own lit/dark polygon.
# Run (from the folder that should get the json): $PY tools/render.py block.py --out r
import json
from bpy_extras.object_utils import world_to_camera_view

RES = (800, 800)
SAMPLES = 16
BAYS, FLOORS, BW, FH, D = 12, 9, 3.0, 2.8, 12.0
W, H = BAYS * BW, FLOORS * FH

conc = h.mat("concrete", (0.10, 0.105, 0.115), rough=0.7)
slab = h.mat("slab", (0.16, 0.16, 0.17), rough=0.6)
blk = h.prim("cube", (W / 2, D / 2, H / 2), (W / 2, D / 2, H / 2), name="block")
h.assign(blk, conc)
roof = h.prim("cube", (W / 2, D / 2, H + 0.5), (W / 2 + 0.3, D / 2 + 0.3, 0.5), name="roof")
h.assign(roof, slab)
# loggias: two columns of balcony boxes sticking out of the front (-Y) face
for col in (2, 9):
    for f in range(FLOORS):
        b = h.prim("cube", ((col + 0.5) * BW, -0.6, f * FH + 0.55), (1.35, 0.6, 0.55), name="balc")
        h.assign(b, slab)
# stairwell strip on top + antenna mast with crossbars
h.assign(h.prim("cube", (W / 2, D / 2, H + 1.8), (2.2, 2.0, 0.8), name="stair"), conc)
mast = h.prim("cylinder", (W / 2 + 1, D / 2, H + 5.5), (0.08, 0.08, 3.0), name="mast")
h.assign(mast, slab)
for z, l in ((H + 7.0, 1.6), (H + 6.0, 2.2), (H + 5.0, 1.2)):
    h.assign(h.prim("cylinder", (W / 2 + 1, D / 2, z), (0.05, 0.05, l), rot=(0, 90, 0), name="bar"), slab)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.016, 0.024, 1)
# suns give flat faces (clean bands when traced): weak warm street wash on the front,
# cold sky from above-right so roof edge and balcony tops catch a line
h.light("SUN", (-25, -30, 2), (W / 2, 0, H * 0.5), energy=3.0, color=(1, 0.6, 0.3), name="street")
h.light("SUN", (W + 20, 8, H + 25), (W / 2, D / 2, H), energy=6.0, color=(0.5, 0.6, 0.8), name="sky")

cam = h.camera((W * 0.1, -27, 1.7), (W * 0.5, 0, H * 0.6), lens=18, name="tower")

# project the window grid (front face) to render pixels
s = bpy.context.scene
bpy.context.view_layer.update()  # camera matrix is stale until the depsgraph updates
s.render.resolution_x, s.render.resolution_y = RES
wins = []
for f in range(FLOORS):
    for b in range(BAYS):
        if b in (2, 9):
            continue  # behind the balconies
        x0, x1 = b * BW + 0.8, b * BW + 2.2
        z0, z1 = f * FH + 0.9, f * FH + 2.3
        q = []
        for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1)):
            p = world_to_camera_view(s, cam, __import__("mathutils").Vector((x, -0.01, z)))
            q.append((round(p.x * RES[0], 1), round((1 - p.y) * RES[1], 1)))
        wins.append({"floor": f, "bay": b, "quad": q})
json.dump(wins, open("block_windows.json", "w"))
