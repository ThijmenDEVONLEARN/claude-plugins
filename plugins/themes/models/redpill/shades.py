# Floating round frameless sunglasses: two dark glossy lenses, thin rims, a bridge. No face.
import math
RES = (900, 420)
glass = h.mat("glass", (0.006, 0.006, 0.01), rough=0.05, metal=0.9, spec=1.0, coat=1.0)
rim = h.mat("rim", (0.5, 0.45, 0.45), rough=0.2, metal=1.0)
for x in (-1.12, 1.12):
    l = h.prim("sphere", (x, 0, 0), (1.0, 0.16, 1.0), name="lens")
    h.assign(l, glass)
    bpy.ops.mesh.primitive_torus_add(location=(x, 0, 0), rotation=(math.radians(90), 0, 0),
                                     major_radius=1.0, minor_radius=0.035)
    t = bpy.context.active_object
    h.assign(t, rim)
# bridge: a thin arc between the lenses
pts = [(-0.14 + 0.28 * i / 8, -0.02, 0.32 + 0.12 * math.sin(math.pi * i / 8)) for i in range(9)]
b = h.skin_skeleton(pts, [(i, i + 1) for i in range(8)], [0.035] * 9, "bridge", subdiv=1)
h.assign(b, rim)
for x in (-2.1, 2.1):   # stubs of the temples, cut short so nothing reads as a face
    s = h.prim("cylinder", (x * 1.0, 0.25, 0.35), (0.03, 0.03, 0.25), rot=(90, 0, 0), name="stub")
    h.assign(s, rim)
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
# big soft panels so the dark glass shows long highlight arcs
h.light("AREA", (3, -4, 3), (0, 0, 0), 900, (1.0, 0.42, 0.44), 3.0, "key")
h.light("AREA", (-4, -2, 0.5), (0, 0, 0), 600, (0.25, 0.88, 0.82), 2.5, "rim")
h.light("AREA", (0, -3, -3), (0, 0, 0), 120, (0.16, 0.04, 0.06), 4, "fill")
h.camera((0.5, -7.5, 0.6), (0, 0, 0), lens=42, name="front")
