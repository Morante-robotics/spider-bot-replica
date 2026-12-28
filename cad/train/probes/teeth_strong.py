"""Second tooth search: of the forms that neither wedge nor lose contact at the worst case (helix counted), the strongest
root, measured on the outline after its partner has cleared it. uv run --no-sync python cad/train/probes/teeth_strong.py"""
import math, os, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teeth as T
from shapely.affinity import rotate as srot, translate as stra
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
G = 0.2                                               # room at the roots: the partner grown 2 x its fattening
B, BETA = 3.6, 30.0                                   # tooth overlap along x, helix
TQ = 131.7                                            # N mm at the motor, stalled on the holder's cells (n20.line)


def raw(m, al, z, s, ra, rf, grow=0.0):
    rb = m * z * math.cos(al) / 2; inv = lambda a: math.tan(a) - a
    th = lambda r: 2 * r * (s / (m * z) + inv(al) - inv(math.acos(min(1.0, rb / r))))
    rs = np.r_[rf - .3, np.linspace(max(rb, rf), ra, 9)]; pts = []; h = [th(max(r, rb)) / 2 / max(r, rb) for r in rs]
    for k in range(z):
        c = 2 * math.pi * k / z
        pts += [(r * math.cos(c - q), r * math.sin(c - q)) for r, q in zip(rs, h)] + [(r * math.cos(c + q), r * math.sin(c + q)) for r, q in list(zip(rs, h))[::-1]]
    g = Polygon(pts).buffer(0).union(Point(0, 0).buffer(rf, 48))
    return g.buffer(grow, join_style=1) if grow else g


def cut(g, z, mate, zm, d, n=31):
    sw = []
    for t in np.linspace(-.5, .5, n):
        th = 360 / z * t
        sw.append(srot(stra(srot(mate, 180 + 180 / zm - th * z / zm, origin=(0, 0)), d, 0), -th, origin=(0, 0)))
    s = unary_union(sw); g = g.difference(unary_union([srot(s, 360 / z * k, origin=(0, 0)) for k in range(z)]))
    return g if g.geom_type == "Polygon" else max(g.geoms, key=lambda q: q.area)


def root(g, m, z, ra, rf, tq):
    """worst bending stress (MPa): the whole torque on one tooth's tip"""
    F = tq / (m * z / 2); w = 0; th = 0
    for r in np.arange(rf + .02, ra - .8, .08):
        q = Point(0, 0).buffer(r, 128).exterior.intersection(g); a = sorted(x.length for x in getattr(q, "geoms", [q]))
        a = [x for x in a if x > .15]
        if len(a) < z: continue
        t = a[len(a) // 2]; s = 6 * F * (ra - r) / (B * t * t)
        if s > w: w, th = s, t
    return w, th


def one(a_):
    m, al, z1, z2, s1, s2, ra1, ra2, a, c, r1t = a_; d = a - c; rf1, rf2 = d - ra2 - G, d - ra1 - G
    if min(rf1, rf2) < 3.2: return None
    g1 = cut(raw(m, al, z1, s1, ra1, rf1), z1, raw(m, al, z2, s2, ra2, rf2, G), z2, d)
    g2 = cut(raw(m, al, z2, s2, ra2, rf2), z2, raw(m, al, z1, s1, ra1, rf1, G), z1, d)
    q1, q2 = root(g1, m, z1, ra1, rf1, TQ * r1t), root(g2, m, z2, ra2, rf2, TQ)
    return max(q1[0], q2[0]), q1, q2, rf1, rf2


def cand(m, al, z1, z2, c, eb, n, keep, ra1max=7.9, ra2max=7.9, rf1min=4.6, rf2min=3.65, seed=1, tot=1.06, tip=.6):
    g = np.random.default_rng(seed); a_l = math.radians(al)
    s1, s2 = g.uniform(.8, 1.7, n) * m, g.uniform(.8, 1.7, n) * m
    ra1 = np.minimum(m * z1 / 2 + g.uniform(.3, 1.2, n) * m, ra1max); ra2 = np.minimum(m * z2 / 2 + g.uniform(.3, 1.3, n) * m, ra2max)
    a = m * (z1 + z2) / 2 + g.uniform(-.3, 1.2, n)
    w, b0, e0, e, t1, t2 = T.form(m, a_l, z1, z2, s1, s2, ra1, ra2, a, c, T.FAT)
    d = a - c - G
    ok = (w > .03) & (e + eb > tot) & (t1 > tip) & (t2 > tip) & (d - ra2 > rf1min) & (d - ra1 > rf2min)
    i = np.where(ok)[0]
    if not len(i): return []
    sc = (np.minimum(s1[i], s2[i]) / m) - .25 * (ra1[i] + ra2[i] - (d[i] - ra2[i]) - (d[i] - ra1[i])) / m; i = i[np.argsort(-sc)[:keep]]
    return [((m, a_l, z1, z2, *(float(v[k]) for v in (s1, s2, ra1, ra2, a)), c, z1 / z2), float(e0[k]), float(e[k]), float(w[k])) for k in i]


if __name__ == "__main__":
    out = []
    with Pool(4) as P:
        for c, tag in ((T.C, "play .56"),):
            for m, z1, z2 in [(1.25, 11, 9), (1.4, 10, 9), (1.5, 9, 9), (1.5, 9, 8), (1.6, 9, 8), (1.6, 8, 8), (1.75, 8, 8), (1.75, 8, 7), (2.0, 7, 7)]:
                for al in (20, 25, 30):
                    eb = B * math.tan(math.radians(BETA)) / math.pi / m
                    q = cand(m, al, z1, z2, c, eb, 600000, 60)
                    if not q: continue
                    r = P.map(one, [x[0] for x in q]); b = min(((v, x) for v, x in zip(r, q) if v), key=lambda t: t[0][0], default=None)
                    if b: out.append((b[0][0], tag, m, (z1, z2), al, "eps %.2f/%.2f + %.2f, wedge %.2f" % (*b[1][1:3], eb, b[1][3]), "s %.2f/%.2f ra %.2f/%.2f a %.2f" % b[1][0][4:9], "rf %.2f/%.2f" % b[0][3:5], "root %.0f MPa %.2f mm / %.0f MPa %.2f mm" % (*b[0][1], *b[0][2])))
    for o in sorted(out, key=lambda o: o[0]): print("%.0f MPa" % o[0], *o[1:])
