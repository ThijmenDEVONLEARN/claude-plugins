# Hero: man in a black ice tub, seen from behind and above, cold dawn light.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "body.py")).read())

skin = h.mat("skin", (0.22, 0.23, 0.24), rough=0.35, spec=0.7, coat=0.4)   # wet skin, grey so the light colours it
man(seat=0.24, arms="rim", m=skin)
# tub: open cylinder with a rounded rim, water at chest height
tub = h.prim("cylinder", (0, 0, 0.37), (0.66, 0.66, 0.37), name="tub")
inner = h.prim("cylinder", (0, 0, 0.45), (0.6, 0.6, 0.37), name="cut")
h.boolean(tub, inner)
h.assign(tub, h.mat("tubm", (0.012, 0.013, 0.015), rough=0.8, spec=0.25))
bpy.ops.mesh.primitive_torus_add(location=(0, 0, 0.74), major_radius=0.63, minor_radius=0.035)
rimr = bpy.context.active_object
for p in rimr.data.polygons: p.use_smooth = True
h.assign(rimr, h.mat("rimm", (0.02, 0.02, 0.025), rough=0.15, spec=0.9, coat=1.0))
water = h.prim("cylinder", (0, 0, 0.6), (0.61, 0.61, 0.01), name="water")
h.assign(water, h.mat("water", (0.005, 0.02, 0.03), rough=0.04, spec=1.0))

w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.02, 0.03, 1)
h.light("AREA", (-2.5, 1.5, 3.2), (0, 0, 0.9), 220, (0.75, 0.9, 1.0), 1.5, "key")        # cool key upper left
h.light("AREA", (1.6, -2.4, 1.4), (0, 0, 0.95), 2200, (0.55, 0.9, 1.0), 0.4, "rimR")      # rim from the far right
h.light("AREA", (-1.8, -2.4, 1.2), (0, 0, 0.95), 1200, (0.6, 0.85, 1.0), 0.4, "rimL")
h.light("AREA", (0, 2.5, 3.5), (0, 0, 0.6), 50, (0.6, 0.75, 0.9), 4.0, "fill")
h.camera((-0.75, 2.0, 1.45), (0, -0.15, 0.72), lens=42, name="cam_tub")
RES = (640, 560)
SAMPLES = 24
