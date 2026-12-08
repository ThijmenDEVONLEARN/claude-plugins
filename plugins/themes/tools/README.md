# Figures from Blender to layered vector SVG

Build a figure in Blender with Python, render it, then trace the render into stacked
vector tone layers for a theme backdrop scene. The result has no `<image>` and every
layer is a `<path id>`, so CSS can animate each one.

```
scene.py --render.py--> front.png (RGBA, transparent bg) --trace.py--> <g id="bb"> 5 paths
```

Python: `PY=/tmp/claude-0/s/043917509924/scratchpad/bl/bin/python` (bpy 5.3, potracer,
pillow, numpy). Screenshots: `node` with `/opt/node22/lib/node_modules/playwright`.

## Files

| file | what |
| --- | --- |
| `render.py` | runs a scene file with headless bpy, renders every camera to `<out>/<camera>.png` |
| `blhelp.py` | helpers the scene file gets as `h`: lights, studio, materials, metaballs, skin skeleton, displace, bulge, primitives, booleans, cameras |
| `trace.py` | PNG to `<g>`/`<symbol>` with N tone layers, char count, `--budget` |
| `examples/bodybuilder.py` | the worked example: a double-biceps bodybuilder from metaball muscles |
| `examples/compose_proof.py` | places a traced figure in an animated 1600x900 scene |
| `proof-bodybuilder.svg` | its output |

## Worked example

```sh
T=/home/user/claude-plugins/plugins/themes/tools
cd /tmp/claude-0/s/043917509924/scratchpad/<you>          # work in your own folder
$PY $T/render.py $T/examples/bodybuilder.py --out r --samples 48      # ~5 s per camera
$PY $T/trace.py r/front.png --layers 5 --height 700 --scale 0.6 --id bb \
    --ramp "#140404,#4a0c0a,#9c1f17,#e0533c,#f3eeea" --out bb.part --preview bb.svg
python3 $T/examples/compose_proof.py bb.part scene.svg
```

`trace.py` prints e.g. `bb: 25642 chars, 486x700 units, scale 0.60, thresholds 90,107,117,133`.

### The scene file

Plain Python; `h` (blhelp) and `bpy` are preloaded and the scene is empty. Make objects,
lights and at least one camera. Optional globals: `RES = (w, h)`, `SAMPLES = 48`.

```python
body = h.metaballs([((0, 0, 1.3), 0.2, (1.2, 0.8, 1.1)),      # (centre, radius, axis scale, rot deg)
                    ((0, 0, 1.7), 0.1)], "torso")
h.assign(body, h.skin((0.4, 0.17, 0.09)))
h.studio(rim_color=(1, 0.05, 0.03), key_color=(0.85, 0.9, 1))
h.camera((0, -5.2, 0.85), (0, 0, 0.98), lens=55, name="front")
h.orbit_cameras((0, 0, 0.98), dist=5.2, height=0.85, angles=(25, -25))  # extra angles
```

render.py flags: `--res 800` (long side), `--samples`, `--only front,cam25`,
`--blend file.blend` (save to inspect in a real Blender), `--engine eevee` (needs a GPU:
fails headless here, Cycles CPU is the default and takes 3-5 s at 640x800).

### Making organic shapes fast

- **Metaballs** (`h.metaballs`): best for bodies and creatures. `radius` is the visible
  radius of a lone blob. Blobs in ONE call fuse into smooth skin. Make each muscle or
  part its own call (own object): overlaps then meet in a crease, and creases are what
  read as definition. All-in-one looks like a dough figure; all-separate looks like a
  balloon animal. The example uses one fused core (ribcage, waist, abs, lats, traps)
  plus separate pecs, delts, biceps, triceps, forearms, thighs, shins and head.
  A negative radius carves (eye sockets, linea alba).
- **Skin skeleton** (`h.skin_skeleton(verts, edges, radii)`): tubes along a vertex
  graph + subdivision: tails, tentacles, branches, wire figures.
- **Sculpt-ish**: `h.displace` (noise: rock, bark, veins), `h.bulge(ob, centre, r, amt)`
  (inflate/carve brush; call `h.apply_mods` first), `h.smooth_mesh`.
- **Hard surface**: `h.prim` + `h.boolean(ob, cutter, "DIFFERENCE")`.
- `h.mirror_x(blobs)` mirrors a list of blob specs to the other side.

## trace.py

Silhouette (alpha) = layer 0 in the darkest ramp color. Luminance inside it is cut at
N-1 quantiles; layer i = every pixel at least that bright. Layers stack, so there are
never gaps between tones. Each layer is potraced into one path with relative commands
and 1-decimal coordinates.

- `--layers N` and `--ramp` (N hex colors, darkest first). `--thresholds 90,110,...`
  pins the cuts (use it to keep tones stable between renders of one series).
- `--height` scales to SVG units; `--symbol` gives `<symbol viewBox>` to reuse with `<use>`.
- `--scale` downsamples before tracing: the main knob for size. `--turd` drops specks,
  `--opttol` merges curves, `--blur` smooths tone edges.
- `--budget N` coarsens step by step until the snippet is at most N chars.
- Paths get `id="ID-0"` (silhouette) to `ID-{N-1}` (highlights). Reuse the silhouette as
  a clip for light sweeps: `<clipPath id="c"><use href="#ID-0"/></clipPath>`.

### Char cost (measured on the bodybuilder, 700 units tall)

| layers | scale 1.0 | 0.6 | 0.4 |
| --- | --- | --- | --- |
| 3 | 20.3k | 13.5k | 10.3k |
| 4 | 28.6k | 19.9k | 14.7k |
| 5 | 36.9k | 25.6k | 19.0k |

A scene should stay under about 55k chars, so plan **one hero figure at 15-25k**, or two
or three smaller ones at 8-12k each (3-4 layers, scale 0.4, `--budget`). Cost follows
the length of the outlines, not the output size: busy shading (noise, many highlights)
costs more than smooth forms. The run takes about a second.

## Making it look good

- **Rim light first.** Two strong colored rims behind the figure (`h.rim`, or
  `h.studio`, plus low rims for the legs) draw a bright edge that survives posterizing
  and pulls the figure off a dark backdrop. Then one hard key for the chrome highlights
  and a weak cool fill so shadows keep a tone.
- **Silhouette first.** Pose for a readable outline: limbs away from the body, gaps
  between arms and head, a strong V or S shape. Check the render as a flat black shape;
  if that doesn't read, no shading will save it. Front views with clear negative space
  read best at backdrop sizes.
- **3-5 tone layers.** 3 is poster-like and cheap, 5 gives sculpted muscle. More only
  adds chars. Pick the ramp from the theme's palette: near-black silhouette, two
  mid-tones in the theme hue, a bright accent, a near-white for specular highlights.
- **Glossy materials** (low roughness + coat, `h.skin(oiled=True)`, `h.chrome()`) give the
  crisp highlights that become the top layer. Matte surfaces trace to mush. Full
  `h.chrome()` mirrors the world, which is black by default: give it lights or a
  bright `studio(world=...)` to reflect, or it renders as a black ball.
- **Look at it.** Screenshot the composed scene with playwright and read it at full
  size and at 50%. Iterate on the 3D model, not on the SVG.
- **Animate cheaply**: scale the figure group from its feet (`transform-origin`) for
  breathing/pump, fade the highlight layer, run a clipped gradient band across it for
  a light sweep. Put the resting state in the markup (reduced motion shows only that)
  and don't set `transform` attributes on elements CSS animates (CSS replaces them; wrap
  in a `<g>` instead).
- Keep the figure to one side; the middle and the bottom belong to the text and the
  message box.
