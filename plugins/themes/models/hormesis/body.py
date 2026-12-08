# Shared man (seen from behind) for the hormesis scenes. exec'd by tub.py / bench.py.
# Z up, he faces -Y, camera sits behind him (+Y). seat at z=SEAT.
def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

def limb(v, r, name, step=0.025):
    """A smooth tube along a polyline: one fused metaball chain."""
    from mathutils import Vector
    blobs = []
    for i in range(len(v) - 1):
        a, b = Vector(v[i]), Vector(v[i + 1])
        n = max(1, int((b - a).length / step))
        for k in range(n):
            t = k / n
            blobs.append((tuple(a.lerp(b, t)), r[i] + (r[i + 1] - r[i]) * t))
    blobs.append((v[-1], r[-1]))
    return h.metaballs(blobs, name, resolution=0.012, threshold=0.6)


def man(seat=0.0, lean=0.0, arms="rim", m=None, rim_z=0.74):
    """arms: 'rim' (resting out on a tub rim) or 'knees' (elbows on knees, sauna)."""
    z = seat
    f = lean  # forward lean: shifts upper body to -Y
    parts = [
        ("torso", [E((0, 0.02 - f * 0.3, z + 0.22), 0.17, (1.15, 0.8, 1.0)),          # lower back / hips
                   E((0, 0.03 - f * 0.6, z + 0.45), 0.19, (1.3, 0.75, 1.1)),          # rib cage
                   E((0, 0.04 - f * 0.8, z + 0.6), 0.13, (1.85, 0.8, 0.75)),           # upper back
                   E((0, 0.07 - f * 0.6, z + 0.42), -0.02, (0.4, 1.0, 5.0)),          # spine groove
                   E((0.12, 0.06 - f * 0.7, z + 0.5), 0.09, (0.9, 0.5, 1.4), (0, 15, 0)),   # lats
                   E((-0.12, 0.06 - f * 0.7, z + 0.5), 0.09, (0.9, 0.5, 1.4), (0, -15, 0)),
                   E((0, 0.03 - f * 0.9, z + 0.71), 0.068, (1.05, 1.0, 1.1)),          # neck
                   E((0.1, 0.03 - f * 0.9, z + 0.67), 0.075, (1.6, 0.8, 0.6), (0, -22, 0)),   # traps
                   E((-0.1, 0.03 - f * 0.9, z + 0.67), 0.075, (1.6, 0.8, 0.6), (0, 22, 0))]),
        ("deltL", [E((0.22, 0.01 - f * 0.8, z + 0.61), 0.09, (1.0, 1.0, 1.1))]),
        ("deltR", [E((-0.22, 0.01 - f * 0.8, z + 0.61), 0.09, (1.0, 1.0, 1.1))]),
        ("head", [E((0, -0.01 - f * 1.1, z + 0.85), 0.108, (0.9, 1.0, 1.08)),
                  E((0, -0.04 - f * 1.1, z + 0.77), 0.075, (1.05, 0.9, 0.8)),
                  E((0.088, -0.01 - f * 1.1, z + 0.83), 0.024, (0.55, 1.0, 1.4)),     # ears
                  E((-0.088, -0.01 - f * 1.1, z + 0.83), 0.024, (0.55, 1.0, 1.4))]),
    ]
    arm_obs = []
    for sx in (1, -1):
        if arms == "rim":   # up and out to a round rim, forearms along it
            q = rim_z + 0.04
            v = [(sx * 0.24, 0.0, z + 0.62), (sx * 0.4, 0.04, (z + 0.58 + q) / 2), (sx * 0.6, 0.02, q),
                 (sx * 0.62, -0.2, q), (sx * 0.52, -0.42, q)]
            r = [0.07, 0.058, 0.048, 0.044, 0.038]
        else:               # elbows on knees, forearms hanging forward
            v = [(sx * 0.25, 0.0 - f * 0.8, z + 0.6), (sx * 0.32, -0.1, z + 0.4), (sx * 0.27, -0.3, z + 0.22),
                 (sx * 0.12, -0.45, z + 0.18), (sx * 0.05, -0.5, z + 0.18)]
            r = [0.075, 0.06, 0.05, 0.042, 0.04]
            parts.append(("leg%d" % sx, [E((sx * 0.12, -0.2, z + 0.06), 0.09, (1.0, 2.4, 0.85)),
                                         E((sx * 0.14, -0.45, z + 0.06), 0.075),
                                         E((sx * 0.15, -0.5, z - 0.22), 0.06, (1.0, 1.0, 3.0))]))
        arm_obs.append(limb(v, r, "arm%d" % sx))
    obs = []
    for n, blobs in parts:
        ob = h.metaballs(blobs, n, resolution=0.012, threshold=0.6)
        if m:
            h.assign(ob, m)
        obs.append(ob)
    for a in arm_obs:
        if m:
            h.assign(a, m)
    return obs + arm_obs
