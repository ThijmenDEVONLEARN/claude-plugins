# Limitless: the clear round tablet, biconvex with a score line, tilted 30 deg, 3/4 from above.
# Glass with a faint warm tint, hard key top-left (crescent rim), amber fill right, grey-blue world.
import math
t = h.prim("sphere", (0, 0, 0), (1.0, 1.0, 0.36), name="tab")
for p in t.data.polygons:
    p.use_smooth = True
h.subdivide(t, 2)
h.apply_mods(t)
groove = h.prim("cube", (0, 0, 0.36), (1.2, 0.035, 0.06), name="score")
h.boolean(t, groove)
m = bpy.data.materials.new("glass")
m.use_nodes = True
b = m.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.96, 0.98, 1.0, 1)
b.inputs["Roughness"].default_value = 0.04
b.inputs["IOR"].default_value = 1.5
b.inputs["Transmission Weight"].default_value = 1.0
b.inputs["Coat Weight"].default_value = 0.4
h.assign(t, m)
t.rotation_euler = (math.radians(-30), math.radians(12), math.radians(20))
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.6, 0.68, 1)
h.light("AREA", (-3, -2, 4), (0, 0, 0), energy=900, color=(0.95, 0.98, 1.0), size=0.6, name="key")
h.light("AREA", (3.5, 0.5, 0.6), (0, 0, 0), energy=500, color=(1.0, 0.6, 0.2), size=2.0, name="amber")
h.light("AREA", (0, 3, 2), (0, 0, 0), energy=400, color=(1.0, 0.85, 0.6), size=1.0, name="back")
# a dark card with a warm stripe under it so the glass refracts something crisp
card = h.prim("cube", (0, 0.4, -1.0), (3, 3, 0.02), name="card")
h.assign(card, h.mat("card", (0.02, 0.025, 0.03), rough=0.6))
card.visible_camera = False
strip = h.prim("cube", (0.6, 0.4, -0.98), (0.25, 3, 0.02), name="strip")
h.assign(strip, h.mat("strip", (1, 0.6, 0.2), emit=(1, 0.6, 0.2, 4)))
strip.visible_camera = False
h.camera((0, -2.6, 4.6), (0, 0, 0), lens=70, name="tablet")
RES = (500, 500)
SAMPLES = 24
