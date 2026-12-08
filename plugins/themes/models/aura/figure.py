# aura: calm young man in a long coat, collar up, hands in pockets, hair over one eye.
# Run: $PY tools/render.py figure.py --out r   (h = blhelp, bpy preloaded)
# PASS env var: "body" (everything but the coat skirt), "hem" (only the skirt), else all.
# Cameras: "wide" (3/4 view, knee height, 35 mm) and "close" (head and shoulders, 85 mm).
# Units ~ metres, feet at z=0, faces -Y, +X = figure's left = screen right.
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


cloth = h.mat("coat", (0.018, 0.016, 0.03), rough=0.32, spec=0.6, coat=0.5)
dark = h.mat("dark", (0.01, 0.01, 0.015), rough=0.45)
skin = h.mat("skin", (0.05, 0.035, 0.04), rough=0.4, coat=0.3)
hairm = h.mat("hair", (0.012, 0.01, 0.02), rough=0.55, spec=0.4)

# (z, rx, ry, cx, front gap deg); hip shifts to -X: weight on the right leg
UPPER = [(1.69, .1, .095, 0, 26), (1.6, .098, .092, 0, 24), (1.54, .12, .1, 0, 24), (1.495, .19, .11, 0, 26),
         (1.43, .235, .13, 0, 22), (1.30, .215, .135, 0, 16), (1.12, .19, .125, -.005, 10),
         (1.00, .20, .13, -.012, 10), (0.88, .232, .148, -.02, 12)]
SKIRT = [(0.88, .232, .148, -.02, 12), (0.70, .27, .17, -.022, 17),
         (0.53, .30, .19, -.018, 22), (0.37, .325, .205, -.01, 27)]

objs = []
if PASS != "hem":
    objs.append(h.assign(loft(UPPER, "coat"), cloth))
    # sleeves: shoulder -> elbow -> wrist sunk into the coat pocket
    for sx in (1, -1):
        objs.append(h.assign(h.skin_skeleton(
            [(sx * .205, .01, 1.41), (sx * .255, .045, 1.14), (sx * .19, -.07, .955), (sx * .16, -.09, .93)],
            [(0, 1), (1, 2), (2, 3)], [.064, .056, .05, .045], f"sleeve{sx}"), cloth))
    # legs: right (-X) straight under the hip, left (+X) relaxed, knee forward, foot out
    for sx, knee, foot in ((-1, (-.10, -.01, .5), (-.11, .0, .07)), (1, (.13, -.06, .5), (.19, -.02, .07))):
        objs.append(h.assign(h.skin_skeleton(
            [(sx * .09, 0, .92), knee, foot, (foot[0] + sx * .02, foot[1] - .15, .035)],
            [(0, 1), (1, 2), (2, 3)], [.088, .07, .052, .05], f"leg{sx}"), dark))
    objs.append(h.assign(h.metaballs([((.17, .01, 1.43), .07, (1.2, 1.3, .8)), ((-.17, .01, 1.43), .07, (1.2, 1.3, .8))], "delts"), cloth))
    objs.append(h.assign(h.metaballs([((0, .0, 1.2), .15, (1.1, .75, 1.6))], "shirt"), h.mat("shirt", (0.004, 0.004, 0.006), rough=0.95, spec=0.1)))

    # head + hair built around the neck pivot, then turned 15 deg to screen right, chin down
    head = [h.assign(h.metaballs([((0, 0, .03), .05, (1, 1, 1.6)),                 # neck
                                   ((0, -.01, .12), .1, (.82, .95, 1.08)),          # skull
                                   ((0, -.045, .055), .062, (.95, 1, .8)),          # jaw
                                   ((0, -.1, .1), .016, (.8, 1, 1.6))], "head",      # nose
                                  resolution=.008), skin)]
    hair = h.metaballs([((0, .01, .18), .108, (.95, 1.05, .72)), ((0, .055, .12), .1, (.95, .9, 1)),
                        ((.07, .0, .15), .06), ((-.07, .0, .15), .06), ((0, .06, .05), .06, (1.1, .8, 1))],
                       "hair", resolution=.008, threshold=.5)
    head.append(h.assign(hair, hairm))
    # shaggy strands: (root, mid, tip); the long lock falls over the left eye (screen right)
    strands = [((.02, -.06, .22), (.06, -.12, .15), (.05, -.125, .07)),
               ((.05, -.05, .21), (.085, -.1, .14), (.08, -.1, .08)),
               ((-.02, -.06, .22), (-.03, -.12, .17), (-.01, -.12, .13)),
               ((-.06, -.04, .2), (-.095, -.08, .14), (-.095, -.07, .09)),
               ((.09, -.02, .17), (.11, -.03, .1), (.1, -.02, .05)),
               ((-.09, .0, .17), (-.11, .0, .1), (-.1, .01, .05)),
               ((0, .1, .14), (0, .13, .06), (.01, .12, .0)),
               ((.05, .09, .16), (.08, .12, .08), (.08, .1, .02)),
               ((-.05, .09, .16), (-.08, .12, .08), (-.08, .1, .02)),
               # shaggy outline: tips that break the cap's round silhouette
               ((.08, .04, .2), (.13, .05, .15), (.15, .06, .08)), ((-.08, .04, .2), (-.13, .05, .15), (-.15, .06, .08)),
               ((.03, .11, .2), (.06, .17, .13), (.07, .18, .05)), ((-.03, .11, .2), (-.06, .17, .13), (-.07, .17, .06)),
               ((.04, .03, .25), (.09, .05, .29), (.14, .07, .27)), ((-.03, .05, .25), (-.07, .09, .29), (-.11, .12, .26)),
               ((0, .07, .24), (.01, .14, .26), (.03, .2, .22))]
    for i, (a, b, c) in enumerate(strands):
        head.append(h.assign(h.skin_skeleton([a, b, c], [(0, 1), (1, 2)], [.036, .024, .005], f"strand{i}"), hairm))
    piv = bpy.data.objects.new("neck", None)
    bpy.context.scene.collection.objects.link(piv)
    piv.location = (0, 0, 1.6)
    piv.rotation_euler = (math.radians(9), 0, math.radians(15))
    for o in head:
        o.parent = piv
    objs += head

if PASS != "body":
    objs.append(h.assign(loft(SKIRT, "skirt"), cloth))

# light: violet-white key low and in front (the aura), cool blue rim behind-left,
# violet rim behind-right, low rims for the legs, almost no fill
w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
h.light("AREA", (0.5, -2.0, 0.1), (0, 0, 1.4), 70, (0.75, 0.6, 1.0), 1.2, "key")
h.rim(-1, 2.2, (0, 0, 1.3), 2200, (0.35, 0.5, 1.0), 0.8)
h.rim(1, 2.0, (0, 0, 1.3), 2200, (0.65, 0.4, 1.0), 0.8)
h.rim(-1, 0.6, (0, 0, 0.6), 1200, (0.35, 0.5, 1.0), 0.8)
h.rim(1, 0.6, (0, 0, 0.6), 1200, (0.65, 0.4, 1.0), 0.8)
h.fill((3, -3, 1.5), (0, 0, 1.2), 15, (0.6, 0.6, 1.0))

a = math.radians(22)
h.camera((3.2 * math.sin(a), -3.2 * math.cos(a), 0.45), (0, 0, 0.98), lens=35, name="wide")
b = math.radians(32)
h.camera((2.4 * math.sin(b), -2.4 * math.cos(b), 1.62), (0, 0, 1.52), lens=85, name="close")
RES = (500, 900)
SAMPLES = 16
