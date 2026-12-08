# Suited man (sigma theme). Run: $PY tools/render.py man.py --out r   with env POSE=
#   walk0..walk7  side view walk cycle (faces +X, camera at -Y, orthographic, fixed frame)
#   tie0, tie1    waist-up, 3/4 back view, right hand at the knot / pulled down
#   back          standing back view, hands in pockets
# Metaball body (jacket = one fused family, so shoulders/chest/hem read as one garment),
# separate trousers, shoes, head + slicked hair cap. No face is modelled.
import math
import os

POSE = os.environ.get("POSE", "walk0")
SAMPLES = 16
V = lambda *a: tuple(a)


def rot(v, ang, axis="y"):
    """rotate (x,z) in the sagittal plane: positive ang swings the limb forward (+X)."""
    x, y, z = v
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return (x * c - z * s, y, x * s + z * c) if axis == "y" else v


def add(a, b):
    return tuple(p + q for p, q in zip(a, b))


def chain(start, segs):
    """segs: [(length, angle_deg_from_down)] -> joint list; angle >0 points forward (+X)."""
    pts, p, acc = [start], start, 0
    for L, ang in segs:
        acc += ang
        p = add(p, (L * math.sin(math.radians(acc)), 0, -L * math.cos(math.radians(acc))))
        pts.append(p)
    return pts


def tube(a, b, r0, r1, n=5, sq=(1, 1, 1)):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append((tuple(a[k] + (b[k] - a[k]) * t for k in range(3)), r0 + (r1 - r0) * t, sq))
    return out


def figure(legs, arms, lean=4, head_tilt=0, off=(0, 0, 0), pockets=False):
    """legs/arms: per side (+1 = figure's left, y>0; -1 right) -> (thigh, knee) / (shoulder, elbow).
    Builds at the origin and returns the min z of the shoes so the caller can ground it."""
    hipz = 0.95
    torso = []
    lz = math.tan(math.radians(lean))
    def T(x, y, z):  # lean the upper body forward around the hip
        return (x + (z - hipz) * lz, y, z)
    # jacket: chest, squared shoulders (flattened wide blobs), tapered waist, flared hem
    torso += [(T(0.01, 0, 1.34), 0.17, (0.88, 1.2, 1.15)),
              (T(0, 0, 1.16), 0.15, (0.85, 1.05, 1.0)),
              (T(0.0, 0, 1.00), 0.16, (0.92, 1.12, 0.9)),
              (T(0.0, 0, 0.84), 0.15, (1.1, 1.2, 0.5)),       # hem ring, flared past the hip
              (T(0.02, 0, 1.47), 0.11, (0.85, 1.0, 0.7))]
    for s in (1, -1):
        torso += [(T(0, s * 0.19, 1.475), 0.085, (0.9, 1.25, 0.55)),  # padded square shoulder
                  (T(0.0, s * 0.17, 1.40), 0.09, (0.85, 1.0, 1.0))]
    # lapel / shirt-front ridge so the rim catches the chest in profile
    torso += [(T(0.12, 0, 1.33), 0.05, (0.6, 1.4, 1.6))]
    jacket = list(torso)
    trousers, shoes, sleeves, hands = [], [], [], []
    for s in (1, -1):
        th, kn = legs[s]
        hip = (0.0, s * 0.09, 0.93)
        hp, kp, ap = chain(hip, [(0.45, th), (0.44, -kn)])
        trousers += tube(hp, kp, 0.085, 0.06, 6) + tube(kp, ap, 0.06, 0.05, 6)
        # pointed oxford: heel, vamp and a long tapered toe, kept level with the ground
        heel = add(ap, (-0.02, 0, -0.05))
        shoes += [(heel, 0.045, (1.2, 0.9, 0.8)), (add(heel, (0.1, 0, -0.005)), 0.042, (1.6, 0.85, 0.75)),
                  (add(heel, (0.2, 0, -0.012)), 0.03, (1.9, 0.7, 0.6))]
        sh, el = arms[s]
        shp = T(0.0, s * 0.235, 1.43)
        if pockets:
            ep = T(-0.02, s * 0.27, 1.13)
            wp = T(0.06, s * 0.22, 0.95)
            sleeves += tube(shp, ep, 0.065, 0.055, 5) + tube(ep, wp, 0.055, 0.045, 5)
        else:
            sp, ep, wp = chain(shp, [(0.31, sh), (0.28, el)])
            sleeves += tube(sp, ep, 0.065, 0.052, 5) + tube(ep, wp, 0.052, 0.044, 5)
            hands += [(add(wp, (0.0, 0, -0.06)), 0.045, (0.8, 0.6, 1.3))]
    head = [(T(0.0, 0, 1.70), 0.105, (0.95, 0.82, 1.1)),
            (T(0.05, 0, 1.64), 0.07, (1.0, 0.75, 0.8)),          # strong jaw
            (T(0.0, 0, 1.58), 0.06, (1.0, 1.0, 1.2))]             # neck
    hair = [(T(-0.015, 0, 1.745), 0.1, (1.0, 0.86, 0.75)),         # slicked-back cap
            (T(-0.06, 0, 1.70), 0.08, (0.9, 0.8, 0.9))]
    collar = [(T(0.02, 0, 1.56), 0.075, (1.0, 1.05, 0.5))]
    tie = [(T(0.155, 0, 1.30 - 0.06 * i), 0.022, (0.4, 1.0, 1.6)) for i in range(4)]
    parts = {"jacket": (jacket, M["suit"]), "trousers": (trousers, M["suit"]),
             "sleeves": (sleeves, M["suit"]), "shoes": (shoes, M["shoe"]), "hands": (hands, M["skin"]),
             "head": (head, M["skin"]), "hair": (hair, M["hair"]), "collar": (collar, M["shirt"]),
             "tie": (tie, M["suit"])}
    obs = []
    for name, (blobs, m) in parts.items():
        if not blobs:
            continue
        ob = h.metaballs(blobs, name, resolution=0.02)
        h.assign(ob, m)
        obs.append(ob)
    zmin = min(min((ob.matrix_world @ v.co).z for v in ob.data.vertices) for ob in obs)
    for ob in obs:
        ob.location.z -= zmin
    return obs


M = {"suit": h.mat("suit", (0.05, 0.055, 0.065), rough=0.35, coat=0.3),
     "shoe": h.mat("shoe", (0.02, 0.02, 0.02), rough=0.15, coat=1.0),
     "skin": h.mat("skin", (0.05, 0.045, 0.045), rough=0.4),
     "hair": h.mat("hair", (0.02, 0.02, 0.02), rough=0.2, coat=0.6),
     "shirt": h.mat("shirt", (0.6, 0.62, 0.65), rough=0.5)}

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.004, 0.005, 1)

if POSE.startswith("walk"):
    i = int(POSE[4:])
    ph = 2 * math.pi * i / 8
    def leg(p):  # thigh swing and knee bend for a slow, long stride
        th = 24 * math.sin(p)
        kn = 6 + 38 * max(0.0, math.sin(p + 1.9)) ** 1.5
        return th, kn
    legs = {1: leg(ph), -1: leg(ph + math.pi)}
    arms = {1: (-22 * math.sin(ph), 14 + 8 * max(0, -math.sin(ph))), -1: (22 * math.sin(ph), 14 + 8 * max(0, math.sin(ph)))}
    figure(legs, arms, lean=3)
    # rim from behind-left and behind-right (the street lamps), dim cool fill from the front
    h.light("AREA", (-2.5, 3.0, 2.4), (0, 0, 1.1), 900, (0.85, 0.92, 1.0), 0.8)
    h.light("AREA", (2.8, 2.6, 2.0), (0, 0, 1.1), 900, (1, 0.97, 0.94), 0.8)
    h.light("AREA", (0, 2.5, 4.0), (0, 0, 1.6), 400, (0.9, 0.95, 1), 1.0)
    h.light("AREA", (0, -4, 1.5), (0, 0, 1.0), 25, (0.7, 0.8, 1), 4)
    h.camera((0, -10, 1.0), (0, 0, 1.0), name=POSE, ortho=2.3)
    RES = (520, 520)
elif POSE.startswith("tie"):
    up = POSE == "tie0"
    legs = {1: (0, 4), -1: (0, 4)}
    arms = {1: (8, 10), -1: (0, 0)}
    obs = figure(legs, arms, lean=0)
    # right arm (y<0) raised to the knot: rebuild it as its own sleeve + hand
    bpy.data.objects.remove(bpy.data.objects["sleeves"])
    bpy.data.objects.remove(bpy.data.objects["hands"])
    z0 = bpy.data.objects["jacket"].location.z
    knot = (0.17, -0.02, 1.54 if up else 1.47)
    sh = (0.0, -0.235, 1.43)
    el = (0.16, -0.30, 1.22 if up else 1.18)
    sl = tube(sh, el, 0.066, 0.055, 5) + tube(el, add(knot, (0.02, -0.06, -0.02)), 0.055, 0.045, 5)
    sl += tube((0.0, 0.235, 1.43), (0.02, 0.27, 1.13), 0.065, 0.055, 5) + tube((0.02, 0.27, 1.13), (0.07, 0.26, 0.86), 0.055, 0.045, 5)
    hd = [(add(knot, (0.0, -0.035, 0.0)), 0.042, (0.8, 1.2, 1.1)), (add(knot, (0.0, 0.0, 0.03)), 0.022, (0.6, 1.2, 0.8)),
          ((0.07, 0.26, 0.80), 0.045, (0.8, 0.6, 1.3))]
    for nm, bl, m in (("sl2", sl, M["suit"]), ("hd2", hd, M["skin"])):
        ob = h.metaballs(bl, nm, resolution=0.02)
        h.assign(ob, m)
        ob.location.z = z0
    # 3/4 back view from behind-right; hard rim from the city lights in front-left
    h.light("AREA", (2.6, 2.2, 2.2), (0, 0, 1.45), 1400, (0.9, 0.95, 1.0), 0.6)
    h.light("AREA", (2.4, -2.0, 2.6), (0, 0, 1.5), 1100, (1, 0.98, 0.95), 0.6)
    h.light("AREA", (-3, -1, 3.5), (0, 0, 1.5), 40, (0.7, 0.8, 1), 3)
    a = math.radians(40)  # behind (-X) and to his right (-Y)
    h.camera((-6 * math.cos(a), -6 * math.sin(a), 1.45), (0.0, 0, 1.38), name=POSE, ortho=1.15)
    RES = (520, 520)
else:  # back, hands in pockets
    figure({1: (0, 3), -1: (0, 3)}, {1: (0, 0), -1: (0, 0)}, lean=0, pockets=True)
    h.light("AREA", (3.5, -2.0, 2.8), (0, 0, 1.2), 1600, (0.92, 0.95, 1.0), 0.6)
    h.light("AREA", (3.5, 2.0, 2.6), (0, 0, 1.2), 1600, (0.92, 0.95, 1.0), 0.6)
    h.light("AREA", (2.5, 0, 4.5), (0, 0, 1.6), 500, (1, 1, 1), 1.0)
    h.light("AREA", (-4, 0, 1.5), (0, 0, 1.0), 15, (0.7, 0.8, 1), 4)
    h.camera((-10, 0, 1.0), (0, 0, 1.0), name=POSE, ortho=2.15)
    RES = (520, 520)
