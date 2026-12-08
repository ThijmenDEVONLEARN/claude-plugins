# Man on the sauna bench from behind: elbows on knees, towel over the shoulders, warm rim from the stove.
# Reused (tinted red) for the red-light scene.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "body.py")).read())

skin = h.mat("skin", (0.3, 0.17, 0.1), rough=0.3, spec=0.7, coat=0.6)   # sweaty skin
man(seat=0.45, lean=0.08, arms="knees", m=skin)
z, f = 0.45, 0.08
towel = h.metaballs([((0, 0.1 - f * 0.9, z + 0.68), 0.1, (2.3, 0.6, 0.45)),        # across the shoulders
                     ((0.21, 0.04 - f * 0.8, z + 0.65), 0.085, (1.1, 1.3, 1.0)),      # over each shoulder
                     ((-0.21, 0.04 - f * 0.8, z + 0.65), 0.085, (1.1, 1.3, 1.0)),
                     ((0.04, 0.14 - f * 0.7, z + 0.5), 0.1, (1.5, 0.35, 1.5), (0, 8, 0))],  # hanging down the back
                    "towel", resolution=0.01)
h.assign(towel, h.mat("cloth", (0.75, 0.72, 0.68), rough=0.9))
cedar = h.mat("cedar", (0.42, 0.2, 0.08), rough=0.55, spec=0.3)
for k in range(6):
    h.assign(h.prim("cube", (0, -0.25 + k * 0.09, z - 0.02), (0.6, 0.04, 0.018), name=f"slat{k}"), cedar)
w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.01, 0.005, 1)
h.light("AREA", (1.8, -1.6, 0.9), (0, 0, 1.0), 1800, (1.0, 0.5, 0.15), 0.4, "stove_rim")
h.light("AREA", (-1.6, -1.8, 1.6), (0, 0, 1.0), 700, (1.0, 0.7, 0.4), 0.4, "rimL")
h.light("AREA", (0.5, 2.5, 3.0), (0, 0, 0.9), 120, (1.0, 0.75, 0.5), 3.0, "top")
h.camera((0.5, 2.5, 1.25), (0, -0.1, 0.8), lens=42, name="cam_bench")
RES = (520, 620)
SAMPLES = 16
