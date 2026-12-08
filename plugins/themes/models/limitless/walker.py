# Limitless: neutral mannequin in a slim jacket, back view, mid-stride. No face, no likeness.
# Limbs are skin-skeleton tubes, torso and head metaballs. He walks away into the light.
cloth = h.mat("jacket", (0.05, 0.05, 0.06), rough=0.35, coat=0.3)
trou = h.mat("trousers", (0.03, 0.03, 0.035), rough=0.45)
hair = h.mat("hair", (0.04, 0.03, 0.025), rough=0.4)
h.assign(h.metaballs([((0, 0, 1.67), 0.105, (0.9, 1.0, 1.15))], "head", resolution=0.01), hair)
h.assign(h.metaballs([((0, 0, 1.52), 0.06), ((0, 0, 1.33), 0.17, (1.25, 0.65, 1.1)),
                      ((0, 0, 1.1), 0.15, (1.05, 0.62, 1.2)), ((0, 0, 0.92), 0.14, (1.1, 0.7, 0.7)),
                      ((-0.19, 0, 1.43), 0.08), ((0.19, 0, 1.43), 0.08)], "torso", resolution=0.01), cloth)


def limb(pts, r, m, name):
    ob = h.skin_skeleton(pts, [(i, i + 1) for i in range(len(pts) - 1)], r, name=name)
    return h.assign(ob, m)


# arms swing opposite to the legs (left arm forward = +y, away from camera)
limb([(-0.21, 0, 1.44), (-0.25, 0.08, 1.18), (-0.25, 0.2, 0.95), (-0.24, 0.25, 0.86)], [0.055, 0.05, 0.042, 0.04], cloth, "armL")
limb([(0.21, 0, 1.44), (0.25, -0.08, 1.18), (0.26, -0.16, 0.95), (0.26, -0.18, 0.86)], [0.055, 0.05, 0.042, 0.04], cloth, "armR")
# right leg forward, left leg pushing off behind
limb([(0.09, 0, 0.92), (0.1, 0.14, 0.5), (0.1, 0.2, 0.08), (0.1, 0.32, 0.04)], [0.075, 0.058, 0.045, 0.04], trou, "legR")
limb([(-0.09, 0, 0.92), (-0.1, -0.12, 0.5), (-0.1, -0.3, 0.14), (-0.1, -0.38, 0.06)], [0.075, 0.058, 0.045, 0.04], trou, "legL")
# rims from in front of him (he walks away from camera, into the light)
h.rim(-1, 1.6, target=(0, 0, 1.0), energy=1600, color=(1.0, 0.7, 0.35))
h.rim(1, 1.6, target=(0, 0, 1.0), energy=1600, color=(0.8, 0.88, 1.0))
h.light("AREA", (0, 4, 1.4), (0, 0, 1.0), energy=800, color=(1, 0.8, 0.5), size=2, name="front")
h.camera((0.3, -6, 1.0), (0, 0, 0.9), lens=60, name="walker")
RES = (300, 520)
SAMPLES = 16
