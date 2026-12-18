"""fresh: the viewer and the manual are stale as soon as a file they were made from changes."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import fresh  # noqa: E402


def test_stamp_then_change(tmp_path, monkeypatch):
    monkeypatch.setattr(fresh, "TARGETS", {"viewer": {"stamp": "viewer/sources.json", "make": "x",
                                                       "inputs": ["cad/robot/*.py"]}})
    (tmp_path / "cad" / "robot").mkdir(parents=True)
    (tmp_path / "viewer").mkdir()
    part = tmp_path / "cad" / "robot" / "shells.py"
    part.write_text("R = 1\n")
    assert fresh.stale("viewer", str(tmp_path)) == ["(never stamped)"]
    fresh.stamp("viewer", str(tmp_path))
    assert fresh.stale("viewer", str(tmp_path)) == []
    part.write_text("R = 2\n")
    assert fresh.stale("viewer", str(tmp_path)) == ["cad/robot/shells.py"]
    (tmp_path / "cad" / "robot" / "layout.py").write_text("")
    assert fresh.stale("viewer", str(tmp_path)) == ["cad/robot/layout.py", "cad/robot/shells.py"]
    assert fresh.check(str(tmp_path)) == 1


def test_only_a_milestone_commit_needs_them_current():
    """Morante, 2026-12-18: the viewer and the manual are remade per milestone (a plate, a kit, a build-log entry)."""
    assert not fresh.is_milestone(["cad/robot/shells.py", "tools/cad_verify.py"])
    assert fresh.is_milestone(["cad/robot/shells.py", "print/robot/robot-red-1.3mf"])
    assert fresh.is_milestone(["kits/05-c14-joint/kit.html"]) and not fresh.is_milestone(["kits/README.md"])
    assert fresh.is_milestone(["build-log/5-final-assembly.md"]) and fresh.is_milestone(["build-log.md"])
