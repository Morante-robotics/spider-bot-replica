"""Time, grams and support of a sliced .3mf, per object, from its G-code. uv run --no-sync python cad/train/probes/slice_info.py plate.3mf ..."""
import math, re, sys, zipfile
for path in sys.argv[1:]:
    z = zipfile.ZipFile(path); g = z.read(next(n for n in z.namelist() if n.endswith(".gcode"))).decode(errors="replace"); cfg = next((z.read(n).decode() for n in z.namelist() if n.endswith("model_settings.config")), "")
    names = {}
    for m in re.finditer(r'<object id="(\d+)">(.*?)</object>', cfg, re.S):
        q = re.search(r'key="name" value="([^"]+)"', m.group(2)); names[m.group(1)] = q.group(1) if q else m.group(1)
    order = re.findall(r"; start printing object, unique label id: (\d+)", g); lab = {}
    k = math.pi * .875 ** 2 * 1.24e-3; use, sup, feat, ob = {}, {}, "", "-"
    for l in g.splitlines():
        if l.startswith("; FEATURE:"): feat = l[10:].strip()
        elif l.startswith("; start printing object"): ob = l.rsplit(" ", 1)[-1]
        elif l.startswith("; stop printing object"): ob = "-"
        elif l.startswith("G1") or l.startswith("G2") or l.startswith("G3"):
            m = re.search(r" E(-?[\d.]+)", l)
            if m and re.search(r" [XYIJ]", l) and float(m.group(1)) > 0:
                e = float(m.group(1)) * k; use[ob] = use.get(ob, 0) + e
                if feat.startswith("Support"): sup[ob] = sup.get(ob, 0) + e
    t = re.search(r"total estimated time: ([^\n;]+)", g) or re.search(r"model printing time: ([^;\n]+)", g)
    print("%s: %s, %.1f g, support %.2f g" % (path.rsplit("/", 1)[-1], t.group(1).strip() if t else "?", sum(use.values()), sum(sup.values())))
    ids = re.search(r"model label id: ([\d,]+)", g); print("   ids", ids.group(1) if ids else sorted(use), "| names", list(names.values()))
    print("   ", {o: (round(v, 2), round(sup.get(o, 0), 2)) for o, v in use.items()})
