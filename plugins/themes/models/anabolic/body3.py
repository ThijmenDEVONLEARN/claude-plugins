# anabolic: a posable bodybuilder from metaball muscles (improves tools/examples/bodybuilder.py).
# Run: POSE=crab $PY tools/render.py models/anabolic/body.py --out r   (h, bpy preloaded)
# POSE: latspread (golden era), dbl (front double biceps, plus camera "up" for scene 2),
#       crab (most muscular, mass monster), sidechest, rearlat, backdbl.
# Trace notes: render each pose twice, LIGHT=key and LIGHT=rim (VEINS=file.json with POSE=dbl
# writes the scene-2 vein paths in render pixels). Stack the key pass as grey 0/90/150 (cuts at
# the 60% / 90% luminance quantiles inside the silhouette) and trace it with trace.py --layers 3
# --thresholds 45,120; trace the rim pass (luminance >= 140) on its own as a 2-layer trace and
# keep only its top path as ID-3, so the long thin rim outline is paid for once.
# Each muscle is its own metaball object so neighbours meet in a crease (= definition).
# Muscles hang on bones (shoulder->elbow->wrist, hip->knee->ankle), so a pose is just
# joint positions. Units ~ metres, feet at z=0, figure faces -Y, +X = figure's left.
import math
import os
from mathutils import Vector as V

POSE = os.environ.get("POSE", "dbl")
MONSTER = POSE in ("crab", "rearlat", "sidechest")
GOLDEN = POSE == "latspread"
WAIST = 0.72 if GOLDEN else (1.08 if MONSTER else 0.95)
TRAP = 1.55 if POSE == "crab" else (1.0 if GOLDEN else 1.35)
LAT = 1.7 if POSE in ("latspread", "rearlat") else (1.5 if POSE == "backdbl" else 1.25)
HZ = -0.02 if POSE == "crab" else (0.0 if POSE == "backdbl" else (-0.06 if GOLDEN else -0.03))  # head sunk between the traps
DELT = 0.14 if MONSTER else 0.132
GROUPS = []  # (name, [blob specs])


def rot_to(d):
    """Euler degrees that turn an ellipsoid's local Z onto direction d."""
    e = V(d).normalized().to_track_quat("Z", "Y").to_euler()
    return tuple(math.degrees(a) for a in e)


def on(a, b, t, r, rad=(1, 1), length=1.6, off=(0, 0, 0)):
    """Ellipsoid blob on the bone a->b at fraction t, long axis along the bone."""
    a, b = V(a), V(b)
    return ((a + (b - a) * t + V(off))[:], r, (rad[0], rad[1], length), rot_to(b - a))


def E(co, r, s=None, rot=None):
    return (tuple(co), r, s, rot)


def add(name, blobs):
    GROUPS.append((name, blobs))


def mx(p, s):
    return (p[0] * s, p[1], p[2])


# ---------- pose: joints per side (s=+1 figure's left, -1 right) ----------
def arm_joints(s):
    S = V((0.25 * s, 0.0, 1.47))
    if POSE in ("dbl", "backdbl"):
        E_, W, n = V((0.53 * s, 0.03, 1.55)), V((0.47 * s, -0.04, 1.82)), V((0, -0.55, 1))
        if POSE == "backdbl":
            E_, W, n = V((0.53 * s, 0.06, 1.55)), V((0.45 * s, 0.02, 1.82)), V((0, -0.2, 1))
    elif POSE == "crab":  # elbows forward and low, fists meet in front of the navel
        S = V((0.25 * s, -0.04, 1.45))
        E_, W, n = V((0.45 * s, -0.2, 1.2)), V((0.09 * s, -0.33, 0.98)), V((-0.3 * s, -0.3, 1))
    elif POSE in ("latspread", "rearlat"):  # fists on the waist, elbows flared
        E_, W, n = V((0.56 * s, 0.04, 1.20)), V((0.21 * s, -0.04, 1.03)), V((0, -1, 0.4))
    elif POSE == "sidechest":  # near (left) arm bent across the chest, right hand grips it
        if s > 0:
            E_, W, n = V((0.30, -0.30, 1.22)), V((-0.02, -0.40, 1.20)), V((0.2, -0.2, 1))
        else:
            E_, W, n = V((-0.18, -0.26, 1.13)), V((0.0, -0.40, 1.16)), V((0.3, -0.5, 1))
    return S, E_, W, n.normalized()


def leg_joints(s):
    H = V((0.105 * s, 0.0, 0.92))
    K = V((0.19 * s, -0.03, 0.49))
    A = V((0.175 * s, 0.02, 0.07))
    if POSE in ("dbl", "latspread", "crab") and s > 0:  # left leg steps out, toe turned
        K, A = V((0.23, -0.07, 0.50)), V((0.30, -0.04, 0.07))
    if POSE == "sidechest" and s > 0:  # near leg bent on the ball of the foot
        K, A = V((0.15, -0.16, 0.50)), V((0.16, -0.02, 0.10))
    if POSE in ("backdbl", "rearlat") and s < 0:  # one leg back to show the calf
        K, A = V((-0.2, 0.06, 0.50)), V((-0.24, 0.16, 0.10))
    return H, K, A


# ---------- torso (fused core plus separate slabs) ----------
core = [E((0, 0.03, 1.30), 0.19, (1.15, 0.80, 1.1)),               # ribcage
        E((0, 0.02, 1.06), 0.12 * WAIST, (1.05, 0.82, 1.2)),        # waist
        E((0, 0.01, 0.90), 0.15, (1.2, 0.85, 0.8)),                  # pelvis
        E((0, 0.03, 1.55), 0.1, (1.35, 1.0, 0.85)),                  # neck: short and wide, no cone
        E((0, -0.07, 1.12), 0.06, (1.4, 0.8, 2.2)),                  # ab wall
        E((0, -0.165, 1.10), -0.024, (0.3, 1.0, 4.0)),               # linea alba
        E((0, 0.165, 1.20), -0.03, (0.35, 1.0, 5.5))]                # spine groove
for s in (1, -1):
    core += [E((0.042 * s, -0.105, y), 0.046, (1.0, 0.55, 0.8)) for y in (1.19, 1.11, 1.03)]
    core += [E((0.038 * s, -0.095, 0.955), 0.04, (1.0, 0.55, 0.8)),
             E((0.11 * s, -0.05, 1.03), 0.06, (0.8, 0.8, 1.4), (0, 12 * s, 0)),  # oblique
             E((0.055 * s, 0.13, 1.08), 0.05, (0.9, 0.8, 3.0)),                   # erector
             E((0.075 * s, 0.14, 1.36), 0.06, (1.0, 0.55, 1.3), (0, 20 * s, 0))]  # rhomboid
    core += [E((0.035 * s, 0.155, z), 0.03, (1.6, 0.5, 0.55), (0, -35 * s, 0)) for z in (0.98, 1.04, 1.1)]  # christmas tree
add("core", core)
head = [E((0, -0.025, 1.74 + HZ), 0.094, (0.96, 1.0, 0.98)),         # small ROUND skull
        E((0, -0.06, 1.67 + HZ), 0.058, (1.2, 0.9, 0.75))]            # jaw, in shadow
add("head", head)

N = V((0, 0.03, 1.66 if POSE == "crab" else 1.65))                  # trap attaches high on the neck
for s in (1, -1):
    ac = V((0.23 * s, 0.03, 1.51))
    # trap: a thick sloping wedge neck->shoulder (was a flat collar), plus the upper back slab
    add(f"trap{s}", [on(N, ac, 0.42, 0.085 * TRAP, (1.0, 0.95), 2.1, (0, 0.02, 0.012)),
                     on(N, ac, 0.75, 0.065 * TRAP, (1.0, 1.0), 1.6, (0, 0.03, 0)),
                     E((0.09 * s, 0.11, 1.42), 0.1 * TRAP, (1.0, 0.6, 1.5), (0, -15 * s, 0))])
    add(f"lat{s}", [on((0.26 * s, 0.05, 1.37), (0.13 * s, 0.05, 1.0), 0.38, 0.1 * LAT, (1.0, 0.7), 1.9,
                       (0.04 * s * LAT, 0.02, 0)),
                    E((0.2 * s, 0.1, 1.33), 0.075, (1.0, 0.8, 0.9))])          # teres / rear
    add(f"pec{s}", [E((0.135 * s, -0.085, 1.37), 0.13, (1.2, 0.62, 0.74), (0, -10 * s, 0)),
                    E((0.17 * s, -0.07, 1.31), 0.08, (1.2, 0.7, 0.6), (0, -25 * s, 0))])
    add(f"serr{s}", [E((0.175 * s, -0.06, z), 0.03, (0.8, 0.8, 0.6)) for z in (1.27, 1.22, 1.17)])

# ---------- arms ----------
for s in (1, -1):
    S, El, W, n = arm_joints(s)
    out = V((s, 0, 0))
    up = (El - S).normalized()
    add(f"delt{s}", [E(S + out * 0.05 + V((0, 0, 0.025)), DELT, (1.0, 1.05, 1.08)),
                     E(S + out * 0.02 + V((0, -0.07, -0.02)), 0.08),
                     E(S + out * 0.02 + V((0, 0.07, -0.01)), 0.08),
                     on(S, El, 0.28, 0.075, (1, 1), 1.4)])
    add(f"bi{s}", [on(S, El, 0.56, 0.108, (1, 1), 1.5, n * 0.055),
                   on(S, El, 0.6, 0.092, (1, 1), 0.95, n * 0.12)])          # peak, mountain high
    add(f"tri{s}", [on(S, El, 0.45, 0.08, (1, 1), 1.8, -n * 0.05),
                    on(S, El, 0.38, 0.062, (1, 1), 1.6, -n * 0.07 + out * 0.03)])
    fd = (W - El).normalized()
    if POSE in ("dbl", "backdbl"):  # fists curl in toward the head
        fd = (fd + V((-0.9 * s, 0, 0))).normalized()
    add(f"fore{s}", [E(El, 0.055),
                     on(El, W, 0.24, 0.094, (1.1, 0.95), 1.55, n * 0.022),   # brachioradialis
                     on(El, W, 0.3, 0.07, (1, 1), 1.6, -n * 0.025),          # flexors
                     on(El, W, 0.65, 0.058, (1, 1), 1.8),
                     E(W, 0.048),
                     E(W + fd * 0.072, 0.066, (1.0, 0.95, 1.15), rot_to(fd))])  # fist

# ---------- legs ----------
for s in (1, -1):
    H, K, A = leg_joints(s)
    out = V((s, 0, 0))
    add(f"glute{s}", [E(H + V((0.03 * s, 0.085, -0.02)), 0.13, (1.0, 0.9, 1.0))])
    add(f"quad{s}", [on(H, K, 0.45, 0.112, (1, 1), 2.0, out * 0.07 + V((0, -0.01, 0))),   # sweep
                     on(H, K, 0.45, 0.088, (1, 1), 2.0, V((0, -0.045, 0))),            # rectus
                     on(H, K, 0.82, 0.074, (1, 1), 1.3, -out * 0.035 + V((0, -0.03, 0))),  # teardrop
                     on(H, K, 0.3, 0.078, (1, 1), 1.6, -out * 0.055)])                   # adductor
    add(f"ham{s}", [on(H, K, 0.5, 0.088, (1, 1), 2.0, V((0, 0.05, 0)))])
    add(f"shin{s}", [E(K, 0.058),
                     on(K, A, 0.3, 0.088, (1, 1), 1.55, V((0.024 * s, 0.045, 0))),   # calf, outer head
                     on(K, A, 0.3, 0.078, (1, 1), 1.45, V((-0.022 * s, 0.04, 0))),    # inner head
                     on(K, A, 0.55, 0.052, (1, 1), 2.4),
                     on(K, A, 0.8, 0.045, (1, 1), 2.0),
                     E(A, 0.045),
                     E(A + V((0.01 * s, -0.07, -0.025)), 0.05, (1.0, 2.3, 0.65))])   # foot

skin = h.mat("skin", (0.36, 0.15, 0.08), rough=0.6, spec=0.25)  # satin, not glossy
shade = h.mat("head", (0.12, 0.05, 0.03), rough=0.6, spec=0.25)  # darker: the head reads as a round shadowed ball, not a lit cone
for name, blobs in GROUPS:
    h.assign(h.metaballs(blobs, name, resolution=0.009, threshold=0.6), shade if name == "head" else skin)
tr = h.prim("cylinder", (0, 0.04, 0.875), (0.215 * max(WAIST, 1), 0.2, 0.065), name="trunks")  # covers the glutes
h.assign(tr, h.mat("trunks", (0.015, 0.015, 0.02), rough=0.2, spec=0.9))

# ---------- light: black world, one hard key, two rims (the oil sheen) ----------
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
BACK = POSE in ("backdbl", "rearlat")
fy = 1 if BACK else -1  # the side the camera is on
LIGHT = os.environ.get("LIGHT", "all")  # key | rim: one pass each, compose.py stacks them as tone layers
KEY, RIM = LIGHT in ("all", "key"), LIGHT in ("all", "rim")
if not KEY:
    pass
elif GOLDEN:  # one bare bulb top-left
    h.light("AREA", (-1.6, 2.2 * fy, 3.0), (0, 0, 1.2), energy=1400, color=(1, 0.9, 0.75), size=0.8, name="bulb")
elif POSE == "dbl":  # hard side key from camera right for the striations
    h.light("AREA", (2.6, -0.6, 1.8), (0.5, 0, 1.6), energy=1500, color=(1, 0.97, 0.94), size=0.2, name="side")
    h.light("SPOT", (0, -1.2, 4.2), (0, 0, 1.2), energy=1200, color=(1, 0.97, 0.94), size=0.1)
else:       # hard top spot, slightly forward
    h.light("SPOT", ((1.4 if POSE == "crab" else 0), 1.2 * fy, 4.2), (0, 0, 1.2), energy=2600, color=(1, 0.97, 0.94), size=0.1)
CAMXY = {"dbl": (0, -5.4), "crab": (0.3, -4.4), "latspread": (0.6, -5), "sidechest": (5, -2.6),
         "rearlat": (0, 5.4), "backdbl": (-0.6, 5.3)}[POSE]
back = math.atan2(-CAMXY[1], -CAMXY[0])  # rims sit behind the figure, 45 deg either side of the camera axis
for da, z, e in ((0.8, 2.0, 2600), (-0.8, 2.0, 2200), (0.85, 0.5, 1500), (-0.85, 0.5, 1300)) if RIM else ():
    h.light("AREA", (3.5 * math.cos(back + da), 3.5 * math.sin(back + da), z), (0, 0, z * 0.6), energy=e,
            color=(1, 1, 1), size=0.3)  # rims, low pair for the legs

# ---------- cameras ----------
if POSE == "dbl":
    h.camera((0, -5.4, 1.0), (0, 0, 1.0), lens=80, name="dbl")
    h.camera((0.25, -3.6, 1.55), (0, 0, 1.45), lens=55, name="up")         # upper body, elbow height, near front
elif POSE == "crab":
    h.camera((0.3, -4.4, 1.12), (0, 0, 1.22), lens=70, name="crab")           # low hero angle, cut at mid-thigh
elif POSE == "latspread":
    h.camera((0.6, -5.0, 0.95), (0, 0, 1.05), lens=80, name="latspread")     # near-front, low: shows the V
elif POSE == "sidechest":
    h.camera((5.0, -2.6, 1.0), (0, 0, 1.0), lens=80, name="sidechest")
elif POSE == "rearlat":
    h.camera((0, 5.4, 1.0), (0, 0, 1.0), lens=80, name="rearlat")
elif POSE == "backdbl":
    h.camera((-0.6, 5.3, 1.1), (0, 0, 1.05), lens=80, name="backdbl")
RES = (640, 800)
SAMPLES = 16

# ---------- vein paths for the "up" camera (drawn in the SVG as strokes that fill in) ----------
if POSE == "dbl" and os.environ.get("VEINS"):
    import json
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = RES
    bpy.context.view_layer.update()
    cam = bpy.data.objects["up"]
    out = []
    for s in (1, -1):
        S, El, W, n = arm_joints(s)
        for a, b, t0, t1, rad, wig in ((S, El, 0.3, 0.98, 0.115, 0.0), (El, W, 0.0, 0.9, 0.08, 0.0)):
            a, b = V(a), V(b)
            pts = []
            for k in range(9):
                t = t0 + (t1 - t0) * k / 8
                p = a + (b - a) * t
                d = (cam.location - p)
                d = (d - (b - a).normalized() * d.dot((b - a).normalized())).normalized()
                side = d.cross((b - a).normalized())
                q = p + d * rad + side * wig * math.sin(k * 1.1)
                v = world_to_camera_view(sc, cam, q)
                pts.append((round(v.x * RES[0], 1), round((1 - v.y) * RES[1], 1)))
            out.append(pts)
    json.dump(out, open(os.environ["VEINS"], "w"))
