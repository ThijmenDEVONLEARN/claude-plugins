# Plain matte black mug of black coffee, hard window light from the left, no fill.
RES = (440, 440)
SAMPLES = 14
black = h.mat("mug", (0.02, 0.021, 0.024), rough=0.35, spec=0.6, coat=0.4)
coffee = h.mat("coffee", (0.03, 0.015, 0.006), rough=0.05, spec=1.0)
mug = h.prim("cylinder", (0, 0, 0.45), (0.4, 0.4, 0.45), name="mugbody")
cut = h.prim("cylinder", (0, 0, 0.55), (0.35, 0.35, 0.45), name="cut")
h.boolean(mug, cut)
h.assign(mug, black)
cup = h.prim("cylinder", (0, 0, 0.78), (0.352, 0.352, 0.01), name="coffee")
h.assign(cup, coffee)
handle = h.prim("torus", (0.44, 0, 0.47), (0.22, 0.22, 0.6), (90, 0, 0), "handle")
h.assign(handle, black)
w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.0, 0.0, 0.0, 1)
h.light("AREA", (-2.5, -1.2, 1.6), (0, 0, 0.5), 600, (1.0, 0.8, 0.55), 1.2, "window")
h.light("AREA", (1.6, 1.8, 1.4), (0.4, 0, 0.5), 300, (0.6, 0.7, 0.9), 0.6, "rim")
h.light("AREA", (-0.4, -1.0, 2.6), (0, 0, 0.78), 60, (1.0, 0.85, 0.5), 0.3, "spec")
h.camera((0.0, -3.6, 1.7), (0.08, 0, 0.5), lens=55, name="mug")
