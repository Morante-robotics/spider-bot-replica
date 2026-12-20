"""Spider-Bot's bought parts (cad/cots): which there are, that a missing source fails, the numbers the designs use and
that every body, cutout and keep-out builds. tests/test_cots.py (the template's) checks their fields and sources."""
import os
import sys
from types import SimpleNamespace

import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
from cad import cots, fits  # noqa: E402


def test_the_six_bought_parts():
    assert set(cots.ALL) == {"n20", "ag13", "ss12d00", "m3", "jst_xh", "led5"}
    for name, m in cots.ALL.items():
        assert m.MEASURED_ON_ARRIVAL is False, name


def test_part_with_no_source_fails():
    good = cots.ALL["ag13"]
    bad = SimpleNamespace(**{k: getattr(good, k) for k in cots.REQUIRED})
    bad.SOURCE = ()
    assert any("no SOURCE" in p for p in cots.problems({"x": bad}))
    bad.SOURCE = ("https://example.com/not-in-hardware-md",)
    assert any("not a «Buy at» link" in p for p in cots.problems({"x": bad}))
    bad.SOURCE = ("owned: a drawer",)
    assert any("is not in its hardware.md row" in p for p in cots.problems({"x": bad}))
    del bad.SOURCE
    assert any("no SOURCE" in p for p in cots.problems({"x": bad}))


def test_numbers_are_todays():
    """The values drive.py / power.py / shells.py use today (the fixer replaces them with these names)."""
    m3, n20 = cots.m3, cots.n20
    assert (n20.W, n20.H, n20.L, n20.SHAFT_R, n20.SHAFT_FLAT) == (12.0, 10.0, 24.0, 1.5, 0.5)
    assert (m3.SHANK_R, m3.SOCKET_HEAD_R, m3.SOCKET_HEAD_H, m3.PILOT_R) == (1.5, 2.75, 3.0, 1.4)
    assert (m3.BUTTON_HEAD_R, m3.BUTTON_HEAD_H, m3.M3X5, m3.M3X10, m3.M3X16) == (2.85, 1.65, 5.0, 10.0, 16.0)
    assert m3.HOLE_R == m3.SHANK_R + fits.STEEL.side and abs(m3.HOLE_D - fits.bore(3, fits.STEEL)) < 1e-12
    assert (cots.ag13.D, cots.ag13.H) == (11.6, 5.4)
    assert cots.ss12d00.BODY == (8.6, 3.5, 3.6) and cots.ss12d00.LEVER == (1.5, 3.0, 1.5) and cots.ss12d00.THROW == 1.5
    assert cots.jst_xh.SIZE == (9.9, 5.8, 11.5)
    led = cots.led5
    assert (led.D, led.FLANGE_D, led.FLANGE_H, led.H, led.R, led.RES_D, led.RES_L) == (5.0, 5.8, 1.0, 8.6, 2.5, 2.3, 6.5)


def test_bodies_cutouts_keepouts_build():
    for name, m in cots.ALL.items():
        a = (10.0,) if name == "m3" else ()
        for f in (m.body, m.cutout):
            s = f(*a)
            assert s.is_valid and s.volume > 1, (name, f.__name__)
        assert m.keepout().volume > 1, name
        assert m.cutout(*a).volume > m.body(*a).volume * 0.9, name
    assert cots.m3.body(16, "button").is_valid and cots.n20.dbore(4).volume > 20


def test_dfm_imports():
    from cad import dfm
    assert dfm.MODULE_MIN is fits.MODULE_MIN or dfm.MODULE_MIN == fits.MODULE_MIN
    assert dfm.WALL_MIN == fits.WALL_MIN and dfm.FIRST_LAYER == fits.FIRST_LAYER and dfm.SUPPORT_MAX == 0.30
