# Front double-biceps bodybuilder, built from metaball muscle groups.
# Run: $PY ../render.py bodybuilder.py --out out   (h = blhelp and bpy are preloaded)
# Units ~ metres, feet at z=0, figure faces the camera (-Y), +X = figure's left.
# Trick: each muscle is its OWN metaball object, so muscles do not melt into one
# blob: where two overlap they meet in a crease, which is what reads as definition.

def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

# (name, blobs, mirror?)  blobs are the figure's left side (+X) when mirrored
GROUPS = [
    # torso is ONE family so abs/lats/traps fuse into soft bumps instead of balls
    ("core", [E((0, 0.03, 1.30), 0.18, (1.15, 0.78, 1.1)),            # ribcage
              E((0, 0.02, 1.07), 0.12, (1.0, 0.78, 1.15)),             # waist, kept narrow
              E((0, 0.01, 0.89), 0.15, (1.25, 0.82, 0.8)),             # pelvis
              E((0, 0.02, 1.56), 0.085, (1.15, 1.0, 1.1)),             # neck
              E((0.0, -0.06, 1.12), 0.06, (1.4, 0.8, 2.2)),             # ab wall
              E((0.0, -0.16, 1.10), -0.025, (0.3, 1.0, 4.0))]          # linea alba groove
             + sum(([E((x, 0.03, 1.535), 0.09, (1.5, 0.8, 0.55), (0, -22 if x > 0 else 22, 0)),  # traps
                     E((x * 2.1, 0.07, 1.35), 0.09, (0.9, 0.6, 1.0)),           # lat top
                     E((x * 1.85, 0.065, 1.24), 0.085, (0.8, 0.6, 1.1)),         # lat mid
                     E((x * 1.3, 0.05, 1.13), 0.07, (0.8, 0.6, 1.0)),            # lat into waist
                     E((x * 0.42, -0.10, 1.19), 0.045, (1.0, 0.55, 0.8)),        # abs
                     E((x * 0.44, -0.105, 1.11), 0.046, (1.0, 0.55, 0.8)),
                     E((x * 0.42, -0.10, 1.03), 0.044, (1.0, 0.55, 0.85)),
                     E((x * 1.15, -0.05, 1.04), 0.065, (0.8, 0.8, 1.4), (0, 12 if x > 0 else -12, 0)),  # oblique
                     E((x * 1.68, -0.06, 1.22), 0.03, (1.3, 0.8, 0.7)),          # serratus
                     E((x * 1.72, -0.05, 1.17), 0.028, (1.3, 0.8, 0.7))]
                    for x in (0.105, -0.105)), []), False),
    ("head", [E((0, -0.005, 1.735), 0.092, (0.9, 1.0, 1.08)),
              E((0, -0.04, 1.655), 0.072, (1.12, 0.92, 0.75)),          # heavy jaw
              E((0.085, 0.0, 1.71), 0.02, (0.6, 1.0, 1.4)),
              E((-0.085, 0.0, 1.71), 0.02, (0.6, 1.0, 1.4))], False),  # ears
    ("delt", [E((0.285, 0.0, 1.45), 0.11, (1.05, 1.1, 1.0)),
              E((0.255, -0.06, 1.41), 0.075)], True),
    ("pec", [E((0.115, -0.08, 1.37), 0.125, (1.2, 0.6, 0.72), (0, -10, 0)),
             E((0.16, -0.065, 1.315), 0.075, (1.2, 0.7, 0.6), (0, -25, 0))], True),
    # arms: upper arm out level with the shoulder, forearm straight up, fist by the head
    ("bicep", [E((0.415, -0.045, 1.505), 0.085, (1.6, 1.0, 1.05)),
               E((0.43, -0.05, 1.56), 0.062, (1.2, 0.9, 1.0))], True),   # the peak
    ("tricep", [E((0.40, 0.04, 1.43), 0.075, (1.7, 0.95, 0.9))], True),
    ("forearm", [E((0.575, -0.01, 1.50), 0.055),                         # elbow
                 E((0.578, -0.025, 1.585), 0.068, (1.0, 0.95, 1.5), (0, -6, 0)),
                 E((0.553, -0.03, 1.69), 0.044, (1.0, 1.0, 1.5)),
                 E((0.535, -0.04, 1.775), 0.06, (0.9, 1.1, 1.15))], True),  # fist
    # legs: quad heads fuse into one sweeping thigh, calf diamond separate
    ("thigh", [E((0.15, 0.03, 0.86), 0.12, (1.0, 0.9, 0.85)),            # glute/hip
               E((0.20, -0.005, 0.64), 0.09, (0.85, 1.0, 1.9), (0, 7, 0)),  # vastus lateralis
               E((0.135, -0.06, 0.665), 0.085, (0.95, 0.9, 2.0), (0, 3, 0)),  # rectus
               E((0.085, -0.05, 0.50), 0.07, (0.9, 0.9, 1.15)),           # teardrop
               E((0.07, 0.01, 0.71), 0.075, (0.8, 1.0, 1.6))], True),     # adductor
    ("shin", [E((0.135, -0.01, 0.425), 0.052),                           # knee
              E((0.14, 0.0, 0.18), 0.05, (1.0, 1.0, 2.6)),
              E((0.14, 0.0, 0.06), 0.037),
              E((0.14, -0.06, 0.03), 0.045, (1.0, 2.2, 0.6))], True),     # foot
    ("calf", [E((0.16, 0.035, 0.29), 0.072, (1.05, 1.0, 1.5)),
              E((0.115, 0.03, 0.30), 0.062, (1.0, 1.0, 1.4))], True),
]

skin = h.skin((0.40, 0.17, 0.09))
for name, blobs, mirror in GROUPS:
    sides = [(name, blobs)]
    if mirror:
        sides = [(name + "L", blobs),
                 (name + "R", [((-c[0], c[1], c[2]), r, s, rot and (rot[0], -rot[1], -rot[2]))
                               for c, r, s, rot in blobs])]
    for n, b in sides:
        h.assign(h.metaballs(b, n, resolution=0.01, threshold=0.6), skin)

# posing trunks: a black band around the pelvis
tr = h.prim("cylinder", (0, 0.01, 0.875), (0.205, 0.15, 0.065), name="trunks")
h.assign(tr, h.mat("trunks", (0.015, 0.015, 0.02), rough=0.2, spec=0.9))

# lights: hard chrome-white key high front-left, strong red rims behind, faint cool fill
h.studio(rim_color=(1.0, 0.05, 0.03), key_color=(0.85, 0.9, 1.0), strength=1.0)
h.camera((0, -5.2, 0.85), (0, 0, 0.98), lens=55, name="front")
h.orbit_cameras((0, 0, 0.98), dist=5.2, height=0.85, angles=(25,), lens=55)
RES = (640, 800)
