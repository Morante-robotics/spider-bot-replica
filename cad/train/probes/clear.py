"""Clearances of the layout on the real STLs, 24 poses, 4 processes. uv run --no-sync python cad/train/probes/clear.py"""
import itertools, os, sys
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.dirname(HERE); sys.path.insert(0, TR)
import layout3d as L
os.chdir(os.path.join(L.ROOT, "cad", "robot")); sys.path.insert(0, os.getcwd())
LIM = 1.5                                       # gaps over this are not listed
S = {}


def init():
    import verify as V
    def man(n):
        p = V.PARTS[n]; m = p.get("mesh")
        if m is None: return L.load(p["stl"])
        m = m.copy(); m.merge_vertices(); return L.Manifold(L.Mesh(np.asarray(m.vertices, "f4"), np.asarray(m.faces, "u4")))
    near = L.box((-37, -46, -2), (37, 46, 62))
    S.update(P=L.parts(), V=V, OLD={n: man(n) for n in ["base", "body", *V.LEGS, *V.POSTS, "cell-lid", "jst-xh", "ss12d00-switch", "leds"] if n in V.PARTS})
    for n in ("base", "body"): S["OLD"][n] = S["OLD"][n] ^ near
    S["near"] = L.box((-37, -46, 7), (37, 46, 62))
    S["P"]["wire-room"] = L.box((L.MX0 - 6, L.MC[0] - 5, L.MC[1] - 3.8), (L.MX0 - .2, L.MC[0] + 5, L.MC[1] + 3.8))


def gap(a, b):
    p, q = a.bounding_box(), b.bounding_box()
    if any(p[i] - q[i + 3] > LIM or q[i] - p[i + 3] > LIM for i in range(3)): return LIM
    if a.is_empty() or b.is_empty(): return LIM
    v = (a ^ b).volume()
    return -round(v, 2) if v > 1e-3 else round(a.min_gap(b, LIM), 2)


def pose(k):
    P, V, OLD = S["P"], S["V"], S["OLD"]; mov = [n for n in P if n in L.RATIO]; fix = [n for n in P if n not in L.RATIO]; stay = [n for n in OLD if n not in V.LEGS]; r = {}
    if k < 0:
        for a, b in itertools.combinations(fix, 2): r[a, b] = gap(P[a], P[b])
        for f in fix:
            for o in stay: r[f, o] = gap(P[f], OLD[o])
        return k, r
    T = {n: L.at_pose(n, P[n], k) for n in mov}; X = V.poses(k)
    G = {n: OLD[n].transform(np.asarray(X.get(n, np.eye(4)), float)[:3, :4]) ^ S["near"] for n in V.LEGS}
    for m in mov:
        for f in fix: r[m, f] = gap(T[m], P[f])
        for o in stay: r[m, o] = gap(T[m], OLD[o])
        for n in G: r[m, n] = gap(T[m], G[n])
    for f in fix:
        for n in G: r[f, n] = gap(P[f], G[n])
    for a, b in itertools.combinations(mov, 2): r[a, b] = gap(T[a], T[b])
    return k, r


if __name__ == "__main__":
    W = {}
    with Pool(4, init) as pool:
        for k, r in pool.imap_unordered(pose, range(-1, 24)):
            print("pose", k, file=sys.stderr, flush=True)
            for q, g in r.items():
                if q not in W or g < W[q][0]: W[q] = (g, k)
    print("negative: mm3 of overlap; nothing listed is over %.1f apart" % LIM)
    leg = lambda n: n.startswith("leg-") and "post" not in n
    kind = lambda a, b: "new x legs" if leg(b) else ("moving" if a in L.RATIO else "fixed") + " x " + ("new moving" if b in L.RATIO else "new fixed" if b in L.PRINTED or b in L.BOUGHT else "what stays")
    for tag in sorted({kind(*q) for q in W}):
        rows = sorted((g, *q, k) for q, (g, k) in W.items() if kind(*q) == tag and g < LIM)
        print("\n" + tag); print("\n".join("  %6.2f  %s x %s  (pose %s)" % x for x in rows))
