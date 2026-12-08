# Limitless: generic golden-hour skyline strip + a suspension-bridge tower and cable fan.
# Box towers with setbacks and a few spires, no signature building. Low sun behind, gold.
import math, random
random.seed(11)
tw = h.mat("tower", (0.08, 0.06, 0.05), rough=0.25, spec=0.8, coat=0.3)
stone = h.mat("stone", (0.22, 0.16, 0.1), rough=0.5)
cable = h.mat("cable", (0.05, 0.04, 0.03), rough=0.3, metal=0.7)


def box(c, s, m):
    return h.assign(h.prim("cube", c, s, name="b"), m)


x = 7
while x < 58:
    w = random.uniform(0.9, 2.3)
    ht = random.choice((2.5, 3.5, 4.5, 5.5, 6.5, 8, 9.5)) * random.uniform(0.85, 1.1)
    y = random.uniform(8, 18)
    box((x, y, ht / 2), (w / 2, w / 2, ht / 2), tw)
    if random.random() < 0.55:                     # setback
        box((x, y, ht + 0.6), (w / 3, w / 3, 0.6), tw)
        if random.random() < 0.4:                  # spire
            h.assign(h.prim("cone", (x, y, ht + 2.0), (w / 7, w / 7, 0.9), name="sp"), tw)
    x += w + random.uniform(0.0, 0.9)

# bridge tower at the left: a stone block with two pointed-arch openings cut through it
bx = 3.0
tower = box((bx, 2, 6.55), (1.6, 0.8, 6.55), stone)
for dx in (-0.62, 0.62):
    cut = box((bx + dx, 2, 5.3), (0.42, 1.2, 4.0), stone)
    h.boolean(tower, cut)
    tip = box((bx + dx, 2, 9.3), (0.3, 1.2, 0.3), stone)
    tip.rotation_euler = (0, math.radians(45), 0)
    h.boolean(tower, tip)
# cable fan to the right of the tower down to the deck, and main catenary
for i in range(9):
    end = bx + 2 + i * 1.5
    zz = 1.2
    dx, dz = end - bx, zz - 12.6
    ln = math.hypot(dx, dz)
    c = h.prim("cylinder", ((bx + end) / 2, 1.8, (12.6 + zz) / 2), (0.03, 0.03, ln / 2), name="c")
    c.rotation_euler = (0, math.atan2(dx, dz), 0)
    h.assign(c, cable)
box((15, 1.8, 1.0), (16, 0.5, 0.15), stone)
pts = [(bx + t, 1.8, 12.6 - 11.0 * math.sin(math.pi * t / 34) ** 0.7) for t in range(0, 30)]
cat = h.skin_skeleton(pts, [(i, i + 1) for i in range(len(pts) - 1)], [0.06] * len(pts), name="cat", subdiv=1)
h.assign(cat, cable)

sun = bpy.data.lights.new("sun", "SUN")
sun.energy = 5
sun.color = (1.0, 0.6, 0.2)
so = bpy.data.objects.new("sun", sun)
bpy.context.scene.collection.objects.link(so)
so.rotation_euler = (math.radians(-80), 0, math.radians(20))   # from behind
h.light("AREA", (-5, -10, 6), (20, 10, 5), energy=1200, color=(0.5, 0.6, 0.8), size=10, name="fill")
cd = bpy.data.cameras.new("skyline")
cd.type = "ORTHO"
cd.ortho_scale = 56
cam = bpy.data.objects.new("skyline", cd)
bpy.context.scene.collection.objects.link(cam)
cam.location = (27, -40, 6.6)
cam.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.camera = cam
RES = (1400, 315)
SAMPLES = 12
