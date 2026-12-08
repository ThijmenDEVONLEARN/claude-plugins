# "Locked In" S4: the timer. Hourglass with matte caps and three posts, glass seen only as
# Fresnel edges, amber-glowing sand. Rendered in parts so CSS can move the sand:
#   PART=frame|glass|top|bottom|stream $PY ../../tools/render.py hourglass.py --out r-<part>
# (every part uses the same camera, so the traced layers stack in register)
import math
import os

import bmesh

CYAN = (0.37, 0.89, 0.9)
AMBER = (1.0, 0.62, 0.2)
PART = os.environ.get("PART", "frame")


def lathe(profile, name, seg=48):
    """Revolve (r, z) points around Z into a closed smooth mesh."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z))
                      for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((a[i], a[j], b[j], b[i]))
    for ring in (rings[0], rings[-1]):
        if len(set(v.co.to_tuple() for v in ring)) > 1:
            bm.faces.new(ring)
    bm.normal_update()
    bm.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def bulb(z):
    """Glass radius at height z: two bulbs meeting at a narrow neck at z=.15."""
    t = abs(z - 0.15) / 0.13
    return 0.006 + 0.054 * math.sin(math.pi * min(t, 1) ** 0.85) ** 0.9 + (0.026 if t > 0.92 else 0) * (t - 0.92) / 0.08


ZS = [0.02 + 0.26 * i / 60 for i in range(61)]
objs = {}
if PART == "frame":
    m = h.mat("wood", (0.012, 0.02, 0.022), rough=0.3, spec=0.8, coat=0.6)
    for z in (0.009, 0.291):
        cap = h.prim("cylinder", (0, 0, z), (0.088, 0.088, 0.011), name="cap")
        bv = cap.modifiers.new("bev", "BEVEL")
        bv.width, bv.segments = 0.006, 3
        h.assign(cap, m)
    for a in (60, 180, 300):  # no post in front of the sand stream
        x, y = 0.074 * math.cos(math.radians(a)), 0.074 * math.sin(math.radians(a))
        h.assign(h.prim("cylinder", (x, y, 0.15), (0.0055, 0.0055, 0.131), name="post"), m)
elif PART == "glass":
    g = lathe([(bulb(z), z) for z in ZS], "glass")
    gm = bpy.data.materials.new("fresnel")
    gm.use_nodes = True
    nt = gm.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 2.5
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.62, 0.91, 0.91, 1)
    em.inputs["Strength"].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    nt.links.new(pw.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    h.assign(g, gm)
else:
    sand = h.mat("sand", (0.6, 0.35, 0.1), rough=0.8, emit=(*AMBER, 1.2))
    if PART == "top":   # what is left above: a band under the neck's upper bulb, dipped in the middle
        prof = [(0.0, 0.153)] + [(bulb(z) - 0.002, z) for z in ZS if 0.155 <= z <= 0.2] + [(0.0, 0.19)]
        h.assign(lathe(prof, "top"), sand)
    elif PART == "bottom":   # a pile with a cone on top
        prof = [(0.0, 0.022)] + [(bulb(z) - 0.002, z) for z in ZS if 0.022 <= z <= 0.07] + [(0.0, 0.098)]
        h.assign(lathe(prof, "bottom"), sand)
    else:
        h.assign(h.prim("cylinder", (0, 0, 0.12), (0.0016, 0.0016, 0.033), name="stream"), sand)

# cold monitor key from the left, warm amber behind the sand, black world
h.light("AREA", (-0.6, -0.5, 0.2), (0, 0, 0.15), energy=40, color=CYAN, size=0.4, name="mon")
h.light("AREA", (0.5, 0.3, 0.3), (0, 0, 0.15), energy=8, color=CYAN, size=0.3, name="rim")
h.light("POINT", (0, 0.15, 0.08), (0, 0, 0), energy=3, color=AMBER, size=0.03, name="amber")
h.camera((0, -1.05, 0.06), (0, 0, 0.15), lens=50, name="hg")
RES = (300, 400)
SAMPLES = 16
