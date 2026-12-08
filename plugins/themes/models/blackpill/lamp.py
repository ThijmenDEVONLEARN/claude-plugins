# blackpill: cobra-head sodium streetlamp, side view (scenes 2 and 5).
# Traced as silhouette + rim + the glowing lens; cone and glow are SVG gradients.
# Run: $PY tools/render.py lamp.py --out r
RES = (420, 900)
SAMPLES = 16

steel = h.mat("steel", (0.05, 0.055, 0.06), rough=0.35, metal=0.6)
h.assign(h.prim("cylinder", (0, 0, 3.6), (0.09, 0.09, 3.6), name="pole"), steel)
h.assign(h.prim("cylinder", (0, 0, 0.25), (0.14, 0.14, 0.25), name="foot"), steel)
# curved arm: a tube along an arc out to the right
arc = [(0, 0, 7.0), (0.05, 0, 7.45), (0.3, 0, 7.8), (0.75, 0, 8.0), (1.3, 0, 8.05), (1.8, 0, 8.0)]
arm = h.skin_skeleton(arc, [(i, i + 1) for i in range(len(arc) - 1)], [0.06] * len(arc), name="arm")
h.assign(arm, steel)
# flat cobra head, tilted slightly down, with a glowing lens underneath
head = h.metaballs([((2.15, 0, 7.98), 0.22, (2.2, 1.0, 0.45), (0, 6, 0))], "head", resolution=0.02)
h.assign(head, steel)
lens = h.prim("sphere", (2.2, 0, 7.88), (0.38, 0.17, 0.05), rot=(0, 6, 0), name="lens")
h.assign(lens, h.mat("lens", (1, 0.6, 0.25), emit=(1, 0.6, 0.24, 12)))

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (-3, 3, 9), (1, 0, 6), energy=900, color=(0.45, 0.55, 0.75), size=2, name="sky")
h.light("POINT", (2.2, -0.6, 7.4), (2, 0, 8), energy=60, color=(1, 0.55, 0.2), name="spill")
h.camera((1.0, -14, 4.3), (1.0, 0, 4.3), name="lamp", ortho=9.0)
