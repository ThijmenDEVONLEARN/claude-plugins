# Man in a suit seen from behind, hands in pockets, backlit by a dawn window.
# Run: $PY tools/render.py man.py --out r   (h = blhelp, bpy preloaded)
# Figure faces -Y (toward the window); the camera stands behind him at +Y.
RES = (420, 760)
SAMPLES = 12

def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

suit = h.mat("suit", (0.012, 0.013, 0.016), rough=0.35, spec=0.7, coat=0.3)
hair = h.mat("hair", (0.01, 0.008, 0.006), rough=0.4, spec=0.6)

parts = [
    # jacket: broad shoulders, tapered back, flare over the hips
    ("jacket", [E((0, 0, 1.32), 0.2, (1.3, 0.7, 1.05)),
                E((0, 0, 1.07), 0.17, (1.12, 0.66, 1.0)),
                E((0, 0, 0.9), 0.16, (1.12, 0.68, 0.9)),
                E((0, 0.0, 0.8), 0.15, (1.15, 0.66, 0.45)),
                E((0.19, 0.0, 1.44), 0.085, (1.5, 0.9, 0.6), (0, -14, 0)),
                E((-0.19, 0.0, 1.44), 0.085, (1.5, 0.9, 0.6), (0, 14, 0)),
                E((0, 0.0, 1.5), 0.08, (1.4, 1.0, 0.8))], None),
    ("neck", [E((0, 0.01, 1.56), 0.068, (1.0, 1.0, 1.2))], None),
    ("head", [E((0, 0.0, 1.68), 0.108, (0.86, 1.0, 1.1)),
              E((0, 0.01, 1.745), 0.085, (0.95, 1.0, 0.6)),
              E((0.095, 0.0, 1.67), 0.02, (0.5, 1.0, 1.4)),
              E((-0.095, 0.0, 1.67), 0.02, (0.5, 1.0, 1.4))], None),
    ("legL", [E((0.1, 0, 0.6), 0.095, (1.0, 1.0, 2.4)),
              E((0.1, 0, 0.24), 0.08, (1.0, 1.0, 2.7)),
              E((0.105, -0.06, 0.03), 0.055, (0.95, 2.2, 0.6))], None),
    ("legR", [E((-0.1, 0, 0.6), 0.095, (1.0, 1.0, 2.4)),
              E((-0.1, 0, 0.24), 0.08, (1.0, 1.0, 2.7)),
              E((-0.105, -0.06, 0.03), 0.055, (0.95, 2.2, 0.6))], None),
]
for name, blobs, _ in parts:
    ob = h.metaballs(blobs, name)
    h.assign(ob, hair if name == "head" else suit)
# sleeves: shoulder, elbow (out from the body), wrist going forward into the pocket
for x in (1, -1):
    arm = h.skin_skeleton([(0.27 * x, 0.0, 1.43), (0.33 * x, 0.02, 1.13), (0.24 * x, -0.09, 0.9)],
                          [(0, 1), (1, 2)], [0.075, 0.06, 0.05], name=f"arm{x}")
    h.assign(arm, suit)
# collar line: a thin ring at the jacket neck so the rim catches it
c = h.prim("torus", (0, 0.0, 1.53), (0.08, 0.075, 0.03), name="collar")
h.assign(c, suit)

# dawn window in front of him (-Y): strong warm gold rims from both front sides
w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
gold = (1.0, 0.62, 0.22)
h.light("AREA", (1.5, -1.5, 1.9), (0, 0, 1.2), 2200, gold, 0.8, "rimR")
h.light("AREA", (-1.5, -1.5, 1.6), (0, 0, 1.1), 1800, gold, 0.8, "rimL")
h.light("AREA", (0, -0.8, 2.8), (0, 0, 1.6), 800, (1, 0.8, 0.5), 0.6, "top")
h.light("AREA", (0, 4, 1.4), (0, 0, 1.0), 25, (0.5, 0.6, 0.8), 4, "room")
h.camera((0, 4.2, 1.0), (0, 0, 0.93), lens=75, name="man")
