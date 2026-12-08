# Bedside digital alarm clock, slightly turned. The face is left dark: the gold "4:00"
# segments are drawn as SVG on it. Prints the face corners in pixels for that overlay.
import math
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
RES = (520, 340)
SAMPLES = 14
body = h.mat("body", (0.03, 0.033, 0.04), rough=0.4, spec=0.6)
face = h.mat("face", (0.003, 0.003, 0.004), rough=0.7, spec=0.2)
glow = h.mat("glow", (0.9, 0.6, 0.2), rough=0.5, emit=(1.0, 0.6, 0.18, 3))
b = h.prim("cube", (0, 0, 0.45), (1.0, 0.42, 0.45), name="clockbody")
bev = b.modifiers.new("bev", "BEVEL"); bev.width = 0.15; bev.segments = 5
h.assign(b, body)
f = h.prim("cube", (0, -0.41, 0.47), (0.82, 0.03, 0.32), name="face")
bev = f.modifiers.new("bev", "BEVEL"); bev.width = 0.04; bev.segments = 3
h.assign(f, face)
# warm spill on the nightstand-facing edge so the digits seem to light the body
s = h.prim("cube", (0, -0.43, 0.13), (0.6, 0.01, 0.008), name="spill")
h.assign(s, glow)
root = bpy.data.objects.new("root", None); bpy.context.scene.collection.objects.link(root)
for o in (b, f, s):
    o.parent = root
root.rotation_euler = (0, 0, math.radians(-22))
w = bpy.context.scene.world or bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.0, 0.0, 0.0, 1)
h.light("AREA", (0, -1.2, 0.5), (0, 0, 0.45), 40, (1.0, 0.62, 0.2), 1.2, "digits")
h.light("AREA", (2.5, 2.0, 2.4), (0, 0, 0.5), 700, (0.45, 0.58, 0.85), 1.5, "window")
cam = h.camera((-0.9, -4.6, 1.5), (0, 0, 0.45), lens=50, name="clock")
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = RES
bpy.context.view_layer.update()
for c in ((-0.78, -0.44, 0.77), (0.78, -0.44, 0.77), (0.78, -0.44, 0.17), (-0.78, -0.44, 0.17)):
    p = root.matrix_world @ Vector(c)
    u = world_to_camera_view(sc, cam, p)
    print("FACE", round(u.x * RES[0], 1), round((1 - u.y) * RES[1], 1))
