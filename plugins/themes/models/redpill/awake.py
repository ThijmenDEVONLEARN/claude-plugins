# Scene 5: one red capsule standing upright, glossy, lit by the warm key only.
RES = (360, 640)
R, L = 0.5, 1.3
col = h.mat("red", (0.75, 0.01, 0.02), rough=0.12, spec=0.8, coat=1.0)
pale = h.mat("pale", (0.86, 0.78, 0.75), rough=0.18, spec=0.7, coat=1.0)
for sgn, m in ((1, col), (-1, pale)):
    c = h.prim("cylinder", (0, 0, sgn * L / 4), (R, R, L / 4), name="cy")
    s = h.prim("sphere", (0, 0, sgn * L / 2), (R, R, R), name="sp")
    h.assign(c, m); h.assign(s, m)
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (3, -3, 3), (0, 0, 0), 700, (1.0, 0.42, 0.44), 2, "key")
h.light("AREA", (-3, 2, 1), (0, 0, 0), 500, (1.0, 0.2, 0.25), 1, "rim")
h.light("AREA", (0.5, -3, 0.5), (0, 0, 0), 80, (1, 0.9, 0.9), 0.5, "spec")
h.camera((0, -8, 0.3), (0, 0, 0), lens=60, name="front")
