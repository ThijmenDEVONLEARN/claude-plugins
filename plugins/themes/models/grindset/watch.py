# Macro of a wrist with a steel watch, seen from above (ortho), wrist running diagonally.
# Dial is left blank and dark: indices and hands are drawn as crisp SVG over it.
# The dial centre is the world origin top, which projects to the image centre.
import math
RES = (560, 560)
SAMPLES = 14
ROT = 28  # wrist angle on screen

steel = h.mat("steel", (0.75, 0.77, 0.8), rough=0.22, metal=1.0)
brushed = h.mat("brushed", (0.42, 0.44, 0.48), rough=0.3, metal=0.5, spec=0.8)
dial = h.mat("dial", (0.006, 0.007, 0.009), rough=0.3, spec=0.3)
skin = h.mat("skin", (0.35, 0.22, 0.16), rough=0.5)
shirt = h.mat("shirt", (0.55, 0.57, 0.6), rough=0.7)
cloth = h.mat("cloth", (0.015, 0.016, 0.02), rough=0.6)

parts = []
wrist = h.prim("cylinder", (0, 0, -0.6), (0.56, 0.5, 2.4), (0, 90, 0), "wrist")
h.assign(wrist, skin); parts.append(wrist)
hand = h.metaballs([((-3.2, 0, -0.6), 0.7, (1.4, 1.1, 0.7)), ((-2.5, 0, -0.6), 0.55, (1.2, 1.0, 0.95))], "hand")
h.assign(hand, skin); parts.append(hand)
cuff = h.prim("cylinder", (1.55, 0, -0.6), (0.7, 0.66, 0.25), (0, 90, 0), "cuff")
h.assign(cuff, shirt); parts.append(cuff)
sleeve = h.prim("cylinder", (2.7, 0, -0.6), (0.85, 0.8, 0.95), (0, 90, 0), "sleeve")
h.assign(sleeve, cloth); parts.append(sleeve)
case = h.prim("cylinder", (0, 0, 0.0), (0.42, 0.42, 0.07), name="case")
h.assign(case, brushed); parts.append(case)
bezel = h.prim("torus", (0, 0, 0.075), (0.4, 0.4, 0.55), name="bezel")
h.assign(bezel, steel); parts.append(bezel)
face = h.prim("cylinder", (0, 0, 0.06), (0.33, 0.33, 0.03), name="dial")
h.assign(face, dial); parts.append(face)
for sx in (1, -1):
    for sy in (1, -1):
        lug = h.prim("cube", (0.17 * sx, 0.45 * sy, -0.03), (0.06, 0.1, 0.05), name="lug")
        h.assign(lug, steel); parts.append(lug)
# bracelet: a brushed band round the wrist with a polished centre row, grooved into links
band = h.prim("cylinder", (0, 0, -0.6), (0.6, 0.535, 0.17), (0, 90, 0), "band")
h.assign(band, brushed); parts.append(band)
mid = h.prim("cylinder", (0, 0, -0.6), (0.615, 0.55, 0.06), (0, 90, 0), "mid")
h.assign(mid, steel); parts.append(mid)
for i in range(-8, 9):
    a = math.radians(90 + i * 11)
    g = h.prim("cube", (0, 0.62 * math.cos(a), 0.57 * math.sin(a) - 0.6), (0.2, 0.012, 0.03), (math.degrees(a) - 90, 0, 0), "groove")
    h.assign(g, dial); parts.append(g)
root = bpy.data.objects.new("root", None)
bpy.context.scene.collection.objects.link(root)
for p in parts:
    p.parent = root
root.rotation_euler = (0, 0, math.radians(ROT))

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.011, 0.013, 1)
h.light("AREA", (-2.5, 2.5, 3.0), (0, 0, 0), 900, (0.95, 0.97, 1.0), 3.5, "softbox")
h.light("AREA", (2.5, -2.0, 1.2), (0, 0, 0), 300, (1.0, 0.65, 0.25), 1.0, "kicker")
h.light("AREA", (0, 0, 4), (0, 0, 0), 40, (0.6, 0.7, 0.9), 6, "fill")
h.camera((0, 0, 6), (0, 0, 0.0), name="watch", ortho=3.2)
# dial radius in px for the SVG overlay: 0.33 * RES / ortho
print("DIAL px radius", 0.33 * RES[0] / 3.2, "centre", RES[0] / 2, RES[1] / 2)
