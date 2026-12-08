# CHAD: original caricature archetype (no likeness), head + neck + torso as one signed
# distance field (numpy), meshed with surface nets. SDF planes keep the jaw, brow and abs
# crisp where metaballs/rings go soft. Units ~ metres, face looks along -Y, head centre
# at z=0, +X = figure's left. The figure turns; lights and camera stay.
# Run: VIEW=q|p|t $PY tools/render.py head.py --out r --samples 24   (h = blhelp, bpy preloaded)
#   q = 3/4 head and shoulders facing left (scenes 1, 3, 5), p = profile facing left (scene 2),
#   t = marble torso, jaw underside to a cut waist on a plinth (scene 4; torso.py sets VIEW=t).
import os, math, bmesh
import numpy as np
from mathutils import Matrix

VIEW = os.environ.get("VIEW", "q")
A = lambda *v: np.array(v, np.float32)


def ell(p, c, r):
    q = (p - c) / r
    k0 = np.linalg.norm(q, axis=1)
    k1 = np.linalg.norm(q / r, axis=1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)


def cap(p, a, b, r):
    a, b = A(*a), A(*b)
    pa, ba = p - a, b - a
    t = np.clip(pa @ ba / (ba @ ba), 0, 1)
    return np.linalg.norm(pa - t[:, None] * ba, axis=1) - r


def box(p, c, b, r):
    q = np.abs(p - A(*c)) - (A(*b) - r)
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r


def smin(a, b, k):
    hh = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * hh - k * hh * (1 - hh)


def smax(a, b, k):
    return -smin(-a, -b, k)


def plane3(p, a, b, c, inside):
    a, b, c, inside = map(lambda v: np.array(v, np.float32), (a, b, c, inside))
    n = np.cross(b - a, c - a)
    n /= np.linalg.norm(n)
    if n @ (inside - a) > 0:
        n = -n
    return (p - a) @ n


G = (0.100, 0.026, -0.078)   # gonion under the ear: jaw flares wider than the cheekbones
C = (0.032, -0.098, -0.113)  # chin corner
RT = (0.070, 0.032, 0.004)  # top of ramus under the ear


TILT = math.radians(2)   # chin a touch up
PIV = A(0, 0.03, -0.08)


def tilt(p):
    q = p - PIV
    c, s_ = math.cos(TILT), math.sin(TILT)
    return np.stack([q[:, 0], q[:, 1] * c - q[:, 2] * s_, q[:, 1] * s_ + q[:, 2] * c], 1) + PIV


def hair(p):
    """Short dark hair mass with a side part (unmirrored: the part sits on the figure's left)."""
    t = tilt(p)
    x, y, z = t[:, 0], t[:, 1], t[:, 2]
    hd = ell(t, A(0, 0.018, 0.035), A(0.078, 0.1, 0.092)) - 0.0045                # skull + short crop
    hd = smin(hd, ell(t, A(-0.016, 0.0, 0.106), A(0.05, 0.062, 0.026)), 0.02)       # swept to one side
    front = 0.066 - z                                                             # forehead line
    side = np.maximum(-0.056 - y, 0.024 - 0.55 * np.maximum(y - 0.02, 0) - z)      # temples, back
    hd = smax(hd, np.minimum(front, side), 0.002)                                 # square temple corner
    hd = hd - 0.0011 * np.sin((x - 0.03) * 380 - 25 * np.maximum(z - 0.06, 0))     # combed strands, read as sheen streaks
    return smax(hd, -cap(t, (0.03, -0.11, 0.122), (0.03, 0.07, 0.128), 0.0045), 0.002)  # side part


def head(p):
    m = tilt(p)
    m[:, 0] = np.abs(m[:, 0])
    z = m[:, 2]
    # round skull, face mass, muzzle
    d = ell(m, A(0, 0.018, 0.035), A(0.078, 0.1, 0.092))
    d = smin(d, ell(m, A(0, -0.03, -0.02), A(0.082, 0.064, 0.07)), 0.02)
    d = smin(d, ell(m, A(0, -0.068, -0.05), A(0.038, 0.04, 0.03)), 0.012)
    # curved brow ridge over each eye, high cheekbones, small hollow under them
    for a, b in (((0.004, -0.099, 0.02), (0.028, -0.101, 0.025)), ((0.028, -0.101, 0.025), (0.056, -0.08, 0.017))):
        d = smin(d, cap(m, a, b, 0.0115), 0.012)
    d = smin(d, ell(m, A(0.066, -0.048, -0.006), A(0.02, 0.032, 0.013)), 0.012)
    d = smax(d, -ell(m, A(0.079, -0.042, -0.04), A(0.01, 0.02, 0.012)), 0.01)
    # jaw: a convex block of planes, wide square gonial angle, short square chin
    jaw = np.maximum.reduce([
        plane3(m, G, C, RT, (0, -0.03, -0.06)),
        plane3(m, G, C, (0, -0.102, -0.117), (0, -0.03, -0.05)),
        plane3(m, C, (0, -0.106, -0.115), (0, -0.106, -0.07), (0, -0.03, -0.08)),
        (m - A(*G)) @ A(0, 0.97, -0.24),
        z + 0.0])
    d = smin(d, jaw - 0.003, 0.035)
    d = smax(d, -ell(m, A(0, -0.109, -0.1), A(0.0035, 0.008, 0.011)), 0.003)       # cleft
    # deep-set eyes: socket, ball, upper lid
    d = smax(d, -ell(m, A(0.031, -0.094, 0.0), A(0.019, 0.022, 0.011)), 0.004)
    d = np.minimum(d, ell(m, A(0.031, -0.074, 0.002), A(0.0125, 0.0125, 0.0125)))
    d = smin(d, ell(m, A(0.031, -0.085, 0.008), A(0.015, 0.006, 0.004)), 0.002)
    # straight nose: bridge, tip, flat underside
    nose = cap(m, (0, -0.103, 0.006), (0, -0.128, -0.025), 0.0085)
    nose = smin(nose, ell(m, A(0, -0.114, -0.031), A(0.017, 0.012, 0.008)), 0.006)
    nose = np.maximum(nose, -(z + 0.037))
    d = smin(d, nose, 0.005)
    # lips and a cut mouth line
    d = smin(d, ell(m, A(0, -0.104, -0.047), A(0.022, 0.011, 0.0065)), 0.004)
    d = smin(d, ell(m, A(0, -0.103, -0.058), A(0.02, 0.011, 0.0065)), 0.004)
    d = smax(d, -ell(m, A(0, -0.112, -0.0525), A(0.025, 0.014, 0.0012)), 0.001)
    # ears with a hollow
    ear = ell(m, A(0.084, 0.045, -0.012), A(0.011, 0.016, 0.028))
    ear = smax(ear, -ell(m, A(0.094, 0.043, -0.015), A(0.005, 0.009, 0.015)), 0.004)
    return smin(d, ear, 0.004)


def figure(p, torso=False):
    d = np.minimum(head(p), hair(p))
    # thick neck (a touch narrower than the jaw so the gonial angle stays separate)
    m = p.copy()
    m[:, 0] = np.abs(p[:, 0])
    x, y, z = m[:, 0], m[:, 1], m[:, 2]
    neck = smax(ell(m * A(1, 1, 0), A(0, 0.02, 0), A(0.072, 0.062, 1)), z + 0.03, 0.03)
    neck = smin(neck, cap(m, (0.058, 0.035, -0.07), (0.018, -0.03, -0.2), 0.015), 0.02)  # sternomastoid
    d = smin(d, neck, 0.008)
    # traps like a roof, delts, arms broken off like an antique torso
    body = cap(m, (0.0, 0.05, -0.15), (0.19, 0.035, -0.25), 0.035)
    body = smin(body, ell(m, A(0, 0.025, -0.42), A(0.175, 0.115, 0.2)), 0.03)         # ribcage
    body = smin(body, ell(m, A(0, 0.005, -0.6), A(0.138, 0.088, 0.2)), 0.03)          # abdomen
    body = smin(body, ell(m, A(0.13, 0.045, -0.41), A(0.07, 0.065, 0.13)), 0.02)      # lats
    delt = ell(m, A(0.235, 0.0, -0.29), A(0.072, 0.082, 0.085))
    arm = np.maximum(cap(m, (0.25, 0.01, -0.3), (0.275, 0.02, -0.6), 0.064), -(z + 0.37 - 0.5 * (x - 0.25)))
    body = smin(body, np.maximum(smin(delt, arm, 0.01), x - 0.262), 0.02)  # arms broken off at the shoulder
    # pec plates with a flat lower edge meeting on a sternum line
    pec = ell(m, A(0.08, -0.046, -0.33), A(0.11, 0.042, 0.1))
    pec = smax(pec, -(z + 0.395 - 0.3 * x), 0.004)
    body = smin(body, pec, 0.012)
    body = smax(body, -cap(m, (0, -0.15, -0.27), (0, -0.15, -0.40), 0.007), 0.004)
    body = smin(body, cap(m, (0.016, -0.058, -0.235), (0.165, -0.025, -0.255), 0.008), 0.012)  # clavicle
    # 2x4 abs as rounded blocks, obliques, serratus
    for zz, yy, w in ((-0.448, -0.086, 0.03), (-0.513, -0.083, 0.029), (-0.578, -0.08, 0.028), (-0.643, -0.075, 0.027)):
        body = smin(body, box(m, (0.035, yy, zz), (w, 0.014, 0.027), 0.009), 0.003)
    body = smax(body, -box(m, (0, -0.1, -0.55), (0.0035, 0.03, 0.13), 0.002), 0.002)  # linea alba
    body = smin(body, ell(m, A(0.105, -0.025, -0.6), A(0.036, 0.05, 0.1)), 0.02)
    d = smin(d, body, 0.03)
    if torso:  # cut flat at the waist, set on a plinth
        d = np.maximum(d, -(z + 0.715))
        d = np.minimum(d, box(p, (0, 0.01, -0.77), (0.19, 0.14, 0.045), 0.004))
    return d


def surface_nets(F, org, st):
    """Naive surface nets: one vertex per sign-changing cell, one quad per crossed edge."""
    s = F < 0
    nx, ny, nz = F.shape
    O = np.array([(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)], np.float32)
    c = np.stack([F[i:nx - 1 + i, j:ny - 1 + j, k:nz - 1 + k] for i, j, k in O.astype(int)], -1)
    ins = c < 0
    act = ins.any(-1) & ~ins.all(-1)
    cv = c[act]
    acc = np.zeros((len(cv), 3), np.float32)
    cnt = np.zeros(len(cv), np.float32)
    for a in range(8):
        for b in range(a + 1, 8):
            if np.abs(O[a] - O[b]).sum() != 1:
                continue
            fa, fb = cv[:, a], cv[:, b]
            mk = (fa < 0) != (fb < 0)
            t = np.where(mk, fa / np.where(mk, fa - fb, 1), 0)
            acc += mk[:, None] * (O[a] + t[:, None] * (O[b] - O[a]))
            cnt += mk
    verts = (np.argwhere(act) + acc / cnt[:, None]) * st + org
    vid = -np.ones(act.shape, np.int64)
    vid[act] = np.arange(len(cv))
    faces = []
    for ax in range(3):
        sl0 = [slice(None)] * 3
        sl1 = [slice(None)] * 3
        sl0[ax], sl1[ax] = slice(0, -1), slice(1, None)
        e = s[tuple(sl0)] != s[tuple(sl1)]
        o1, o2 = [a for a in range(3) if a != ax]
        idx = np.argwhere(e)
        idx = idx[(idx[:, o1] > 0) & (idx[:, o2] > 0) & (idx[:, o1] < F.shape[o1] - 1) & (idx[:, o2] < F.shape[o2] - 1)]
        q = []
        for d1, d2 in ((1, 1), (0, 1), (0, 0), (1, 0)):
            c_ = idx.copy()
            c_[:, o1] -= d1
            c_[:, o2] -= d2
            q.append(vid[c_[:, 0], c_[:, 1], c_[:, 2]])
        q = np.stack(q, 1)
        flip = s[idx[:, 0], idx[:, 1], idx[:, 2]]
        q[flip] = q[flip][:, ::-1]
        faces.append(q)
    return verts, np.concatenate(faces)


torso = VIEW == "t"
lo, hi, st = ((A(-0.34, -0.2, -0.83), A(0.34, 0.2, 0.17), 0.004) if torso else
              (A(-0.34, -0.17, -0.42), A(0.34, 0.2, 0.17), 0.002))
axes = [np.arange(lo[i], hi[i], st, dtype=np.float32) for i in range(3)]
Y, Zg = np.meshgrid(axes[1], axes[2], indexing="ij")
F = np.empty([len(a) for a in axes], np.float32)
for i, xv in enumerate(axes[0]):                # one x slab at a time keeps memory small
    P = np.stack([np.full(Y.size, xv, np.float32), Y.ravel(), Zg.ravel()], 1)
    F[i] = np.maximum(figure(P, torso), (lo[2] + 2 * st) - P[:, 2]).reshape(Y.shape)  # closed bottom
V, Fc = surface_nets(F, lo, st)

me = bpy.data.meshes.new("chad")
me.from_pydata(V.tolist(), [], Fc.tolist())
bm = bmesh.new()
bm.from_mesh(me)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
for _ in range(2):
    bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
# material per vertex: hair where the hair mass is the outer surface, stubble on the jaw band
bm.verts.ensure_lookup_table()
VC = np.array([v.co[:] for v in bm.verts], np.float32)
hd, fd = hair(VC), head(VC)
tz = tilt(VC)
on_hair = hd <= fd + 0.0005
stub = (~on_hair & (np.abs(fd) < 0.003) & (tz[:, 2] < -0.08) & (tz[:, 2] > -0.125)
        & (np.abs(tz[:, 0]) > 0.026) & (tz[:, 1] < 0.04))
bm.to_mesh(me)
bm.free()
ob = bpy.data.objects.new("chad", me)
bpy.context.scene.collection.objects.link(ob)
stone = h.mat("stone", (0.62, 0.6, 0.57) if torso else (0.5, 0.49, 0.47), rough=0.42, spec=0.55)
hairm = h.mat("crop", (0.02, 0.02, 0.019), rough=0.5, spec=0.4)
stubm = h.mat("stubble", (0.26, 0.255, 0.25), rough=0.7, spec=0.3)
for mt in (stone, hairm, stubm):
    me.materials.append(mt)
for f in me.polygons:
    f.use_smooth = True
    vs = list(f.vertices)
    if not torso and on_hair[vs].sum() >= 3:
        f.material_index = 1
    elif not torso and stub[vs].sum() >= 3:
        f.material_index = 2

rot = {"q": -35, "p": -90, "t": -28}[VIEW]
ob.matrix_world = Matrix.Rotation(math.radians(rot), 4, "Z")

w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)


def sun(direction, strength, name, angle=1.5):
    ld = bpy.data.lights.new(name, "SUN")
    ld.energy, ld.angle = strength, math.radians(angle)
    o = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(o)
    o.location = direction
    h.aim(o, (0, 0, 0))
    return o


# classic B&W hard key from the upper side in front of the face; jaw edge and cheekbone catch it
if VIEW == "p":
    sun((-0.7, 1.0, 0.4), 4.0, "key")         # grazes from just behind the face plane: brow, nose, lips, chin edges
    sun((0.3, 1.0, 0.35), 1.6, "rim")
    sun((0.1, 1.0, -0.75), 3.0, "jawrim")      # from below: lights the jaw line and under the chin
else:
    k = h.light("SPOT", (-1.9, -1.3, 2.3), (0, 0, -0.02), 900, size=0.03, name="key")
    k.data.spot_size, k.data.spot_blend = math.radians(10), 0.5   # pool on the head, chest falls off
    sun((1.0, 0.9, 0.45), 1.4, "rim")          # edge on the back of the jaw, neck and shoulder
    sun((0.8, -1.0, -0.1), 0.2, "fill")       # keeps the shadow side one tone above black
if torso:
    sun((-1.2, -0.8, 0.9), 3.6, "tkey")
    h.camera((0, -3, -0.46), (0, 0, -0.46), name="t", ortho=0.75)
    RES = (600, 800)
elif VIEW == "p":
    h.camera((0.0, -3, -0.025), (0.0, 0, -0.025), name="p", ortho=0.39)
    RES = (560, 720)
else:
    h.camera((0.0, -3, -0.09), (0.0, 0, -0.09), name="q", ortho=0.5)
    RES = (600, 760)
