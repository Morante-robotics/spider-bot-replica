"""Wedge and contact in 3D: the outlines slice by slice along x, helix, axes nearer or further, skewed (journals and idler
bore at opposite extremes), teeth fatter. After the reviewer's te.py. uv run --no-sync python cad/train/probes/wedge.py"""
import math, os, sys
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import layout3d as L, teeth as T
from cad import fits as F
from shapely.affinity import rotate, translate
from shapely.prepared import prep
CB = math.cos(math.radians(L.AL)); THIN = 0.3


def interval(A0, B0, z1, z2, a, tw, x0, x1, phase, fat, close, skew):
    """free turn (deg) of the second gear with the first held, over 9 slices; None: blocked. Both flanks are measured with
    the second gear THIN thinner, so that a wedge shows as a negative play"""
    A = A0.buffer(fat); B = B0.buffer(fat - THIN); rb = L.M * z2 * CB / 2; lo, hi = -99, 99
    for x in np.linspace(x0, x1, 9):
        pa = prep(rotate(A, phase * 360 / z1 + tw * x, origin=(0, 0))); base = 180 + 180 / z2 - (phase * 360 / z1 + tw * x) * z1 / z2
        hit = lambda d: pa.intersects(translate(rotate(B, base + d, origin=(0, 0)), a - close, skew * x))
        st = next((d for d in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6) if not hit(d)), None)
        if st is None: return None
        def edge(sg):
            o, q = st, st + sg * .5
            while not hit(q):
                o = q; q += sg * .5
                if abs(q) > 25: return q
            for _ in range(8):
                m = (o + q) / 2
                if hit(m): q = m
                else: o = m
            return o
        g = math.degrees(THIN / rb); lo, hi = max(lo, edge(-1) + g), min(hi, edge(1) - g)
    return (hi - lo) * math.radians(1) * rb


def job(j):
    name, k1, fat, close, skew = j; t1, t2 = L.TEETH[k1], L.TEETH["idler"]
    a = L.A_CI if k1 == "crank" else L.A_PI
    v = [interval(L.PROFILE[k1], L.PROFILE["idler"], t1["z"], t2["z"], a, L.TW(k1), L.IT[0], L.CT[1], f, fat, close, skew) for f in np.linspace(0, 1, 12, endpoint=False)]
    return name, "blocked" if None in v else "%.2f mm free at the base circle%s" % (min(v), "" if min(v) > 0 else "  WEDGED")


if __name__ == "__main__":
    J, ID, K = L.J_PLAY, F.STEEL.side, L.KEY; js = []
    print("plays: journal %.2f, idler %.2f, key %.2f, centre error %.2f" % (J, ID, K, L.ERR))
    for fat in (0.05, 0.10):
        js += [("crank x idler, teeth %.2f fatter, no skew" % fat, "crank", fat, J + ID + K + L.ERR, 0)]
        for ph in (25, 45, 65):
            c, s = math.cos(math.radians(ph)), math.sin(math.radians(ph))
            js += [("crank x idler, teeth %.2f fatter, play split %d deg between closeness and skew %+d" % (fat, ph, sg), "crank", fat, (J + ID + K) * c + L.ERR, sg * s * (J / 4.4 + ID / 3.15)) for sg in (1, -1)]
        js += [("pinion x idler, teeth %.2f fatter, no skew" % fat, "pinion", fat, L.PLAY_PI, 0)]
        for sg in (1, -1): js += [("pinion x idler, teeth %.2f fatter, 45 deg, skew %+d" % (fat, sg), "pinion", fat, (L.PLAY_PI - L.ERR) * .707 + L.ERR, sg * .707 * (.15 / 4.4 + ID / 3.15))]
    with Pool(4) as P:
        for r in P.imap(job, js): print("  %s: %s" % r, flush=True)
    for k1, a, c in (("crank", L.A_CI, L.PLAY_CI), ("pinion", L.A_PI, L.PLAY_PI)):
        t1, t2 = L.TEETH[k1], L.TEETH["idler"]; f = T.form(L.M, math.radians(L.AL), t1["z"], t2["z"], t1["s"], t2["s"], t1["ra"], t2["ra"], a, c, L.FAT); sh = 2 * L.TH / L.OVERLAP * L.EPS_B
        print("contact ratio %s x idler: %.2f nominal, %.2f with the axes %.2f apart, %.2f also shifted %.2f along x; backlash nominal %.2f" % (k1, f[2] + L.EPS_B, f[3] + L.EPS_B, c, f[3] + L.EPS_B - sh, 2 * L.TH, f[1]))
