# Standing monk seen from behind (camera at -Y, figure faces +Y): robe, hands clasped
# behind the back, a scarf hanging down the back. The scarf glows (emission) so it
# becomes the brightest trace layer and gets the scene's one saturated ember.
RES = (300, 600)
SAMPLES = 16

def E(co, r, s=None, rot=None):
    return (co, r, s, rot)

robe = h.mat("robe", (0.08, 0.07, 0.065), rough=0.6)
skin = h.mat("skin", (0.25, 0.16, 0.12), rough=0.4)
scarf = h.mat("scarf", (0.5, 0.12, 0.03), rough=0.6, emit=(1, 0.3, 0.06, 1.2))

h.assign(h.metaballs([E((0, 0, 0.45), 0.26, (1.0, 0.8, 1.9)),     # robe skirt, wide at the hem
                      E((0, 0, 0.12), 0.27, (1.05, 0.85, 0.5)),
                      E((0, 0, 1.15), 0.2, (1.05, 0.75, 1.3)),     # back
                      E((0, 0, 1.38), 0.15, (1.6, 0.7, 0.5))], "robe"), robe)   # shoulders
h.assign(h.metaballs([E((0, 0.02, 1.62), 0.1, (0.95, 1, 1.08)),
                      E((0, 0.02, 1.50), 0.06)], "head"), skin)
h.assign(h.metaballs([E((x, -0.06, 1.17), 0.075, (1, 1, 2.4), (0, -12 if x > 0 else 12, 0)) for x in (0.22, -0.22)]
                     + [E((0, -0.14, 0.93), 0.085, (1.8, 0.8, 0.9))], "arms"), robe)   # sleeves meet behind the back
h.assign(h.metaballs([E((0.09, -0.19, 1.25), 0.05, (1.0, 0.5, 2.4), (0, -8, 0)),        # scarf over the shoulder,
                      E((0.12, -0.2, 0.92), 0.045, (1.0, 0.5, 2.2), (0, -4, 0)),       # hanging down the back
                      E((0.02, -0.16, 1.42), 0.06, (2.4, 0.6, 0.55))], "scarf"), scarf)

h.light("AREA", (0, 3, 1.4), (0, 0, 1.0), energy=300, color=(1, 0.5, 0.25), size=2, name="dawn")  # sun ahead of him
h.rim(1, 1.6, (0, 0, 1.0), energy=400, color=(1, 0.5, 0.25))
h.rim(-1, 1.6, (0, 0, 1.0), energy=400, color=(1, 0.5, 0.25))
h.camera((0, -6, 1.0), (0, 0, 0.9), lens=55, name="back")
