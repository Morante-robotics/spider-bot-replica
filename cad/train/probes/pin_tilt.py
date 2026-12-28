"""How far each crank pin can tilt inside its leg before the plastic touches, on the exported STLs (crank-N, leg-N): the pin is
turned about its own point, from the axis of the bore's cone, in 12 directions; the first tilt that touches is the limit.
    uv run --no-sync python cad/train/probes/pin_tilt.py"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); sys.path.insert(0, ROOT)
import numpy as np, trimesh, manifold3d as M3
from robotics_harness.cad import verify as CV
SPEC = os.path.join(ROOT, "cad", "robot", "verify.py")
def man(m):
    m = m.copy(); m.merge_vertices()
    return M3.Manifold(M3.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
def about(axis, a, p): return trimesh.transformations.rotation_matrix(a, axis, p)
def limits(spec, meshes):
    """[(leg, crank, least free tilt, most, the cone's half-angle)] in deg."""
    import shells as SH                                 # on the path once the spec is loaded
    out_ = []
    for i in range(8):
        n = f"leg-{i}"; lg = spec.WALK["legs"][n]; A0 = np.asarray(lg["pin"], float); sx = np.sign(A0[0])
        leg = meshes[n].copy(); leg.apply_transform(np.asarray(lg["pose0"], float))
        crank = meshes[lg["crank"]]
        c = np.asarray(SH.CONE_AXIS[i % 4], float) * [sx, 1, 1]                 # the cone's axis, outwards, at the leg's neutral pose
        R0 = np.asarray(lg["pose0"], float)[:3, :3]; c = R0 @ c; out = np.array([sx, 0, 0.])
        reach = SH.TAIL - 0.05                                                    # the pin only: from the leg's mouth outwards
        pin = trimesh.intersections.slice_mesh_plane(crank, out, A0 - out * reach, cap=True)
        lim = []; ml, mp = man(leg), man(pin); assert ml.volume() > 1 and mp.volume() > 1, (n, ml.status(), mp.status())
        for ph in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            e = np.cross(c, [0, 0, 1.0]); e /= np.linalg.norm(e); ax = np.cos(ph) * e + np.sin(ph) * np.cross(c, e); last = 0.0
            to_c = trimesh.geometry.align_vectors(out, c); T0 = np.eye(4); T0[:3, :3] = to_c[:3, :3]; T0[:3, 3] = A0 - T0[:3, :3] @ A0
            for a in np.arange(4.0, 20.1, 0.5):
                if (ml ^ mp.transform((about(ax, np.radians(a), A0) @ T0)[:3])).volume() > 0.002: break
                last = a
            lim.append(last)
        out_.append((n, lg["crank"], min(lim), max(lim), SH.CONE_FLARE[i % 4]))
    return out_

if __name__ == "__main__":
    spec = CV.load_spec(SPEC)
    for n, c, a, b, cone in limits(spec, CV.load_meshes(spec, SPEC)):
        print(f"{n} on {c}: free tilt from the cone's axis {a:.1f}..{b:.1f} deg; cone {cone:.1f}")
