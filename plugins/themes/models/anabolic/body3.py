# anabolic v3: the chad bodies for the edit (extends body.py: same metaball muscles on bones).
# Run with a3 driver: POSE=<pose> PASS=shade|id ANCH=anch.json $PY rend.py body3.py out.png
# POSE: dbl (front double biceps), crab (most muscular), dlup / dldown (deadlift, same camera),
#       curl (arm close-up with dumbbell), bed (arms at sides, front view = overhead on a bed).
# PASS=shade: lit render (key + amber rims). PASS=id: flat emission, R = object index * 4,
#       G = camera distance, for ink lines (label borders) and line weight (depth jumps).
# No head: only a neck stub; ANCH writes neck base / grips / bar centre in render pixels.
# Every muscle (and every ab block) is its own object, so their borders become ink lines.
import json
import math
import os
from mathutils import Matrix, Vector as V

POSE = os.environ.get("POSE", "dbl")
PART = {"curlU": "upper", "curlF": "fore", "curlD": "db",  # curl split: upper arm / forearm+fist / dumbbell
        "dlL": "legs", "dlT": "torso", "dlA": "arms", "dlB": "bar", "dlF": "barF", "dlT0": "torso0", "dlL0": "legs0"}.get(POSE)  # deadlift rig pieces (lockout)
if PART:
    POSE = "curl" if POSE.startswith("curl") else "dl"
PASS = os.environ.get("PASS", "shade")
DL = POSE in ("dlup", "dldown", "dl")
WAIST = 1.05
TRAP = 1.6 if POSE in ("crab", "dbl") else 1.4
LAT = 1.45
DELT = 0.15
GROUPS = []  # (name, blobs, rigid transform or None)
HINGE = None
if POSE == "dldown":  # torso hinged 40 deg forward around the hips, hips back and down
    piv = V((0, 0, 0.92))
    HINGE = Matrix.Translation(V((0, 0.14, 0.72))) @ Matrix.Rotation(math.radians(40), 4, "X") @ Matrix.Translation(-piv)
elif POSE == "dlup":  # lockout: chest up, a little lean back
    piv = V((0, 0, 0.92))
    HINGE = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(-4), 4, "X") @ Matrix.Translation(-piv)


def rot_to(d):
    e = V(d).normalized().to_track_quat("Z", "Y").to_euler()
    return tuple(math.degrees(a) for a in e)


def on(a, b, t, r, rad=(1, 1), length=1.6, off=(0, 0, 0)):
    a, b = V(a), V(b)
    return ((a + (b - a) * t + V(off))[:], r, (rad[0], rad[1], length), rot_to(b - a))


def E(co, r, s=None, rot=None):
    return (tuple(co), r, s, rot)


def add(name, blobs, rigid=True):
    GROUPS.append((name, blobs, HINGE if rigid else None))


def W(p):  # torso-frame point -> world
    return (HINGE @ V(p)) if HINGE else V(p)


# ---------- pose ----------
def arm_joints(s):
    """Shoulder, elbow, wrist in WORLD space, biceps normal, fist direction (None = along forearm)."""
    S = W((0.25 * s, 0.0, 1.47))
    fd = None
    if POSE == "dbl":
        E_, Wr, n = V((0.55 * s, 0.03, 1.56)), V((0.49 * s, -0.05, 1.84)), V((0, -0.55, 1))
        fd = (V((0.47 * s, -0.04, 1.82)) - E_).normalized() + V((-0.9 * s, 0, 0))
    elif POSE == "crab":
        S = V((0.25 * s, -0.04, 1.45))
        E_, Wr, n = V((0.45 * s, -0.2, 1.2)), V((0.09 * s, -0.33, 0.98)), V((-0.3 * s, -0.3, 1))
    elif POSE == "bed":
        E_, Wr, n = V((0.45 * s, 0.03, 1.18)), V((0.52 * s, -0.02, 0.9)), V((0, -1, 0.1))
    elif POSE == "dlup":
        E_, Wr, n = V((0.37 * s, -0.02, 1.17)), V((0.35 * s, -0.12, 0.88)), V((0, -1, 0))
        fd = V((0, -0.2, -1))
    elif POSE == "dldown":
        E_, Wr, n = V((0.36 * s, -0.24, 0.86)), V((0.36 * s, -0.27, 0.57)), V((0, -1, 0))
        fd = V((0, 0, -1))
    elif POSE == "dl":  # lockout, arms hanging straight, hands outside the thighs, bar in front of them
        E_, Wr, n = V((0.33 * s, -0.08, 1.18)), V((0.35 * s, -0.15, 0.9)), V((0, -1, 0))
        fd = V((0, -0.05, -1))
    elif POSE == "curl":
        if s < 0:  # working arm hangs straight down (bottom of the curl); the editor rotates the forearm up
            E_, Wr, n = V((-0.33, -0.06, 1.17)), V((-0.335, -0.08, 0.89)), V((0, -1, 0.1))
            fd = V((0, -0.02, -1))
        else:
            E_, Wr, n = V((0.45, 0.03, 1.18)), V((0.52, -0.02, 0.9)), V((0, -1, 0.1))
    return S, E_, Wr, n.normalized(), (fd.normalized() if fd else (Wr - E_).normalized())


def leg_joints(s):
    H = V((0.105 * s, 0.0, 0.92))
    K = V((0.19 * s, -0.03, 0.49))
    A = V((0.175 * s, 0.02, 0.07))
    if POSE in ("dbl", "crab") and s > 0:
        K, A = V((0.23, -0.07, 0.50)), V((0.30, -0.04, 0.07))
    if POSE == "dldown":
        H, K, A = V((0.105 * s, 0.14, 0.72)), V((0.21 * s, -0.13, 0.45)), V((0.18 * s, 0.02, 0.07))
    if POSE in ("dlup", "dl"):
        H, K, A = V((0.105 * s, 0.0, 0.92)), V((0.2 * s, -0.04, 0.49)), V((0.18 * s, 0.02, 0.07))
    return H, K, A


# ---------- torso ----------
add("core", [E((0, 0.03, 1.30), 0.195, (1.18, 0.82, 1.1)),
             E((0, 0.02, 1.06), 0.12 * WAIST, (1.05, 0.82, 1.2)),
             E((0, 0.01, 0.90), 0.15, (1.2, 0.85, 0.8))]
    + [E((0.11 * s, -0.05, 1.03), 0.06, (0.8, 0.8, 1.4), (0, 12 * s, 0)) for s in (1, -1)]
    + [E((0.055 * s, 0.13, 1.08), 0.05, (0.9, 0.8, 3.0)) for s in (1, -1)]
    + [E((0.075 * s, 0.14, 1.36), 0.06, (1.0, 0.55, 1.3), (0, 20 * s, 0)) for s in (1, -1)])
if HINGE and POSE == "dldown":  # neck stays upright on the hinged shoulders (head looks forward)
    nb0 = W((0, 0.03, 1.55))
    GROUPS.append(("neck", [E(nb0, 0.085, (1.1, 1.0, 1.0)), E(nb0 + V((0, -0.03, 0.08)), 0.072, (1.05, 1.0, 1.0))], None))
else:  # neck as wide as the A1 head's neck (84/108 of the head width) so the head sits on it without a step
    add("neck", [E((0, 0.03, 1.57), 0.085, (1.1, 1.0, 1.0)), E((0, 0.02, 1.64), 0.072, (1.05, 1.0, 1.0))])
for s in (1, -1):  # 8-pack: every block its own object so the grid becomes ink
    for i, (z, y) in enumerate(((1.205, -0.1), (1.125, -0.082), (1.045, -0.076), (0.965, -0.086))):
        add(f"ab{s}{i}", [E((0.054 * s, y, z), 0.06 if i < 3 else 0.052, (1.0, 0.6, 0.7))])

N = V((0, 0.03, 1.68))  # traps climb to the ears
for s in (1, -1):
    ac = V((0.24 * s, 0.03, 1.51))
    add(f"trap{s}", [on(N, ac, 0.4, 0.088 * TRAP, (1.0, 0.95), 2.1, (0, 0.02, 0.012)),
                     on(N, ac, 0.75, 0.066 * TRAP, (1.0, 1.0), 1.6, (0, 0.03, 0)),
                     E((0.09 * s, 0.11, 1.42), 0.1 * TRAP, (1.0, 0.6, 1.5), (0, -15 * s, 0))])
    add(f"lat{s}", [on((0.26 * s, 0.05, 1.37), (0.13 * s, 0.05, 1.0), 0.38, 0.1 * LAT, (1.0, 0.7), 1.9,
                       (0.04 * s * LAT, 0.02, 0)), E((0.2 * s, 0.1, 1.33), 0.075, (1.0, 0.8, 0.9))])
    add(f"pec{s}", [E((0.135 * s, -0.09, 1.37), 0.14, (1.2, 0.62, 0.74), (0, -10 * s, 0)),
                    E((0.17 * s, -0.075, 1.31), 0.085, (1.2, 0.7, 0.6), (0, -25 * s, 0))])
    for j, z in enumerate((1.27, 1.21, 1.15)):
        add(f"serr{s}{j}", [E((0.19 * s, -0.035, z), 0.028, (0.8, 0.6, 0.55))])

# ---------- arms (world space, not hinged) ----------
ARMS = {}
for s in (1, -1):
    S, El, Wr, n, fd = arm_joints(s)
    ARMS[s] = (S, El, Wr, fd)
    out = V((s, 0, 0))
    add(f"delt{s}", [E(S + out * 0.05 + V((0, 0, 0.025)), DELT, (1.0, 1.05, 1.08)),
                     E(S + out * 0.02 + V((0, -0.07, -0.02)), 0.085),
                     E(S + out * 0.02 + V((0, 0.07, -0.01)), 0.085),
                     on(S, El, 0.28, 0.08, (1, 1), 1.4)], False)
    if POSE == "curl" and s < 0:  # one long smooth belly, no ball stacked on a ball
        add(f"bi{s}", [on(S, El, 0.56, 0.12, (1, 1), 2.1, n * 0.05), on(S, El, 0.66, 0.09, (1, 1), 1.4, n * 0.1)], False)
    else:
        add(f"bi{s}", [on(S, El, 0.56, 0.118, (1, 1), 1.5, n * 0.06),
                       on(S, El, 0.62, 0.105, (1, 1), 0.9, n * 0.14)], False)  # peak, mountain high
    add(f"tri{s}", [on(S, El, 0.45, 0.085, (1, 1), 1.8, -n * 0.05),
                    on(S, El, 0.38, 0.066, (1, 1), 1.6, -n * 0.07 + out * 0.03)], False)
    add(f"fore{s}", [E(El, 0.058),
                     on(El, Wr, 0.26, 0.112, (1.1, 0.95), 1.55, n * 0.025),
                     on(El, Wr, 0.3, 0.082, (1, 1), 1.6, -n * 0.03),
                     on(El, Wr, 0.66, 0.068, (1, 1), 1.8),
                     E(Wr, 0.058)], False)
    if POSE == "bed":
        add(f"fist{s}", [E(Wr + fd * 0.09, 0.075, (1.05, 0.55, 1.45), rot_to(fd))], False)
    else:
        knk = [E(Wr + fd * (0.1 + 0.0) + V((0, -0.06, 0)) + V((k * 0.03 - 0.045, 0, 0)), 0.03) for k in range(4)] if (POSE == "curl" and s < 0) or POSE == "dl" else []
        add(f"fist{s}", [E(Wr + fd * 0.078, 0.082, (1.0, 0.95, 1.12), rot_to(fd))] + knk, False)

# ---------- legs ----------
for s in (1, -1):
    H, K, A = leg_joints(s)
    out = V((s, 0, 0))
    add(f"glute{s}", [E(H + V((0.03 * s, 0.09, -0.02)), 0.148, (1.0, 0.95, 1.0))], False)
    add(f"quad{s}", [on(H, K, 0.42, 0.138, (1, 1), 2.0, out * 0.09 + V((0, -0.01, 0))),
                     on(H, K, 0.45, 0.09, (1, 1), 2.0, V((0, -0.045, 0)))], False)
    add(f"tear{s}", [on(H, K, 0.82, 0.078, (1, 1), 1.3, -out * 0.035 + V((0, -0.03, 0)))], False)
    add(f"add{s}", [on(H, K, 0.3, 0.08, (1, 1), 1.6, -out * 0.055)], False)
    add(f"ham{s}", [on(H, K, 0.5, 0.1, (1, 1), 2.0, V((0, 0.06, 0)))], False)
    add(f"shin{s}", [E(K, 0.06),
                     on(K, A, 0.3, 0.102, (1, 1), 1.55, V((0.026 * s, 0.05, 0))),
                     on(K, A, 0.3, 0.08, (1, 1), 1.45, V((-0.022 * s, 0.04, 0))),
                     on(K, A, 0.55, 0.054, (1, 1), 2.4),
                     on(K, A, 0.8, 0.046, (1, 1), 2.0),
                     E(A, 0.046),
                     E(A + V((0.01 * s, -0.07, -0.025)), 0.05, (1.0, 2.3, 0.65))], False)

# ---------- build ----------
OBJS = []  # (object, kind) kind: body | trunks | prop
for name, blobs, M in GROUPS:
    if POSE == "bed" and name[:4] in ("glut", "quad", "tear", "add1", "add-", "ham1", "ham-", "shin"):
        continue  # legs are under the sheet (drawn in vector)
    if POSE == "curl" and name[:4] in ("glut", "quad", "tear", "add1", "add-", "ham1", "ham-", "shin"):
        continue
    ob = h.metaballs(blobs, name, resolution=0.009, threshold=0.6)
    if M:
        ob.matrix_world = M @ ob.matrix_world
    OBJS.append((ob, "body"))
if POSE not in ("curl", "bed"):
    tr = h.prim("cylinder", (0, 0.04, 0.875), (0.225, 0.2, 0.068), name="trunks")
    bpy.context.view_layer.update()  # matrix_world is stale until the depsgraph updates
    if HINGE:
        tr.matrix_world = HINGE @ tr.matrix_world
    if POSE == "dldown":
        tr.location = V((0, 0.12, 0.69))
    OBJS.append((tr, "trunks"))

BAR = None
if DL:  # bent barbell, three plates a side, centred on the grips
    g = (ARMS[1][2] + ARMS[1][3] * 0.078 + ARMS[-1][2] + ARMS[-1][3] * 0.078) / 2
    BAR = g
    sag = 0.06 if POSE in ("dlup", "dl") else 0.035  # the bar bends under the load
    segs = 14
    for i in range(segs):
        x0, x1 = -1.1 + 2.2 * i / segs, -1.1 + 2.2 * (i + 1) / segs
        xm = (x0 + x1) / 2
        z = -sag * (xm / 1.1) ** 2 * (1 if abs(xm) > 0.3 else 0.3)
        c = h.prim("cylinder", (g.x + xm, g.y, g.z + z), (0.022, 0.022, (x1 - x0) / 2 + 0.004), (0, 90, 0),
                   name=f"bar{'F' if xm < -0.3 else 'N'}{i}")  # far end goes behind the legs in the rig
        OBJS.append((c, "prop"))
    for s in (1, -1):
        for k, (r, th) in enumerate(((0.225, 0.022), (0.225, 0.022), (0.19, 0.02))):
            x = s * ((0.8 if POSE == "dl" else 0.62) + k * 0.05)  # rig: plates wide so the near fist stays clear
            z = -sag * (x / 1.1) ** 2
            p = h.prim("cylinder", (g.x + x, g.y, g.z + z), (r, r, th), (0, 90, 0), name=f"plate{s}{k}")
            OBJS.append((p, "prop"))
        c = h.prim("cylinder", (g.x + s * (0.73 if POSE == "dl" else 0.55), g.y, g.z - sag * 0.25), (0.035, 0.035, 0.02), (0, 90, 0), name=f"collar{s}")
        OBJS.append((c, "prop"))
if POSE == "curl":
    S, El, Wr, fd = ARMS[-1]
    g = Wr + fd * 0.078
    BAR = g
    ax = V((1, 0, 0))  # supinated grip: handle across the body
    rq = rot_to(ax)
    c = h.prim("cylinder", g[:], (0.018, 0.018, 0.13), rq, name="dbh")
    OBJS.append((c, "prop"))
    for s in (1, -1):
        for k, r in enumerate((0.075, 0.065)):
            p = h.prim("cylinder", (g + ax * s * (0.12 + k * 0.035))[:], (r, r, 0.018), rq, name=f"dbp{s}{k}")
            OBJS.append((p, "prop"))

HOLD = ("quad", "tear", "add", "ham", "shin", "glute", "core", "neck", "ab", "trap", "lat", "pec", "serr", "delt", "trunks")
PIECES = {  # rig pieces by object-name prefix
    "upper": ("delt", "bi", "tri", "pec", "lat", "trap", "serr", "neck", "core", "ab", "fore1", "fist1"),  # all but the working forearm
    "fore": ("fore-1", "fist-1"), "db": ("db",),
    "legs": ("quad", "tear", "add", "ham", "shin", "trunks"),  # the shorts' leg part stays on the thighs; make.py clips both parts to their own flesh
    "torso": ("core", "neck", "ab", "trap", "lat", "pec", "serr", "delt", "glute", "trunks"),
    "legs0": ("quad", "tear", "add", "ham", "shin"),
    "torso0": ("core", "neck", "ab", "trap", "lat", "pec", "serr", "delt", "glute"),  # flesh only: clip mask for the torso's shorts
    "arms": ("bi", "tri", "fore", "fist"), "bar": ("barN", "plate1", "collar1"), "barF": ("barF", "plate-1", "collar-1")}
if PART:
    keep = [(o, k) for o, k in OBJS if o.name.startswith(PIECES[PART])]
    for o, k in OBJS:
        if (o, k) in keep:
            continue
        if PART == "arms" and o.name.startswith(HOLD):
            o.is_holdout = True  # body hides the far arm but is not drawn
        else:
            bpy.data.objects.remove(o)
    OBJS = keep

# ---------- cameras (one per pose; the deadlift pair shares one so the frames line up) ----------
CAMS = {"dbl": ((0, -4.8, 1.15), (0, 0, 1.24), 66),
        "crab": ((0.3, -4.4, 1.12), (0, 0, 1.22), 70),
        "dlup": ((1.9, -4.3, 1.0), (0, -0.08, 0.84), 50),
        "dldown": ((1.9, -4.3, 1.0), (0, -0.08, 0.84), 50),
        "curl": ((-2.6, -3.7, 1.3), (-0.18, 0, 1.12), 62),  # 3/4 front from the working arm's side
        "dl": ((4.07, -2.35, 1.05), (0.1, -0.06, 0.98), 70),  # 3/4 side (60 deg)
        "bed": ((0, -6.0, 1.05), (0, 0, 1.05), 80)}
loc, tgt, lens = CAMS[POSE]
cam = h.camera(loc, tgt, lens=lens, name=POSE)
RES = (900, 900) if DL else (720, 900)

# ---------- materials / light ----------
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
if PASS == "id":
    for i, (ob, kind) in enumerate(OBJS):
        m = bpy.data.materials.new(f"id{i}")
        m.use_nodes = True
        nt = m.node_tree
        for nd in list(nt.nodes):
            nt.nodes.remove(nd)
        cd = nt.nodes.new("ShaderNodeCameraData")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 2.0
        mr.inputs["From Max"].default_value = 7.0
        cmb = nt.nodes.new("ShaderNodeCombineColor")
        cmb.inputs["Red"].default_value = (i + 1) * 4 / 255
        cmb.inputs["Blue"].default_value = {"body": 0.0, "trunks": 0.5, "prop": 1.0}[kind]
        em = nt.nodes.new("ShaderNodeEmission")
        outn = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], cmb.inputs["Green"])
        nt.links.new(cmb.outputs["Color"], em.inputs["Color"])
        nt.links.new(em.outputs["Emission"], outn.inputs["Surface"])
        h.assign(ob, m)
    json.dump([o.name for o, k in OBJS], open(os.environ.get("NAMES", "/dev/null"), "w"))
else:
    skin = h.mat("skin", (0.4, 0.27, 0.2), rough=0.45, spec=0.35)
    trunk = h.mat("trunks", (0.015, 0.015, 0.02), rough=0.3, spec=0.6)
    iron = h.mat("iron", (0.03, 0.03, 0.035), rough=0.35, metal=0.6)
    for ob, kind in OBJS:
        h.assign(ob, {"body": skin, "trunks": trunk, "prop": iron}[kind])
    cl, ct = V(loc), V(tgt)
    fwd = (ct - cl).normalized()
    right = fwd.cross(V((0, 0, 1))).normalized()
    up = right.cross(fwd)
    # hard key from upper camera-left, two warm rims behind left and right (the amber edge)
    h.light("AREA", ct - fwd * 3 - right * 2.2 + up * 2.2, ct, energy=1300, color=(1, 0.97, 0.94), size=0.4, name="key")
    for sd, e in ((1, 1100), (-1, 800)):
        h.light("AREA", ct + fwd * 2.6 + right * sd * 2.4 + up * 1.2, ct, energy=e, color=(1, 1, 1), size=0.35)
    h.light("AREA", ct - fwd * 3 + right * 2.5 - up * 0.5, ct, energy=80, color=(1, 1, 1), size=3)  # weak fill

# ---------- anchors in render pixels ----------
if os.environ.get("ANCH"):
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = RES
    bpy.context.view_layer.update()

    def px(p):
        v = world_to_camera_view(sc, cam, V(p))
        return [round(v.x * RES[0], 1), round((1 - v.y) * RES[1], 1)]
    an = {"neck_base": px(W((0, 0.0, 1.6))), "neck_top": px(W((0, -0.01, 1.7)))}
    for s, nm in ((1, "grip_l"), (-1, "grip_r")):
        S, El, Wr, fd = ARMS[s]
        an[nm] = px(Wr + fd * 0.078)
    if BAR is not None:
        an["bar_centre"] = px(BAR)
    an["shoulder_l"], an["shoulder_r"] = px(ARMS[1][0]), px(ARMS[-1][0])
    an["elbow_r"], an["wrist_r"], an["wrist_l"] = px(ARMS[-1][1]), px(ARMS[-1][2]), px(ARMS[1][2])
    an["waist"] = px(W((0, -0.1, 0.92)))
    an["thigh"] = px(W((0, -0.1, 0.72)))
    an["knee"] = px((leg_joints(1)[1] + leg_joints(-1)[1]) / 2)
    an["elbow_r"] = px(ARMS[-1][1])
    an["hip"] = px(W((0, 0.0, 0.92)))
    an["ankle"] = px((leg_joints(1)[2] + leg_joints(-1)[2]) / 2)
    an["shoulder_mid"] = px((ARMS[1][0] + ARMS[-1][0]) / 2)
    an["front"] = px(W((0, -0.3, 0.92)))  # with hip: which image direction is the figure's front
    an["ppm"] = round(abs(px((0, 0, 1.0))[1] - px((0, 0, 0.0))[1]), 2)  # render px per metre (vertical)
    an["crown"] = px(W((0, -0.01, 1.93)))
    json.dump(an, open(os.environ["ANCH"], "w"))

# ---------- vein guide curves (render px), clipped to their muscles in the trace step ----------
if os.environ.get("VEINS"):
    import random
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = RES
    bpy.context.view_layer.update()
    rng = random.Random(7)
    cpos = cam.location.copy()

    def px(p):
        v = world_to_camera_view(sc, cam, V(p))
        return [round(v.x * RES[0], 1), round((1 - v.y) * RES[1], 1)]

    def frame_at(a, b, p):  # unit vectors: toward camera (perp to bone) and sideways
        t = (b - a).normalized()
        d = cpos - p
        d = (d - t * d.dot(t)).normalized()
        return d, d.cross(t)

    def bone_vein(a, b, t0, t1, rad, side0, amp, ph, n=14):
        a, b = V(a), V(b)
        pts = []
        for k in range(n + 1):
            t = t0 + (t1 - t0) * k / n
            p = a + (b - a) * t
            d, sd = frame_at(a, b, p)
            ang = side0 + amp * math.sin(k * 0.55 + ph)  # angle around the bone, 0 = facing the camera
            pts.append(p + (d * math.cos(ang) + sd * math.sin(ang)) * rad(t))
        return pts

    out = []
    for s in (1, -1):
        S, El, Wr, fd = ARMS[s]
        tag = [f"delt{s}", f"bi{s}", f"fore{s}", f"tri{s}"]
        bir = lambda t: 0.1 + 0.06 * math.sin(math.pi * min(max((t - 0.2) / 0.8, 0), 1))
        fr_ = lambda t: 0.095 - 0.045 * t
        ph = rng.uniform(0, 6)
        up = bone_vein(S, El, 0.32, 1.0, bir, 0.3 * s, 0.14, ph)
        lo = bone_vein(El, Wr, 0.02, 0.9, fr_, 0.25 * s, 0.18, ph + 1)
        out.append({"pts": [px(p) for p in up + lo], "on": tag})
        lo2 = bone_vein(El, Wr, 0.12, 0.85, fr_, -0.45 * s, 0.16, ph + 2, 10)
        out.append({"pts": [px(p) for p in lo2], "on": tag})
        for seg, a_, b_, rf, k0, t0, sgn in ((up, S, El, bir, 7, 0.65, -1), (lo, El, Wr, fr_, 4, 0.28, 1), (lo, El, Wr, fr_, 9, 0.6, -1)):
            br = bone_vein(a_, b_, t0, min(t0 + 0.3, 1.0), rf, 0.3 * s + sgn * 0.55, 0.08, ph, 6)
            br = [seg[k0]] + [p + (seg[k0] - br[0]) * (1 - j / 6) for j, p in enumerate(br)][1:]
            out.append({"pts": [px(p) for p in br], "on": tag})
        # delt: two veins over the cap toward the biceps
        for off in (0.0,):
            a_ = S + V((0.03 * s, -0.12, 0.08 + off))
            b_ = S + V((0.1 * s, -0.1, -0.12 + off))
            pts = [a_ + (b_ - a_) * (k / 8) + V((0, 0, 0.012 * math.sin(k * 1.3 + off * 40))) for k in range(9)]
            out.append({"pts": [px(p) for p in pts], "on": [f"delt{s}"]})
        # lower abs: from the oblique down toward the trunks
        a_ = W((0.15 * s, -0.12, 1.04)); b_ = W((0.06 * s, -0.16, 0.9))
        pts = [a_ + (b_ - a_) * (k / 8) + V((0.008 * math.sin(k * 1.7), 0, 0)) for k in range(9)]
        out.append({"pts": [px(p) for p in pts], "on": ["core", "ab"]})
    json.dump(out, open(os.environ["VEINS"], "w"))
