# aura: calm young man in a long coat, collar up, hands in pockets, hair over one eye.
# Run: $PY tools/render.py figure.py --out r   (h = blhelp, bpy preloaded)
# PASS env var: "body" (everything but the coat skirt), "hem" (only the skirt), else all.
# Cameras: "wide" (3/4 view, knee height, 35 mm) and "close" (3/4 profile bust, chin height, 85 mm).
# Units ~ metres, feet at z=0, faces -Y, +X = figure's left = screen right.
# Toon look: every material is matte (no gloss), so the 3-tone trace gives flat cel bands.
import math
import os

PASS = os.environ.get("PASS", "all")


def loft(rings, name, n=28, thick=0.012):
    """Coat shell from rings (z, rx, ry, cx, gap_deg): open at the front by gap."""
    verts, faces = [], []
    for z, rx, ry, cx, gap in rings:
        for i in range(n):
            a = math.radians(gap + (360 - 2 * gap) * i / (n - 1))
            verts.append((cx + rx * math.sin(a), -ry * math.cos(a), z))
    for r in range(len(rings) - 1):
        for i in range(n - 1):
            p = r * n + i
            faces.append((p, p + 1, p + n + 1, p + n))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    s = ob.modifiers.new("sol", "SOLIDIFY")
    s.thickness = thick
    h.subdivide(ob, 2)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def matte(name, c):
    return h.mat(name, c, rough=1.0, spec=0.0)


cloth = matte("coat", (0.02, 0.018, 0.035))
dark = matte("dark", (0.008, 0.008, 0.012))
skin = matte("skin", (0.32, 0.25, 0.3))
hairm = matte("hair", (0.01, 0.008, 0.018))

# (z, rx, ry, cx, front gap deg); hip shifts to -X: weight on the right leg.
# The top rings are a high stand-up collar that flares open around the jaw.
UPPER = [(1.70, .14, .13, 0, 78), (1.64, .115, .106, 0, 58), (1.58, .104, .096, 0, 36), (1.52, .13, .105, 0, 26),
         (1.48, .19, .11, 0, 24), (1.43, .235, .13, 0, 20), (1.30, .215, .135, 0, 14), (1.12, .19, .125, -.005, 10),
         (1.00, .20, .13, -.012, 10), (0.88, .232, .148, -.02, 12)]
SKIRT = [(0.88, .232, .148, -.02, 12), (0.70, .27, .17, -.022, 17),
         (0.53, .30, .19, -.018, 22), (0.37, .325, .205, -.01, 27)]

objs = []
if PASS != "hem":
    objs.append(h.assign(loft(UPPER, "coat"), cloth))
    # sleeves: shoulder -> elbow angled out from the coat -> wrist sunk into the pocket
    for sx in (1, -1):
        objs.append(h.assign(h.skin_skeleton(
            [(sx * .21, .01, 1.41), (sx * .33, .07, 1.13), (sx * .22, -.06, .97), (sx * .18, -.09, .93)],
            [(0, 1), (1, 2), (2, 3)], [.062, .056, .05, .045], f"sleeve{sx}"), cloth))
    # legs: right (-X) straight under the hip, left (+X) relaxed, knee forward, foot out
    for sx, knee, foot in ((-1, (-.10, -.01, .5), (-.11, .0, .07)), (1, (.13, -.06, .5), (.19, -.02, .07))):
        objs.append(h.assign(h.skin_skeleton(
            [(sx * .09, 0, .92), knee, foot, (foot[0] + sx * .02, foot[1] - .15, .035)],
            [(0, 1), (1, 2), (2, 3)], [.088, .07, .052, .05], f"leg{sx}"), dark))
    objs.append(h.assign(h.metaballs([((.17, .01, 1.43), .07, (1.2, 1.3, .8)), ((-.17, .01, 1.43), .07, (1.2, 1.3, .8))], "delts"), cloth))
    objs.append(h.assign(h.metaballs([((0, .0, 1.2), .15, (1.1, .75, 1.6))], "shirt"), dark))

    # head + hair around the neck pivot, then turned toward the camera, chin a bit down
    head = [h.assign(h.metaballs([((0, 0, .0), .048, (1, 1, 2)),                  # neck
                                   ((0, .0, .13), .092, (.8, .92, 1.0)),            # skull
                                   ((0, -.04, .06), .055, (.85, .95, .85)),         # jaw
                                   ((0, -.075, .02), .026, (1.1, .9, .8)),          # chin
                                   ((0, -.095, .1), .014, (.7, 1, 1.7))], "head",   # nose
                                  resolution=.006), skin)]
    # cap sits on the back and top only so the face stays open
    hair = h.metaballs([((0, .025, .17), .1, (.95, 1.0, .75)), ((0, .06, .11), .09, (.95, .85, 1))], "hair", resolution=.007, threshold=.5)
    head.append(h.assign(hair, hairm))
    # locks: (root, bend, tip). They grow out and then FALL, tips well below the root,
    # uneven lengths with gaps between them; the long one hangs over the near (left) eye.
    locks = [((.04, -.07, .21), (.085, -.125, .15), (.08, -.12, .03)),      # over the left eye, long
             ((-.01, -.08, .21), (.0, -.13, .16), (-.01, -.12, .1)),        # fringe
             ((-.06, -.06, .2), (-.11, -.09, .13), (-.12, -.07, .03)),       # right temple
             ((.08, -.02, .2), (.14, -.03, .12), (.15, -.02, .0)),           # left side, past the jaw
             ((.07, .06, .2), (.14, .08, .12), (.15, .1, .02)),              # back left
             ((-.07, .06, .2), (-.14, .08, .13), (-.15, .1, .04)),           # back right
             ((.03, .0, .25), (.07, .08, .3), (.13, .17, .17)),              # crown tufts arc up, fall back
             ((-.04, .01, .25), (-.08, .07, .29), (-.14, .15, .15)),
             ((.0, -.02, .25), (.03, -.1, .29), (.06, -.16, .17)),            # front tuft over the brow
             ((0, .09, .19), (.0, .16, .12), (.0, .15, .02))]                 # nape
    for i, (a, b, c) in enumerate(locks):
        head.append(h.assign(h.skin_skeleton([a, b, c], [(0, 1), (1, 2)], [.045, .034, .007], f"lock{i}"), hairm))
    piv = bpy.data.objects.new("neck", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.location = (0, 0, 1.6)
    piv.scale = (1.12, 1.12, 1.12)
    piv.rotation_euler = (math.radians(10), 0, math.radians(28))
    for o in head:
        o.parent = piv
    objs += head

if PASS != "body":
    objs.append(h.assign(loft(SKIRT, "skirt"), cloth))

# light: violet-white key low and in front (the aura, lights chin and jaw from below),
# cool blue rim behind-left, violet rim behind-right, low rims for the legs, no fill
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("SPOT", (0.9, -1.2, 0.9), (0, 0, 1.66), 90, (0.8, 0.65, 1.0), 0.05, "key")
h.rim(-1, 2.2, (0, 0, 1.3), 2200, (0.35, 0.5, 1.0), 0.5)
h.rim(1, 2.0, (0, 0, 1.3), 2200, (0.65, 0.4, 1.0), 0.5)
h.rim(-1, 0.6, (0, 0, 0.6), 1000, (0.35, 0.5, 1.0), 0.5)
h.rim(1, 0.6, (0, 0, 0.6), 1000, (0.65, 0.4, 1.0), 0.5)

a = math.radians(30)
h.camera((3.2 * math.sin(a), -3.2 * math.cos(a), 0.45), (0, 0, 0.98), lens=35, name="wide")
b = math.radians(62)
h.camera((2.6 * math.sin(b), -2.6 * math.cos(b), 1.66), (0, 0, 1.6), lens=85, name="close")
RES = (500, 900)
SAMPLES = 16
