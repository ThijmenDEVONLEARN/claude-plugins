# label-border ink as stroked centerlines (half the chars of filled outlines)
import numpy as np


def thin(m):
    """Zhang-Suen thinning, vectorized."""
    m = m.astype(np.uint8).copy()
    m[0, :] = m[-1, :] = m[:, 0] = m[:, -1] = 0
    while True:
        changed = False
        for step in (0, 1):
            P = np.pad(m, 1)
            p2, p3, p4, p5 = P[:-2, 1:-1], P[:-2, 2:], P[1:-1, 2:], P[2:, 2:]
            p6, p7, p8, p9 = P[2:, 1:-1], P[2:, :-2], P[1:-1, :-2], P[:-2, :-2]
            nb = [p2, p3, p4, p5, p6, p7, p8, p9]
            B = sum(n.astype(int) for n in nb)
            A = sum(((nb[i] == 0) & (nb[(i + 1) % 8] == 1)).astype(int) for i in range(8))
            if step == 0:
                c = (p2 * p4 * p6 == 0) & (p4 * p6 * p8 == 0)
            else:
                c = (p2 * p4 * p8 == 0) & (p2 * p6 * p8 == 0)
            rm = (m == 1) & (B >= 2) & (B <= 6) & (A == 1) & c
            if rm.any():
                m[rm] = 0
                changed = True
        if not changed:
            return m.astype(bool)


NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def chains(m, minlen=6):
    """thinned mask -> pixel polylines: greedy walk, 4-neighbours first, from line ends first."""
    pts = set(zip(*np.nonzero(m)))
    nbs = lambda p: [(p[0] + dy, p[1] + dx) for dy, dx in ORD if (p[0] + dy, p[1] + dx) in pts]
    ends = sorted(p for p in pts if len(nbs(p)) == 1)
    seen = set()
    out = []
    for p in ends + sorted(pts):
        if p in seen:
            continue
        line = [p]
        seen.add(p)
        while True:
            nx = [n for n in nbs(line[-1]) if n not in seen]
            if not nx:
                break
            seen.add(nx[0])
            line.append(nx[0])
        if len(line) >= minlen:
            out.append([(x, y) for y, x in line])
    return out


ORD = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]


def rdp(pts, eps):
    if len(pts) < 3:
        return pts
    a, b = np.array(pts[0], float), np.array(pts[-1], float)
    P = np.array(pts, float)
    d = b - a
    L = np.hypot(*d) or 1
    dist = np.abs(d[0] * (P[:, 1] - a[1]) - d[1] * (P[:, 0] - a[0])) / L
    i = int(dist.argmax())
    if dist[i] > eps:
        return rdp(pts[:i + 1], eps)[:-1] + rdp(pts[i:], eps)
    return [pts[0], pts[-1]]
