# Sauna: three tiers of slatted cedar bench and a heater with a stone basket, low camera.
import math
import random
random.seed(4)
cedar = h.mat("cedar", (0.42, 0.2, 0.08), rough=0.55, spec=0.3)
# bench tiers along X, stepping up and back (+Y); 8 cm boards, 1 cm gaps, slatted risers too
for t, (y0, z0) in enumerate([(0.0, 0.45), (0.5, 0.9), (1.0, 1.35)]):
    for k in range(5):
        h.assign(h.prim("cube", (-0.8, y0 + k * 0.09, z0), (1.7, 0.04, 0.018), name=f"slat{t}{k}"), cedar)
    for k in range(4):
        h.assign(h.prim("cube", (-0.8, y0 - 0.02, z0 - 0.06 - k * 0.1), (1.7, 0.012, 0.04), name=f"riser{t}{k}"), cedar)
# heater: steel drum with an open wire basket of stones on top
drum = h.prim("cylinder", (0.95, -0.7, 0.3), (0.3, 0.3, 0.3), name="drum")
h.assign(drum, h.mat("steel", (0.03, 0.03, 0.03), rough=0.35, metal=1.0))
bpy.ops.mesh.primitive_cylinder_add(vertices=14, location=(0.95, -0.7, 0.8), scale=(0.3, 0.3, 0.2))
cage = bpy.context.active_object
w = cage.modifiers.new("wire", "WIREFRAME"); w.thickness = 0.018
h.assign(cage, h.mat("wire", (0.04, 0.04, 0.04), rough=0.4, metal=1.0))
stone = h.mat("stone", (0.08, 0.07, 0.065), rough=0.7)
hot = h.mat("hot", (0.1, 0.05, 0.02), rough=0.6, emit=(1.0, 0.35, 0.08, 5.0))
i = 0
for ring, (rad, n, z) in enumerate([(0.0, 1, 0.66), (0.17, 7, 0.66), (0.08, 5, 0.8), (0.2, 9, 0.8),
                                    (0.1, 6, 0.94), (0.2, 8, 0.96), (0.06, 3, 1.06)]):
    for k in range(n):
        a = k * 6.283 / n + ring
        s = random.uniform(0.075, 0.095)
        st = h.prim("ico", (0.95 + rad * math.cos(a), -0.7 + rad * math.sin(a), z + random.uniform(-0.02, 0.02)),
                    (s, s * 0.9, s * 0.72), rot=(random.uniform(0, 90), random.uniform(0, 90), 0), name=f"st{i}")
        h.displace(st, 0.015, 0.4, subdiv=2)
        h.assign(st, hot if i % 6 == 0 else stone)
        i += 1
h.light("POINT", (0.95, -0.7, 0.8), (0.95, -0.7, 0), 80, (1.0, 0.45, 0.12), 0.1, "ember")
h.light("AREA", (0.2, -0.8, 2.8), (0, 0.3, 0.8), 450, (1.0, 0.62, 0.28), 2.5, "amber")
h.light("AREA", (2.4, 0.6, 1.8), (0.6, -0.4, 0.9), 900, (1.0, 0.5, 0.18), 0.5, "rim")
h.camera((1.9, -3.0, 0.7), (-0.2, 0.5, 0.85), lens=30, name="cam_stove")
RES = (720, 560)
SAMPLES = 16
