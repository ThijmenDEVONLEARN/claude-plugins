"""Shared 2D side-profile data for the mewing head (units: cm, origin = ear canal).
u = forward (face points +u, screen right), v = up. Points: (u, v, sharp).
Used by head.py / xsec.py (Blender slabs) and by the SVG composer (rim stroke)."""
import math

TILT = 4.0  # deg, chin slightly raised

# cranium + upper face, down to the mouth corner (the mandible slab carries the chin)
SKULL = [(-6.6, -9.0, 0), (-7.4, -4.5, 0), (-9.3, 0.5, 0), (-9.4, 5.0, 0), (-7.6, 9.6, 0),
         (-3.5, 12.9, 0), (2.0, 13.4, 0), (6.6, 11.6, 0), (9.4, 7.8, 0), (10.4, 4.6, 0),
         (10.9, 3.1, 0), (10.1, 1.7, 1), (11.3, -0.6, 0), (13.4, -3.2, 0), (13.5, -3.9, 0),
         (12.4, -4.6, 0), (11.1, -4.9, 1), (11.75, -6.0, 0), (11.5, -6.9, 1), (10.6, -7.2, 0),
         (5.0, -6.0, 0), (1.0, -3.0, 0)]

HAIR = [(-6.9, -3.6, 0), (-9.0, 0.5, 0), (-9.75, 5.0, 0), (-7.9, 10.0, 0), (-3.6, 13.4, 0),
        (2.0, 13.9, 0), (6.9, 12.0, 0), (8.9, 9.0, 1), (6.0, 9.4, 0), (2.2, 8.0, 0),
        (-0.6, 5.2, 1), (-2.4, 2.0, 0), (-4.4, 1.0, 0), (-5.6, -2.4, 0)]

# AFTER: sharp chin, gonial angle ~114 deg, flat under-chin
JAW_AFTER = [(-0.5, 0.0, 0), (-0.6, -7.2, 1), (5.0, -10.0, 0), (9.6, -12.2, 1), (11.3, -10.8, 0),
             (11.0, -9.2, 0), (10.5, -8.8, 1), (11.3, -7.6, 0), (10.7, -6.9, 0), (6.0, -6.0, 0), (2.0, -2.0, 0)]
NECK_AFTER = [(-6.4, -20, 0), (-7.0, -7.6, 0), (-4.0, -4.0, 0), (1.0, -6.5, 0), (8.4, -12.0, 0),
              (4.4, -12.9, 0), (3.3, -14.6, 0), (3.1, -20, 0)]

# BEFORE: retruded round chin, gonial angle ~128 deg, submental fullness, slack lips
JAW_BEFORE = [(-2.3, 0.0, 0), (-1.5, -6.6, 0), (3.5, -10.6, 0), (8.4, -12.8, 0), (10.0, -11.2, 0),
              (9.9, -9.6, 0), (9.6, -9.1, 1), (11.1, -7.8, 0), (10.6, -6.9, 0), (6.0, -6.0, 0), (2.0, -2.0, 0)]
NECK_BEFORE = [(-6.4, -20, 0), (-7.0, -7.6, 0), (-4.0, -4.0, 0), (1.0, -7.0, 0), (7.6, -12.6, 0),
               (5.4, -14.2, 0), (3.6, -15.6, 0), (3.2, -20, 0)]

# ice rim line (silhouette front edge): brow -> nose -> lips -> chin -> jawline -> ear
RIM_AFTER = [(10.4, 4.6), (10.9, 3.1), (10.1, 1.7), (11.3, -0.6), (13.4, -3.2), (13.5, -3.9),
             (12.4, -4.6), (11.1, -4.9), (11.9, -6.0), (11.6, -6.9), (10.8, -7.2), (11.5, -7.6), (10.6, -8.8),
             (11.0, -9.4), (11.3, -10.8), (9.6, -12.2), (5.0, -10.0), (-0.6, -7.2), (-0.5, -2.5)]
RIM_BEFORE = [(10.4, 4.6), (10.9, 3.1), (10.1, 1.7), (11.3, -0.6), (13.4, -3.2), (13.5, -3.9),
              (12.4, -4.6), (11.1, -4.9), (11.9, -6.0), (11.6, -6.9), (10.8, -7.2), (11.1, -7.8), (9.6, -9.1),
              (9.9, -9.7), (10.0, -11.2), (8.4, -12.8), (3.5, -10.6), (-1.5, -6.6), (-2.0, -2.5)]


def tilt(pts, deg=TILT):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(u * c - v * s, u * s + v * c, *rest) for u, v, *rest in pts]


def angle(a, b, c):
    """angle at b in degrees"""
    ux, uy, vx, vy = a[0] - b[0], a[1] - b[1], c[0] - b[0], c[1] - b[1]
    return math.degrees(math.acos((ux * vx + uy * vy) / math.hypot(ux, uy) / math.hypot(vx, vy)))


if __name__ == "__main__":
    print("after gonial", angle(JAW_AFTER[0], JAW_AFTER[1], JAW_AFTER[3]))
    print("before gonial", angle(JAW_BEFORE[0], JAW_BEFORE[1], JAW_BEFORE[3]))


def bezier(pts, closed=True):
    """Catmull-Rom through the points as cubic Bezier segments [(p0, c1, c2, p1)].
    A point flagged sharp gets zero tangent (a corner). Shared by Blender and the SVG."""
    n = len(pts)
    P = [(p[0], p[1]) for p in pts]
    sharp = [len(p) > 2 and p[2] for p in pts]

    def tan(i):
        if sharp[i] or (not closed and i in (0, n - 1)):
            return (0.0, 0.0)
        a, b = P[(i - 1) % n], P[(i + 1) % n]
        return ((b[0] - a[0]) / 2, (b[1] - a[1]) / 2)

    segs = []
    for i in range(n if closed else n - 1):
        j = (i + 1) % n
        ti, tj = tan(i), tan(j)
        segs.append((P[i], (P[i][0] + ti[0] / 3, P[i][1] + ti[1] / 3),
                     (P[j][0] - tj[0] / 3, P[j][1] - tj[1] / 3), P[j]))
    return segs


def sample(pts, closed=True, k=12):
    out = []
    for p0, c1, c2, p1 in bezier(pts, closed):
        for s in range(k):
            t = s / k
            a, b, c, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
            out.append((a * p0[0] + b * c1[0] + c * c2[0] + d * p1[0], a * p0[1] + b * c1[1] + c * c2[1] + d * p1[1]))
    return out
