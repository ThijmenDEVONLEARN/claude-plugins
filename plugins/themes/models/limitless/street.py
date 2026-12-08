# Limitless: the fractal street tile. One-point canyon slice between depth Y0 and 2.2*Y0,
# camera shifted so the vanishing point lands at (1180, 280) of a 1600x900 frame.
# Built so the near slice exactly fills the frame and the far slice is the frame / 2.2
# around the VP: nested copies scaled 2.2x about the VP tile with no seam.
import math
K = 2.2
H = 4.0                     # camera height (m)
F = 1600 * 24 / 36          # focal length in px (24 mm on 36 mm sensor)
k0 = 620 / H                # px per m at the near slice (ground hits y=900)
Y0 = F / k0                 # near slice depth
Y1 = Y0 * K                 # far slice depth
XL, XR = -1180 / k0, 420 / k0   # wall planes: frame edges at the near slice
L = Y1 - Y0
ym = (Y0 + Y1) / 2

stone = h.mat("stone", (0.32, 0.25, 0.18), rough=0.55)
dark = h.mat("dark", (0.05, 0.04, 0.035), rough=0.7)
glass = h.mat("glass", (0.02, 0.02, 0.025), rough=0.08, spec=1.0)
asph = h.mat("asph", (0.09, 0.08, 0.07), rough=0.35, spec=0.6)
paint = h.mat("paint", (0.85, 0.82, 0.75), rough=0.5)
cab = h.mat("cab", (0.9, 0.55, 0.03), rough=0.25, coat=0.6)
iron = h.mat("iron", (0.03, 0.03, 0.03), rough=0.4, metal=0.6)
cloth = h.mat("cloth", (0.06, 0.05, 0.05), rough=0.6)


def box(x0, x1, y0, y1, z0, z1, m, name="b"):
    ob = h.prim("cube", ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
                ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2), name=name)
    return h.assign(ob, m)


# ground: road + sidewalks, curbs
box(XL, XR, Y0, Y1, -0.2, 0, asph, "road")
box(XL, XL + 3.0, Y0, Y1, 0, 0.15, stone, "walkL")
box(XR - 1.6, XR, Y0, Y1, 0, 0.15, stone, "walkR")
# crosswalk stripes across the road, middle of the slice
for i in range(7):
    x = XL + 3.6 + i * 0.75
    if x > XR - 2.0:
        break
    box(x, x + 0.4, ym + 0.2, ym + 2.4, 0, 0.01, paint, "zebra")


def facade(x, side, top):
    """Wall plane at x, facing the street (side=+1 faces +x). Piers, sills, windows, cornice."""
    t = 0.6
    xa, xb = (x - t, x) if side > 0 else (x, x + t)
    box(xa, xb, Y0, Y1, 0, top, stone, "wall")
    bay = L / 4
    for b in range(4):
        y = Y0 + b * bay
        # pier between bays
        px = (xb, xb + 0.35) if side > 0 else (xa - 0.35, xa)
        box(px[0], px[1], y, y + 0.5, 0, top, stone, "pier")
        z = 4.2
        while z + 2.2 < top - 1.5:
            wx = (xb - 0.02, xb + 0.01) if side > 0 else (xa - 0.01, xa + 0.02)
            box(wx[0], wx[1], y + 0.95, y + bay - 0.45, z, z + 2.0, glass, "win")
            sx = (xb, xb + 0.18) if side > 0 else (xa - 0.18, xa)
            box(sx[0], sx[1], y + 0.8, y + bay - 0.3, z - 0.15, z, stone, "sill")
            z += 3.4
    # storefront band + cornice
    cx = (xb, xb + 0.7) if side > 0 else (xa - 0.7, xa)
    box(cx[0], cx[1], Y0, Y1, top - 0.8, top - 0.3, stone, "cornice")
    sx = (xb, xb + 0.25) if side > 0 else (xa - 0.25, xa)
    box(sx[0], sx[1], Y0, Y1, 3.4, 3.9, dark, "band")
    return xb if side > 0 else xa


facade(XL, 1, 34)
facade(XR, -1, 30)

# fire escape on the left wall: platforms + ladders
for z in (7.6, 11.0, 14.4, 17.8, 21.2):
    y0 = Y0 + L * 0.28
    box(XL + 0.35, XL + 1.6, y0, y0 + 3.2, z, z + 0.08, iron, "fe")
    box(XL + 1.55, XL + 1.62, y0, y0 + 3.2, z + 0.08, z + 1.0, iron, "rail")

# lamp posts on both sidewalks
for x, s in ((XL + 2.4, 1), (XR - 1.0, -1)):
    yy = Y0 + L * (0.62 if s > 0 else 0.35)
    h.assign(h.prim("cylinder", (x, yy, 3.2), (0.07, 0.07, 3.2), name="post"), iron)
    arm = h.prim("cylinder", (x + s * 0.7, yy, 6.3), (0.04, 0.04, 0.75), (0, 90, 0), name="arm")
    h.assign(arm, iron)
    h.assign(h.prim("sphere", (x + s * 1.4, yy, 6.2), (0.28, 0.28, 0.16), name="head"),
             h.mat("lamp", (1, 0.8, 0.4), emit=(1, 0.75, 0.35, 8)))

# a generic boxy cab in the road
cx, cy = XL + 5.4, Y0 + L * 0.3
box(cx - 0.9, cx + 0.9, cy, cy + 4.6, 0.35, 1.1, cab, "cab")
box(cx - 0.8, cx + 0.8, cy + 1.2, cy + 3.4, 1.1, 1.55, cab, "cabin")
box(cx - 0.75, cx + 0.75, cy + 1.15, cy + 3.45, 1.12, 1.5, glass, "cabglass")
for wy in (cy + 0.9, cy + 3.7):
    for wx in (cx - 0.9, cx + 0.9):
        h.assign(h.prim("cylinder", (wx, wy, 0.35), (0.35, 0.35, 0.12), (0, 90, 0), name="wheel"), dark)

# pedestrians: simple mannequins on the sidewalks
def person(x, y, s=1.0):
    E = lambda c, r, sc=None: ((x + c[0] * s, y + c[1] * s, c[2] * s), r * s, sc)
    ob = h.metaballs([E((0, 0, 1.62), 0.11), E((0, 0, 1.2), 0.19, (1.1, 0.65, 1.9)),
                      E((-0.08, 0, 0.45), 0.085, (0.9, 0.9, 5.2)), E((0.08, 0, 0.45), 0.085, (0.9, 0.9, 5.2))],
                     "ped", resolution=0.03)
    return h.assign(ob, cloth)


person(XL + 1.2, Y0 + L * 0.5)
person(XL + 2.0, Y0 + L * 0.8, 1.05)
person(XR - 0.7, Y0 + L * 0.55)
person(XL + 4.2, ym + 1.3, 0.97)

# light: low gold sun from the far end of the street, cool sky fill
sun = bpy.data.lights.new("sun", "SUN")
sun.energy = 6.0
sun.color = (1.0, 0.62, 0.22)
sun.angle = math.radians(1.5)
so = bpy.data.objects.new("sun", sun)
bpy.context.scene.collection.objects.link(so)
so.rotation_euler = (math.radians(-78), math.radians(-14), 0)   # points back down the street
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.25, 0.32, 0.42, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.35
h.light("AREA", (0, Y1 + 6, 3), (0, Y0, 6), energy=3000, color=(1, 0.6, 0.25), size=8, name="glow")

cd = bpy.data.cameras.new("street")
cd.lens = 24
cd.sensor_fit = "HORIZONTAL"
cd.sensor_width = 36
cd.shift_x = -(1180 - 800) / 1600
cd.shift_y = -(450 - 280) / 1600
cam = bpy.data.objects.new("street", cd)
bpy.context.scene.collection.objects.link(cam)
cam.location = (0, 0, H)
cam.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.camera = cam
RES = (1200, 675)
SAMPLES = 16
