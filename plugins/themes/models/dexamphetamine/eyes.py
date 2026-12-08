# "Locked In" S3: upper face strip lit from below by the monitor. Neutral, no identity.
#   $PY ../../tools/render.py eyes.py --out r
# The lids are modelled CLOSED (smooth lid bulges, crease shadows, brow, nose bridge): this is
# the skin layer only. The open eye (almond opening, whites, iris #0c2a2c, pupil, glints) and
# the blink lid are drawn as SVG paths on top in the theme, so the blink can cover the iris
# exactly. Real scale in metres; face looks along -Y at the camera (the monitor sits under it).
CYAN = (0.37, 0.89, 0.9)

skin = h.mat("skin", (0.2, 0.13, 0.1), rough=0.5, spec=0.4)

balls = [
    ((0, 0.07, 0.015), 0.085, (1.0, 1.05, 1.15)),             # skull/forehead mass
    ((0, -0.03, 0.02), 0.012, (1.0, 0.8, 1.0)),                # glabella
    ((0, -0.034, -0.026), 0.012, (1.0, 1.1, 2.2)),             # nose bridge, forward so it catches light
]
for s in (1, -1):
    x = s * 0.031
    balls += [
        ((s * 0.036, -0.022, 0.021), 0.014, (2.0, 0.8, 0.55), (0, s * -6, 0)),  # brow, tilted down at the outside
        ((s * 0.054, -0.004, -0.032), 0.026, (1.2, 1.0, 0.9)),  # cheekbone
        ((x, -0.03, 0.002), -0.012, (1.7, 0.9, 0.8)),           # shallow almond socket
        ((x, -0.017, -0.001), 0.0105, (1.45, 1.0, 0.85)),       # closed lid over the eyeball
        ((x, -0.016, 0.0075), 0.009, (1.7, 0.9, 0.5)),          # upper fold under the brow (crease + hood)
    ]
face = h.metaballs(balls, "face", resolution=0.002)
h.assign(face, skin)

h.light("AREA", (0, -0.45, -0.07), (0, 0, 0.0), energy=5, color=CYAN, size=0.35, name="mon")
h.light("AREA", (0, -0.3, 0.4), (0, 0, 0.0), energy=0.25, color=CYAN, size=0.5, name="spill")  # faint top spill: lit-to-shadow step under the brow

cam = h.camera((0, -0.7, 0.006), (0, 0, 0.006), lens=85, name="eyes")
cam.data.shift_x = -0.275
RES = (800, 110)
SAMPLES = 24
