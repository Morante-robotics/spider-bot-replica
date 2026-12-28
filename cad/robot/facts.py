"""Facts of plan.json that `rh verify` does not check and no picture shows, measured on the exported parts (spec.json gate «facts»):
m14, s4, j6, j7, j11, g10, t-n2. A line per fact, FAIL first word when it is not so.

    uv run python cad/robot/facts.py
"""
import glob, json, os, re, sys
import numpy as np, trimesh
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, HERE):
    if p not in sys.path: sys.path.insert(0, p)
from robotics_harness.cad import verify as CV
from robotics_harness.cad.verify import Report, check_closed, check_openings
SPEC = os.path.join(HERE, "verify.py")
bad = []

def fact(i, ok, text):
    print(f"{'ok   ' if ok else 'FAIL '} {i}: {text}")
    if not ok: bad.append(i)

def outline(m, origin, normal):
    """the part's section there, as shapely polygons in the plane's own coordinates, and the map into them."""
    s = m.section(plane_origin=origin, plane_normal=normal); p, T = s.to_2D()
    inv = np.linalg.inv(T); return p.polygons_full, lambda q: (inv @ np.r_[np.asarray(q, float), 1.0])[:2]

def main():
    from shapely.geometry import Point, LineString
    spec = CV.load_spec(SPEC); meshes = CV.load_meshes(spec, SPEC); base, body = meshes["base"], meshes["body"]
    import joint as JT, legguide as LG, shells as SH
    # m14: the reference render's meshes stay out of the build and the gates
    src = {f: open(f).read() for f in glob.glob(os.path.join(HERE, "*.py")) if os.path.basename(f) not in ("views.py", "facts.py")}
    users = sorted(os.path.basename(f) for f, s in src.items() if re.search(r"carcass-jenscolt|reference\.stl|import views|from views", s))
    S = float(json.load(open(os.path.join(HERE, "spec.json")))["dims"]["S_start"]["value"])
    r = trimesh.load(os.path.join(HERE, "out", "reference.stl")).extents / trimesh.load(os.path.join(HERE, "out", "jenscolt-assembled.stl")).extents
    fact("m14", not users, f"the reference meshes are read by views.py only (other readers: {', '.join(users) or 'none'})")
    fact("m14", bool(np.allclose(r, S, atol=1e-3)), f"out/reference.stl is the assembled reference at the robot's scale S = {S:g}")
    # s4: the screws of the robot
    lab = {n: t for n, t in spec.LABELS["en"].items() if n in spec.PARTS and re.search(r"\bM\d", t)}
    sizes = sorted({m for t in lab.values() for m in re.findall(r"M\d\s*[×x]\s*\d+", t)}); hw = open(os.path.join(ROOT, "hardware.md")).read()
    fact("s4", all(z.startswith("M3") for z in sizes) and len(lab) >= 17, f"{len(lab)} screws, all labelled M3: {', '.join(sizes)}")
    fact("s4", all(re.search(z.replace("×", r"\s*×\s*") + r"\b", hw) for z in sizes), "each of those lengths has its line in hardware.md")
    # j6: the wires' line (x 0, front to back) against the joint's bosses
    xy = [JT.at(s * JT.PA, JT.PIN_RC) for s in (1, -1)]; d = min(abs(float(p[0])) for p in xy) - JT.BOSS_W
    df = min(abs(float(p[0])) for _, p, _ in JT.front_xy(SH)) - JT.BOSS_FR
    fact("j6", d >= 3.0 and df >= 3.0, f"the wires' line x 0 passes {d:.1f} mm from the pin bosses and {df:.1f} mm from the front screw bosses (3 or more)")
    # j7: mouth closed, no opening nobody designed, no exception left for the mouth's seam, the front rim 0.2 over the base
    for f, w in ((check_closed, "the mouth is closed"), (check_openings, "every opening has its function")):
        rep = Report(); f(spec, meshes, rep, None); fact("j7", rep.fails == 0, w + ("" if rep.fails == 0 else ": " + rep.text()[:300]))
    names = [k["name"] for k in spec.OPENINGS["known"]]
    fact("j7", not [n for n in names if re.search("mouth|seam|rim", n)], f"no exception for the mouth's seam among the {len(names)} known openings")
    gap = []
    for a in np.arange(-18.0, 18.1, 3.0):                                         # up through the front wall: the body's rim over the wall's top
        for R in (41.5, 42.0, 42.5, 43.0):
            p = JT.at(a, R); zb, zo = (m.ray.intersects_location([[p[0], p[1], -5.0]], [[0, 0, 1.0]])[0][:, 2] for m in (base, body)); top = zb[zb < 30].max(); gap.append(zo[zo > top].min() - top)
    fact("j7", 0.19 <= min(gap) <= 0.30, f"the front rim is {min(gap):.2f} mm over the base's front wall where it is closest (0.2)")
    # j11: walls round the front screws, the clamped floor, the ribs rooted at every x
    for sx, p, dd in JT.front_xy(SH):
        nm = "+x" if sx > 0 else "-x"; P, to = outline(base, [p[0], p[1], 10.0], [0, 0, 1]); c = to([p[0], p[1], 10.0]); poly = min(P, key=lambda q: q.distance(Point(c)))
        inner = min(poly.interiors, key=lambda q: LineString(q).distance(Point(c)))
        w = min(LineString(poly.exterior).distance(Point(q)) for q in np.array(inner.coords))
        fact("j11", w >= 1.19, f"front screw boss {nm}: {w:.2f} mm of wall round its counterbore (1.2)")
        off = 0.5 * (1.5 + 0.15 + 3.0)                                            # between the hole's edge and the head's: solid from the head's face to the boss top
        z = base.ray.intersects_location([[p[0] - off, p[1], 0.0]], [[0, 0, 1.0]], multiple_hits=True)[0][:, 2]; z = np.sort(z)
        fl = max((b - a for a, b in zip(z[:-1], z[1:]) if a <= 11.0 <= b), default=0.0)
        fact("j11", abs(fl - 2.0) < 0.05, f"front screw {nm}: {fl:.2f} mm of base between the head and the boss top (2.0)")
        xs = np.arange(dd["rib_x"][0] + 0.3, dd["rib_x"][1] - 0.2, 1.0); loose = []
        for x in xs:
            P, to = outline(base, [x, 0, 0], [1, 0, 0]); z = dd["rib_z0"] + 0.2      # from the rib's tip to 1 mm inside the wall, all plastic
            root = LineString([to([x, JT.rib_tip(dd) - 0.4, z]), to([x, dd["yw"] - 1.0, z])])
            if not any(q.contains(root) for q in P): loose.append(round(float(x), 1))
        fact("j11", not loose, f"front rib {nm}: one piece with the wall in {len(xs)} sections 1 mm apart" + (f", loose at x {loose}" if loose else ""))
    # g10: the wedge supports, on the designed solids and on the base
    lo = hi = None
    for k in range(8):
        s = LG.wedge_add(k); b = s.bounding_box(); n = len(s.solids()); pad = LG.pad_top(k)
        fact("g10", n == 1 and b.min.Z >= 6.0 - 1e-3 and b.max.Z <= max(LG.CUP_TOP, pad) + 1e-3,
             f"wedge support {k}: {n} solid, z {b.min.Z:.2f} to {b.max.Z:.2f} (6.0 to 13.9" + (f"; its two pads, legs-on-pins, to {pad:.2f})" if pad > LG.CUP_TOP + 0.05 else ")"))
    fact("g10", LG.WEDGE_FIL >= 2.0 and len(base.split(only_watertight=False)) == 1, f"widened {LG.WEDGE_FIL} mm into the bowl (as designed, not measured); the base is one piece (its weight is not checked)")
    # the free tilt the walking scenario allows each leg on its pin is the one the parts have
    sys.path.insert(0, os.path.join(ROOT, "cad", "train", "probes")); import pin_tilt
    for n, _, least, _, _ in pin_tilt.limits(spec, meshes):
        fact("tilt", spec._TILT[n]["deg"] <= least, f"{n}: {least:.1f} deg free on its crank pin (the spec says {spec._TILT[n]['deg']:.1f})")
    # t-n2: no test takes a leg off the old cranks: they are cut
    kit = open(os.path.join(ROOT, "kits", "assembly-manual", "notes.json")).read()
    fact("t-n2", "The legs do not come off the old cranks: cut the cranks" in kit, "the manual frees the old legs by cutting the old cranks, and tries a leg only on a new one")
    print(f"facts: {'FAIL ' + ', '.join(sorted(set(bad))) if bad else 'PASS'}"); return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
