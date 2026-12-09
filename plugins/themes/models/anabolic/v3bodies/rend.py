# usage: POSE=.. PASS=shade|id $PY rend.py scene.py out.png
import os, sys
sys.path.insert(0, "/home/user/claude-plugins/plugins/themes/tools")
import bpy, blhelp as h
h.reset()
scene, out = sys.argv[1], sys.argv[2]
g = {"bpy": bpy, "h": h, "__name__": "__scene__", "__file__": scene}
exec(compile(open(scene).read(), scene, "exec"), g)
s = bpy.context.scene
s.render.resolution_x, s.render.resolution_y = g["RES"]
s.render.resolution_percentage = 100
s.render.film_transparent = True
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGBA"
s.render.engine = "CYCLES"; s.cycles.device = "CPU"
if os.environ.get("PASS") == "id":
    s.view_settings.view_transform = "Standard"
    s.cycles.samples = 1; s.cycles.use_denoising = False
    s.cycles.filter_width = 0.01
    s.render.dither_intensity = 0
else:
    s.view_settings.view_transform = "AgX"
    s.cycles.samples = 24; s.cycles.use_denoising = True; s.cycles.max_bounces = 3
s.render.filepath = os.path.abspath(out)
bpy.ops.render.render(write_still=True)
