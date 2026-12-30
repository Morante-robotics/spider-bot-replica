"""The drive (cad/robot/drive.py, train of 2026-12-28): what `rh verify` does not ask. The turning parts pushed to the end of their
bearings' plays touch nothing that stands still (the old cranks passed a fixed part at 0.20 with 0.25 of play, and rubbed), the walls'
ends hold a hand, the gears keep their tooth numbers, and every printed solid is closed."""
import glob
import os
import sys

import pytest
import trimesh

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "cad", "robot", "out")
sys.path[:0] = [ROOT, os.path.join(ROOT, "cad", "robot")]
import drive as D  # noqa: E402
import drive_verify as DV  # noqa: E402


def built():
    if not glob.glob(os.path.join(OUT, "leg-*.stl")) or not os.path.exists(os.path.join(OUT, "pinion.stl")):
        pytest.skip("cad/robot/out not built: run cad/robot/build.py first")


def test_nothing_touches_at_the_end_of_its_play():
    built()
    rows = DV.play_clearance(range(0, 24, 3))
    assert rows and all(r[0] > 0.1 for r in rows), rows


def test_more_play_is_caught(monkeypatch):
    """a crank gear 0.35 looser on its key would reach the caps"""
    built()
    monkeypatch.setitem(D.PLAY_R, "crank-gear", D.PLAY_R["crank-gear"] + 0.35)
    monkeypatch.setattr(D, "PLAY_X", D.PLAY_X + 0.25)
    assert any(r[0] <= 0 and r[1] == "crank-gear-1" for r in DV.play_clearance([0]))


def test_wall_ends_hold_a_hand():
    assert min(DV.finger_safety().values()) >= 1.2


def test_cap_ears_three_times_the_broken_one(monkeypatch):
    assert min(DV.ear_safety().values()) >= 3.0
    monkeypatch.setattr(D, "EAR_T", D.W)
    assert min(DV.ear_safety().values()) < 3.0


def test_no_tooth_breaks_at_the_stall():
    """the whole stall torque on the tip of one tooth; three times the motor breaks one"""
    assert min(DV.tooth_safety(DV.STALL_3V).values()) >= 1.0
    assert min(DV.tooth_safety(3 * DV.STALL_3V).values()) < 1.0


def test_the_tooth_numbers():
    assert {k: (v["z"], v["ra"]) for k, v in D.TEETH.items()} == {"crank": (10, 7.90), "idler": (9, 7.45), "pinion": (8, 7.13)}


@pytest.mark.parametrize("name", list(D.PARTS))
def test_every_printed_solid_is_closed(name):
    built()
    m = trimesh.load(os.path.join(OUT, f"{name}.stl"), force="mesh")
    assert m.is_volume and m.body_count == 1
