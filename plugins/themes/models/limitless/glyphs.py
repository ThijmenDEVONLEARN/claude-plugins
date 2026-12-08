# Limitless: extruded letters and digits for the "words rain from the ceiling" beat. Built-in font, traced to paths (never embedded). Warm practical light from below.
import math, random
random.seed(7)
gold = h.mat("gold", (1.0, 0.62, 0.16), rough=0.22, metal=0.8, coat=0.3)


def glyph(ch, loc, size, rot):
    cu = bpy.data.curves.new("g", "FONT")
    cu.body = ch
    cu.size = size
    cu.extrude = size * 0.08
    cu.bevel_depth = size * 0.015
    cu.align_x = "CENTER"
    ob = bpy.data.objects.new("g", cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = [math.radians(a) for a in rot]
    ob.data.materials.append(gold)
    return ob


# column strip: x in [-1, 1], z from 0 down to -14 (camera ortho)
col = "R7aE3x9Qs2tA5=8k"
z = 0
for i, ch in enumerate(col):
    s = random.choice((0.7, 0.9, 1.1, 0.6))
    glyph(ch, (random.uniform(-0.35, 0.35), random.uniform(-0.5, 0.5), z), s,
          (90 + random.uniform(-25, 25), random.uniform(-15, 15), random.uniform(-25, 25)))
    z -= s * 1.05 + 0.25
h.light("AREA", (0, -3, -18), (0, 0, -7), energy=5000, color=(1.0, 0.6, 0.2), size=6, name="below")
h.light("AREA", (-4, -4, 2), (0, 0, -7), energy=1800, color=(1.0, 0.9, 0.75), size=3, name="key")
h.camera((0, -20, -6.5), (0, 0, -6.5), name="glyphs", ortho=16)
RES = (450, 1150)
SAMPLES = 12
