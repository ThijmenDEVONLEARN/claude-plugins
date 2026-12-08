# Midsagittal cross-section of the mewing head: one flat part per render (PART env var),
# traced as an outline and drawn as ice line art in the SVG. Same camera as head.py.
# Parts: skin, cranium, maxilla (with hard palate), upteeth, mandible, lowteeth,
#        tonguelow, tonguehigh, airway, hyoid.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profile as P

PART = os.environ.get("PART", "tonguehigh")
RES = (640, 640)
SAMPLES = 1

S = {
    "skin": P.SKULL[:20] + [(11.5, -7.4, 0), (10.5, -8.8, 1), (11.0, -9.2, 0), (11.3, -10.8, 0), (9.6, -12.2, 1),
                            (5.0, -12.6, 0), (3.6, -14.0, 0), (3.4, -18, 0), (-6.2, -18, 0), (-6.6, -9.0, 0), (-7.4, -4.5, 0)],
    "cranium": [(-8.3, 1.0, 0), (-8.4, 5.0, 0), (-6.8, 9.0, 0), (-3.2, 12.0, 0), (2.0, 12.5, 0), (6.2, 10.8, 0),
                (8.8, 7.4, 0), (9.6, 4.2, 0), (9.0, 2.6, 1), (5.0, 2.0, 0), (1.0, 0.6, 0), (-2.0, -1.2, 0), (-5.6, -1.6, 0)],
    "maxilla": [(9.5, 1.2, 0), (10.0, -1.6, 0), (10.6, -4.4, 0), (10.3, -5.6, 1), (8.6, -5.2, 0), (5.0, -4.8, 0),
                (2.4, -4.6, 1), (2.6, -3.7, 0), (6.0, -3.6, 0), (8.0, -3.0, 0), (8.2, -0.6, 0)],
    "upteeth": [(10.4, -5.4, 0), (10.9, -6.6, 0), (10.5, -7.1, 1), (9.8, -6.5, 0), (9.6, -5.3, 1)],
    "mandible": [(-0.3, -0.6, 0), (0.6, -0.8, 0), (0.4, -6.4, 0), (5.0, -9.2, 0), (9.6, -9.0, 0), (9.9, -7.4, 1),
                 (10.6, -8.4, 0), (10.9, -10.8, 0), (9.4, -11.8, 1), (5.0, -9.6 - 0.8, 0), (-0.4, -7.0, 1), (-1.0, -3.0, 0)],
    "lowteeth": [(9.9, -7.2, 0), (10.3, -6.6, 1), (10.6, -7.0, 0), (10.6, -8.2, 0), (10.0, -8.4, 1)],
    "tonguelow": [(9.4, -7.6, 0), (8.6, -6.9, 0), (6.0, -6.6, 0), (3.4, -7.2, 0), (2.2, -8.6, 0), (2.4, -10.6, 0),
                  (4.4, -10.8, 0), (7.4, -9.4, 0), (9.2, -8.6, 0)],
    "tonguehigh": [(9.6, -6.0, 0), (8.6, -5.3, 0), (6.0, -5.0, 0), (3.6, -4.9, 0), (2.2, -5.9, 0), (2.0, -8.4, 0),
                   (2.4, -10.6, 0), (4.4, -10.8, 0), (7.4, -9.2, 0), (9.4, -7.6, 0)],
    "airway": [(1.2, -2.2, 0), (2.0, -2.6, 0), (1.6, -5.2, 0), (1.4, -9.0, 0), (1.6, -13.6, 0), (2.2, -18, 0),
               (0.6, -18, 0), (0.1, -13.6, 0), (-0.1, -9.0, 0), (0.2, -5.2, 0), (0.4, -3.0, 0)],
}

m = h.mat("flat", (0, 0, 0), emit=(1, 1, 1, 1))
if PART == "hyoid":
    ob = h.prim("sphere", (*P.tilt([(3.6, -12.4)])[0], 0), (0.55, 0.4, 0.4))
    h.assign(ob, m)
else:
    cu = bpy.data.curves.new(PART, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.resolution_u = 16
    sp = cu.splines.new("BEZIER")
    pts = P.tilt(S[PART])
    sp.bezier_points.add(len(pts) - 1)
    for bp, (u, v, sharp) in zip(sp.bezier_points, pts):
        bp.co = (u, v, 0)
        bp.handle_left_type = bp.handle_right_type = "VECTOR" if sharp else "AUTO"
    sp.use_cyclic_u = True
    cu.materials.append(m)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(PART, cu))
h.camera((0, -2, 100), (0, -2, 0), name=PART, ortho=32)
