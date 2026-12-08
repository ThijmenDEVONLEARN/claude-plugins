# Stylized bottlenose dolphin, arched jump, side view (body in the XZ plane, head right).
# Run: $PY tools/render.py dolphin.py --out r
import math

R = 1.0                      # arc radius; body runs along the arc from head (right) to tail (left)
A0, A1 = 38, 142             # degrees


def at(t, off=0.0):
    """Point on the arc at body fraction t (0 head tip, 1 tail), pushed off outward/inward."""
    a = math.radians(A0 + (A1 - A0) * t)
    return ((R + off) * math.cos(a), 0.0, (R + off) * math.sin(a) - 0.6)


def thick(t):
    prof = [(0, .02), (.07, .026), (.1, .05), (.16, .085), (.3, .108), (.42, .104), (.6, .078), (.78, .046), (.9, .028), (1, .022)]
    for (t0, r0), (t1, r1) in zip(prof, prof[1:]):
        if t <= t1:
            return r0 + (r1 - r0) * (t - t0) / (t1 - t0)
    return .03


body = [(at(t), thick(t), (1.0, 0.9, 1.0)) for t in [i / 90 for i in range(91)]]
body.append((at(0.135, 0.035), 0.05, (1.0, 0.9, 1.0)))      # melon bump over the beak
skin = h.mat("dolphin", (0.08, 0.5, 0.72), rough=0.3, spec=0.5, coat=0.3)
h.assign(h.metaballs(body, "body", resolution=0.012), skin)
# pale pink belly: a slimmer copy pushed inward so it breaks through the lower surface
belly = [(at(t, -0.05), thick(t) * 0.88, (1.0, 0.8, 1.0)) for t in [i / 60 for i in range(6, 50)]]
h.assign(h.metaballs(belly, "belly", resolution=0.012), h.mat("belly", (0.95, 0.55, 0.75), rough=0.35))


def fin(name, t, out, blobs, y=0.0):
    """Fin rooted at body fraction t. Each blob (phi, r, scale, push): long axis = outward
    normal (out=1) or inward (-1) swept phi degrees toward the tail, centre pushed along it.
    Blobs of one fin fuse into one smooth fin."""
    a = math.radians(A0 + (A1 - A0) * t)
    n = (out * math.cos(a), out * math.sin(a))
    tg = (-math.sin(a), math.cos(a))          # toward the tail
    c = at(t)
    spec = []
    for phi, r, scale, push in blobs:
        p = math.radians(phi)
        d = (n[0] * math.cos(p) + tg[0] * math.sin(p), n[1] * math.cos(p) + tg[1] * math.sin(p))
        spec.append(((c[0] + d[0] * push, y, c[2] + d[1] * push), r, scale, (0, -math.degrees(math.atan2(d[0], d[1])), 0)))
    return h.assign(h.metaballs(spec, name, resolution=0.008), skin)


fin("dorsal", 0.42, 1, [(40, 0.08, (0.6, 0.16, 1.5), 0.15), (25, 0.06, (0.9, 0.16, 0.7), 0.1)])
fin("pec", 0.22, -1, [(55, 0.055, (0.5, 0.2, 1.8), 0.15)], y=-0.08)
fin("flukeA", 1.0, 1, [(55, 0.075, (0.42, 0.18, 1.8), 0.13)])
fin("flukeB", 1.0, -1, [(55, 0.075, (0.42, 0.18, 1.8), 0.13)])

w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.01, 0.04, 1)
T = (0, 0, 0.3)
h.light("AREA", (1.6, -2.4, -1.4), T, 300, (1.0, 0.35, 0.7), 2.0, "key_pink")   # low pink from below-right lights the belly
h.light("AREA", (-1.6, 2.4, 2.4), T, 1500, (0.2, 0.95, 1.0), 1.0, "rim_cyan")   # cyan rim from back-left, above
h.light("AREA", (-0.5, -3, 2.5), T, 90, (0.75, 0.95, 1.0), 4, "fill_top")      # soft cool top light for the back
h.camera((0, -5, 0.25), (0, 0, 0.25), name="dolphin", ortho=2.4)
RES = (640, 400)
SAMPLES = 24
