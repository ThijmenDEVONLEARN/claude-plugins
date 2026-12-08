# Front double-biceps bodybuilder, built from metaball muscles.
# Run: $PY ../render.py bodybuilder.py --out out   (h = blhelp, bpy are preloaded)
# Units ~ metres, feet at z=0, figure faces the camera (-Y), +X = figure's left.

E = lambda co, r, s=None, rot=None: (co, r, s, rot)

right = [
    # shoulders, traps, back width (V-taper lives in the lats)
    E((0.10, 0.04, 1.55), 0.11, (1.5, 0.8, 0.55), (0, -28, 0)),   # trap slope
    E((0.31, 0.00, 1.45), 0.13, (1.0, 1.0, 0.95)),                # delt cap
    E((0.27, -0.04, 1.40), 0.09, (1.0, 0.8, 1.0)),                # front delt
    E((0.21, 0.06, 1.22), 0.15, (0.95, 0.75, 1.5), (0, 14, 0)),   # lat flare
    # chest
    E((0.12, -0.10, 1.37), 0.13, (1.15, 0.6, 0.72), (0, -8, 0)),  # pec
    E((0.17, -0.07, 1.31), 0.08, (1.2, 0.7, 0.6), (0, -25, 0)),   # pec lower edge
    E((0.11, -0.10, 1.215), 0.065, (1.25, 0.65, 0.55)),           # serratus/rib edge
    # abs: three rows of blocks + obliques
    E((0.045, -0.115, 1.17), 0.052, (1.0, 0.6, 0.8)),
    E((0.047, -0.118, 1.09), 0.052, (1.0, 0.6, 0.8)),
    E((0.045, -0.115, 1.01), 0.05, (1.0, 0.6, 0.85)),
    E((0.13, -0.06, 1.04), 0.08, (0.8, 0.8, 1.4), (0, 10, 0)),    # oblique
    # arm: upper arm horizontal, forearm vertical, fist by the ear
    E((0.45, -0.035, 1.505), 0.10, (1.35, 0.95, 1.05)),           # biceps peak
    E((0.44, 0.03, 1.42), 0.085, (1.5, 0.9, 0.8)),                # triceps under
    E((0.59, 0.0, 1.47), 0.055),                                  # elbow
    E((0.585, -0.02, 1.57), 0.07, (1.0, 0.95, 1.5), (0, -6, 0)),  # forearm belly
    E((0.555, -0.02, 1.67), 0.05, (1.0, 1.0, 1.4)),               # wrist
    E((0.54, -0.035, 1.76), 0.06, (1.0, 1.05, 1.1)),              # fist
    # legs
    E((0.16, -0.02, 0.84), 0.12, (1.05, 0.9, 0.9)),               # hip / glute side
    E((0.15, -0.03, 0.66), 0.13, (0.95, 0.95, 1.7), (0, 4, 0)),   # quad sweep
    E((0.10, -0.07, 0.50), 0.075, (0.9, 0.8, 1.0)),               # teardrop
    E((0.20, -0.02, 0.62), 0.08, (0.6, 0.8, 1.6), (0, 8, 0)),     # outer sweep
    E((0.14, 0.0, 0.43), 0.055),                                  # knee
    E((0.15, 0.03, 0.28), 0.085, (1.0, 1.0, 1.4)),                # calf
    E((0.15, 0.01, 0.12), 0.045, (1.0, 1.0, 2.0)),                # shin/ankle
    E((0.15, -0.05, 0.03), 0.05, (1.0, 2.0, 0.6)),                # foot
]
mid = [
    E((0.0, 0.0, 1.70), 0.105, (0.82, 0.95, 1.18)),               # head
    E((0.0, -0.06, 1.63), 0.06, (0.85, 0.8, 0.8)),                # jaw
    E((0.0, 0.02, 1.55), 0.08, (1.2, 1.0, 1.0)),                  # neck
    E((0.0, 0.03, 1.30), 0.20, (1.25, 0.75, 1.15)),               # ribcage
    E((0.0, 0.02, 1.06), 0.13, (1.0, 0.75, 1.1)),                 # waist (keep narrow)
    E((0.0, 0.0, 0.88), 0.15, (1.3, 0.8, 0.75)),                  # pelvis
    E((0.0, -0.16, 1.09), -0.03, (0.35, 1.0, 4.5)),               # linea alba groove
]
body = h.metaballs(h.mirror_x(right) + mid, "body", resolution=0.012, threshold=0.6)
h.smooth_mesh(body, 0.5, 4)
h.assign(body, h.skin((0.42, 0.2, 0.12)))

# posing trunks: body ∩ slab, pushed out a touch
import bpy
trunk = body.copy(); trunk.data = body.data.copy(); bpy.context.scene.collection.objects.link(trunk)
trunk.modifiers.clear()
cut = h.prim("cube", (0, 0, 0.87), (0.5, 0.5, 0.075), (0, 0, 0))
h.boolean(trunk, cut, "INTERSECT")
d = trunk.modifiers.new("fat", "DISPLACE"); d.strength = 0.008
h.assign(trunk, h.mat("trunks", (0.02, 0.02, 0.025), rough=0.25, spec=0.8))

# lights: chrome-white key high front-left, red rims behind both shoulders, faint fill
h.studio(rim_color=(1.0, 0.06, 0.04), key_color=(0.85, 0.9, 1.0))
h.camera((0, -5.2, 0.95), (0, 0, 0.98), lens=55, name="front")
h.orbit_cameras((0, 0, 0.98), dist=5.2, height=0.95, angles=(25,), lens=55)
RES = (640, 800)
