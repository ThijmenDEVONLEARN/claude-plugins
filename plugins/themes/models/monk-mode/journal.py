# Open journal on a low table seen 3/4 from above, with a pen lying across it.
# Pages bend up from the spine; a candle from the right rakes across them.
import math
RES = (640, 420)
SAMPLES = 16

paper = h.mat("paper", (0.55, 0.46, 0.36), rough=0.7)
cover = h.mat("cover", (0.06, 0.04, 0.03), rough=0.5)
pen = h.mat("pen", (0.02, 0.02, 0.02), rough=0.15, spec=0.9, coat=0.8)

def page(side):
    # a bent page: grid with z lifted near the spine
    verts, faces, n, m = [], [], 12, 6
    for i in range(n + 1):
        u = i / n
        x = side * u * 0.42
        z = 0.045 * math.sin(math.pi * min(u * 1.6, 1.0) ** 0.6) * (1 - 0.6 * u) + 0.01 * u  # rises from the spine, falls to the edge
        for j in range(m + 1):
            verts.append((x, (j / m - 0.5) * 0.6, z))
    for i in range(n):
        for j in range(m):
            a = i * (m + 1) + j
            faces.append((a, a + m + 1, a + m + 2, a + 1) if side > 0 else (a, a + 1, a + m + 2, a + m + 1))
    me = bpy.data.meshes.new("page")
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new("page", me)
    bpy.context.scene.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    return h.assign(ob, paper)

page(1); page(-1)
h.assign(h.prim("cube", (0, 0, -0.008), (0.45, 0.32, 0.008)), cover)
p = h.assign(h.prim("cylinder", (0.12, -0.05, 0.05), (0.009, 0.009, 0.2), (0, 90, 28)), pen)
h.assign(h.prim("cone", (0.12 + 0.2 * math.cos(math.radians(28)) + 0.015, -0.05 + 0.2 * math.sin(math.radians(28)) + 0.008, 0.05),
                (0.009, 0.009, 0.025), (0, 90, 28)), pen)
h.light("POINT", (1.1, 0.2, 0.45), energy=120, color=(1, 0.55, 0.25), name="candle")
h.light("AREA", (-1, -1.5, 1.5), (0, 0, 0), energy=6, color=(0.6, 0.65, 0.8), size=3, name="fill")
h.camera((-0.25, -1.25, 1.05), (0, 0, 0), lens=50, name="top")
