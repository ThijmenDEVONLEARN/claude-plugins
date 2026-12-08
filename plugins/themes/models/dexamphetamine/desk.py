# "Locked In" S1/S6 wide + S2 over-the-shoulder: a person at a desk at night, seen from
# behind, headphones on, lit only by the monitor. Run:
#   $PY ../../tools/render.py desk.py --out r       (cameras: wide, shoulder)
# Person faces +Y (toward the monitor); the camera sits behind. The screen plane emits but
# is hidden from the camera, so the screen is a transparent hole the SVG fills with a glow.
import math
from mathutils import Matrix

CYAN = (0.37, 0.89, 0.9)
AMBER = (1.0, 0.7, 0.25)

w = bpy.data.worlds.new("w")
bpy.context.scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.0005, 0.001, 0.001, 1)


def sheen(m, amount=1.0):
    """Fabric sheen: grazing light only, which is exactly a rim on a back-lit hoodie."""
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Sheen Weight"].default_value = amount
    b.inputs["Sheen Roughness"].default_value = 0.3
    return m


cloth = sheen(h.mat("hoodie", (0.012, 0.018, 0.02), rough=0.8, spec=0.3))
hair = sheen(h.mat("hair", (0.008, 0.008, 0.009), rough=0.45, spec=0.6), 0.8)
skin = h.mat("skin", (0.12, 0.07, 0.05), rough=0.5, spec=0.4)
gloss = h.mat("gloss", (0.01, 0.012, 0.014), rough=0.12, spec=1.0, coat=1.0)
matte = h.mat("matte", (0.008, 0.01, 0.011), rough=0.35, spec=0.6)

# body: one fused hoodie torso with sloping shoulders, leaning in a little
torso = h.metaballs([
    ((0, 0.04, 0.88), 0.16, (1.05, 0.68, 1.35)),
    ((0.13, 0.07, 1.01), 0.065, (1.5, 0.95, 0.7), (0, -16, 0)),
    ((-0.13, 0.07, 1.01), 0.065, (1.5, 0.95, 0.7), (0, 16, 0)),
    ((0, 0.05, 1.03), 0.1, (1.55, 0.85, 0.65)),
    ((0, 0.0, 1.09), 0.058, (1.75, 0.95, 0.7)),              # hood fold at the neck
    ((0.2, 0.17, 0.93), 0.055, (0.8, 1.7, 0.9), (32, 0, 0)),  # upper arms reaching forward
    ((-0.2, 0.17, 0.93), 0.055, (0.8, 1.7, 0.9), (32, 0, 0)),
], "torso", resolution=0.012)
h.assign(torso, cloth)
neck = h.metaballs([((0, 0.085, 1.14), 0.052, (1.0, 1.0, 1.2))], "neck", resolution=0.01)
h.assign(neck, skin)
head = h.metaballs([((0, 0.1, 1.255), 0.092, (0.86, 1.05, 1.08)),
                    ((0, 0.07, 1.29), 0.08, (0.98, 1.0, 0.9)),
                    ((0, 0.03, 1.235), 0.06, (0.9, 0.8, 1.1))], "hair", resolution=0.008)
h.displace(head, strength=0.006, size=0.02)  # short hair: a slightly broken outline
h.assign(head, hair)

# headphones: band over the crown, two cups with cushion rings
band = h.prim("torus", (0, 0.1, 1.27), name="band")
band.data.transform(Matrix.Rotation(math.radians(90), 4, "X") @ Matrix.Scale(0.11, 4)
                    @ Matrix.Diagonal((1, 1, 0.6, 1)))
band.data.update()
h.boolean(band, h.prim("cube", (0, 0.1, 1.155), (0.3, 0.3, 0.12), name="cut"))
h.assign(band, gloss)
for s in (1, -1):
    cup = h.prim("cylinder", (s * 0.112, 0.1, 1.245), (0.052, 0.052, 0.026), (0, 90, 0), name=f"cup{s}")
    bv = cup.modifiers.new("bev", "BEVEL")
    bv.width, bv.segments = 0.014, 4
    h.assign(cup, gloss)
    ring = h.prim("torus", (s * 0.09, 0.1, 1.245), (0.042, 0.042, 0.042), (0, 90, 0), name=f"pad{s}")
    h.assign(ring, matte)

# chair back, below the shoulders
chair = h.prim("cube", (0, -0.17, 0.66), (0.2, 0.03, 0.24), name="chair")
bv = chair.modifiers.new("bev", "BEVEL")
bv.width, bv.segments = 0.08, 4
h.assign(chair, matte)

# desk, keyboard, mug, monitor (frame with a hole) on a stand
desk = h.prim("cube", (0.4, 0.62, 0.72), (0.85, 0.38, 0.02), name="desk")
h.assign(desk, matte)
h.assign(h.prim("cube", (0.05, 0.42, 0.75), (0.22, 0.07, 0.01), name="kb"), gloss)
h.assign(h.prim("cylinder", (-0.3, 0.42, 0.79), (0.042, 0.042, 0.055), name="mug"), gloss)
MX, MY, MZ = 0.42, 0.85, 1.28
bez = h.prim("cube", (MX, MY, MZ), (0.29, 0.015, 0.185), name="bezel")
h.boolean(bez, h.prim("cube", (MX, MY - 0.02, MZ), (0.275, 0.05, 0.17), name="hole"))
h.assign(bez, gloss)
h.assign(h.prim("cube", (MX, MY + 0.05, 0.92), (0.03, 0.015, 0.18), name="neck"), gloss)
h.assign(h.prim("cube", (MX, MY + 0.02, 0.745), (0.13, 0.09, 0.008), name="foot"), gloss)
screen = h.prim("cube", (MX, MY - 0.004, MZ), (0.275, 0.002, 0.17), name="screen")
h.assign(screen, h.mat("scr", (0, 0, 0), emit=(*CYAN, 5)))
screen.visible_camera = False

# wall clock, up and right of the monitor
CLOCK = (0.62, 1.3, 1.6)
clock = h.prim("cylinder", CLOCK, (0.085, 0.085, 0.012), (90, 0, 0), name="clock")
bv = clock.modifiers.new("bev", "BEVEL")
bv.width, bv.segments = 0.01, 3
h.assign(clock, gloss)

# light: the monitor is the key (cyan area facing the person), small cyan kickers at the
# monitor's edges for the rim, one tiny amber accent by the clock (time)
h.light("AREA", (MX, MY - 0.03, MZ), (MX, -1, MZ), energy=260, color=CYAN, size=0.55, name="mon")
h.light("AREA", (MX - 0.3, MY - 0.05, MZ + 0.12), (0, 0.1, 1.2), energy=40, color=CYAN, size=0.15, name="rimL")
h.light("AREA", (MX + 0.3, MY - 0.05, MZ + 0.12), (0, 0.1, 1.2), energy=40, color=CYAN, size=0.15, name="rimR")
h.light("POINT", (CLOCK[0] - 0.1, CLOCK[1] - 0.15, CLOCK[2] - 0.05), (0, 0, 0), energy=1.5, color=AMBER, size=0.05, name="amber")

wide = h.camera((-0.4, -2.6, 1.42), (0.0, 1, 1.08), lens=45, name="wide")
wide.data.shift_x, wide.data.shift_y = -0.266, -0.041
sh = h.camera((-0.7, -0.8, 1.4), (0.1, 1, 1.25), lens=50, name="shoulder")
sh.data.shift_x, sh.data.shift_y = -0.1375, -0.144
RES = (800, 450)
SAMPLES = 24
PROBE = [("sTL", (MX - .275, MY - .004, MZ + .17)), ("sTR", (MX + .275, MY - .004, MZ + .17)), ("sBL", (MX - .275, MY - .004, MZ - .17)), ("sBR", (MX + .275, MY - .004, MZ - .17)),
         ("head", (0, 0.1, 1.28)), ("mon", (MX, MY, MZ)), ("clock", CLOCK), ("deskL", (-0.45, 0.24, 0.74)),
         ("deskR", (1.25, 0.24, 0.74)), ("shL", (-0.2, 0.05, 1.02)), ("cup", (0.15, 0.1, 1.26)), ("cupL", (-0.15, 0.1, 1.26))]
