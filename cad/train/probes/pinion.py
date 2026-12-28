"""The pinion (8 T) for the chosen idler: strongest root with contact and wedge margin. uv run --no-sync python cad/train/probes/pinion.py"""
import math, os, sys
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import teeth as T, teeth_strong as S, layout3d as L
M, AL = L.M, math.radians(L.AL); S.B = L.OVERLAP; EB = L.EPS_B; I = L.TEETH["idler"]; C = L.PLAY_PI; T.FAT = L.FAT; G = 2 * L.FAT; Z = L.TEETH["pinion"]["z"]


def pin(a_):
    s, ra, a = a_; d = a - C; rf = d - I["ra"] - G
    g = S.cut(S.raw(M, AL, Z, s, ra, rf), Z, S.raw(M, AL, 9, I["s"], I["ra"], I["rf"], G), 9, d); q = S.root(g, M, Z, ra, rf, S.TQ)
    return q[0], q[1], rf


if __name__ == "__main__":
    n = 3000000; g = np.random.default_rng(4); s, ra, a = g.uniform(.8, 1.7, n) * M, M * Z / 2 + g.uniform(.3, 1.3, n) * M, M * (Z + 9) / 2 + g.uniform(-.3, 1.4, n)
    w, b0, e0, e, t1, t2 = T.form(M, AL, Z, 9, s, I["s"], ra, I["ra"], a, C, T.FAT)
    ok = (w > .30) & (e + EB > 1.20) & (t1 > .6) & (a - C - G - ra > I["rf"] - .01) & (a - C - G - I["ra"] > 3.65); i = np.where(ok)[0]; print(len(i), "forms, play", C, "helix adds", round(EB, 3))
    i = i[np.argsort(-s[i] / M + .25 * (ra[i] - (a[i] - C - G - I["ra"])) / M)[:200]]
    with Pool(4) as P: r = P.map(pin, [(float(s[k]), float(ra[k]), float(a[k])) for k in i])
    j = min(range(len(r)), key=lambda k: r[k][0]); k = i[j]
    print("pinion s %.3f ra %.2f a %.2f rf %.2f: %.0f MPa, root %.2f; contact %.2f nominal, %.2f apart; wedge %.2f" % (s[k], ra[k], a[k], r[j][2], r[j][0], r[j][1], e0[k] + EB, e[k] + EB, w[k]))
