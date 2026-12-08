# Unlit palette render for tracing: $PY flat_render.py out_dir [cams]  (W, CAMS env as level0)
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
import blhelp as h  # noqa: E402

os.environ["FLAT"] = "1"
h.reset()
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "level0.py")).read(), {"bpy": bpy, "h": h, "__name__": "x"})
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.device = "CPU"
s.cycles.samples = 6
s.cycles.use_denoising = False
s.cycles.max_bounces = 0
s.view_settings.view_transform = "Standard"
s.render.film_transparent = False
s.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.79, 0.69, 0.22, 1)  # fog e6d880 linear
for c in [o for o in s.objects if o.type == "CAMERA"]:
    s.camera = c
    s.render.filepath = os.path.abspath(os.path.join(sys.argv[1], c.name + ".png"))
    bpy.ops.render.render(write_still=True)
    print("rendered", c.name)
