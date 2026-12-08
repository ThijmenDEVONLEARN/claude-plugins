# Seated monk in side profile, facing +X (image right), cross-legged, straight back,
# hands in lap, robe with a draped fold over the near shoulder. Lit by a warm candle
# from the right so the trace keeps one ember rim. Camera from -Y.
RES = (560, 640)
SAMPLES = 24

def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

robe = h.mat("robe", (0.10, 0.075, 0.06), rough=0.55, spec=0.4)
skin = h.mat("skin", (0.32, 0.2, 0.14), rough=0.35, spec=0.6, coat=0.3)

parts = [
    # crossed legs under the robe: one wide low mass, knees forward
    ("legs", [E((0.08, 0, 0.13), 0.30, (1.3, 1.4, 0.5)),
              E((0.36, -0.14, 0.14), 0.12, (1.1, 1.2, 0.95)),      # near knee
              E((0.30, 0.16, 0.13), 0.11, (1.1, 1.2, 0.9)),        # far knee
              E((-0.16, 0, 0.14), 0.21, (1.0, 1.3, 0.7))], robe),
    ("torso", [E((-0.06, 0, 0.32), 0.22, (1.05, 1.2, 0.85)),
               E((-0.05, 0, 0.56), 0.18, (0.85, 1.15, 1.35)),
               E((-0.04, 0, 0.78), 0.15, (0.9, 1.6, 0.55))], robe),
    # sleeve: shoulder -> elbow at the side -> forearm forward into the lap
    ("arm", [E((-0.02, -0.22, 0.72), 0.085),
             E((0.00, -0.25, 0.55), 0.095, (1.0, 1.0, 1.5), (0, 8, 0)),
             E((0.08, -0.22, 0.40), 0.09),
             E((0.18, -0.12, 0.33), 0.08, (1.6, 1.0, 0.8))], robe),
    ("hands", [E((0.27, -0.04, 0.33), 0.055, (1.3, 1.2, 0.7))], skin),
    # drape: a diagonal fold from the near shoulder down across the chest
    ("drape", [E((0.02, -0.12, 0.70), 0.07, (0.7, 0.5, 2.6), (0, -35, 0)),
               E((0.10, -0.12, 0.52), 0.06, (0.7, 0.5, 2.2), (0, -40, 0))], robe),
    ("neck", [E((0.0, 0, 0.90), 0.075, (1.1, 1, 1.3))], skin),
    ("head", [E((0.02, 0, 1.03), 0.11, (1.05, 0.92, 1.0)),
              E((0.10, 0, 0.96), 0.045, (1.0, 0.85, 1.0)),   # jaw, chin tucked
              E((0.135, 0, 1.005), 0.02, (0.9, 0.7, 1.3)),   # nose
              E((-0.01, -0.105, 1.02), 0.022, (0.5, 0.5, 1.2))], skin),  # ear
]
for name, blobs, m in parts:
    h.assign(h.metaballs(blobs, name), m)

# candle key from the right/behind, a warm rim, a faint cool fill from camera side
h.light("POINT", (1.4, 0.3, 0.55), energy=300, color=(1, 0.55, 0.22), size=0.05, name="candle")
h.light("AREA", (0.9, 1.4, 1.4), (0, 0, 0.7), energy=260, color=(1, 0.45, 0.15), size=0.4, name="rim")
h.light("AREA", (-1.5, -3, 1.2), (0, 0, 0.6), energy=10, color=(0.6, 0.65, 0.8), size=3, name="fill")
h.camera((0.08, -4.2, 0.6), (0.08, 0, 0.56), lens=90, name="side")
