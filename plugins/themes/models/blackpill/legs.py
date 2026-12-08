# blackpill: legs walking out of frame to the right (scene 5), side view, slightly above.
# One stride pose (the SVG translates it out of frame, no pose swap).
# Two trouser legs with a clear gap, sneakers, all dark; the only warm spot is a small
# emissive strip on the trailing heel (traced as the top tone = faint sodium glint).
# The frame cuts at the waist; the SVG puts that cut above the top edge of the screen.
# Run: $PY tools/render.py legs.py --out rl2
RES = (520, 700)
SAMPLES = 16


def limb(a, b, r0, r1, n=8):
    return [(tuple(a[i] + (b[i] - a[i]) * t / (n - 1) for i in range(3)), r0 + (r1 - r0) * t / (n - 1))
            for t in range(n)]


jeans = h.mat("jeans", (0.4, 0.42, 0.46), rough=0.8, spec=0.2)
shoe = h.mat("shoe", (0.3, 0.31, 0.33), rough=0.6, spec=0.3)
sole = h.mat("sole", (0.85, 0.85, 0.87), rough=0.6)
glint = h.mat("glint", (1, 0.5, 0.15), emit=(1, 0.5, 0.15, 6))

# walking toward +X. (hip, knee, ankle, foot pitch deg): near leg reaches forward, heel strike;
# far leg trails, heel lifted, toe pushing off
LEGS = [((0.0, -0.1, 0.95), (0.20, -0.1, 0.53), (0.36, -0.1, 0.11), -12),
        ((0.0, 0.1, 0.95), (-0.08, 0.1, 0.52), (-0.30, 0.1, 0.17), 35)]
import math
for i, (hip, knee, ank, pitch) in enumerate(LEGS):
    h.assign(h.metaballs(limb((hip[0], hip[1], 1.25), hip, 0.10, 0.095, 4) + limb(hip, knee, 0.095, 0.075)
                         + limb(knee, ank, 0.07, 0.062), f"leg{i}", resolution=0.01), jeans)
    p = math.radians(pitch)
    fx, fz = math.cos(p), -math.sin(p)          # foot direction in the XZ plane

    def at(d, up=0.0):
        return (ank[0] + fx * d - fz * up * 0 + math.sin(p) * up, ank[1], ank[2] + fz * d + math.cos(p) * up - 0.05)
    h.assign(h.metaballs([(at(-0.02, 0.03), 0.06, (1.4, 0.85, 0.8)), (at(0.08, 0.0), 0.055, (1.6, 0.85, 0.65)),
                          (at(0.17, -0.01), 0.045, (1.3, 0.85, 0.6))], f"shoe{i}", resolution=0.008), shoe)
    s = h.prim("cube", at(0.07, -0.045), (0.14, 0.05, 0.014), rot=(0, pitch, 0), name=f"sole{i}")
    h.assign(s, sole)
    if i == 1:   # trailing heel catches the lamp
        g = h.prim("cube", at(-0.085, -0.005), (0.006, 0.04, 0.035), rot=(0, pitch, 0), name="glint")
        h.assign(g, glint)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (0.3, -2.0, 2.2), (0, 0, 0.5), energy=50, color=(0.6, 0.7, 0.85), size=2, name="cool")

h.camera((0.05, -3.6, 1.5), (0.03, 0, 0.62), lens=50, name="walk")
