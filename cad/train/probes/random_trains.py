"""B. Whole trains at random: 4 crank gears, 3 idlers and the pinion TOGETHER (idler 1 nearer crank 1 is further from crank 2),
one full crank turn. Every axis has its own play at each end (journal in its slot, idler on its screw, motor shaft), its own centre
error, every gear its fatness, every crank gear its eccentricity on the key (it turns with the crank), every gear its place along x.
The free turn of a mesh comes from the real cut outlines (wedge.interval's test, tabulated and interpolated), slice by slice along
the helix; the tightest trains are run again on the outlines themselves. The parts are held where the draw puts them: a real
train can move away from a tight tooth, so this is the hard side. Half of the trains draw every play inside its circle, half put every
play at its full size (random direction) and every tooth at the limit.
FAIL: any wedge at the set's own limit (first 0.05, spare 0.10), or a contact ratio of 1 or less.
    uv run --no-sync python cad/train/probes/random_trains.py [trains]      (GEARS=spare: the second set)"""
import math, os, sys, time
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import layout3d as L, teeth as T
from cad import fits as F
from shapely.affinity import rotate, translate
from shapely.prepared import prep
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
CB = math.cos(math.radians(L.AL)); THIN = 0.35; ZI = L.TEETH["idler"]["z"]; RBI = L.M * ZI * CB / 2
FA = np.array([0, .05, .10]); DA = np.linspace(-.85, .85, 12); PHS = np.arange(12) / 12
AX = {**{"c%d" % i: L.C[i] for i in range(4)}, **{"i%d" % i: L.I[i] for i in range(3)}, "p": L.MC}
MESH = [("c0", "i0"), ("c1", "i0"), ("c1", "i1"), ("c2", "i1"), ("c2", "i2"), ("c3", "i2"), ("p", "i1")]
HALF = {"c": (L.WX0 + L.WX1) / 2, "i": L.GI, "p": (L.WX0 + L.WX1) / 2}                  # where the axis is held, |x|


def edge_pair(PA, k1, B, ph, a, s=0.):
    """(lo, hi) turn of the idler, mm at its base circle, before it touches the held gear; tooth of k1 at ph pitches off the line of centres"""
    z1 = L.TEETH[k1]["z"]; base = 180 + 180 / ZI - ph * 360 / ZI; hit = lambda d: PA.intersects(translate(rotate(B, base + d, origin=(0, 0)), a, s))
    st = next((d for d in (0, 1, -1, 2, -2, 3, -3, 4, -4) if not hit(d)), None)
    if st is None: return -9., -9.                                                              # tips on roots: blocked
    r = []
    for sg in (-1, 1):
        o, q = st, st + sg
        while not hit(q) and abs(q) < 30: o = q; q += sg
        for _ in range(9):
            m = (o + q) / 2; o, q = (o, m) if hit(m) else (m, q)
        r.append(math.radians(o) * RBI)
    return r[0] + THIN, r[1] - THIN


def table(j):
    k1, f1, f2 = j; z1 = L.TEETH[k1]["z"]; A = L.PROFILE[k1].buffer(f1); B = L.PROFILE["idler"].buffer(f2 - THIN); a0 = L.A_CI if k1 == "crank" else L.A_PI
    return [[edge_pair(prep(rotate(A, ph * 360 / z1, origin=(0, 0))), k1, B, ph, a0 + d) for d in DA] for ph in PHS]


def lookup(tb, ph, da, f1, f2):
    """linear in the four variables; ph periodic"""
    def ax(v, g): i = np.clip(((v - g[0]) / (g[1] - g[0])).astype(int), 0, len(g) - 2); return i, (v - g[0]) / (g[1] - g[0]) - i
    u = (ph % 1) * 12; i0 = u.astype(int) % 12; t0 = u - np.floor(u); i1, t1 = ax(da, DA); i2, t2 = ax(f1, FA); i3, t3 = ax(f2, FA); r = 0
    for b in range(16):
        q = [(b >> k) & 1 for k in range(4)]; w = 1
        for c, t in zip(q, (t2, t3, t0, t1)): w = w * (t if c else 1 - t)
        r = r + w[..., None] * tb[i2 + q[0], i3 + q[1], (i0 + q[2]) % 12, i1 + q[3]]
    return r


def draw(g, n, limit, full):
    """each axis: offset (y, z) at -x and +x end, eccentricity on the key, fatness, place along x; (n, ...)"""
    def disc(r, m=1):
        a = g.uniform(0, 2 * math.pi, (n, m)); q = r * (np.ones((n, m)) if full else np.sqrt(g.uniform(0, 1, (n, m)))); return np.stack([q * np.cos(a), q * np.sin(a)], -1)
    t = {}
    for k in AX:
        # both ends on their own (skew) or, half of the time, both the same way (the axes at their closest or furthest)
        r = {"c": L.J_PLAY, "i": F.STEEL.side, "p": F.STEEL.side + F.MOTOR_SEAT.side / 2}[k[0]]; e = disc(r, 2); same = g.uniform(size=n) < .5; e[same, 1] = e[same, 0]
        t[k] = dict(e=e + disc(L.ERR / 2), key=disc(L.KEY)[:, 0] if k[0] == "c" else np.zeros((n, 2)), f=np.full(n, limit) if full else g.uniform(0, limit, n), x=g.uniform(-1, 1, n) * L.TH)
    return t


def pose(t, m, th, x):
    """mesh m at crank turn th (n trains, th, x broadcast): change of centre distance, side shift, phase of the first gear in pitches"""
    c, i = m; c0, i0 = np.array(AX[c]), np.array(AX[i]); d0 = i0 - c0; a0 = np.hypot(*d0); u = d0 / a0; v = np.array([-u[1], u[0]]); K = c[0]
    at = lambda k: t[k]["e"][:, None, None, 0] * (.5 - x / 2 / HALF[k[0]])[..., None] + t[k]["e"][:, None, None, 1] * (.5 + x / 2 / HALF[k[0]])[..., None]
    k = t[c]["key"]; cs, sn = np.cos(th), np.sin(th); ecc = np.stack([k[:, 0, None, None] * cs - k[:, 1, None, None] * sn, k[:, 0, None, None] * sn + k[:, 1, None, None] * cs], -1)
    d = at(i) - at(c) - ecc; da, s = d @ u, d @ v; k1 = "crank" if K == "c" else "pinion"; z1 = L.TEETH[k1]["z"]
    gear = {"c": "crank-gear-%s" % (int(c[1]) + 1 if K == "c" else 0), "p": "pinion"}[K]; rat = L.RATIO[gear]
    # tooth position on the line of centres: the design phase, the turn, the helix (each gear's own shift along x moves it a little: the free turn takes it up)
    ph = (math.radians(L.PH[gear]) + th * rat + math.radians(L.TW(k1)) * x - math.atan2(u[1], u[0])) * z1 / 2 / math.pi
    da = np.hypot(a0 + da, s) - a0
    return k1, da, s, ph


def shift(k1, s):
    """a side shift s of the idler turns the line of centres by s / a: the idler must turn that, and roll on the held gear, mm at its base circle"""
    a = L.A_CI if k1 == "crank" else L.A_PI; z1 = L.TEETH[k1]["z"]; return s / a * (1 + z1 / ZI) * RBI, s / a * z1 / 2 / math.pi


XS = np.linspace(L.IT[0], L.CT[1], 6); TH = np.linspace(0, 2 * math.pi, 120, endpoint=False)


def free(tb, t, m):
    """least free turn (mm at the base circle) over the turn, and where; least contact ratio"""
    k1, da, s, ph = pose(t, m, TH[None, :, None], XS[None, None, :]); sh, dph = shift(k1, s); n = da.shape[0]; fx = lambda k: np.broadcast_to(t[k]["f"][:, None, None], da.shape)
    e = lookup(tb[k1], np.broadcast_to(ph, da.shape) - dph, np.clip(da, DA[0], DA[-1]), fx(m[0]), fx(m[1]))
    w = (e[..., 1] + sh).min(-1) - (e[..., 0] + sh).max(-1); j = w.argmin(1)
    t1, t2 = L.TEETH[k1], L.TEETH["idler"]; a = (L.A_CI if k1 == "crank" else L.A_PI) + da.mean(-1).max(1); eps = T.form(L.M, math.radians(L.AL), t1["z"], ZI, t1["s"], t2["s"], t1["ra"], t2["ra"], a, 0, 0)[2]
    ov = L.OVERLAP + t[m[0]]["x"] - t[m[1]]["x"]                                      # the discs' sides: apart along x costs overlap
    return w[np.arange(n), j], j, eps + ov * math.tan(math.radians(L.BETA)) / math.pi / L.M, np.abs(da).max()


def direct(j):
    """the same mesh on the outlines, no table"""
    t, m, th, f1, f2 = j; lo, hi = -9, 9
    for x in np.linspace(L.IT[0], L.CT[1], 9):
        k1, da, s, ph = pose(t, m, np.array([[[th]]]), np.array([[[x]]])); a0 = L.A_CI if k1 == "crank" else L.A_PI; s = float(s[0, 0, 0]); ph = float(ph[0, 0, 0]); r = float(da[0, 0, 0]) + a0
        A = prep(rotate(L.PROFILE[k1].buffer(f1), ph * 360 / L.TEETH[k1]["z"], origin=(0, 0))); e = edge_pair(A, k1, L.PROFILE["idler"].buffer(f2 - THIN), ph, math.sqrt(r * r - s * s), s)
        lo, hi = max(lo, e[0]), min(hi, e[1])
    return hi - lo


if __name__ == "__main__":
    t0 = time.time(); print("gear set %s; plays a side: journal %.2f, idler %.2f, motor shaft %.2f, key %.2f, centre error %.2f a pair; %d trains a row, one full turn in %d steps" % (L.SET, L.J_PLAY, F.STEEL.side, F.STEEL.side + F.MOTOR_SEAT.side / 2, L.KEY, L.ERR, N, len(TH)))
    with Pool(4) as P:
        js = [(k, a, b) for k in ("crank", "pinion") for a in FA for b in FA]; r = np.array(P.map(table, js, 1)); tb = {k: r[9 * i:9 * i + 9].reshape(3, 3, 12, len(DA), 2) for i, k in enumerate(("crank", "pinion"))}
        g = np.random.default_rng(28); bad = 0
        for lim in (.05, .10):
            for full in (False, True):
                W, J, E, dm = [], [], [], 0; ts = []
                for c in range(0, N, 500):
                    t = draw(g, min(500, N - c), lim, full); q = [free(tb, t, m) for m in MESH]; W.append(np.array([v[0] for v in q]).T); J.append(np.array([v[1] for v in q]).T); E.append(np.array([v[2] for v in q]).T); dm = max(dm, max(v[3] for v in q)); ts.append(t)
                W, J, E = map(np.concatenate, (W, J, E)); wk = W.min(1); o = np.argsort(wk)[:40]; js = []
                for i in o:
                    t = {k: {a: b[i % 500:i % 500 + 1] for a, b in v.items()} for k, v in ts[i // 500].items()}; m = MESH[W[i].argmin()]; js.append((t, m, TH[J[i, W[i].argmin()]], float(t[m[0]]["f"][0]), float(t[m[1]]["f"][0])))
                d = np.array(P.map(direct, js, 4)); n = int((wk <= 0).sum()); must = lim <= L.FAT + 1e-9; no = must and (n > 0 or d.min() <= 0 or E.min() <= 1); bad += no
                print("teeth %s 0.%02d, plays %s: wedged %d of %d (%.2f %%); least free turn %.3f mm (on the outlines, 40 tightest: %.3f, table off by %.3f at most); lowest contact ratio %.2f; centre distance moved up to %.2f%s"
                      % ("at" if full else "up to", round(lim * 100), "at their full size" if full else "at random", n, len(wk), 100 * n / len(wk), wk.min(), d.min(), np.abs(d - wk[o]).max(), E.min(), dm, "" if must else "  (information: over this set's limit)") + ("  <- FAIL" if no else ""), flush=True)
    print("B random trains: %s (%.0f s)" % ("FAIL" if bad else "PASS", time.time() - t0)); sys.exit(bool(bad))
