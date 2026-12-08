"""Render a scene-building python file with headless bpy to PNG(s).

  PY=/path/to/venv/bin/python   # venv with the bpy wheel
  $PY render.py scene.py --out outdir [--res 800] [--samples 48] [--engine cycles|eevee]

scene.py is plain python run with `h` (blhelp) and `bpy` already imported. It builds
objects, lights and one or more cameras (h.camera / h.orbit_cameras). Every camera is
rendered to outdir/<camera name>.png with a transparent background (RGBA), which is
what trace.py wants. Optional globals the scene may set: RES=(w, h), SAMPLES=int.
"""
import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import blhelp as h  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--out", default="renders")
    ap.add_argument("--res", type=int, default=800, help="long side in px")
    ap.add_argument("--samples", type=int, default=48)
    ap.add_argument("--engine", default="cycles", choices=["cycles", "eevee"],
                    help="eevee needs a GPU/EGL; headless containers usually only have cycles")
    ap.add_argument("--only", help="comma list of camera names to render")
    ap.add_argument("--blend", help="also save the .blend here")
    a = ap.parse_args()

    h.reset()
    g = {"bpy": bpy, "h": h, "__name__": "__scene__", "__file__": a.scene}
    exec(compile(open(a.scene).read(), a.scene, "exec"), g)

    s = bpy.context.scene
    w, ht = g.get("RES", (a.res, a.res))
    if "RES" not in g:
        w = ht = a.res
    s.render.resolution_x, s.render.resolution_y = w, ht
    s.render.resolution_percentage = 100
    s.render.film_transparent = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Punchy"
    if a.engine == "eevee":
        s.render.engine = "BLENDER_EEVEE"
    else:
        s.render.engine = "CYCLES"
        s.cycles.device = "CPU"
        s.cycles.samples = g.get("SAMPLES", a.samples)
        s.cycles.use_denoising = True
        s.cycles.max_bounces = 4
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.blend))

    cams = [o for o in s.objects if o.type == "CAMERA"]
    if a.only:
        keep = a.only.split(",")
        cams = [c for c in cams if c.name in keep]
    if not cams:
        sys.exit("scene made no camera: call h.camera() or h.orbit_cameras()")
    os.makedirs(a.out, exist_ok=True)
    for c in cams:
        s.camera = c
        s.render.filepath = os.path.abspath(os.path.join(a.out, c.name + ".png"))
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print(f"rendered {s.render.filepath} {w}x{ht} in {time.time() - t:.1f}s")


if __name__ == "__main__":
    main()
