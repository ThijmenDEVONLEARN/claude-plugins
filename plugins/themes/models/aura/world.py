# aura: floating rocks (4 broken stones) and the stone plateau he stands on.
# Run: $PY tools/render.py world.py --out r   -> stone0..stone3.png, plateau.png
# Rocks: low-poly broken stones, lit from below only (violet), tops stay dark.
# Each object sits far from the others and has its own orthographic camera.
import math

stone = h.mat("stone", (0.06, 0.055, 0.09), rough=0.7)
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)

ROCKS = [(1.0, (1.3, 1.0, 0.8), 11), (0.8, (1.0, 0.9, 1.1), 23), (0.9, (1.5, 1.1, 0.7), 5), (0.7, (1.1, 1.0, 0.9), 37)]
for i, (r, sc, seed) in enumerate(ROCKS):
    x = i * 10
    ob = h.prim("ico", (x, 0, 0), name=f"rock{i}", smooth=False)
    ob.scale = tuple(r * s for s in sc)
    ob.rotation_euler = (math.radians(seed), math.radians(seed * 2), math.radians(seed * 3))
    tex = bpy.data.textures.new(f"v{i}", "VORONOI")
    tex.noise_scale = 0.6 + 0.05 * i
    d = ob.modifiers.new("disp", "DISPLACE")
    d.texture, d.strength = tex, 0.45
    sub = ob.modifiers.new("sub", "SUBSURF")
    sub.levels = sub.render_levels = 2
    sub.subdivision_type = "SIMPLE"
    dec = ob.modifiers.new("dec", "DECIMATE")
    dec.ratio = 0.12
    # move displace after subdivision so the voronoi cells break the shape
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_move_down(modifier="disp")
    h.assign(ob, stone)
    h.light("AREA", (x, -0.5, -3), (x, 0, 0), 900, (0.55, 0.35, 1.0), 2.0, f"under{i}")
    h.light("AREA", (x - 2, 2, 2), (x, 0, 0), 60, (0.3, 0.4, 1.0), 1.0, f"back{i}")
    h.camera((x, -8, 0.6), (x, 0, 0), name=f"stone{i}", ortho=3.4)

# plateau: a broken slab, seen from the figure's low camera height
bpy.ops.mesh.primitive_cylinder_add(vertices=11, location=(100, 0, -0.3))
slab = bpy.context.active_object
slab.scale = (2.7, 1.3, 0.32)
h.subdivide(slab, 3)
slab.modifiers["sub"].subdivision_type = "SIMPLE"
tex = bpy.data.textures.new("crack", "VORONOI")
tex.noise_scale = 0.7
d = slab.modifiers.new("disp", "DISPLACE")
d.texture, d.strength = tex, 0.4
dec = slab.modifiers.new("dec", "DECIMATE")
dec.ratio = 0.15
h.assign(slab, stone)
h.light("AREA", (100, -1.5, 2.5), (100, 0, 0), 500, (0.6, 0.45, 1.0), 3.0, "glow")
h.light("AREA", (97, 3, 1.5), (100, 0, 0), 300, (0.35, 0.5, 1.0), 2.0, "rimp")
h.camera((100, -8, 1.3), (100, 0, -0.3), lens=50, name="plateau")
RES = (480, 320)
SAMPLES = 12
