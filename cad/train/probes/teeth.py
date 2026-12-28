"""Tooth search: worst-case wedge and contact ratio of crank x idler. Random search over tooth form, each tooth count and
pressure angle; the numbers of plan.json (a). uv run --no-sync python cad/train/probes/teeth.py"""
import math, os, sys
import numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path[:0] = [R, R + "/cad", R + "/cad/robot"]
from cad import fits as F
JR = 1.5 / .7; JB = JR + F.TURN.side; FLAT = 1.7               # drive.JR (Ø3 at S 0.70); the crank's bed flat
J = math.sqrt(JB ** 2 - (JR ** 2 - FLAT ** 2)) - FLAT          # journal play when it bears on the bed flat's two edges
ERR = 0.10                                                      # centre error (assumed: holes' place on the print)
FAT = 0.10                                                      # teeth fatter a flank: printed holes come out 0.2 under (coupon c5, cots/m3.py)
C = J + F.STEEL.side + ERR


def inv(a): return np.tan(a) - a


def form(m, al, z1, z2, s1, s2, ra1, ra2, a, c=C, fat=FAT):
    """worst wedge backlash (mm, axes c closer, fat a flank), nominal backlash, contact ratio nominal and with the axes c
    apart (capped at the base circles), tooth tip widths; s = tooth thickness at the pitch circle m z / 2"""
    rb1, rb2 = m * z1 * math.cos(al) / 2, m * z2 * math.cos(al) / 2
    pb = math.pi * m * math.cos(al)

    def th(z, s, r):
        rb = m * z * math.cos(al) / 2
        return 2 * r * (s / (m * z) + inv(al) - inv(np.arccos(np.clip(rb / r, -1, 1))))

    def bl(a, f):
        r1, r2 = a * z1 / (z1 + z2), a * z2 / (z1 + z2)
        u = r1 > rb1 + 1e-6
        return np.where(u, 2 * math.pi * r1 / z1 - th(z1, s1, np.maximum(r1, rb1)) - th(z2, s2, np.maximum(r2, rb2)) - 4 * f, -9)

    def eps(a):
        L = np.sqrt(np.maximum(a * a - (rb1 + rb2) ** 2, 0))
        e1 = np.minimum(np.sqrt(np.maximum(ra1 ** 2 - rb1 ** 2, 0)), L)
        e2 = np.minimum(np.sqrt(np.maximum(ra2 ** 2 - rb2 ** 2, 0)), L)
        return (e1 + e2 - L) / pb
    return bl(a - c, fat), bl(a, 0), eps(a), eps(a + c), th(z1, s1, ra1), th(z2, s2, ra2)


def search(m, z1, z2, al, n=400000, ra1max=8.0, ra2max=8.15, tip=0.6, seed=1, c=C, fat=FAT, rf1min=4.6, rf2min=3.65):
    g = np.random.default_rng(seed)
    al = math.radians(al)
    s1, s2 = g.uniform(.7, 1.6, n) * m, g.uniform(.7, 1.6, n) * m
    ra1 = np.minimum(m * z1 / 2 + g.uniform(.6, 1.6, n) * m, ra1max)
    ra2 = np.minimum(m * z2 / 2 + g.uniform(.6, 1.6, n) * m, ra2max)
    a = m * (z1 + z2) / 2 + g.uniform(-.6, 1.2, n)
    w, b0, e0, e, t1, t2 = form(m, al, z1, z2, s1, s2, ra1, ra2, a, c, fat)
    root = a - c - 2 * fat
    rf1, rf2 = root - ra2, root - ra1
    ok = (w > .03) & (t1 > tip) & (t2 > tip) & (rf1 > rf1min) & (rf2 > rf2min)      # crank gear's bore; idler's bore 1.65 + wall 2.0
    if not ok.any(): return None
    i = np.argmax(np.where(ok, e, -9))
    q = lambda v: round(float(v[i]), 2)
    return dict(m=m, z=(z1, z2), al=round(math.degrees(al), 1), worst=q(e), nominal=q(e0), wedge=q(w), backlash=q(b0), a=q(a),
                s=(q(s1), q(s2)), ra=(q(ra1), q(ra2)), rf=(q(rf1), q(rf2)), tip=(q(t1), q(t2)))


if __name__ == "__main__":
    print("journal play %.2f + idler %.2f + centre error %.2f = %.2f; teeth fatter %.2f a flank" % (J, F.STEEL.side, ERR, C, FAT))
    t = form(1.0, math.radians(20), 10, 10, 1.52, 1.52, 6.0, 6.0, 10.1, .5)
    print("today (m 1, 10/10 T, 0.5 of play and error): backlash left %.2f, contact ratio nominal %.2f, worst %.2f" % (t[0], t[2], t[3]))
    out = []
    for m, z1, z2 in [(1.25, 11, 9), (1.25, 11, 11), (1.35, 10, 9), (1.4, 10, 9), (1.4, 10, 10), (1.5, 9, 9), (1.5, 9, 10), (1.6, 9, 8), (1.6, 8, 8), (1.75, 8, 8)]:
        for al in (14.5, 17.5, 20, 22.5, 25):
            r = search(m, z1, z2, al)
            if r: out.append(r)
    for r in sorted(out, key=lambda r: -r["worst"])[:16]: print(r)
