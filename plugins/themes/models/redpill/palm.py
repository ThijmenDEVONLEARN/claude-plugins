# Open palm (palm up, wrist exiting right) holding two capsules: blue left, red right.
# PART env var picks what renders: hand | blue | red | all (default). Same camera for all,
# so the traced layers line up. Run: PART=hand $PY render.py palm.py --out r
import os
PART = os.environ.get("PART", "all")
RES = (900, 640)

def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

# palm: fingers point to -X, wrist to +X, palm faces +Z, thumb on the far side (+Y)
palm = [E((0.05, 0, 0), 0.30, (1.35, 1.25, 0.42)),
        E((0.42, 0.02, -0.02), 0.20, (1.1, 1.15, 0.6)),       # heel / wrist
        E((0.8, 0.02, -0.05), 0.19, (2.0, 1.05, 0.75)),        # wrist, cut by frame
        E((0.25, -0.28, 0.0), 0.11, (1.5, 0.8, 0.7)),         # hypothenar pad (near side)
        E((0.18, 0.26, 0.02), 0.13, (1.5, 0.9, 0.75))]        # thenar pad (thumb base)
fingers = []
# (base y, lengths, curl) index..pinky from far (+Y) to near (-Y)
for y, segs, spread in [(0.21, (0.20, 0.15, 0.12), 8), (0.07, (0.22, 0.17, 0.13), 2),
                         (-0.07, (0.21, 0.16, 0.12), -3), (-0.20, (0.16, 0.12, 0.10), -10)]:
    x, z, ang = -0.30, 0.03, 0.0
    import math
    d = math.radians(spread)
    for i, L in enumerate(segs):
        ang += (10, 28, 34)[i]            # relaxed curl upward
        a = math.radians(ang)
        r = (0.062, 0.055, 0.048)[i] * (0.85 if y < -0.15 else 1)
        steps = 3
        for k in range(steps):
            x -= L / steps * math.cos(a) * math.cos(d)
            y += L / steps * math.cos(a) * math.sin(d) * -1
            z += L / steps * math.sin(a)
            fingers.append(E((x, y, z), r))
    fingers.append(E((x - 0.01, y, z + 0.01), r * 0.95))
thumb = []
x, y, z = 0.12, 0.36, 0.02
for i, (dx, dy, dz, r) in enumerate([(-0.06, 0.035, 0.015, 0.075)] * 3 + [(-0.065, 0.0, 0.03, 0.062)] * 3 + [(-0.05, -0.02, 0.04, 0.055)] * 2):
    x, y, z = x + dx, y + dy, z + dz
    thumb.append(E((x, y, z), r))

skin = h.mat("skin", (0.58, 0.46, 0.42), rough=0.45, spec=0.5, coat=0.15)
hand = [h.metaballs(palm + fingers[:0], "palm", resolution=0.012, threshold=0.6)]
# each finger its own object so the gaps between fingers stay open
n = len(fingers) // 4
for i in range(4):
    hand.append(h.metaballs(fingers[i * n:(i + 1) * n], f"f{i}", resolution=0.01, threshold=0.6))
hand.append(h.metaballs(thumb, "thumb", resolution=0.01, threshold=0.6))
for o in hand:
    h.assign(o, skin)


def capsule(cx, color, hi, name, tilt=0):
    """Two-tone capsule lying across the palm (axis ~Y): colored half toward camera."""
    R, L = 0.085, 0.20
    col = h.mat(name + "c", color, rough=0.12, spec=0.8, coat=1.0)
    pale = h.mat(name + "p", (0.86, 0.78, 0.75), rough=0.18, spec=0.7, coat=1.0)
    parts = []
    for sgn, m in ((-1, col), (1, pale)):
        c = h.prim("cylinder", (0, sgn * L / 4, 0), (R, R, L / 4), rot=(90, 0, 0), name=name + "cy" + str(sgn))
        s = h.prim("sphere", (0, sgn * L / 2, 0), (R, R, R), name=name + "sp" + str(sgn))
        for o in (c, s):
            h.assign(o, m)
            parts.append(o)
    import bpy as _b
    root = _b.data.objects.new(name, None)
    _b.context.scene.collection.objects.link(root)
    for o in parts:
        o.parent = root
    root.location = (cx, -0.02 if cx < 0 else -0.06, 0.16)
    root.rotation_euler = (0, 0, math.radians(tilt))
    return parts

blue = capsule(-0.16, (0.02, 0.09, 0.75), None, "blue", tilt=62)
red = capsule(0.2, (0.75, 0.01, 0.02), None, "red", tilt=-58)

show = {"hand": hand, "blue": blue, "red": red}
if PART != "all":
    for k, obs in show.items():
        for o in obs:
            o.hide_render = k != PART

# light: warm red-pink key upper right, teal rim from the left, weak dark fill from below
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (2.5, -2.0, 3.0), (0, 0, 0.1), 110, (1.0, 0.42, 0.44), 1.5, "key")
h.light("AREA", (-3.0, 1.5, 1.2), (0, 0, 0.1), 1400, (0.25, 0.88, 0.82), 0.8, "rimL")
h.light("AREA", (-1.0, 2.5, 0.6), (0, 0, 0.1), 900, (0.25, 0.88, 0.82), 0.6, "rimB")
h.light("AREA", (0, -1.5, -1.5), (0, 0, 0), 60, (0.16, 0.04, 0.06), 3, "fill")
h.light("AREA", (0.3, -1.2, 2.2), (0, 0, 0.15), 50, (1, 0.9, 0.9), 0.3, "spec")
h.camera((0.1, -2.6, 1.6), (0.05, 0.0, 0.08), lens=50, name="front")
