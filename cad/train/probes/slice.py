"""A. What the slicer does to the teeth: slice the gears as `rh plate` does (0.2 layers, P2S), rebuild every layer's outline from the
G-code's outer walls + line width, and compare it with the CAD, flank by flank. Second number: the plastic the walls lay down where
two of them share a tooth thinner than two lines (it has to go somewhere: to the flanks). Printed and measured pieces go through
the same way as a calibration. xy_contour_compensation=0.07 is its own failing case. FAIL: a flank more than 0.05 fatter (GEARS=spare: 0.10).
    uv run --no-sync python cad/train/probes/slice.py [classic|arachne|key=value]      (GEARS=spare: the second set)"""
import json, math, os, re, subprocess, sys, tempfile, zipfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
import layout3d as L, trimesh, shapely
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
FA = math.pi * .875 ** 2


def flat_gear(name):
    """gear with its disc on the bed, axis on the origin"""
    m = {"crank": lambda: L.crank_gear(0), "idler": lambda: L.idler(0), "pinion": L.pinion}[name](); c = {"crank": L.C[0], "idler": L.I[0], "pinion": L.MC}[name]
    m = m.translate((0, -c[0], -c[1])).rotate((0, 90 if name == "idler" else -90, 0)); return m.translate((0, 0, -m.bounding_box()[2]))


def today_gear():
    """a gear of coupon c3: m 1, 10 T, 3 wide, bore Ø3.3 (two of them turned freely on M3 screws at a 10.1 centre distance)"""
    return L.cs(Polygon(L.D.gear_profile(10))).extrude(L.D.GW) - L.Manifold.cylinder(9, 1.65, 1.65, 64).translate((0, 0, -1))


def hole(r): return L.box((-6, -6, 0), (6, 6, 2)) - L.Manifold.cylinder(4, r, r, 96).translate((0, 0, -1))
def lying(r): return L.Manifold.cylinder(12, r, r, 96).rotate((90, 0, 0)).translate((0, 6, r))


def parse(path):
    """{part number: {z: (outer wall segments [(p, q, width)], all beads [(p, q, mm3)])}}"""
    z = zipfile.ZipFile(path); g = z.read(next(n for n in z.namelist() if n.endswith(".gcode"))).decode(errors="replace")
    fr = json.loads(z.read("Metadata/project_settings.config"))["filament_flow_ratio"]; fr = float(fr[0] if isinstance(fr, list) else fr)
    out, ob, feat, w, zz, p = {}, None, "", .42, 0., np.zeros(2)
    for l in g.splitlines():
        if l[0:1] == ";":
            if l.startswith("; FEATURE:"): feat = l[10:].strip()
            elif l.startswith("; LINE_WIDTH:"): w = float(l[13:])
            elif l.startswith("; Z_HEIGHT:"): zz = float(l[11:])
            elif l.startswith("; start printing object"): ob = int(l.rsplit(" ", 1)[-1])
            elif l.startswith("; stop printing object"): ob = None
        elif l.startswith(("G1 ", "G0 ")):
            v = {a: float(b) for a, b in re.findall(r"([XYE])(-?\d*\.?\d+)", l)}; q = np.array([v.get("X", p[0]), v.get("Y", p[1])])
            if ob is not None and v.get("E", 0) > 0 and (q != p).any() and not feat.startswith("Support"):
                o, b = out.setdefault(ob, {}).setdefault(round(zz, 2), ([], [])); b.append((p, q, v["E"] * FA / fr))
                if feat in ("Outer wall", "Overhang wall"): o.append((p, q, w))
            p = q
        elif l.startswith(("G2 ", "G3 ")) and re.search(r" E\d*\.?\d*[1-9]", l): raise SystemExit("printing arcs in the G-code: not read here")
    return [out[k] for k in sorted(out)]


def outline(seg):
    """printed outline of a layer: the outer walls' beads and what they enclose"""
    b = unary_union([LineString([p, q]).buffer(w / 2, 12) for p, q, w in seg]); return unary_union([Polygon(g.exterior) for g in getattr(b, "geoms", [b])]), b


def section(m, z):
    return unary_union([Polygon(c) for c in m.slice(z).to_polygons() if Polygon(c).exterior.is_ccw])


def gear_report(name, m, layers, rf, ra, z, limit):
    dev, over, rad = [], [], []
    for h in sorted(layers):
        seg, beads = layers[h]
        if h < 1.45 or h > m.bounding_box()[5] - 1.0: continue                                    # teeth only: above the disc, below the hub's end
        cad = section(m, h - .1); prt, _ = outline(seg)
        if cad.area < 40: continue
        ext = prt.exterior; pts = np.array([ext.interpolate(t).coords[0] for t in np.arange(0, ext.length, .05)]); r = np.hypot(*pts.T)
        k = (r > rf + .25) & (r < ra - .12); q = shapely.points(pts[k]); d = shapely.distance(q, cad.exterior) * np.where(shapely.contains(cad, q), -1, 1)
        nr = pts[k]; near = shapely.get_coordinates(shapely.line_interpolate_point(cad.exterior, shapely.line_locate_point(cad.exterior, q)))
        # which flank: the CAD solid lies clockwise or not of the point
        a = .15 / r[k]; ca, sa = np.cos(a), np.sin(a); rot = np.c_[nr[:, 0] * ca - nr[:, 1] * sa, nr[:, 0] * sa + nr[:, 1] * ca]
        side = shapely.contains(cad, shapely.points(rot)); dev.append(np.c_[d, side, r[k], np.full(k.sum(), h)]); rad.append(r.max() - np.hypot(*np.array(cad.exterior.coords).T).max())
        # plastic laid against plastic wanted, ring by ring
        P = np.array([(p, q) for p, q, _ in beads]); V = np.array([v for *_, v in beads]); n = np.maximum(1, (np.hypot(*(P[:, 1] - P[:, 0]).T) / .02).astype(int))
        c = np.concatenate([p + (q - p) * ((np.arange(k_) + .5) / k_)[:, None] for (p, q), k_ in zip(P, n)]); v = np.repeat(V / n, n)
        g = np.linspace(-.21, .21, 9); s = np.repeat(v, 81) / 81; R = np.hypot((c[:, None, None, 0] + g[None, :, None]), (c[:, None, None, 1] + g[None, None, :])).ravel()
        bins = np.arange(rf + .3, ra + .41, .2); got = np.histogram(R, bins, weights=s)[0] / .2
        want = np.array([cad.intersection(Point(0, 0).buffer(b, 96) - Point(0, 0).buffer(a, 96)).area for a, b in zip(bins, bins[1:])]); over.append(np.c_[got, want])
    d = np.concatenate(dev); o = np.array(over).mean(0); mid = bins[:-1] + .1
    L_, R_ = d[d[:, 1] == 1, 0], d[d[:, 1] == 0, 0]
    sq = (o[:, 0] - o[:, 1]) / (2 * z * .2); tip = mid > ra - .2                                       # excess spread over the two flanks of a ring
    cum = float((o[mid < ra + .4, 0] - o[mid < ra + .4, 1])[mid > ra - 1.2].sum()) / (2 * z * 1.2)      # the outer 1.2 mm together: what the tip passes on to the flank below it
    print("%-22s flanks median %+.3f / %+.3f, 95 %% %+.3f / %+.3f, worst %+.3f; tip radius %+.3f" % (name, np.median(L_), np.median(R_), np.percentile(L_, 95), np.percentile(R_, 95), d[:, 0].max(), max(rad)))
    print("     plastic over what the CAD holds, as fatness a flank by radius: " + " ".join("r%.1f %+.02f" % (a, b) for a, b, t in zip(mid, sq, tip) if not t) + "; mean of the outer 1.2: %+.3f" % cum)
    return max(np.percentile(L_, 95), np.percentile(R_, 95)), cum


def slice_all(ms, gen):
    """slice {name: manifold}, each at its own place on the bed -> layers centred as the manifold is"""
    import trimesh as T
    d = tempfile.mkdtemp(); args = []; org = []
    for i, (n, m) in enumerate(ms.items()):
        b = m.bounding_box(); x, y = 60 + 25 * (i % 5), 60 + 25 * (i // 5); L.tri(m).export(f"{d}/{n}.stl"); args.append(f"{d}/{n}.stl:{x},{y}"); org.append((x - b[0], y - b[1]))
    extra = ["--set", *([gen] if "=" in gen else ["wall_generator=" + gen])] if gen != "classic" else []
    r = subprocess.run(["uv", "run", "--no-sync", "rh", "plate", f"{d}/p.3mf", *args, "--standard", *extra], cwd=L.ROOT, capture_output=True, text=True)
    if not os.path.exists(f"{d}/p.3mf"): raise SystemExit(r.stdout[-800:] + r.stderr[-800:])
    q = parse(f"{d}/p.3mf"); res = {}
    if len(q) != len(ms): raise SystemExit("%d objects in the G-code, %d parts" % (len(q), len(ms)))
    for k, lay in enumerate(q):                                                                        # which part: by place
        c = np.mean([p for h in lay for p, _, _ in lay[h][1]], 0); i = min(range(len(ms)), key=lambda j: np.hypot(*(c - (60 + 25 * (j % 5) + 6, 60 + 25 * (j // 5) + 6)))); o = np.array(org[i])
        res[list(ms)[i]] = {h: tuple([(p - o, q_ - o, w) for p, q_, w in t] for t in lay[h]) for h in lay}
    return res


if __name__ == "__main__":
    gen = sys.argv[1] if len(sys.argv) > 1 else "classic"; T_ = L.TEETH
    ms = {k: flat_gear(k) for k in ("crank", "idler", "pinion")}; ms["c3-gear"] = today_gear(); ms["hole-3.1"] = hole(1.55); ms["hole-3.3"] = hole(1.65); ms["hole-3.2"] = hole(1.60); ms["journal-4.0"] = lying(2.0)
    res = slice_all(ms, gen); bad = []; print("gear set %s, walls %s, limit %.2f a flank" % (L.SET, gen, L.FAT))
    for k in ("crank", "idler", "pinion"):
        t = T_[k]; w, c = gear_report(k, ms[k], res[k], t["rf"], t["ra"], t["z"], L.FAT); bad += [(k, w)] if w > L.FAT else []; bad += [(k + " plastic", c)] if c > L.FAT else []
    print("calibration, pieces printed and measured:"); gear_report("c3 gear (turned)", ms["c3-gear"], res["c3-gear"], 3.75, 6.0, 10, .05)
    for n, r, txt in (("hole-3.1", 1.55, "an M3 (2.94 to 3.0) did not pass: at least 0.05 a side smaller"), ("hole-3.2", 1.60, "pressed firmly on the 3.0 shaft (c10): about 0.10 a side smaller"), ("hole-3.3", 1.65, "an M3 passed: at most 0.18 a side smaller")):
        v = []
        for h, (s, _) in res[n].items():
            b = unary_union([LineString([p, q]).buffer(w / 2, 12) for p, q, w in s if max(np.hypot(*p), np.hypot(*q)) < 3]); hs = [Polygon(i) for g in getattr(b, "geoms", [b]) for i in g.interiors]
            v += [math.sqrt(max(hs, key=lambda q: q.area).area / math.pi) - r] if hs else []
        print("  %s: sliced radius %+.3f from the CAD (%d layers); printed: %s" % (n, np.median(v), len(v), txt))
    v = [];
    for h, (s, _) in res["journal-4.0"].items():
        x = np.array([(p, q) for p, q, w in s]); v.append(2 * np.abs(x[..., 0]).max() + s[0][2]) if len(x) else 0
    print("  journal Ø4.0: sliced width %.2f; printed 3.9 to 4.0" % max(v))
    print("not shown by slicing: how far a bead spreads past its nominal width (flow), the nozzle's corner rounding, shrinkage (0.02 on a gear), blobs at the seam")
    print("A slice: " + ("FAIL " + ", ".join("%s %+.3f" % b for b in bad) if bad else "PASS")); sys.exit(bool(bad))
