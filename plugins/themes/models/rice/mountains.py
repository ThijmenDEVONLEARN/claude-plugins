# Low-poly pastel mountain range for the rice wallpaper: 3 depth layers, one camera each.
# Run: $PY tools/render.py models/rice/mountains.py --out r --samples 16
# Each ridge is a jittered triangulated grid, flat shaded, lit by a warm sun from the
# upper left (the moon side) so every facet gets its own tone; trace.py quantizes them.
import random
import bmesh

def ridge(name, ox, peaks, seed, nx=34, ny=7, depth=3.0):
    rnd = random.Random(seed)
    bm = bmesh.new()
    vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = -8 + 16 * i / nx + (rnd.uniform(-.18, .18) if 0 < i < nx else 0)
            y = depth * j / ny
            hx = max(hgt * max(0, 1 - abs(x - px) / w) ** 1.2 for px, hgt, w in peaks)
            prof = 1 - abs(y - depth * .45) / (depth * .55)  # ridge line a bit behind the front
            z = max(0, hx * max(prof, 0) + rnd.uniform(-.12, .12) * hx * (0 < j < ny))
            row.append(bm.verts.new((x + ox, y, z)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            a, b, c, d = vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]
            if (i + j) % 2:
                bm.faces.new((a, b, c)); bm.faces.new((a, c, d))
            else:
                bm.faces.new((a, b, d)); bm.faces.new((b, c, d))
    # skirt down to z=-1 along the front so the silhouette has a solid base
    for i in range(nx):
        a, b = vs[0][i], vs[0][i + 1]
        a2 = bm.verts.new((a.co.x, a.co.y, -1)); b2 = bm.verts.new((b.co.x, b.co.y, -1))
        bm.faces.new((a, a2, b2, b))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = False
    return ob

m = h.mat("rock", (0.6, 0.55, 0.75), rough=0.9, spec=0.1)
#            name    x offset  peaks (x, height, half width)                           seed
for n, ox, pk, sd in [("far", 0, [(-5, 2.2, 3.5), (-1.5, 1.6, 2.5), (2.5, 2.6, 3.5), (6.5, 1.9, 3)], 1),
                      ("mid", 30, [(-6.5, 1.9, 3), (-3, 1.3, 2.5), (4, 1.6, 2.8), (7.2, 2.3, 2.6)], 2),
                      ("near", 60, [(-7, 1.5, 3.2), (-4.2, 0.9, 2.2), (5.5, 1.1, 2.6), (7.6, 1.6, 2.0)], 3)]:
    h.assign(ridge(n, ox, pk, sd), m)
    h.camera((ox, -20, 1.6), (ox, 0, 1.6), name=n, ortho=16)

sun = h.light("SUN", (-5, -6, 8), (2, 2, 0), energy=4, color=(1, 0.9, 0.8))
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.25, 0.22, 0.4, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
RES = (1600, 400)
SAMPLES = 16
