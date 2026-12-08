# Fluted Doric column: full (x=-2) and broken with a fallen chunk (x=+2).
# Run: $PY tools/render.py column.py --out r   -> colA.png (full), colB.png (broken)
import math

marble = h.mat("marble", (0.86, 0.80, 0.90), rough=0.45, spec=0.3)


def shaft(x, hgt):
    s = h.prim("cylinder", (x, 0, hgt / 2), (0.2, 0.2, hgt / 2), name="shaft")
    s.scale = (0.2, 0.2, hgt / 2)
    for i in range(16):                               # flutes: shallow grooves cut lengthwise
        a = 2 * math.pi * i / 16
        c = h.prim("cylinder", (x + 0.215 * math.cos(a), 0.215 * math.sin(a), hgt / 2), (0.035, 0.035, hgt), name="f")
        h.boolean(s, c, "DIFFERENCE")
    return h.assign(s, marble)


def base(x):
    h.assign(h.prim("cube", (x, 0, -0.06), (0.3, 0.3, 0.06)), marble)            # stylobate step


shaft(-2, 2.2)
base(-2)
h.assign(h.prim("cylinder", (-2, 0, 2.27), (0.26, 0.26, 0.07)), marble)       # echinus
h.assign(h.prim("cone", (-2, 0, 2.22), (0.26, 0.26, 0.06), rot=(180, 0, 0)), marble)
h.assign(h.prim("cube", (-2, 0, 2.39), (0.3, 0.3, 0.05)), marble)            # abacus

b = shaft(2, 1.6)
base(2)
cut = h.prim("cube", (2, 0, 1.75), (0.6, 0.6, 0.25), rot=(0, 24, 8), name="snap")
h.boolean(b, cut, "DIFFERENCE")                                                # snapped top
nick = h.prim("cube", (2.2, -0.1, 1.38), (0.12, 0.2, 0.08), rot=(0, -30, 20), name="nick")
h.boolean(b, nick, "DIFFERENCE")
chunk = h.prim("cylinder", (2.68, -0.05, 0.2), (0.2, 0.2, 0.17), rot=(0, 84, 12), name="chunk")
h.boolean(chunk, h.prim("cube", (2.95, 0, 0.3), (0.15, 0.4, 0.2), rot=(0, 30, 10)), "DIFFERENCE")
h.assign(chunk, marble)

w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.01, 0.04, 1)
for x in (-2, 2):
    T = (x, 0, 1.1)
    h.light("AREA", (x + 3, -2.5, 1.6), T, 900, (1.0, 0.3, 0.65), 1.5, "key_pink")
    h.light("AREA", (x - 2.4, 2.6, 2.6), T, 2600, (0.2, 0.95, 1.0), 0.8, "rim_cyan")
    h.light("AREA", (x - 1, -4, 1.5), T, 120, (0.7, 0.6, 1.0), 4, "fill_lav")
h.camera((-2, -8, 1.2), (-2, 0, 1.2), name="colA", ortho=2.7)
h.camera((2.25, -8, 0.85), (2.25, 0, 0.85), name="colB", ortho=2.0)
RES = (360, 480)
SAMPLES = 16
