# blackpill: the black capsule, macro product shot (scene 3).
# Glossy black, two halves with a seam ridge, a few water drops, one long thin
# softbox above = the cold specular stripe, orange lamp rim from behind-left.
# Run: $PY tools/render.py capsule.py --out r
RES = (900, 420)
SAMPLES = 32

black = h.mat("capsule", (0.004, 0.004, 0.005), rough=0.08, spec=0.7, coat=1.0)
glass = h.mat("drop", (0.9, 0.95, 1.0), rough=0.02, spec=0.9)
glass.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1.0

L, R = 0.8, 0.34   # half length of the straight part, radius (axis along X)
for s, name in ((1, "capA"), (-1, "capB")):
    half = h.prim("cylinder", (s * L / 2, 0, R), (R, R, L / 2), rot=(0, 90, 0), name=name)
    cap = h.prim("sphere", (s * L, 0, R), (R, R, R), name=name + "end")
    for o in (half, cap):
        h.assign(o, black)
# seam: one half slightly wider with a lip, like a real two-part shell
bpy.ops.mesh.primitive_torus_add(location=(0.02, 0, R), rotation=(0, 1.5708, 0), major_radius=R + 0.004,
                                 minor_radius=0.006, major_segments=64)
lip = bpy.context.active_object
h.assign(lip, black)
for x, y, r in ((-0.35, -0.12, 0.035), (0.25, -0.18, 0.025), (0.55, -0.05, 0.02), (-0.7, -0.08, 0.02)):
    z = R + (R * R - y * y) ** 0.5
    d = h.prim("sphere", (x, y, z + r * 0.4), (r, r, r * 0.7), name="drop")
    h.assign(d, glass)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.012, 0.016, 1)
# long thin cold softbox above, parallel to the capsule = the stripe
st = h.light("AREA", (0, -0.5, 2.2), (0, 0, R), energy=900, color=(0.88, 0.93, 1.0), name="stripe")
st.data.shape = "RECTANGLE"
st.data.size, st.data.size_y = 3.2, 0.08
h.light("AREA", (-2.2, 1.6, 0.9), (0, 0, R), energy=1100, color=(1, 0.55, 0.18), size=0.8, name="lamp")
h.light("AREA", (2.0, 1.4, 0.4), (0, 0, R), energy=150, color=(1, 0.6, 0.25), size=0.5, name="lamp2")

h.camera((1.3, -4.8, 1.8), (0, 0, R), lens=45, name="macro")
