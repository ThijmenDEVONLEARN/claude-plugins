# MARBLE TORSO for scene 4: collarbone to waist, head cut off at the jaw underside.
# Muscles as separate metaball groups (creases read as carving), then decimated and
# flat shaded so every muscle is a set of chiselled planes. Original figure, no statue copy.
import math


def E(co, r, s=None, rot=None):
    return (co, r, s, rot)


GROUPS = [
    ("core", [E((0, 0.03, 1.30), 0.19, (1.2, 0.78, 1.1)),            # ribcage
              E((0, 0.02, 1.06), 0.12, (1.05, 0.78, 1.15)),           # waist
              E((0, 0.01, 0.9), 0.15, (1.25, 0.82, 0.8)),             # pelvis
              E((0, 0.02, 1.58), 0.1, (1.05, 1.0, 1.2)),              # neck, as wide as the jaw
              E((0.0, -0.16, 1.10), -0.025, (0.3, 1.0, 4.0))]         # linea alba
             + sum(([E((x * 0.95, 0.06, 1.53), 0.09, (1.5, 0.8, 0.62), (0, -30 if x > 0 else 30, 0)),  # traps
                     E((x * 1.75, 0.06, 1.26), 0.1, (0.85, 0.6, 1.85), (0, 20 if x > 0 else -20, 0)),  # lats
                     E((x * 1.05, -0.05, 1.03), 0.06, (0.8, 0.8, 1.4), (0, 12 if x > 0 else -12, 0))]  # obliques
                    for x in (0.105, -0.105)), []), False),
    ("abs", [E((0.048, -0.095, z), 0.05, (1.05, 0.55, 0.75)) for z in (1.19, 1.11, 1.03, 0.955)], True),
    ("jaw", [E((0, -0.04, 1.69), 0.09, (1.35, 1.1, 0.45))], False),      # only the jaw underside shows
    ("delt", [E((0.3, 0.0, 1.44), 0.11, (1.05, 1.1, 1.05)), E((0.27, -0.06, 1.40), 0.075)], True),
    ("pec", [E((0.115, -0.08, 1.37), 0.13, (1.2, 0.6, 0.72), (0, -10, 0)),
             E((0.16, -0.065, 1.315), 0.075, (1.2, 0.7, 0.6), (0, -25, 0))], True),
    ("arm", [E((0.36, 0.0, 1.25), 0.085, (1.0, 1.0, 1.9), (0, -12, 0))], True),
    ("serratus", [E((0.2, -0.06, 1.2 - i * 0.045), 0.026, (1.3, 0.6, 0.6), (0, -25, 0)) for i in range(3)], True),
]

marble = h.mat("marble", (0.7, 0.69, 0.66), rough=0.3, spec=0.6)
for name, blobs, mirror in GROUPS:
    sides = [(name, blobs)]
    if mirror:
        sides.append((name + "R", [((-c[0], c[1], c[2]), r, s, rot and (rot[0], -rot[1], -rot[2]))
                                   for c, r, s, rot in blobs]))
    for n, b in sides:
        ob = h.metaballs(b, n, resolution=0.012, threshold=0.6)
        d = ob.modifiers.new("dec", "DECIMATE")
        d.ratio = 0.3
        h.apply_mods(ob)
        for p in ob.data.polygons:
            p.use_smooth = False
        h.assign(ob, marble)

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
k = h.light("SPOT", (-2.6, -2.2, 3.4), (0, 0, 1.3), 1400, size=0.08, name="key")
k.data.spot_size, k.data.spot_blend = math.radians(20), 0.5
h.light("AREA", (2.0, 2.4, 1.8), (0, 0, 1.3), 150, size=0.4, name="rim")
# 3/4 facing left like the head; camera frames jaw underside to hips
h.camera((0.75, -2.1, 1.3), (0, 0, 1.27), lens=50, name="torso")
RES = (560, 800)
