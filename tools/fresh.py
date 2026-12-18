#!/usr/bin/env python3
"""Keeps the generated documentation in step with the robot: the 3D viewer (viewer/), the assembly manual
(kits/assembly-manual/) and the MuJoCo model (sim/mujoco/).

Each one stores, in its sources.json, the sha256 of every file it was made from. `check` hashes them again and names
every output whose sources changed since, with the command that makes it again.

All are remade per milestone, not per CAD change (Morante, 2026-12-18): a commit that touches a print plate, a kit
or the build log (MILESTONE) must carry them current; a CAD iteration in between may leave them stale. The
pre-commit hook (.githooks/pre-commit) and CI run `gate` with the commit's files.

    python3 tools/fresh.py check            # exit 1 and the commands to run if anything is stale
    python3 tools/fresh.py gate FILE ...    # exit 1 only if a FILE is a milestone file and something is stale
    python3 tools/fresh.py stamp viewer     # written by viewer/src/export.py when it finishes
    python3 tools/fresh.py stamp manual     # written by tools/workshop_kit.py --manual (English, in the repo)
    python3 tools/fresh.py stamp mjcf       # written by tools/mjcf_export.py --publish sim/mujoco

Standard library only: CI runs it without installing the CAD libraries.
"""
import glob
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The robot's CAD: every part's code, its spec and the shared modules it imports.
CAD = ["cad/robot/*.py", "cad/robot/spec.json", "cad/legs/*.py", "cad/body/*.py", "cad/base/*.py", "cad/eyes/*.py",
       "cad/motion.py", "cad/fits.py", "cad/common.py"]

TARGETS = {
    "viewer": {
        "stamp": "viewer/sources.json",
        "make": "uv run python viewer/src/export.py",
        "inputs": CAD + ["cad/robot/verify-result.txt", "viewer/src/*"],
    },
    "manual": {
        "stamp": "kits/assembly-manual/sources.json",
        "make": "uv run python tools/workshop_kit.py cad/robot/verify.py kits/assembly-manual --manual "
                "--notes kits/assembly-manual/notes.json",
        "inputs": CAD + ["kits/assembly-manual/notes.json", "print/robot/*.3mf", "tools/workshop_kit.py",
                         "tools/figures.py"],
    },
    "mjcf": {
        "stamp": "sim/mujoco/sources.json",
        "make": "uv run python tools/mjcf_export.py cad/robot/verify.py --publish sim/mujoco",
        "inputs": CAD + ["cad/robot/verify.py", "cad/cots/*.py", "print/robot/*.3mf", "tools/mjcf_export.py",
                         "tools/print_report.py"],
    },
}


# A commit touching one of these is a milestone (a print or a result): the viewer and the manual go with it.
MILESTONE = ("print/", "kits/", "build-log/", "build-log.md")


def is_milestone(paths):
    """A kit is its folder (kits/<NN-step>/...): kits/README.md alone is an index, not a milestone."""
    norm = [p.replace(os.sep, "/") for p in paths]
    return any(p.startswith(MILESTONE) and not (p.startswith("kits/") and p.count("/") < 2) for p in norm)


def sources(name, root=ROOT):
    """{relative path: sha256} of every input file of a target, as the files stand now."""
    out = {}
    for pattern in TARGETS[name]["inputs"]:
        for path in sorted(glob.glob(os.path.join(root, pattern))):
            if os.path.isfile(path) and "__pycache__" not in path:
                with open(path, "rb") as f:
                    out[os.path.relpath(path, root).replace(os.sep, "/")] = hashlib.sha256(f.read()).hexdigest()
    return out


def stamp(name, root=ROOT):
    path = os.path.join(root, TARGETS[name]["stamp"])
    with open(path, "w") as f:
        json.dump(sources(name, root), f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"{name}: sources stamped in {TARGETS[name]['stamp']}")


def stale(name, root=ROOT):
    """The input files that changed, appeared or went away since the target was made ([] when it is current)."""
    try:
        with open(os.path.join(root, TARGETS[name]["stamp"])) as f:
            old = json.load(f)
    except FileNotFoundError:
        return ["(never stamped)"]
    new = sources(name, root)
    return sorted(p for p in set(old) | set(new) if old.get(p) != new.get(p))


def check(root=ROOT):
    bad = 0
    for name, t in TARGETS.items():
        changed = stale(name, root)
        if changed:
            bad += 1
            print(f"STALE {name}: {', '.join(changed[:8])}{' …' if len(changed) > 8 else ''}\n  make it again: {t['make']}")
        else:
            print(f"ok    {name}")
    return bad


if __name__ == "__main__":
    cmd = sys.argv[1:2]
    if cmd == ["check"]:
        sys.exit(1 if check() else 0)
    if cmd == ["gate"]:
        files = sys.argv[2:]
        if not is_milestone(files):
            print("not a milestone commit (no print/, kits/ or build-log file): viewer and manual may wait")
            sys.exit(0)
        sys.exit(1 if check() else 0)
    if cmd == ["stamp"] and len(sys.argv) == 3 and sys.argv[2] in TARGETS:
        stamp(sys.argv[2])
        sys.exit(0)
    sys.exit(__doc__)
