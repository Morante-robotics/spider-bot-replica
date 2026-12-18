"""Bought parts (COTS): one module per item of ../../hardware.md, the one home of each bought part's sizes.

Each module gives:
  * its dimension constants (mm), each with its source (hardware.md, the maker's datasheet, a coupon);
  * ITEM: the hardware.md row(s) it is (the text the row starts with);
  * SOURCE: where it is bought: the hardware.md «Buy at» URLs (http(s)), or "owned: <where>" for what is in the
    workshop already (that <where> must be in the row);
  * MEASURED_ON_ARRIVAL: False until every dimension below was measured on the parts that arrived; MEASURED: what was
    measured already ({name: (value, where)}, measurements.csv);
  * body(...): the part as a build123d solid at its local origin (each module's docstring says where and which way);
  * cutout(..., fit=...): the printed pocket or hole it goes into, with the cad/fits.py fit today's code uses;
  * keepout(...): the room it needs besides its body (wires and leads, lever travel, a hex key along the screw axis).

Constants are plain numbers, importable without build123d (a check that never builds does not pay its import);
body/cutout/keepout import build123d when called. A design imports the constants instead of typing them:

    from cad.cots import n20, m3
    U_W = n20.W + 2 * fits.MOTOR_SEAT.side + 2 * WALL

`problems()` lists every module that lacks a field or whose SOURCE is not in hardware.md; tools/tests/test_cots.py
runs it.
"""
import os
import re

from . import ag13, jst_xh, led5, m3, n20, ss12d00

ALL = {"n20": n20, "ag13": ag13, "ss12d00": ss12d00, "m3": m3, "jst_xh": jst_xh, "led5": led5}
HARDWARE_MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "hardware.md")
REQUIRED = ("ITEM", "SOURCE", "MEASURED_ON_ARRIVAL", "MEASURED", "body", "cutout", "keepout")


def _rows(text, item):
    return [ln for ln in text.splitlines() if ln.startswith(f"| {item}")]


def problems(mods=None, hardware_md=HARDWARE_MD):
    """Every way a bought-part module breaks the rules above, as text (empty: all good)."""
    text = open(hardware_md, encoding="utf-8").read()
    out = []
    for name, mod in (mods or ALL).items():
        miss = [f for f in REQUIRED if not hasattr(mod, f)]
        if miss:
            out.append(f"{name}: no {', '.join(miss)}")
            continue
        items = (mod.ITEM,) if isinstance(mod.ITEM, str) else tuple(mod.ITEM)
        rows = [r for it in items for r in _rows(text, it)]
        if len(rows) < len(items):
            out.append(f"{name}: ITEM {items} not all rows of hardware.md")
        src = (mod.SOURCE,) if isinstance(mod.SOURCE, str) else tuple(mod.SOURCE or ())
        if not src:
            out.append(f"{name}: no SOURCE (a hardware.md «Buy at» URL, or 'owned: <where>')")
        for s in src:
            if s.startswith("owned:"):
                where = s.split(":", 1)[1].strip()
                if not where or not any(where in r for r in rows):
                    out.append(f"{name}: SOURCE {s!r}: «{where}» is not in its hardware.md row")
            elif not re.match(r"https?://\S+$", s):
                out.append(f"{name}: SOURCE {s!r} is neither an http(s) URL nor 'owned: <where>'")
            elif f"({s})" not in "".join(rows):
                out.append(f"{name}: SOURCE {s} is not a «Buy at» link of its hardware.md row")
        if not isinstance(mod.MEASURED_ON_ARRIVAL, bool) or not isinstance(mod.MEASURED, dict):
            out.append(f"{name}: MEASURED_ON_ARRIVAL must be a bool and MEASURED a dict")
    return out


def check():
    """Raise if any bought-part module breaks the rules (for a build or a test)."""
    p = problems()
    if p:
        raise ValueError("cad/cots: " + "; ".join(p))
