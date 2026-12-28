"""Ways in and out on the real STLs, seat of the body, support per part. uv run --no-sync python cad/train/probes/paths.py [word ...]
(only the groups named: bench base body legs motor support)"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.dirname(HERE); sys.path.insert(0, TR)
import layout3d as L
import trimesh
P = L.parts(); RO = lambda n: L.load(os.path.join(L.ROBOT_OUT, n + ".stl")); base = RO("base")
DO = sys.argv[1:] or ["bench", "base", "body", "legs", "motor", "support"]
CR = [f"crank-{i+1}" for i in range(4)]; CG = [f"crank-gear-{i+1}" for i in range(4)]; IDL = [f"idler-{i+1}" for i in range(3)]
AX = ["axle-1", "axle-2", "axle-3"]; MU = ["motor", "motor-shaft", "pinion", "motor-holder"]; TRAIN = ["spine", *CR, *CG, *IDL, "front-cap", "rear-cap", *AX]


def meet(a, b, lim=2.0):
    p, q = a.bounding_box(), b.bounding_box()
    if any(p[i] - q[i + 3] > lim or q[i] - p[i + 3] > lim for i in range(3)): return lim
    v = (a ^ b).volume(); return -v if v > 1e-2 else a.min_gap(b, lim)


def go(name, movers, fixed, way, end=.5, lim=2.0, spin=None):
    """movers along the way (offsets; the last is the place): worst overlap (mm3) or least gap before the last `end` mm"""
    w = (lim, "-"); pts = [np.array(p, float) for p in way]
    for a, b in zip(pts, pts[1:]):
        n = max(2, int(np.linalg.norm(b - a) / .7))
        for t in np.linspace(0, 1, n + 1):
            o = a + (b - a) * t
            if np.linalg.norm(o) < end: continue
            for m, q in movers.items():
                for f, F in (fixed(o) if callable(fixed) else fixed).items():
                    g = meet(q.translate(tuple(o)), F, lim)
                    if g < w[0]: w = (g, f"{m} x {f} at {np.round(o, 1).tolist()}")
    print("%-58s %s %.2f  %s" % (name, "OVERLAP mm3" if w[0] < 0 else "least gap", abs(w[0]), w[1]), flush=True); return w[0]


S = lambda *n: {k: P[k] for k in n}
if "bench" in DO:
    u = np.array([0, math.cos(math.radians(L.PIN_ANG[0])), math.sin(math.radians(L.PIN_ANG[0]))]) * L.HALF; s1 = L.KEY_X + L.GD + .05
    go("gear 1 over pin and web, then along the key", S("crank-gear-1"), S("crank-1"), [u + [22, 0, 0], u + [s1, 0, 0], [s1, 0, 0], [0, 0, 0]])
    up = {i: {CR[i]: L.at_pose(CR[i], P[CR[i]], 6), CG[i]: L.at_pose(CG[i], P[CG[i]], 6)} for i in range(4)}   # pins one over the other
    for i in (0, 3): go(f"crank {i+1} with its gear, from above", up[i], S("spine"), [[-.12, 0, 40], [-.12, 0, 0]], end=.5)
    go("crank 2 with its gear, from the front under the bridge", up[1], S("spine"), [[-.12, -32, 17.5], [-.12, 0, 17.5], [-.12, 0, 0]])
    go("crank 3 with its gear, from behind under the bridge", up[2], S("spine"), [[-.12, 32, 17.5], [-.12, 0, 17.5], [-.12, 0, 0]])
    go("idlers 1, 3 from above", S("idler-1", "idler-3"), S("spine"), [[0, 0, 30], [0, 0, 0]])
    go("idler 2 from the front, under the bridge", S("idler-2"), S("spine"), [[0, -16, 12], [0, 0, 8], [0, 0, 0]])
    go("front cap from above", S("front-cap"), S("spine", *CR, *CG, *IDL), [[0, 0, 30], [0, 0, 0]]); go("rear cap from above", S("rear-cap"), S("spine", *CR, *CG, *IDL), [[0, 0, 30], [0, 0, 0]])
if "bench" in DO or "motor" in DO:
    fixed = S("spine", "front-cap", "rear-cap", *AX)
    go("motor + holder + pinion along +x, against the train", S(*MU), fixed, [[-14, 0, 40], [-14, 0, 0], [0, 0, 0]])
    # pinion teeth into idler 2's: along x with the helix turning idler 2 (deg a mm)
    tw = -L.TW("idler"); w = 9
    for dx in np.arange(-9, .01, .5): w = min(w, meet(P["pinion"].translate((float(dx), 0, 0)), L.turn(P["idler-2"], -tw * dx, L.I[1])))
    w2 = min(meet(P["pinion"].translate((float(dx), 0, 0)), L.turn(P["idler-2"], tw * dx, L.I[1])) for dx in np.arange(-9, .01, .5))
    print("pinion's teeth into idler 2's, idler turning %.0f deg a mm: %.2f (other way %.2f)" % (abs(tw), w, w2))
if "base" in DO:
    unit = {k: P[k] for k in TRAIN if k not in IDL}
    for k in (6, 12):
        U = {n: L.at_pose(n, m, k) for n, m in unit.items()}
        for dy in (-2.5, -3.5, -4.5):
            go(f"unit into the base, pose {k}, {-dy:.1f} forward, down to 1.0, back", U, {"base": base}, [[0, dy, 30], [0, dy, 1.0], [0, 0, 1.0], [0, 0, 0]], end=.2, lim=1.0)
if "body" in DO:
    sys.path.insert(0, L.ROOT + "/cad/robot"); import joint as JT
    TM, RM = trimesh.transformations.translation_matrix, trimesh.transformations.rotation_matrix
    body = RO("body") ^ L.box((-60, -60, 5), (60, 60, 95)); lid = RO("cell-lid"); jst = RO("jst-xh"); T = np.eye(4); path = [("seat", T)]
    for s in JT.way_on_path():
        n = 12 if "rot" in s else max(4, int(np.linalg.norm(s["move"]) / .35))
        for k in range(1, n + 1): path.append((str(s)[:24] + " %d/%d" % (k, n), (RM(math.radians(s["deg"] * k / n), s["rot"], s["about"]) if "rot" in s else TM(np.array(s["move"], float) * k / n)) @ T))
        T = path[-1][1]
    path += [("lifted %d" % h, TM([0, 0, h]) @ T) for h in (5, 10, 20, 30)]
    G = {**{n: m for n, m in P.items()}, "cell-lid": lid, "jst": jst}; W = {}
    for tag, M in path:
        b = body.transform(M[:3, :4])
        for n, m in G.items():
            g = meet(b, m)
            if n not in W or g < W[n][0]: W[n] = (g, tag)
    print("body on, whole path and seat, least gap (negative: mm3):", {n: (round(g, 2), t) for n, (g, t) in sorted(W.items(), key=lambda t: t[1][0]) if g < 1.5})
    print("  at the seat only:", {n: round(meet(body, m), 2) for n, m in G.items() if meet(body, m) < 1.5})
if "legs" in DO or "motor" in DO:
    os.chdir(os.path.join(L.ROOT, "cad", "robot")); sys.path.insert(0, os.getcwd()); sys.modules.pop("verify", None); import verify as V
    def man(n):
        p = V.PARTS[n]; m = p.get("mesh"); m = (m if m is not None else trimesh.load(p["stl"])).copy(); m.merge_vertices(); return L.Manifold(L.Mesh(np.asarray(m.vertices, "f4"), np.asarray(m.faces, "u4")))
    LG = {k: man(f"leg-{k}") for k in range(8)}; PO = {n: man(n) for n in V.POSTS}; posed = lambda k, p: LG[k].transform(np.asarray(V.poses(p)[f"leg-{k}"], float)[:3, :4])
if "legs" in DO:
    for k in range(8):
        p = V.ASM_POSE[k]; u = V._leg_u(k); own = f"crank-{k%4+1}"; F = {n: L.at_pose(n, P[n], p) for n in TRAIN if n != own}
        go(f"leg {k} on at pose {p}, motor off", {f"leg-{k}": posed(k, p)}, F, [u * V.LEG_SLIDE[k] + [0, 0, V.LEG_DROP], u * V.LEG_SLIDE[k], [0, 0, 0]], lim=1.0)
if "motor" in DO:
    r = []
    M0 = {n: P[n] for n in MU + ["motor-screw-1", "motor-screw-2"]}; wires = L.box((L.MX0 - 6, L.MC[0] - 5, L.MC[1] - 3.8), (L.MX0, L.MC[0] + 5, L.MC[1] + 3.8)); M0["leads"] = wires
    way = [(-14, dz) for dz in range(40, 0, -3)] + [(-dx, 0) for dx in range(14, -1, -2)]              # from above, 14 out, then in along x
    for p in range(24):
        ob = {**{f"leg-{k}": posed(k, p) for k in range(8)}, **PO}; r.append(min((round(meet(m.translate((x, 0, z)), o, 8.0), 2), n, on) for n, m in M0.items() for x, z in way for on, o in ob.items()) + (p,))
    print("motor unit from above, 14 out, then in, 8 legs and posts on, least gap by pose:", [f"{q[3]}: {q[0]}" for q in r]); print("  best", max(r), "worst", min(r))
if "support" in DO:
    UP = {"spine": (0, 0, 1), "front-cap": (0, 0, -1), "rear-cap": (0, 0, -1), "motor-holder": (-1, 0, 0), "crank-gear-1": (1, 0, 0), "idler-1": (-1, 0, 0), "pinion": (1, 0, 0), "crank-1": None, "cell-holder": (0, 0, 1)}
    for n, up in UP.items():
        m = L.turn(P[n], -L.PIN_ANG[0], L.C[0]) if up is None else P[n]; t = L.tri(m); up = np.array(up or (0, 0, 1), float); c = t.triangles_center @ up; lo = (t.vertices @ up).min(); d = t.face_normals @ up
        s = (d < -math.cos(math.radians(44))) & (c > lo + .25); lv = {}
        for h, a in zip(np.round(c[s] - lo, 0), t.area_faces[s]): lv[int(h)] = round(lv.get(int(h), 0) + float(a), 1)
        print("%-13s overhang past 46 deg %.0f mm2, bed %.0f mm2, by height %s" % (n, t.area_faces[s].sum(), t.area_faces[(d < -.99) & (c < lo + .05)].sum(), {k: v for k, v in sorted(lv.items()) if v > 2}))
