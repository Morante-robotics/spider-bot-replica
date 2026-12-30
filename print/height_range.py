"""Give one object of a sliced plate its own print settings up to a height, and slice the plate again.

    uv run python print/height_range.py print/robot/robot-red-1.3mf body --to 42.5 key=value ...

Above that height, and on every other object, the plate's own settings stay. `rh plate` sets a whole plate only; this
writes Bambu Studio's «height range modifier» (Metadata/layer_config_ranges.xml) into the project it made, so the
project opens in Bambu Studio with the range on the object, ready to print. The object is named as its STL.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import zipfile

from robotics_harness.fab.plate import BAMBU

MODEL = "Metadata/model_settings.config"
RANGES = "Metadata/layer_config_ranges.xml"
SLICED = re.compile(r"plate_\d+\.gcode|slice_info\.config|layer_config_ranges\.xml")      # written again by the slicer


def with_range(src, dst, name, top, settings, layer):
    """Copy project src to dst with the height range 0..top on the object `name`."""
    with zipfile.ZipFile(src) as z:
        model = z.read(MODEL).decode()
        items = {i: z.read(i) for i in z.namelist() if not SLICED.search(i)}
    objs = re.findall(r'<object id="(\d+)">\s*<metadata key="name" value="([^"]*)"', model)
    at = [k for k, (_, n) in enumerate(objs, 1) if re.fullmatch(re.escape(name) + r"(-\d+)?\.stl", n)]
    if len(at) != 1:
        raise SystemExit(f"{src}: {len(at)} objects named {name} among {[n for _, n in objs]}")
    if "<model_instance>" not in model:      # the slicer's command line leaves out which objects a plate holds, and then cannot read its own project
        held = "".join(f'    <model_instance>\n      <metadata key="object_id" value="{o}"/>\n      <metadata key="instance_id" value="0"/>\n'
                       f'      <metadata key="identify_id" value="{200 + k}"/>\n    </model_instance>\n' for k, (o, _) in enumerate(objs))
        model = model.replace("  </plate>", held + "  </plate>", 1)
    opts = "".join(f'   <option opt_key="{k}">{v}</option>\n' for k, v in [("extruder", "0"), ("layer_height", layer), *settings])
    items[MODEL] = model.encode()
    items[RANGES] = (f'<?xml version="1.0" encoding="utf-8"?>\n<objects>\n <object id="{at[0]}">\n  <range min_z="0" max_z="{top:g}">\n'
                     f"{opts}  </range>\n </object>\n</objects>\n").encode()
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for i, data in items.items():
            z.writestr(i, data)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plate")
    ap.add_argument("object")
    ap.add_argument("--to", type=float, required=True, help="height over the bed, mm, where the range ends")
    ap.add_argument("settings", nargs="+", help="key=value, Bambu Studio's names")
    a = ap.parse_args()
    kv = [s.split("=", 1) for s in a.settings]
    out = os.path.abspath(a.plate)
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = os.path.join(tmp, "in.3mf"), os.path.join(tmp, "out.3mf")
        with_range(out, src, a.object, a.to, kv, "0.2")
        r = subprocess.run([BAMBU, "--slice", "1", "--export-3mf", dst, src], cwd=tmp, capture_output=True, text=True, timeout=1800)
        if r.returncode or not os.path.exists(dst):
            sys.exit(f"Bambu Studio failed ({r.returncode}): {(r.stdout + r.stderr)[-1500:]}")
        with zipfile.ZipFile(dst) as z:
            back = z.read(RANGES).decode() if RANGES in z.namelist() else ""
        missing = [k for k, v in kv if f'opt_key="{k}">{v}<' not in back]
        if missing:
            sys.exit(f"the sliced project lost {missing}: {a.plate} left as it was")
        data = open(dst, "rb").read()
    with open(out, "wb") as f:
        f.write(data)
    print(f"wrote {a.plate}: {a.object} up to {a.to:g} mm with {' '.join(a.settings)}")


if __name__ == "__main__":
    main()
