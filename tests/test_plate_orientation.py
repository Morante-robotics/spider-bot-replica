"""The gears lie on the plate with their chamfered face on the bed (found 2026-12-21: `rh verify` check 19 reads the
orientation the spec declares, PRINT_ORIENT, and robot-yellow.3mf had the idlers, transfer and pinion the other way up. The transfer's chamfer then moved to its big gear's face, the one on the bed)."""
import os
import sys
import xml.etree.ElementTree as ET
import zipfile

import pytest
import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from cad import dfm  # noqa: E402

PLATE = os.path.join(ROOT, "print", "robot", "robot-yellow.3mf")
FLAT_GEARS = ["idler-1", "idler-2", "idler-3", "transfer", "pinion"]


def bed_inset(mesh):
    """section area just above the bed over the area just past the chamfer: under 1 when the bed edge is chamfered"""
    z0 = mesh.bounds[0][2]
    a, b = (mesh.section([0, 0, 1], [0, 0, z0 + h]).to_2D()[0].area for h in (0.03, dfm.BED_CHAMFER + 0.1))
    return a / b


def plate_meshes(path):
    with zipfile.ZipFile(path) as z:
        cfg = ET.fromstring(z.read("Metadata/model_settings.config"))
    names = {p.get("id"): next(m.get("value") for m in o.findall("metadata") if m.get("key") == "name")
             for o in cfg.iter("object") for p in o.findall("part")}
    scene = trimesh.load(path, force="scene")
    out = {}
    for node in scene.graph.nodes_geometry:
        T, g = scene.graph[node]
        out[names[g].removesuffix(".stl")] = scene.geometry[g].copy().apply_transform(T)
    return out


@pytest.fixture(scope="module")
def plate():
    return plate_meshes(PLATE)


@pytest.mark.parametrize("name", FLAT_GEARS)
def test_the_chamfered_face_is_on_the_bed(plate, name):
    assert bed_inset(plate[name]) < 0.95


@pytest.mark.parametrize("name", FLAT_GEARS)
def test_the_wrong_way_up_is_caught(plate, name):
    """the same gear turned over: its sharp face on the bed"""
    m = plate[name].copy()
    m.apply_transform(trimesh.transformations.rotation_matrix(3.141592653589793, [1, 0, 0]))
    assert bed_inset(m) > 0.95
