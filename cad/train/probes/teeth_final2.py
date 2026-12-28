"""Crank x idler for the full budget of plays (layout3d.PLAY_CI, teeth layout3d.FAT fatter): strongest root for each helix,
with wedge margin left for the skew. uv run --no-sync python cad/train/probes/teeth_final2.py"""
import math, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import teeth as T, teeth_strong as S, layout3d as L
T.FAT = L.FAT; S.G = 2 * L.FAT; S.B = L.OVERLAP
if __name__ == "__main__":
    print("play", round(L.PLAY_CI, 3), "overlap", L.OVERLAP)
    with Pool(4) as P:
        for be, tot in ((35, 1.02), (40, 1.02), (40, 1.12)):
            eb = S.B * math.tan(math.radians(be)) / math.pi / L.M
            for al in (22.5,):
                for mw in (.24, .30, .36):
                    q = [x for x in S.cand(L.M, al, 10, 9, L.PLAY_CI, eb, 2500000, 2500, seed=9, tot=tot) if x[3] > mw][:110]
                    if not q: print(be, al, mw, "none"); continue
                    r = P.map(S.one, [x[0] for x in q]); w = [(v, x) for v, x in zip(r, q) if v]; v, x = min(w, key=lambda t: t[0][0])
                    print("helix %d, %.1f deg, margin %.2f: %.0f MPa; contact %.2f nominal, %.2f apart; s %.3f/%.3f ra %.2f/%.2f a %.2f rf %.2f/%.2f" % (be, al, x[3], v[0], x[1] + eb, x[2] + eb, *x[0][4:9], v[3], v[4]), flush=True)
