# Dawn mountains: four ridgelines from a fractal height function, each an emissive
# strip so the far ones are lighter (mist). One render, traced in 4 tone layers:
# near ridge = darkest. A small temple eave (curved roof on posts) sits on ridge 3.
import math, random
RES = (1600, 620)
SAMPLES = 4
random.seed(47)

def fbm(x, seed, oct=5):
    # ridged noise: sharp peaks, soft valleys
    v, a, f = 0.0, 1.0, 1.0
    for o in range(oct):
        v += a * (1 - abs(math.sin(x * f + seed * 1.7 + o * 2.3))) * (0.6 + 0.4 * math.cos(x * f * 0.37 + seed + o))
        a *= 0.45; f *= 2.2
    return v

def height(x, base, amp, freq, seed, peak):
    return base + amp * (fbm(x * freq, seed) + 1.3 * math.exp(-((x - peak) / (4 + 0.1 * abs(peak))) ** 2))

def ridge(name, y, base, amp, freq, seed, glow, peak, ledge=None):
    n, verts, faces = 300, [], []
    w = 14 + y * 0.7          # wide enough to fill the view at that distance
    for i in range(n + 1):
        x = -w + 2 * w * i / n
        z = height(x, base, amp, freq, seed, peak)
        if ledge:   # a rocky flat-topped outcrop with sloped shoulders to stand on
            d = max(abs(x - ledge[0]) - ledge[1], 0)
            z = max(z, ledge[2] + 0.05 * math.sin(x * 9) - 1.6 * d)
        verts += [(x, y, -20), (x, y, z)]
    for i in range(n):
        a = 2 * i
        faces.append((a, a + 2, a + 3, a + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    h.assign(ob, h.mat(name, (0, 0, 0), emit=(1, 1, 1, glow)))
    return ob

R3 = (3.0, 2.6, 0.12, 3, -16)
ridge("r4", 70, 6.0, 3.6, 0.07, 4, 0.55, 14)   # far, lightest
ridge("r3", 45, *R3[:4], 0.30, R3[4])
ridge("r2", 28, 0.8, 1.9, 0.17, 2, 0.13, 4)
ridge("r1", 15, -1.2, 1.0, 0.25, 1, 0.0, 9, ledge=(7.4, 0.7, 1.1))   # near, black, a ledge at right
# temple eave on top of ridge 3's peak: posts, a hall and a curved roof, same glow as r3
tm = h.mat("tm", (0, 0, 0), emit=(1, 1, 1, 0.22))
x0, y0 = -16.6, 44.0
z0 = height(x0, *R3) - 0.15
for dx in (-0.75, 0.75):
    h.assign(h.prim("cube", (x0 + dx, y0, z0 + 0.45), (0.09, 0.09, 0.5)), tm)
h.assign(h.prim("cube", (x0, y0, z0 + 0.55), (0.6, 0.3, 0.45)), tm)
# roof: a front-facing strip whose eaves sweep down then curl up at the tips
rv, rf, n = [], [], 40
for i in range(n + 1):
    u = -1 + 2 * i / n
    top = z0 + 1.45 - 0.55 * abs(u) ** 0.8 + 0.22 * abs(u) ** 6
    rv += [(x0 + 1.7 * u, y0 - 0.5, top - 0.18 - 0.05 * (1 - abs(u))), (x0 + 1.7 * u, y0 - 0.5, top)]
for i in range(n):
    rf.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
rme = bpy.data.meshes.new("roof")
rme.from_pydata(rv, [], rf)
roof = bpy.data.objects.new("roof", rme)
bpy.context.scene.collection.objects.link(roof)
h.assign(roof, tm)
h.assign(h.prim("cube", (x0, y0, z0 + 1.55), (0.06, 0.06, 0.15)), tm)   # finial
h.camera((0, -8, 1.2), (0, 40, 4.0), lens=32, name="wide")
