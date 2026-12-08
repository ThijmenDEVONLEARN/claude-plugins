"""Trace a rendered PNG into a layered vector SVG snippet (no raster).

  $PY trace.py front.png --layers 5 --ramp "#1a0505,#5a0f0c,#a3221a,#e8553e,#f4f1ee" \
      --height 700 --id bb --budget 20000 --out bb.svg.part --preview bb.svg

How: the alpha channel is the silhouette (layer 0, darkest ramp color). Luminance inside
it is posterized into N-1 more levels; each level is the set of pixels at least that
bright, so layers STACK (every layer sits fully on top of the one below, no gaps).
Each layer is traced with potrace, written as one <path> with relative commands and
coordinates rounded to 1 decimal. If --budget is given the trace gets coarser
(downscale + bigger speck removal) until the snippet fits.

Output: <g id="ID"> (or <symbol id="ID" viewBox> with --symbol) holding paths with
id="ID-0" (silhouette) .. "ID-{N-1}" (highlights), so a scene can animate layers
separately in CSS or reuse the silhouette as a clip: <clipPath><use href="#ID-0"/></clipPath>.
"""
import argparse
import sys

import numpy as np
import potrace
from PIL import Image, ImageFilter


def num(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    if s.startswith("0."):
        s = s[1:]
    elif s.startswith("-0."):
        s = "-" + s[2:]
    return "0" if s in ("", "-0", "-") else s


def join(vals, prev=""):
    """Numbers with the fewest separators: '-' and '.' after a decimal need no space."""
    out = ""
    for v in vals:
        t = num(v)
        last = _last(prev + out)
        if (prev + out) and not (t[0] == "-" or (t[0] == "." and "." in last)) and (prev + out)[-1] not in "MlcLCz":
            out += " "
        out += t
    return out


def _last(s):
    i = len(s)
    while i and (s[i - 1].isdigit() or s[i - 1] == "."):
        i -= 1
    return s[i:]


def path_d(curves, k):
    """potrace curves -> compact relative path data. k = output units per pixel."""
    d = ""
    for c in curves:
        r = lambda p: (round(p.x * k, 1), round(p.y * k, 1))
        cx, cy = r(c.start_point)
        d += "M" + join([cx, cy], "M")
        cmd = ""
        for seg in c.segments:
            pts = [r(seg.c), r(seg.end_point)] if seg.is_corner else [r(seg.c1), r(seg.c2), r(seg.end_point)]
            vals = []
            if seg.is_corner:
                for x, y in pts:  # corner = two straight lines
                    vals += [x - cx, y - cy]
                    cx, cy = x, y
                want = "l"
            else:
                vals = [v for x, y in pts for v in (x - cx, y - cy)]
                cx, cy = pts[2]
                want = "c"
            if cmd != want:
                d += want
                cmd = want
            d += join(vals, d)
        d += "z"
    return d


# self-check of the number packing (cheap, runs on import)
assert join([0.5, -0.25, 12.0, 0.3]) == ".5-.2 12 .3"
assert join([1.5, 0.5], "c") == "1.5.5"


def masks(img, n, blur, thresholds=None):
    a = np.asarray(img.getchannel("A")) > 127
    rgb = img.convert("RGB")
    if blur:
        rgb = rgb.filter(ImageFilter.GaussianBlur(blur))
    lum = np.asarray(rgb.convert("L"), dtype=float)
    inside = lum[a]
    if thresholds is None:
        # quantiles inside the silhouette, skewed so the top layers stay small highlights
        qs = [(i / n) ** 0.8 for i in range(1, n)]
        thresholds = [float(np.quantile(inside, q)) for q in qs] if inside.size else []
    return [a] + [a & (lum >= t) for t in thresholds], thresholds


def trace(png, layers=5, ramp=None, height=None, ident="fig", scale=1.0, turd=8,
          alphamax=1.0, opttol=0.4, blur=1.0, symbol=False, thresholds=None):
    img = Image.open(png).convert("RGBA")
    bbox = img.getchannel("A").point(lambda v: 255 if v > 127 else 0).getbbox()
    if not bbox:
        raise SystemExit("no opaque pixels: render with a transparent background")
    pad = 2
    bbox = (max(bbox[0] - pad, 0), max(bbox[1] - pad, 0), min(bbox[2] + pad, img.width), min(bbox[3] + pad, img.height))
    img = img.crop(bbox)
    if scale != 1.0:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    k = (height / img.height) if height else (1 / scale)
    ms, th = masks(img, layers, blur, thresholds)
    ramp = ramp or ["#%02x%02x%02x" % ((40 + 200 * i // max(1, layers - 1),) * 3) for i in range(layers)]
    if len(ramp) < layers:
        raise SystemExit(f"ramp has {len(ramp)} colors, need {layers}")
    paths = []
    for i, m in enumerate(ms):
        if not m.any():
            continue
        curves = potrace.Bitmap(~m).trace(turdsize=turd, alphamax=alphamax, opttolerance=opttol)
        d = path_d(curves, k)
        if d:
            paths.append(f'<path id="{ident}-{i}" fill="{ramp[i]}" d="{d}"/>')
    w, h = round(img.width * k, 1), round(img.height * k, 1)
    if symbol:
        out = f'<symbol id="{ident}" viewBox="0 0 {num(w)} {num(h)}" fill-rule="evenodd">' + "".join(paths) + "</symbol>"
    else:
        out = f'<g id="{ident}" fill-rule="evenodd">' + "".join(paths) + "</g>"
    return out, (w, h), th


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("png")
    ap.add_argument("--layers", type=int, default=5, help="tone layers incl. silhouette (3-5 reads best)")
    ap.add_argument("--ramp", help="comma list of hex colors, darkest (silhouette) first")
    ap.add_argument("--thresholds", help="comma list of N-1 luminance cutoffs 0-255 (default: quantiles)")
    ap.add_argument("--height", type=float, help="output height in SVG units (default: pixels)")
    ap.add_argument("--id", default="fig")
    ap.add_argument("--scale", type=float, default=1.0, help="downscale before tracing (fewer nodes)")
    ap.add_argument("--turd", type=int, default=8, help="drop specks smaller than this many px")
    ap.add_argument("--opttol", type=float, default=0.4, help="curve merge tolerance (higher = fewer nodes)")
    ap.add_argument("--blur", type=float, default=1.0, help="blur luminance before posterizing (px)")
    ap.add_argument("--budget", type=int, help="max chars; coarsen until the snippet fits")
    ap.add_argument("--symbol", action="store_true", help="emit <symbol viewBox> instead of <g>")
    ap.add_argument("--out", help="write snippet here (default stdout)")
    ap.add_argument("--preview", help="also write a standalone SVG for looking at")
    a = ap.parse_args()

    ramp = a.ramp.split(",") if a.ramp else None
    th = [float(t) for t in a.thresholds.split(",")] if a.thresholds else None
    scale, turd, opttol = a.scale, a.turd, a.opttol
    while True:
        snip, (w, h), used = trace(a.png, a.layers, ramp, a.height, a.id, scale, turd, 1.0, opttol, a.blur, a.symbol, th)
        if not a.budget or len(snip) <= a.budget or scale < 0.15:
            break
        print(f"  {len(snip)} chars > {a.budget}: coarsening (scale {scale:.2f})", file=sys.stderr)
        scale *= 0.85
        turd = int(turd * 1.3) + 1
        opttol = min(opttol + 0.1, 1.0)
    if a.budget and len(snip) > a.budget:
        print(f"WARNING: still {len(snip)} chars, over budget {a.budget}", file=sys.stderr)
    if a.out:
        open(a.out, "w").write(snip)
    else:
        print(snip)
    if a.preview:
        bg = ""
        open(a.preview, "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {num(w)} {num(h)}">'
            f'<rect width="100%" height="100%" fill="#202028"/>{bg}{snip}</svg>')
    print(f"{a.id}: {len(snip)} chars, {w}x{h} units, scale {scale:.2f}, thresholds "
          + ",".join(f"{t:.0f}" for t in used), file=sys.stderr)


if __name__ == "__main__":
    main()
