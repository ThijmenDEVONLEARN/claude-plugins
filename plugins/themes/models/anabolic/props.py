# anabolic props: two crimp-cap vials (amber, garnet) and a capped syringe on a chrome tray
# (camera "glass"), and a loaded Olympic barbell on a rack (camera "iron").
# Run: $PY tools/render.py models/anabolic/props.py --out r   (h, bpy preloaded)
# The two groups sit 10 m apart so each camera sees only its own.

glass = h.mat("glass", (1, 1, 1), rough=0.02)
gb = glass.node_tree.nodes["Principled BSDF"]
gb.inputs["Transmission Weight"].default_value = 1.0
gb.inputs["IOR"].default_value = 1.5
amber = h.mat("amber", (0.85, 0.42, 0.04), rough=0.05, coat=1.0)
garnet = h.mat("garnet", (0.35, 0.02, 0.05), rough=0.05, coat=1.0)
alu = h.mat("alu", (0.8, 0.8, 0.83), rough=0.25, metal=1.0)
chrome = h.chrome()
iron = h.mat("iron", (0.03, 0.03, 0.035), rough=0.35, metal=0.6)
rubber = h.mat("rubber", (0.02, 0.02, 0.02), rough=0.5)
plastic = h.mat("plastic", (0.9, 0.9, 0.92), rough=0.15)


def vial(x, y, liquid, fill=0.65):
    r, ht = 0.11, 0.42
    h.assign(h.prim("cylinder", (x, y, ht / 2 + 0.02), (r, r, ht / 2)), glass)       # body
    h.assign(h.prim("cylinder", (x, y, ht * fill / 2 + 0.03), (r * 0.9, r * 0.9, ht * fill / 2)), liquid)
    h.assign(h.prim("cylinder", (x, y, ht + 0.055), (r * 0.55, r * 0.55, 0.04)), glass)  # neck
    h.assign(h.prim("cylinder", (x, y, ht + 0.115), (r * 0.72, r * 0.72, 0.04)), alu)    # crimp cap
    h.assign(h.prim("cylinder", (x, y, ht + 0.16), (r * 0.5, r * 0.5, 0.012)), plastic)  # flip top
    # etched label band: a slightly bigger dark ring (no text)
    h.assign(h.prim("cylinder", (x, y, ht * 0.42), (r * 1.01, r * 1.01, 0.08)), h.mat("lbl", (0.85, 0.82, 0.78), rough=0.6))


vial(-0.17, 0.05, amber, 0.7)
vial(0.16, 0.12, garnet, 0.55)
# syringe lying flat in front, capped
sx = 0.0
h.assign(h.prim("cylinder", (sx, -0.25, 0.045), (0.035, 0.035, 0.24), rot=(0, 90, 6)), glass)        # barrel
h.assign(h.prim("cylinder", (sx - 0.02, -0.25, 0.045), (0.03, 0.03, 0.18), rot=(0, 90, 6)), garnet)  # contents
h.assign(h.prim("cylinder", (sx + 0.3, -0.218, 0.045), (0.014, 0.014, 0.12), rot=(0, 90, 6)), plastic)  # cap
h.assign(h.prim("cylinder", (sx - 0.3, -0.282, 0.045), (0.012, 0.012, 0.09), rot=(0, 90, 6)), plastic)  # plunger rod
h.assign(h.prim("cylinder", (sx - 0.39, -0.291, 0.045), (0.05, 0.05, 0.008), rot=(0, 90, 6)), plastic)  # thumb rest
h.assign(h.prim("cylinder", (sx - 0.24, -0.276, 0.045), (0.06, 0.02, 0.006), rot=(0, 90, 6)), plastic)  # flange
# chrome tray with a raised rim
tray = h.prim("cube", (0, -0.05, -0.005), (0.62, 0.42, 0.012), name="tray")
h.assign(tray, chrome)
for (x, y, sx_, sy_) in ((0, -0.47, 0.62, 0.012), (0, 0.37, 0.62, 0.012), (-0.62, -0.05, 0.012, 0.42), (0.62, -0.05, 0.012, 0.42)):
    h.assign(h.prim("cube", (x, y, 0.02), (sx_, sy_, 0.03)), chrome)

# ---------- iron: barbell on a rack, 10 m to the right ----------
X = 10.0
h.assign(h.prim("cylinder", (X, 0, 1.2), (0.016, 0.016, 1.1), rot=(0, 90, 0)), chrome)        # bar
for s in (1, -1):
    for i, (rad, th) in enumerate(((0.225, 0.055), (0.225, 0.055), (0.17, 0.035))):        # 2 big + 1 small plate
        x = X + s * (0.62 + 0.06 * i + th / 2)
        h.assign(h.prim("cylinder", (x, 0, 1.2), (rad, rad, th / 2), rot=(0, 90, 0)), iron)
        h.assign(h.prim("torus", (x + s * th / 2, 0, 1.2), (rad * 0.92, rad * 0.92, rad * 0.35), rot=(0, 90, 0)), iron)  # bevel rim
        h.assign(h.prim("cylinder", (x + s * th / 2, 0, 1.2), (0.06, 0.06, 0.012), rot=(0, 90, 0)), chrome)        # hub
    h.assign(h.prim("cylinder", (X + s * 0.86, 0, 1.2), (0.03, 0.03, 0.1), rot=(0, 90, 0)), chrome)  # sleeve end
    h.assign(h.prim("cylinder", (X + s * 0.565, 0, 1.2), (0.045, 0.045, 0.012), rot=(0, 90, 0)), chrome)  # collar
    # rack upright with a J-hook
    h.assign(h.prim("cube", (X + s * 0.45, 0.05, 0.8), (0.04, 0.04, 0.8)), iron)
    h.assign(h.prim("cube", (X + s * 0.45, -0.03, 1.15), (0.035, 0.06, 0.02)), chrome)
    h.assign(h.prim("cube", (X + s * 0.45, 0.05, 0.02), (0.05, 0.25, 0.02)), iron)

w = bpy.data.worlds.new("w"); bpy.context.scene.world = w
w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.0, 0.0, 1)
for cx in (0, X):
    h.light("AREA", (cx + 0.2, 2.0, 1.6), (cx, 0, 0.6 if cx else 0.2), energy=900, color=(1, 0.1, 0.06), size=1.5, name="back")  # red backlight
    h.light("AREA", (cx - 1.6, -1.4, 2.6), (cx, 0, 0.5 if cx else 0.1), energy=700, color=(1, 0.97, 0.92), size=0.4, name="key")
    h.light("AREA", (cx + 2.0, -1.5, 0.6), (cx, 0, 0.3), energy=120, color=(0.8, 0.85, 1), size=3, name="fill")
h.camera((0.35, -1.9, 1.05), (0.0, 0, 0.18), lens=50, name="glass")
h.camera((X + 0.5, -3.4, 1.55), (X, 0, 1.0), lens=45, name="iron")
RES = (800, 640)
SAMPLES = 32
