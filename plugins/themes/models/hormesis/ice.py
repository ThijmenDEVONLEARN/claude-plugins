# One melted ice cube, top-down three-quarter view, bright edges.
cube = h.prim("cube", (0, 0, 0), (0.025, 0.025, 0.022), rot=(8, -6, 25), name="ice")
bev = cube.modifiers.new("bev", "BEVEL"); bev.width = 0.009; bev.segments = 3
h.subdivide(cube, 2)
h.displace(cube, 0.002, 0.02)
h.assign(cube, h.mat("icem", (0.6, 0.85, 0.95), rough=0.15, spec=0.8, coat=1.0))
h.light("AREA", (-0.15, -0.1, 0.25), (0, 0, 0), 4, (0.8, 0.95, 1.0), 0.05, "k")
h.light("AREA", (0.2, 0.15, 0.05), (0, 0, 0), 6, (0.7, 0.95, 1.0), 0.03, "r")
h.camera((0, -0.14, 0.14), (0, 0, 0), lens=60, name="cam_ice")
RES = (240, 220)
SAMPLES = 16
