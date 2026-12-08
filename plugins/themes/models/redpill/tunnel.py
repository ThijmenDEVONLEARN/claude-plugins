# Rabbit-hole ring: one slightly irregular emissive tube ring seen down the tunnel axis.
# The SVG reuses this single traced ring 6x with <use> + scale for the depth of the tunnel.
import math
RES = (600, 600)
n = 48
pts = []
for i in range(n):
    a = 2 * math.pi * i / n
    r = 1.0 + 0.05 * math.sin(3 * a) + 0.03 * math.sin(7 * a + 1)
    pts.append((r * math.cos(a), 0.06 * math.sin(2 * a), r * math.sin(a)))
ring = h.skin_skeleton(pts, [(i, (i + 1) % n) for i in range(n)], [0.035] * n, "ring", subdiv=1)
h.assign(ring, h.mat("ring", (0.3, 0.02, 0.04), rough=0.3, emit=(1.0, 0.23, 0.29, 6)))
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (2, -3, 2), (0, 0, 0), 300, (1.0, 0.42, 0.44), 2, "key")
h.camera((0, -6, 0), (0, 0, 0), lens=50, name="front", ortho=2.4)
