# blackpill: legs walking away on wet asphalt, seen from above at an angle (scene 5).
# Two stride poses side by side (x=0 and x=4), one camera each: walkA / walkB.
# The composer steps between them (no tween), so the walk reads at 2 steps.
# Run: $PY tools/render.py legs.py --out r
RES = (500, 600)
SAMPLES = 16


def limb(a, b, r0, r1, n=6):
    return [(tuple(a[i] + (b[i] - a[i]) * t / (n - 1) for i in range(3)), r0 + (r1 - r0) * t / (n - 1))
            for t in range(n)]


jeans = h.mat("jeans", (0.025, 0.03, 0.04), rough=0.45, coat=0.2)
shoe = h.mat("shoe", (0.02, 0.02, 0.022), rough=0.3, coat=0.4)
sole = h.mat("sole", (0.5, 0.5, 0.52), rough=0.4)

# walking toward +X (out of frame right). pose: (hip, knee, ankle) per leg
POSES = {
    "A": [((0, 0.1, 0.95), (0.25, 0.1, 0.5), (0.38, 0.1, 0.09)),      # front leg reaching
          ((0, -0.1, 0.95), (-0.12, -0.1, 0.5), (-0.38, -0.1, 0.16))],  # back leg pushing off
    "B": [((0, 0.1, 0.95), (0.08, 0.1, 0.5), (0.02, 0.1, 0.09)),       # passing
          ((0, -0.1, 0.95), (0.18, -0.1, 0.55), (0.05, -0.1, 0.3))],    # swing leg lifted
}
for ox, (name, legs) in zip((0, 4), POSES.items()):
    for i, (hip, knee, ank) in enumerate(legs):
        hip, knee, ank = [(p[0] + ox, p[1], p[2]) for p in (hip, knee, ank)]
        h.assign(h.metaballs(limb(hip, knee, 0.085, 0.07) + limb(knee, ank, 0.065, 0.05),
                             f"leg{name}{i}", resolution=0.012), jeans)
        toe = (ank[0] + 0.13, ank[1], ank[2] - 0.04)
        h.assign(h.metaballs([(ank, 0.06), ((ank[0] + 0.07, ank[1], ank[2] - 0.03), 0.06, (1.6, 0.9, 0.6)),
                              (toe, 0.05, (1.2, 0.9, 0.6))], f"shoe{name}{i}", resolution=0.01), shoe)
        h.assign(h.prim("cube", (ank[0] + 0.06, ank[1], ank[2] - 0.07), (0.11, 0.05, 0.012), name="sole"), sole)
    # hoodie hem over the hips, so the cut-off top reads as a body, not two balls
    h.assign(h.metaballs([((ox, 0, 1.0), 0.2, (1.0, 1.25, 0.7)), ((ox - 0.03, 0, 1.12), 0.2, (1.0, 1.2, 0.7))],
                         f"hem{name}", resolution=0.015), jeans)
    h.camera((ox - 1.6, -3.4, 2.6), (ox + 0.05, 0, 0.45), lens=50, name=f"walk{name}")

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
for ox in (0, 4):
    h.light("POINT", (ox - 1.5, 0.6, 2.6), (ox, 0, 0.5), energy=180, color=(1, 0.55, 0.2), name="sodium")
    h.light("AREA", (ox + 2, 2, 1), (ox, 0, 0.5), energy=120, color=(1, 0.5, 0.18), size=0.5, name="rim")
