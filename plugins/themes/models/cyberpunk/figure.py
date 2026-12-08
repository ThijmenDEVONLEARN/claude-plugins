# Lone figure in a long coat under an 8-rib umbrella, back three-quarters to camera.
# Run: $PY ../../tools/render.py figure.py --out r   (h = blhelp, bpy preloaded)
# Figure faces +Y (away from the camera at -Y), feet at z=0. Cyan rim screen-left,
# magenta rim screen-right, a faint key from above for the umbrella top.
import math

coat = h.mat("coat", (0.02, 0.018, 0.035), rough=0.28, spec=0.7, coat=0.6)   # wet fabric
dark = h.mat("dark", (0.012, 0.01, 0.02), rough=0.45)
umb = h.mat("umb", (0.03, 0.025, 0.05), rough=0.18, spec=0.8, coat=1.0)

# coat: broad shoulders, belted waist, hem flaring open over the legs
body = h.metaballs([
    ((0, 0, 1.40), 0.2, (1.6, 0.7, 0.6)),            # shoulders
    ((0.26, 0, 1.36), 0.09), ((-0.26, 0, 1.36), 0.09),  # shoulder caps
    ((0, 0.01, 1.18), 0.17, (1.15, 0.7, 1.2)),        # back
    ((0, 0.0, 0.95), 0.15, (1.0, 0.75, 1.0)),         # belted waist
    ((0.0, 0.0, 0.66), 0.2, (1.1, 0.85, 1.6)),       # skirt, one long smooth flare
    ((0.03, 0.01, 0.42), 0.2, (1.3, 1.0, 0.45)),      # hem, swung a little to one side
    ((0, 0.03, 1.52), 0.12, (1.5, 1.1, 0.8)),         # raised collar
], "coat", resolution=0.012)
h.assign(body, coat)
belt = h.prim("torus", (0, 0, 0.96), (0.165, 0.12, 0.08), name="belt")
h.assign(belt, dark)
head = h.metaballs([((0, 0.02, 1.68), 0.1, (0.95, 1.0, 1.05)),
                    ((0, 0.05, 1.73), 0.09, (1.05, 1.05, 0.7))], "head", resolution=0.01)  # short hair
h.assign(head, dark)
# legs below the hem, apart, weight on the left leg
LIMB = lambda pts, r, n: h.skin_skeleton(pts, [(i, i + 1) for i in range(len(pts) - 1)], r, n, subdiv=2)
legs = [LIMB([(0.1, 0, 0.5), (0.13, 0.0, 0.04), (0.14, -0.09, 0.0)], [0.065, 0.05, 0.045], "legL"),
        LIMB([(-0.1, 0, 0.5), (-0.17, 0.08, 0.06), (-0.18, -0.01, 0.0)], [0.065, 0.05, 0.045], "legR")]
for o in legs:
    h.assign(o, dark)
# left arm into the pocket, right arm bent up to the umbrella shaft in front of the chest
arms = [LIMB([(0.3, 0, 1.39), (0.32, 0.0, 1.1), (0.22, -0.05, 0.95)], [0.085, 0.075, 0.06], "armL"),
        LIMB([(-0.3, 0, 1.39), (-0.33, -0.06, 1.15), (-0.1, -0.16, 1.28)], [0.085, 0.075, 0.055], "armR")]
for o in arms:
    h.assign(o, coat)

# umbrella on an empty at the hand: tilting the empty tilts shaft and canopy together
piv = bpy.data.objects.new("piv", None)
bpy.context.scene.collection.objects.link(piv)
piv.location = (-0.1, -0.16, 1.28)
shaft = h.prim("cylinder", (0, 0, 0.5), (0.012, 0.012, 0.52), name="shaft")
bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.82, radius2=0.02, depth=0.42, location=(0, 0, 0.86))
can = bpy.context.active_object
sol = can.modifiers.new("sol", "SOLIDIFY")
sol.thickness = 0.012
tip = h.prim("cylinder", (0, 0, 1.08), (0.01, 0.01, 0.05), name="tip")
for o, m in ((shaft, dark), (can, umb), (tip, dark)):
    h.assign(o, m)
    o.parent = piv
piv.rotation_euler = (math.radians(4), math.radians(-9), 0)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.008, 0.03, 1)
CY, MG = (0.05, 0.85, 1.0), (1.0, 0.1, 0.8)
h.light("AREA", (-2.6, 2.4, 1.6), (0, 0, 1.2), 4200, CY, 0.8, "rimC")       # cyan rim, screen-left
h.light("AREA", (-2.2, 2.0, 0.4), (0, 0, 0.5), 2200, CY, 0.6, "rimC2")      # low rim for coat hem
h.light("AREA", (2.6, 2.2, 1.9), (0, 0, 1.4), 3000, MG, 0.8, "rimM")        # magenta rim, screen-right
h.light("AREA", (0.5, -1.0, 4.0), (0, 0, 2.1), 280, (0.7, 0.75, 1.0), 2.0, "top")  # umbrella sheen
h.light("AREA", (0.5, -4, 1.4), (0, 0, 1), 30, (0.3, 0.3, 0.8), 4.0, "fill")
h.camera((0.9, -6.6, 2.6), (0, 0, 1.15), lens=60, name="fig")
RES = (520, 820)
SAMPLES = 24
