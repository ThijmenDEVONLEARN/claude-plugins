# Two palm trees (straight and curved trunk), silhouette only: traced as one tone + a rim line.
# Run: $PY tools/render.py palms.py --out r   -> palmA.png, palmB.png
import math
from mathutils import Vector

dark = h.mat("palm", (0.05, 0.02, 0.1), rough=0.8)


def palm(x0, lean, height, fronds, seed):
    # trunk: a skin tube along a bent line, ringed (wider every few verts)
    n = 14
    verts, radii = [], []
    for i in range(n + 1):
        s = i / n
        verts.append((x0 + lean * s * s, 0, height * s))
        radii.append(0.07 * (1.25 - 0.45 * s) * (1.12 if i % 2 else 1.0))
    t = h.skin_skeleton(verts, [(i, i + 1) for i in range(n)], radii, "trunk%d" % seed, subdiv=1)
    h.assign(t, dark)
    crown = Vector(verts[-1])
    for k in range(fronds):
        phi = 2 * math.pi * (k + 0.3 * seed) / fronds
        L = 1.15 + 0.25 * ((k * 7 + seed) % 3) / 2
        out = Vector((math.cos(phi), 0.45 * math.sin(phi), 0))
        lift = 0.3 + 0.25 * ((k + seed) % 2) + 0.5 * abs(math.sin(phi))
        V, F = [], []
        prev = crown
        for j in range(1, 37):
            s = j / 36
            p = crown + out * (L * s) + Vector((0, 0, L * (lift * s - 1.25 * s * s)))
            along = (p - prev).normalized()
            nrm = along.cross(Vector((0, 1, 0))).normalized()     # in the picture plane
            wq = 0.035 * (1.2 - 0.8 * s)
            i0 = len(V)                                          # rachis: one quad per step
            V += [prev + nrm * wq, prev - nrm * wq, p - nrm * wq, p + nrm * wq]
            F.append((i0, i0 + 1, i0 + 2, i0 + 3))
            if s > 0.08 and j % 2 == 0:
                side = along.cross(Vector((0, 0, 1)))
                side = side.normalized() if side.length > 1e-3 else Vector((0, 1, 0))
                ll = 0.42 * math.sin(math.pi * min(1, s * 1.05)) + 0.07   # leaflets longest mid-frond
                for sg in (1, -1):
                    d = (side * sg * 0.75 + nrm * sg * 0.5 + Vector((0, 0, -0.7)) + along * 0.45).normalized()
                    k0 = len(V)                                  # leaflet: a thin triangle
                    V += [p - along * 0.03, p + along * 0.03, p + d * ll]
                    F.append((k0, k0 + 1, k0 + 2))
            prev = p
        me = bpy.data.meshes.new("frond")
        me.from_pydata([tuple(v) for v in V], [], F)
        ob = bpy.data.objects.new("frond%d_%d" % (seed, k), me)
        bpy.context.scene.collection.objects.link(ob)
        h.assign(ob, dark)
    # coconuts
    h.assign(h.metaballs([(tuple(crown + Vector((0.07 * c, -0.05, -0.1 - 0.03 * (c % 2)))), 0.06) for c in (-1, 0, 1)],
                         "nuts%d" % seed), dark)
    return crown


palm(-3, 0.05, 2.6, 8, 0)
palm(3, 0.75, 2.4, 9, 1)
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.3, 0.3, 0.3, 1)
h.camera((-3, -10, 1.6), (-3, 0, 1.6), name="palmA", ortho=3.6)
h.camera((3.3, -10, 1.6), (3.3, 0, 1.6), name="palmB", ortho=3.6)
RES = (480, 480)
SAMPLES = 8
