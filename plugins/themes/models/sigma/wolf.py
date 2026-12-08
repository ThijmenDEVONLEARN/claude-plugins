# Grey wolf sitting on a ledge, side view facing +X (sigma theme).
# Run: POSE=level|raise|howl $PY tools/render.py wolf.py --out r
# Metaball families: body (chest/back/haunch), legs, head (skull + muzzle + jaw), tail,
# neck ruff with a cloud Displace for a ragged fur edge; cone ears. Rim from behind-right
# (the moon side) is what the trace keeps.
import math
import os

POSE = os.environ.get("POSE", "howl")
ANG = {"level": 0, "raise": 30, "howl": 60}[POSE]
SAMPLES = 16
RES = (520, 520)


def add(a, b):
    return tuple(p + q for p, q in zip(a, b))


def tube(a, b, r0, r1, n=5, sq=(1, 1, 1)):
    return [(tuple(a[k] + (b[k] - a[k]) * i / n for k in range(3)), r0 + (r1 - r0) * i / n, sq) for i in range(n + 1)]


def dirv(deg, L):  # 0 deg = forward (+X), positive = up
    r = math.radians(deg)
    return (L * math.cos(r), 0, L * math.sin(r))


fur = h.mat("fur", (0.06, 0.06, 0.065), rough=0.45, coat=0.2)
parts = []
# body: deep chest high in front, back slopes down to the seated haunch
body = [((0.16, 0, 0.56), 0.17, (1.0, 0.85, 1.2)), ((0.02, 0, 0.47), 0.15, (1.1, 0.8, 1.0)),
        ((-0.14, 0, 0.36), 0.14, (1.0, 0.8, 1.0)), ((-0.24, 0, 0.2), 0.15, (1.1, 0.95, 0.9))]
for s in (1, -1):
    body += [((-0.24, s * 0.09, 0.18), 0.13, (1.15, 0.6, 1.05))]  # haunch
parts.append(("body", body, 0.025))
legs = []
for s in (1, -1):
    legs += tube((0.2, s * 0.08, 0.45), (0.24, s * 0.08, 0.06), 0.055, 0.035, 7)        # foreleg
    legs += [((0.27, s * 0.08, 0.03), 0.04, (1.6, 0.9, 0.7))]                                  # big front paw
    legs += tube((-0.2, s * 0.11, 0.1), (0.02, s * 0.11, 0.03), 0.05, 0.035, 5)          # hind foot along ground
    legs += [((0.05, s * 0.11, 0.025), 0.038, (1.5, 0.9, 0.7))]
parts.append(("legs", legs, 0.0))
# neck rises from the chest; the head turns up by ANG
nb = (0.2, 0, 0.72)
nt = add(nb, dirv(70 + ANG * 0.3, 0.16))
neck = tube(nb, nt, 0.11, 0.09, 4)
ruff = [(add(nb, (-0.01, 0, -0.04)), 0.125, (1.0, 1.0, 1.1)), (add(nb, (0.05, 0, -0.12)), 0.11, (0.9, 0.9, 1.1)),
        (add(nt, (-0.03, 0, -0.02)), 0.1, (1.0, 1.05, 1.0))]
parts.append(("neck", neck + ruff, 0.035))
skull = add(nt, dirv(ANG + 20, 0.07))
head = [(skull, 0.095, (1.15, 0.9, 0.95))]
md = ANG - 5  # muzzle direction
head += tube(add(skull, dirv(md, 0.06)), add(skull, dirv(md, 0.24)), 0.05, 0.026, 6)
jaw = md - (12 if POSE == "howl" else 4)
head += tube(add(add(skull, dirv(md, 0.05)), dirv(md - 90, 0.04)), add(add(skull, dirv(jaw, 0.2)), dirv(md - 90, 0.035)), 0.04, 0.022, 5)
parts.append(("head", head, 0.0))
tail = []
pts = [(-0.34, 0, 0.12), (-0.48, 0, 0.07), (-0.6, 0, 0.05), (-0.72, 0, 0.06), (-0.82, 0, 0.09)]
rads = [0.05, 0.08, 0.095, 0.08, 0.045]  # bushy, peaking mid-tail
for i in range(4):
    tail += tube(pts[i], pts[i + 1], rads[i], rads[i + 1], 3, (1.0, 0.9, 1.0))
parts.append(("tail", tail, 0.03))
for name, blobs, disp in parts:
    ob = h.metaballs(blobs, name, resolution=0.012)
    h.assign(ob, fur)
    if disp:
        h.displace(ob, strength=disp, size=0.035)
# pointed upright ears, laid back as the head rises
for s in (1, -1):
    base = add(skull, add(dirv(ANG + 125, 0.065), (0, s * 0.05, 0)))
    tilt = -12 - ANG * 0.6 + s * 6  # degrees back from vertical, relative to the head
    e = h.prim("cone", base, (0.045, 0.026, 0.1), (0, tilt + 0, 0), name=f"ear{s}")
    e.location = add(base, (math.sin(math.radians(tilt)) * 0.06, 0, 0.06))
    h.assign(e, fur)
# moon rim from behind-right and above, a second softer rim behind-left, weak front fill
h.light("AREA", (1.6, 2.4, 2.0), (0.1, 0, 0.6), 2600, (0.92, 0.96, 1.0), 0.5)
h.light("AREA", (-1.8, 2.4, 1.6), (0, 0, 0.4), 1200, (0.85, 0.9, 1.0), 0.6)
h.light("AREA", (0.5, 1.5, 3.0), (0, 0, 0.8), 400, (1, 1, 1), 0.6)
h.light("AREA", (0, -4, 1.0), (0, 0, 0.5), 12, (0.7, 0.8, 1), 4)
h.camera((0.2, -10, 0.2), (-0.1, 0, 0.55), name=POSE, ortho=1.55)
