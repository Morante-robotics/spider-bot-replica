"""C. The whole train turning in MuJoCo with its real teeth, 10 crank turns each way, friction 0.2 and 0.35, motor on 3 V (n20.line).
Teeth: the cut outlines, FAT fatter, each tooth in convex slabs along the helix (their error is printed and must stay under a quarter of the least backlash).
Axes: every gear is a free body; its bearings (journal with its flat in the slot, bore on its screw, shaft in the wall and the motor's
seat, thrust faces) are contacts inside their real play, with friction at the rubbing point; centre error and key play at full size, at
random directions. Load: the walk's torque (mean 9.1, peak 17.5 N mm on the cranks: verify-result.txt, walk, 9.7 / 18.7 at today's motor)
as forces against the pins' turn, and the robot's weight on the lower pins, its radial part
only (its work is already in the walk's torque). Units: mm, g, ms, so N and N mm. The bodies' inertia is raised to about the motor's own
(rotor through its 100:1 gearbox, 1e5 g mm2): the motion is slow, friction and geometry set the torque.
FAIL: a stop, a peak over half the stall, or a contact error over the limit. Control: the train printed today, the same way.
    uv run --no-sync python cad/train/probes/train_sim.py [new|today|all] [turns]      (GEARS=spare: the second set)"""
import math, os, sys, time
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import layout3d as L, mujoco
from cad import fits as F
from cad.cots import n20
from shapely.affinity import rotate
from shapely.geometry import Point, Polygon, MultiPoint, box as sbox
D = L.D; STALL, RPM = n20.line(3.0, 0.0, n20.STALL_AMPS[1]); W0 = RPM * 2 * math.pi / 60e3
MEAN, PEAK, WEIGHT = 9.7 * abs(D.RATIO["pinion"]), 18.7 * abs(D.RATIO["pinion"]), 3.3
KB, V0, DT = 600.0, .004, .055                                       # bearing N/mm; speed where friction is full, mm/ms; step, ms
MUS = [float(v) for v in os.environ.get("MUS", "0.2,0.35").split(",")]
MU_STEEL = float(os.environ["MU_STEEL"]) if "MU_STEEL" in os.environ else None   # bores on screws, shaft in its bearings
if "BETA" in os.environ: L.BETA = float(os.environ["BETA"])                       # what another helix would do
MU_TEETH = float(os.environ["MU_TEETH"]) if "MU_TEETH" in os.environ else None   # to tell the teeth's friction from the bearings'
J = L.JR; FL = L.FLAT - L.FLAT_CH


def train(which, fat):
    """bodies: centre, turns a crank turn, gears (outline, teeth, deg/mm, x0, x1, group), bearings (x, radius of the journal, of the hole, flat?), thrust (x-, x+, ring radius, play)"""
    q = {}
    if which == "new":
        P = L.PROFILE; w = (L.WX0 + L.WX1) / 2; g = lambda k, ph, x, s, c: dict(poly=rotate(P[k].buffer(fat), ph, origin=(0, 0)), z=L.TEETH[k]["z"], ph=ph, tw=s * L.TW(k), x=x, grp=c)
        for i in range(4): q["crank-%d" % (i + 1)] = dict(c=L.C[i], r=1.0, g=[g("crank", L.PH["crank-gear-%d" % (i + 1)], L.CT, 1, (1, 2))], b=[(-w, J, L.SLW, i), (w, J, L.SLW, i)], t=(L.WB0, J + 1.0, L.TH), key=L.KEY)
        for i in range(3): q["idler-%d" % (i + 1)] = dict(c=L.I[i], r=-10 / 9, g=[g("idler", L.PH["idler-%d" % (i + 1)], L.IT, -1, (2, 1))], b=[(-L.GI, 1.65, 1.80, None), (L.GI, 1.65, 1.80, None)], t=(L.GI, L.RING_R, L.TH), key=0)
        q["pinion"] = dict(c=L.MC, r=L.RATIO["pinion"], g=[g("pinion", L.PH["pinion"], L.CT, 1, (1, 2))], b=[(L.MX1, 1.5, 1.5 + F.MOTOR_SEAT.side / 2, None), (w, 1.5, 1.65, None)], t=(L.GC, 2.0, .10), key=0)
    else:
        w = (D.WX0 + D.WX1) / 2; hx = D.GX - D.IDL_T; pr = lambda z: Polygon(D.gear_profile(z)).buffer(0)
        g = lambda z, ph, x, c: dict(poly=rotate(pr(z).buffer(fat), math.degrees(ph), origin=(0, 0)), z=z, ph=math.degrees(ph), tw=0., x=x, grp=c)
        for i in range(4): q["crank-%d" % (i + 1)] = dict(c=(D.Oy[i], D.Oz), r=1.0, g=[g(10, D.PH["crank-%d" % (i + 1)], (-D.GX, D.GX), (1, 2))], b=[(-w, J, D.SLW, None), (w, J, D.SLW, None)], t=(D.WB0, D.WEBR, D.TH), key=0)
        for i in range(3): q["idler-%d" % (i + 1)] = dict(c=D.I[i], r=-1.0, g=[g(10, D.PH["idler-%d" % (i + 1)], (-hx, hx), (2, 1))], b=[(-hx, 1.65, 1.80, None), (hx, 1.65, 1.80, None)], t=(hx, 5., F.GEAR_THRUST_IDLER.side), key=0)
        q["transfer"] = dict(c=D.T, r=D.RATIO["transfer"], g=[g(13, D.PH["transfer-small"], (-hx, hx), (1, 2)), g(17, D.PH["transfer-big"], (D.XB0, D.XB0 + D.GW), (4, 8))], b=[(-hx, 1.65, 1.80, None), (D.XB0 + D.GW, 1.65, 1.80, None)], t=(hx, 3.65, F.GEAR_THRUST_IDLER.side), key=0)
        q["pinion"] = dict(c=D.MC, r=D.RATIO["pinion"], g=[g(14, D.PH["pinion"], (D.XB0, D.XB0 + D.GW), (8, 4))], b=[(D.MX0, 1.5, 1.6, None), (D.MX1, 1.5, 1.6, None)], t=(D.MX1, 2.0, .10), key=0)
    return q


def slabs(g, nx, nr=2):
    """each tooth: nr radial pieces x nx slabs along x, convex hulls of the outline at both ends; and the worst bulge over the outline at mid slab"""
    p = g["poly"]; r = np.hypot(*np.array(p.exterior.coords).T); ra, rf = r.max(), r.min(); out = []; err = 0.; z = g["z"]; cut = np.linspace(rf + .25 * (ra - rf), ra + .1, nr + 1)
    if nr == 3: cut[1:3] = rf + .28 * (ra - rf), rf + .60 * (ra - rf)
    # one tooth cut out by the middle of its two gaps
    a0 = math.radians(g["ph"]); h = math.pi / z; sect = Polygon([(0, 0)] + [(20 * math.cos(a0 + t), 20 * math.sin(a0 + t)) for t in np.linspace(-h, h, 9)]); tooth = p.intersection(sect)
    xs = np.linspace(*g["x"], nx + 1); tw = math.radians(g["tw"])
    for a, b in zip(cut, cut[1:]):
        c = tooth.intersection(Point(0, 0).buffer(b + .02, 128) - Point(0, 0).buffer(a, 128)); c = max(getattr(c, "geoms", [c]), key=lambda v: v.area); c = c.simplify(.004); v = np.array(c.exterior.coords)[:-1]; dx = xs[1] - xs[0]
        R = lambda t: np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
        mid = MultiPoint(((v @ R(-tw * dx / 2))[:, None] + (v @ R(tw * dx / 2))[None]).reshape(-1, 2) / 2).convex_hull; q = np.array(mid.exterior.coords); far = np.array([p.distance(Point(*k)) for k in q]); err = max(err, far.max())
        for k in range(z):
            for x0, x1 in zip(xs, xs[1:]):
                e = [np.c_[np.full(len(v), x), v @ R(2 * math.pi * k / z + tw * x)] for x in (x0, x1)]; out.append(np.concatenate(e))
    return out, rf, err


def model(q, mu, rng, nx):
    ass, bod, off, err = [], [], {}, 0.
    for n, b in q.items():
        a, k = rng.uniform(0, 2 * math.pi, 2); e = L.ERR / 2 * np.array([math.cos(a), math.sin(a)]); off[n] = e; key = b["key"] * np.array([math.cos(k), math.sin(k)]); geo = []
        for j, g in enumerate(b["g"]):
            s, rf, er = slabs(g, nx if g["tw"] else 1); err = max(err, er)
            for i, v in enumerate(s):
                v = v + [0, *key]; ass.append('<mesh name="%s-%d-%d" vertex="%s" inertia="convex"/>' % (n, j, i, " ".join("%.5f" % t for t in v.ravel()))); geo.append('<geom type="mesh" mesh="%s-%d-%d" contype="%d" conaffinity="%d"/>' % (n, j, i, *g["grp"]))
            x0, x1 = g["x"]; g["tw"] or geo.append('<geom type="cylinder" fromto="%f %f %f %f %f %f" size="%f" contype="%d" conaffinity="%d"/>' % (x0, *key, x1, *key, rf - .02, *g["grp"]))
        I = "1e5 6e4 6e4" if n == "pinion" else "5000 5000 5000"
        bod.append('<body name="%s" pos="0 %f %f"><freejoint/><inertial pos="0 0 0" mass="200" diaginertia="%s"/>%s</body>' % (n, b["c"][0] + e[0], b["c"][1] + e[1], I, "".join(geo)))
    x = '<mujoco><option timestep="%g" gravity="0 0 0" cone="elliptic" impratio="5" iterations="30"/><default><geom friction="%g 0 0" condim="3" solref="-80 -18" solimp=".98 .99 .01" mass="0"/></default><asset>%s</asset><worldbody>%s</worldbody></mujoco>' % (DT, mu, "".join(ass), "".join(bod))
    return mujoco.MjModel.from_xml_string(x), off, err


def run(j):
    which, mu, sg, turns, fat, seed, nx = j; mt_, mu = MU_TEETH if MU_TEETH is not None else mu, mu; q = train(which, fat); m, off, err = model(q, mt_, np.random.default_rng(seed), nx); d = mujoco.MjData(m); names = list(q); nb = len(names); t0 = time.time()
    c = np.array([[0, q[n]["c"][0] + off[n][0], q[n]["c"][1] + off[n][1]] for n in names]); rat = np.array([q[n]["r"] for n in names]); ip = names.index("pinion"); wc = sg * .75 * W0 / abs(rat[ip])
    for i in range(nb): d.qvel[6 * i + 3] = wc * rat[i]
    # bearings: one row a possible touching point
    B = [(i, *b) for i, n in enumerate(names) for b in q[n]["b"]]; bi = np.array([b[0] for b in B]); bx = np.array([b[1] for b in B]); br = np.array([b[2] for b in B]); bh = np.array([b[3] for b in B]); fl = np.array([b[4] is not None for b in B])
    mb = np.array([mu if n.startswith("crank") or MU_STEEL is None else MU_STEEL for n in names])[bi]
    fa = np.array([math.radians(L.PIN_ANG[b[4]] - 90) if b[4] is not None else 0. for b in B]); half = math.acos(FL / J); C1, C2 = [np.stack([np.zeros(len(B)), J * np.cos(fa + s * half), J * np.sin(fa + s * half)], -1) for s in (-1, 1)]; ex = np.array([1., 0, 0]); PB = bx[:, None] * ex
    T = np.array([q[n]["t"] for n in names]); an = np.arange(8) * math.pi / 4; ring = np.stack([np.zeros(8), np.cos(an), np.sin(an)], -1)
    RP = np.concatenate([s * T[:, None, :1] * ex + T[:, None, 1:2] * ring for s in (-1, 1)], 1); RL = np.repeat(np.array([[-1.] * 8 + [1.] * 8]), nb, 0); lim = (T[:, 0] + T[:, 2])[:, None]
    PIN = np.array([[(12.0 * s, s * L.THROW * math.cos(math.radians(L.PIN_ANG[i])), s * L.THROW * math.sin(math.radians(L.PIN_ANG[i]))) for s in (1, -1)] for i in range(4)])
    ang = 0.; tq, pen, tilt, turn, wmin, slow, ncon = [], [], np.zeros(nb), 0., 9, 0., 0; mt = STALL; goal = 2 * math.pi * turns; cl = 4000. * turns + 1500          # four times the slowest free turn: only a stop reaches it
    k = 0; mujoco.mj_forward(m, d)
    while abs(ang) < goal and d.time < cl:
        X, R = d.xpos[1:], d.xmat[1:].reshape(-1, 3, 3); V = d.qvel.reshape(-1, 6); om = np.einsum("nij,nj->ni", R, V[:, 3:]); vel = V[:, :3]; f = np.zeros((nb, 6)); disp = X - c
        def add(i, arm, fo): np.add.at(f, i, np.concatenate([fo, np.cross(arm, fo)], -1))
        # journals: round part along the shift, and the two edges of the flat
        Rb = R[bi]; cen = np.einsum("nij,nj->ni", Rb, PB); s = disp[bi] + cen; s[:, 0] = 0; ns = np.maximum(np.linalg.norm(s, axis=1), 1e-9)
        lo = np.einsum("nji,nj->ni", Rb, s / ns[:, None]); infl = fl & (lo[:, 1] * np.cos(fa) + lo[:, 2] * np.sin(fa) > math.cos(half))
        for arm0, on in ((s / ns[:, None] * br[:, None], ~infl), (np.einsum("nij,nj->ni", Rb, C1), fl), (np.einsum("nij,nj->ni", Rb, C2), fl)):
            p = s + arm0; p[:, 0] = 0; rp = np.maximum(np.linalg.norm(p, axis=1), 1e-9); u = p / rp[:, None]; dp = np.where(on, rp - bh, -1); arm = cen + arm0; v = vel[bi] + np.cross(om[bi], arm); vn = (v * u).sum(1)
            N = np.where(dp > 0, np.maximum(KB * dp + 250 * vn, 0), 0); vt = v - vn[:, None] * u; sp = np.linalg.norm(vt, axis=1); add(bi, arm, -N[:, None] * u - (mb * N * np.tanh(sp / V0) / np.maximum(sp, 1e-9))[:, None] * vt); pen.append(dp.max()) if k % 20 == 0 else 0
        # thrust faces
        a = np.einsum("nij,nkj->nki", R, RP); x = disp[:, None, 0] + a[..., 0]; dp = RL * x - lim
        if dp.max() > 0:
            i, h = np.nonzero(dp > 0); arm = a[i, h]; v = vel[i] + np.cross(om[i], arm); vn = v[:, 0] * RL[i, h]; N = np.maximum(KB / 4 * dp[i, h] + 60 * vn, 0); vt = v.copy(); vt[:, 0] = 0; sp = np.linalg.norm(vt, axis=1)
            fo = -(mu * N * np.tanh(sp / V0) / np.maximum(sp, 1e-9))[:, None] * vt; fo[:, 0] = -N * RL[i, h]; add(i, arm, fo)
        # legs on the pins: against the turn, and the weight on the lower half
        tot = MEAN + (PEAK - MEAN) * math.sin(2 * ang); pa = np.einsum("nij,nkj->nki", R[:4], PIN); rr = np.linalg.norm(pa[..., 1:], axis=-1, keepdims=True); tn = np.concatenate([0 * rr, -pa[..., 2:], pa[..., 1:2]], -1) / rr; w4 = om[:4, 0]
        fo = -tn * (tot / 8 / L.THROW * np.tanh(w4 / (.05 * W0)))[:, None, None]; fo += np.minimum(pa[..., 2:], 0) / rr * WEIGHT / 4 * np.concatenate([0 * rr, pa[..., 1:]], -1) / rr; ii = np.repeat(np.arange(4), 2); add(ii, pa.reshape(-1, 3), fo.reshape(-1, 3))
        wp = om[ip, 0] * np.sign(rat[ip]) * sg; mt = STALL * (1 - wp / W0); f[ip, 3] += mt * np.sign(rat[ip]) * sg
        d.xfrc_applied[1:] = f; mujoco.mj_step(m, d); k += 1; ang += om[0, 0] * DT
        if abs(ang) > .6 * math.pi:
            tq.append(mt); tilt = np.maximum(tilt, np.degrees(np.arccos(np.clip(R[:, 0, 0], -1, 1)))); wmin = min(wmin, wp / W0); slow = slow + DT if wp < .03 * W0 else 0.
            if k % 20 == 0 and d.ncon: pen.append(-d.contact.dist[:d.ncon].min()); ncon += d.ncon
            if slow > 300: break
        if not np.isfinite(d.qpos).all(): return dict(j=j, bad="unstable at %.2f turns" % (ang / 2 / math.pi))
    tq = np.array(tq) if len(tq) else np.array([STALL]); sm = np.convolve(tq, np.ones(40) / 40, "valid") if len(tq) > 40 else tq
    return dict(j=j, turns=abs(ang) / 2 / math.pi, done=abs(ang) >= goal, mean=tq.mean(), peak=sm.max(), p99=np.percentile(sm, 99), wmin=wmin, tilt=dict(zip(names, np.round(tilt, 1))), pen=np.array(pen), err=err, s=time.time() - t0, ncon=ncon / max(1, k / 20), geoms=m.ngeom)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"; turns = float(sys.argv[2]) if len(sys.argv) > 2 else 10; NX = int(os.environ.get("NX", 3))
    js = [(w, mu, sg, turns, L.FAT, 5 + i, NX) for w in (("new", "today") if what == "all" else (what,)) for i, (mu, sg) in enumerate([(mu, sg) for mu in MUS for sg in (1, -1)])]
    print("3 V: stall %.0f N mm, %.0f rpm; legs %.1f mean, %.1f peak N mm on the cranks; gear set %s, teeth %.2f fatter; limit %.0f N mm" % (STALL, RPM, MEAN, PEAK, L.SET, L.FAT, STALL / 2)); bad = 0
    with Pool(4) as P:
        for r in P.imap(run, js, 1):
            n = "%-5s friction %.2f, %s" % (r["j"][0], r["j"][1], "forward" if r["j"][2] < 0 else "back   ")
            if "bad" in r: print(n, r["bad"], " <- FAIL"); bad += r["j"][0] == "new"; continue
            ce = np.percentile(r["pen"], 99) + r["err"]; no = [t for t, v in (("stopped", not r["done"]), ("peak over half the stall", r["peak"] > STALL / 2), ("contact error", ce > .035)) if v]; bad += bool(no) and r["j"][0] == "new"
            print("%s: %.1f turns, motor torque mean %.1f, 99 %% %.1f, peak %.1f N mm; slowest %.0f %% of free speed; tilt %s; contact error: slabs %.3f, sinking 99 %% %.3f, max %.3f mm (%d shapes, %.0f s)%s" % (n, r["turns"], r["mean"], r["p99"], r["peak"], 100 * r["wmin"], "%s %.1f deg" % max(r["tilt"].items(), key=lambda t: t[1]), r["err"], np.percentile(r["pen"], 99), r["pen"].max(), r["geoms"], r["s"], "  <- " + ", ".join(no) if no else ""), flush=True)
    print("C train in MuJoCo: " + ("FAIL" if bad else "PASS")); sys.exit(bool(bad))
