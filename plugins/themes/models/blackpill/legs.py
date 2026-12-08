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
sole = h.mat("sole", (0.6, 0.6, 0.62), rough=0.6)
glint = h.mat("glint", (1, 0.5, 0.15), emit=(1, 0.5, 0.15, 6))

# walking toward +X. (hip, knee, ankle, foot pitch deg): near leg reaches forward, heel strike;
# far leg trails, heel lifted, toe pushing off
LEGS = [((0.0, -0.1, 0.95), (0.20, -0.1, 0.53), (0.36, -0.1, 0.13), -15),
        ((0.0, 0.1, 0.95), (-0.08, 0.1, 0.52), (-0.30, 0.1, 0.20), 32)]
import math
for i, (hip, knee, ank, pitch) in enumerate(LEGS):
    h.assign(h.metaballs(limb((hip[0], hip[1], 1.25), hip, 0.10, 0.095, 4) + limb(hip, knee, 0.10, 0.08)
                         + limb(knee, ank, 0.075, 0.07), f"leg{i}", resolution=0.01), jeans)
    p = math.radians(pitch)

    def at(d, u=0.0):   # point in the foot's frame: d along the foot (toe +), u up
        return (ank[0] + math.cos(p) * d + math.sin(p) * u, ank[1], ank[2] - math.sin(p) * d + math.cos(p) * u)
    h.assign(h.metaballs([(at(-0.04, 0.01), 0.068, (1.3, 0.95, 1.05)), (at(0.07, -0.005), 0.062, (1.5, 0.95, 0.85)),
                          (at(0.17, -0.02), 0.05, (1.3, 0.95, 0.75)), (at(-0.01, 0.075), 0.06)],
                         f"shoe{i}", resolution=0.008), shoe)
    s = h.prim("cube", at(0.06, -0.075), (0.155, 0.06, 0.014), rot=(0, pitch, 0), name=f"sole{i}")
    h.assign(s, sole)
    if i == 1:   # trailing heel catches the lamp
        g = h.prim("cube", at(-0.115, -0.01), (0.008, 0.045, 0.045), rot=(0, pitch, 0), name="glint")
        h.assign(g, glint)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (0.3, -2.0, 2.2), (0, 0, 0.5), energy=50, color=(0.6, 0.7, 0.85), size=2, name="cool")

h.camera((0.05, -2.9, 1.2), (0.03, 0, 0.58), lens=50, name="walk")
# the composer crops the render at the hips (flat cut) and puts that cut above the screen edge
