"""cad_verify spec for cad/robot (plan.json): base fixed, body snapped on, 8 legs carried per crank pose as
motion.legs does (shells.leg_frame), and the interior's parts merged from interior_verify.py when it exists
(PARTS, poses_interior, RETAIN, JOINTS, MARKS, ASSEMBLY, ACCESS, PRINT_ORIENT, LABELS, MEASURE).

    uv run rh verify cad/robot/verify.py --smoke
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, HERE):
    if p not in sys.path: sys.path.insert(0, p)
from cad import fits
from robotics_harness.cad.verify import rod, tool  # noqa: F401
import shells as SH
try:
    import interior_verify as IV
except ModuleNotFoundError as e:
    if e.name != "interior_verify": raise
    IV = None
LEGS = [f"leg-{k}" for k in range(8)]
MOTION = list(range(24))                       # crank poses k (15 deg each), motion.POSES
PARTS = {"base": {"stl": "out/base.stl", "fixed": True},
         "body": {"stl": "out/body.stl"},
         **{n: {"stl": f"out/{n}.stl"} for n in LEGS}}

def poses(t):
    k = int(t) % 24
    out = {n: SH.leg_frame(i, k) for i, n in enumerate(LEGS)}
    if IV is not None and hasattr(IV, "poses_interior"): out.update(IV.poses_interior(t))
    return out

UP = [0, 0, 1]
PLAY = 1.0
RETAIN = {"body": {"spin": None, "slide": None, "play": 0.3, "tilt": 1.0, "by": ["base"]},   # held by the base only (hooks under the ribs, rim on the ledge): legs through the notches, pockets, LEDs, switch do not hold it
          **{n: {"spin": None, "slide": None, "play": PLAY} for n in LEGS}}  # snap bead in the pin's groove + window + body rim
# option D (the leg rides with its pin point on the crank pin, groove = the bead's sweep + 2 x TURN): the legs' play is what retention measures,
# PLAY mm along the pin (was 1.25, 1.65 on the corner legs 0, 3, 4, 7 while the leg slid 1.4-1.7 mm along it)
ALLOWED_CONTACT = {("body", "base"): "body rim seated on the base ledge; snap hooks under the front ribs (fits.PRESS, coupon c1)"}
JOINTS = {("body", "base"): {"fit": fits.PRESS, "why": "plan body-on-base: two Ø4 pins in TURN 0.25 sockets (checks 4 and 16 hold their play) (+x round, -x slot), three flat seats, front snap hooks (PRESS, c11) and the back hook under the cup's rib (catch gap TURN)"},
          **{(n, "base"): {"fit": fits.TURN, "why": "leg neck in its open-top window (plan leg-path; LEG_OPEN 0.4, held by shells.base's leg_gaps over the window) and, at P, the root's lower lands over the cup's two pads: the down-stop at TURN (plan legs-on-pins -z, g3)"} for n in LEGS}}
# --- leg guide at P (plan legs-on-pins, post-in-bracket, leg-posts; legguide.py): 8 printed posts, 8 M3x10 button heads
import legguide as LG
import trimesh as _tm0
POSTS = [f"leg-post-{k}" for k in range(8)]
PSCREWS = [f"post-screw-{k}" for k in range(8)]
for _k in range(8):
    PARTS[POSTS[_k]] = {"stl": f"out/{POSTS[_k]}.stl"}
    PARTS[PSCREWS[_k]] = {"mesh": LG.screw_mesh(_k), "hardware": True, "label": "M3×10 button head (ISO 7380)",
                          "hw": {"en": [[1, "M3×10 button head screw (ISO 7380)"]]}}
    RETAIN[LEGS[_k]] = {"spin": None, "slide": None, "play": PLAY, "tilt": 4.8, "by": [f"crank-{_k % 4 + 1}", "base", POSTS[_k]]}   # g1: crank pin + window + post in the slot, cap over the lands
    RETAIN[POSTS[_k]] = {"spin": [0, 0, 1], "slide": None, "play": 0.25, "tilt": 2.0, "by": ["base"],   # spin: the D socket allows +-10 deg of spin (0.2 a side); the post's round faces carry the leg, so spin does not let it roll; a spun cap clears lands >= TURN and the body >= 0.9 (m4/s1.py)
                              # g2: LOCATOR bore 5.9 deep (1.94 deg), screw from below
                         "with": {PSCREWS[_k]: "its M3 thread in the post's Ø2.8 pilot (coordinator 2026-12-16: the thread is the post's +z holder); "
                                               "the button head bears under the cup floor and pulls the post's cone onto the socket's cone"}}
    RETAIN[PSCREWS[_k]] = {"spin": [0, 0, 1], "slide": [0, 0, 1], "play": 0.3}                                  # its thread in the post's pilot
    _zb0, _zb1 = LG.SEAT_Z1 + 0.3, LG.CUP_TOP + 0.5                                 # the D bore above the cone seat (the cone is the designed contact: ALLOWED_CONTACT)
    JOINTS[(POSTS[_k], "base")] = {"fit": fits.LOCATOR, "where": [[float(LG.PIV[_k][0]), float(LG.PIV[_k][1]), (_zb0 + _zb1) / 2], [9.0, 9.0, _zb1 - _zb0]],
                                   "why": "plan post-in-bracket: D post Ø5.7 in its Ø6.1 D socket (round and flat faces, z SEAT_Z1 + 0.3 .. CUP_TOP); the 90 deg cone seat below is the designed contact"}
    JOINTS[(LEGS[_k], POSTS[_k])] = {"fit": fits.TURN, "why": "plan legs-on-pins at P: the post in the root's slot (TURN a side), the cap over the upper lands"}
    ALLOWED_CONTACT[(POSTS[_k], "base")] = "the post's 0.8 cone seated on the socket's 90 deg cone (designed seat, plan post-in-bracket)"
    ALLOWED_CONTACT[(PSCREWS[_k], "base")] = "button head under the cup floor (its seat); shank through the Ø3.3 hole"
    ALLOWED_CONTACT[(PSCREWS[_k], POSTS[_k])] = "self-tapping thread in the Ø2.8 pilot"
    ALLOWED_CONTACT[(LEGS[_k], POSTS[_k])] = "the post in the leg's slot: a sliding joint, the JOINTS row asks fits.TURN"
_POST_ASM = [(POSTS[k], [0, 0, 1], {"note": "dropped through its leg's slot into the socket (leg number on the cap, the flats key the cap across the slot)"}) for k in range(8)] \
    + [(PSCREWS[k], [0, 0, -1], {"note": "base on its side: M3x10 button head from below through the cup floor into the post (2 mm hex key, thumb on the cap)"}) for k in range(8)]
import cutters as CU                              # the leg path is the one the base windows are cut for (cutters.py)
LEG_DROP = CU.LEG_DROP                            # leg path: lowered LEG_DROP beside its pin with its tube LEG_SLIDE[k] outboard along the pin's own axis
LEG_SLIDE = CU.LEG_SLIDE                          # (u: crank pin end -> leg pivot at its crank pose), then slid inward along -u: the bead clicks in.
ASM_POSE = CU.ASM_POSE                            # legs 5 and 6 start 10 mm out (the drive unit's lug); legs 0, 1, 3 and 6 go on after half a crank turn (pose 12)
def _leg_u(k):
    u = np.asarray(SH.PIV[k], float) - np.asarray(SH.A_ALL[k, ASM_POSE[k]], float)
    return u / np.linalg.norm(u)
_LEG_ASM = [(n, [[0, 0, -LEG_DROP], [float(x) for x in -_leg_u(k) * LEG_SLIDE[k]]],
             {"except": {f"crank-{k % 4 + 1}": "the snap bead flexes over the pin tip (slit, fits.PRESS, coupon c1)"}, "at": ASM_POSE[k],
              "note": "lowered beside the pin, then slid inward along the pin's axis: the bead clicks into the groove"})
            for k, n in sorted(enumerate(LEGS), key=lambda kn: (ASM_POSE[kn[0]], kn[0]))]
import joint as JT
from cad.cots import m3 as _m3c
_HOOKS = "the front snap hooks flex over their ribs (fits.PRESS, coupon c11): the tool excepts whole parts only; the rest of body x base on this path is swept hooks-off (scratchpad j2/hookless.py, see the report)"
ASSEMBLY = [("base", None)] + _LEG_ASM + _POST_ASM + [("body", [0, 0, 1], {"at": SH.KC, "path": JT.way_on_path(), "except": {"base": _HOOKS},
                                                              "note": "front tipped up about the back hook, slid back 1.4, lifted (the way off; on = reverse)"})]
BODY_TOP = 80.5                                  # body roof's top (z, body.stl bbox): the finger presses on the outside, not from inside the shell
ACCESS = [{"at": "body", "tool": tool("finger", [0, 0, BODY_TOP], [0, 0, 1]), "why": "pressed down by hand on the roof: two front clicks"},
          *[{"at": PSCREWS[k], "tool": tool("hex-key", [float(LG.PIV[k][0]), float(LG.PIV[k][1]), LG.CUP_Z0 - LG.BTN_H], [0, 0, -1]),
             "why": "2 mm hex key from below (base on its side), ISO 7380 button head", "tool_en": "2 mm hex key"} for k in range(8)],
          {"at": "body", "tool": tool("finger", [0.0, -46.0, 27.0], [0, -1, 0]),
           "why": "the way off: one hand's fingers under the front rim (y -46, z 27) pull the front up ~6 deg about the back hook, slide it 1.4 back, lift (joint.body_path)"}]
# --- body-on-base front, A + C (plan body-on-base re-plan 2026-12-18, j8/j9): two M3x6 ISO 7380 from below through the base's
# front bosses into the body's finger feet (joint.FOOT_*, BOSS_F*, CB_Z1); the body is held by the base and the two screws
FSCREWS = ["front-screw-0", "front-screw-1"]
_FXY = {n: [float(v) for v in xy] for n, (sx, xy, _) in zip(FSCREWS, JT.front_xy(SH))}
_HEAD_Z = JT.CB_Z1 - _m3c.BUTTON_HEAD_H                                   # head's underside (the key goes in here): 9.25
def _fscrew_mesh(n):
    import trimesh
    x, y = _FXY[n]
    sh = trimesh.creation.cylinder(radius=_m3c.SHANK_R, height=JT.SCREW_L, sections=24); sh.apply_translation([x, y, JT.CB_Z1 + JT.SCREW_L / 2])
    hd = trimesh.creation.cylinder(radius=_m3c.BUTTON_HEAD_R, height=_m3c.BUTTON_HEAD_H, sections=32); hd.apply_translation([x, y, JT.CB_Z1 - _m3c.BUTTON_HEAD_H / 2])
    return trimesh.util.concatenate([sh, hd])
for _n in FSCREWS:
    PARTS[_n] = {"mesh": _fscrew_mesh(_n), "hardware": True, "label": "M3×6 button head (ISO 7380)",
                 "hw": {"en": [[1, "M3×6 button head screw (ISO 7380)"]]}}
    RETAIN[_n] = {"spin": [0, 0, 1], "slide": [0, 0, 1], "play": 0.3}          # its thread in the foot's Ø2.8 pilot (3.9 of thread)
    JOINTS[(_n, "base")] = {"fit": fits.STEEL, "where": [[_FXY[_n][0], _FXY[_n][1], (JT.CB_Z1 + JT.BOSS_FZ1) / 2 + 0.05], [4.0, 4.0, JT.BOSS_FZ1 - JT.CB_Z1 - 0.3]],   # the shank in the Ø3.3 hole (the head on the roof is ALLOWED_CONTACT)
                            "why": "plan body-on-base +z: M3 shank in the boss's Ø3.3 hole (STEEL), head in the Ø6.0 counterbore (head 5.7 + 2 x STEEL)"}
    ALLOWED_CONTACT[(_n, "base")] = "button head on the counterbore's roof (z 10.9): the screw clamps the boss's 2.0"
    ALLOWED_CONTACT[(_n, "body")] = "self-tapping thread in the foot's Ø2.8 pilot (m3.PILOT_R)"
RETAIN["body"]["by"] = ["base", *FSCREWS]                                    # j9: the base (pins, seats, back hook, front hooks) and the two front screws
ACCESS += [{"at": n, "tool": tool("hex-key", [_FXY[n][0], _FXY[n][1], _HEAD_Z], [0, 0, -1]),
            "why": "2 mm hex key or hex screwdriver from below along the screw's axis (robot on its back; Ø4 envelope as the post screws, a Ø6 shaft cleared the legs by 9.51 at all 24 crank poses), ISO 7380 button head; clear of the legs at all 24 crank poses (probe in the report)",
            "tool_en": "2 mm hex screwdriver"} for n in FSCREWS]
def _post_orient(k):
    f = LG.frame(k); M = np.eye(4); M[:3, :3] = np.array([f["sw"], [0, 0, 1.0], f["uw"]]); return M      # lying on its flat (-u down), layers along the axis
_c50, _s50 = np.cos(np.radians(50.0)), np.sin(np.radians(50.0))
PRINT_ORIENT = {"base": np.array([[_c50, 0, _s50, 0], [0, 1, 0, 0], [-_s50, 0, _c50, 0], [0, 0, 0, 1]]),   # tilted 50 deg about y (@0,50,0, print/robot-blue.3mf, 2026-12-20; rh plate: rx, then ry, then rz)
                **{POSTS[k]: _post_orient(k) for k in range(8)},
                "body": np.diag([1.0, -1.0, -1.0, 1.0])}           # rim up (roof on the bed): 180 deg about x
MARKS = {"body": "body-on mark: crank pose 12 (plan step 17)"}
LABELS = {"en": {"base": "base", "body": "body", **{n: f"leg {k}" for k, n in enumerate(LEGS)}, **{n: f"leg-guide post {k}" for k, n in enumerate(POSTS)},
                 **{n: f"post screw {k} (M3×10 button head)" for k, n in enumerate(PSCREWS)},
                 **{n: f"front screw {k} (M3×6 button head)" for k, n in enumerate(FSCREWS)}}}      # builder names (the manual)
SUBASSEMBLY, WIRING = {}, {}
SEE_THROUGH = {"ss12d00-switch": ["body"]}          # the manual draws the body translucent where the switch hides inside it
def _post_measure():
    f = LG.frame(0); P = f["P"]; z = 20.0; sw = f["sw"]
    return [{"what": "leg-guide post Ø5.7 across the flats' side (post 0)", "point": [float(P[0]), float(P[1]), z], "normal": [float(v) for v in f["uw"]],
             "from": [float(P[0] - LG.POST_R * sw[0]), float(P[1] - LG.POST_R * sw[1]), z], "to": [float(P[0] + LG.POST_R * sw[0]), float(P[1] + LG.POST_R * sw[1]), z],
             "nominal": 2 * LG.POST_R, "tol": 0.1, "tool": "caliper"},
            {"what": "socket Ø6.1 (cup 0, LOCATOR)", "point": [float(P[0]), float(P[1]), LG.CUP_TOP - 1.0], "normal": [0, 0, 1],
             "from": [float(P[0] - LG.SOCK_R * sw[0]), float(P[1] - LG.SOCK_R * sw[1]), LG.CUP_TOP - 1.0], "to": [float(P[0] + LG.SOCK_R * sw[0]), float(P[1] + LG.SOCK_R * sw[1]), LG.CUP_TOP - 1.0],
             "nominal": 2 * LG.SOCK_R, "tol": 0.1, "tool": "caliper"},
            {"what": "g1: leg roll at the foot with the post held (check 4 tilt of each leg, limit 4.8 deg incl. the post's 1.94)", "point": [float(P[0]), float(P[1]), LG.PZ], "normal": [0, 0, 1],
             "from": [float(P[0]), float(P[1]), LG.PZ], "to": [float(P[0]), float(P[1]), LG.PZ + 1.0], "nominal": 0.0, "tol": 4.8, "tool": "check 4"}]
MEASURE = _post_measure()
def _junction_sections():
    """The thinnest plane through each leg's tube -> neck rod -> arm junction (shells.JOINT_R, SNAP_WALL): planes normal to the
    rod from the pin tip's plane to the hub cut, and normal to x through the tube's closed end (the part's own STL frame)."""
    motion = SH.motion      # the copy shells.py builds with (a second import, cad.motion, resolves leg 1 and 2 to other pins)
    out = []
    for k, n in enumerate(LEGS):
        P_, A0, *_ = motion.neutral_leg(k % 4, SH.P, n=13)
        u = (P_ - A0) / np.linalg.norm(P_ - A0); sx = 1.0 if k < 4 else -1.0
        mir = np.array([sx, 1.0, 1.0]); A0m, um = A0 * mir, u * mir
        tip = SH.P["XC"] + SH.CL.PINX
        sa = (tip - A0[0]) / u[0]
        out.append({"part": n, "origin": [float(v) for v in A0m], "axis": [float(v) for v in um], "s0": float(sa), "s1": float(SH.HUBCUT - 0.25),
                    "min": 15.0, "why": "tube -> neck rod -> arm, planes normal to the rod (rod alone 17.3)"})
        out.append({"part": n, "origin": [float(sx * (SH.TUBE_X1[k % 4] + 0.1)), float(A0[1]), float(A0[2])], "axis": [sx, 0.0, 0.0],
                    "s0": 0.0, "s1": float(SH.SNAP_WALL - 0.2), "min": 15.0, "why": "the tube's closed end wall and the rod running into it"})
    return out
SECTION_MIN = _junction_sections()
def _guide_sections():
    """Leg guide (legguide.py), appended after the junction planes (STRENGTH 'fea' reads SECTION_MIN[2 * i]): each post's thinnest planes
    (the socket's mouth, z CUP_TOP, where the 20 N sideways load meets the pilot's section; the plane under the cap), and each leg's 2.0
    rails beside the slot (planes normal to the leg's u through P in the neutral frame: two rails, the nearest to P is taken)."""
    out = []
    for k in range(8):
        Pk = LG.PIV[k]
        for z0, z1, mn, why in ((LG.CUP_TOP - 0.2, LG.CUP_TOP + 0.2, 15.0, "post at the socket mouth (pilot Ø2.8 in the D; hand 20 N sideways + 9.1 N up: hand estimate SF ~2 in-plane, see POST_LOAD)"),
                                (LG.CAP_TOP - LG.CAP_T - 0.2, LG.CAP_TOP - LG.CAP_T, 20.0, "post under the cap (cap junction)")):
            out.append({"part": POSTS[k], "origin": [float(Pk[0]), float(Pk[1]), 0.0], "axis": [0.0, 0.0, 1.0], "s0": z0, "s1": z1, "min": mn, "why": why})
        i = k % 4; f = LG.frame(i); sx = 1.0 if k < 4 else -1.0; mir = np.array([sx, 1.0, 1.0])
        P12 = LG.xf(np.linalg.inv(f["Ts"][LG.K_MID]), f["P"])
        out.append({"part": LEGS[k], "origin": [float(v) for v in P12 * mir], "axis": [float(v) for v in f["un"] * mir], "s0": -1.0, "s1": 1.0, "min": 15.0,
                    "why": f"the 2.0 rails beside the slot (RAIL_HW - SLOT_HW) between the lands, planes through the slot at P"})
    return out
SECTION_MIN += _guide_sections()
for _sx, _xy, _d in JT.front_xy(SH):        # j11: the front finger's root, its junction with the foot, the rib's root at the wall face
    _nm = "+x" if _sx > 0 else "-x"; _yc = _d["finger"][0][1] + JT.FING_T / 2
    SECTION_MIN += [{"part": "body", "origin": [float(_xy[0]), _yc, 0.0], "axis": [0.0, 0.0, 1.0], "s0": SH.FING_Z0 - 1.0, "s1": SH.FING_Z0, "min": 14.0,
                     "why": f"front finger {_nm} at its root (z 35): 2.0 x 7.14; the 10 N hand load is the load coupon c15 held (10 N on the seam in four directions, 2 kg at the rim, 2026-12-20)"},
                    {"part": "body", "origin": [float(_xy[0]), _yc, 0.0], "axis": [0.0, 0.0, 1.0], "s0": JT.FOOT_Z1, "s1": JT.FOOT_Z1 + 1.0, "min": 14.0,
                     "why": f"front finger {_nm} where it meets its foot (z 18.6): 2.0 x 7.14; the 10 N hand load is the load coupon c15 held (10 N on the seam in four directions, 2 kg at the rim, 2026-12-20)"},
                    {"part": "base", "origin": [float(_xy[0]), float(_d["yw"]), 14.2], "axis": [0.0, 1.0, 0.0], "s0": -0.25, "s1": 0.25, "min": 8.0,
                     "why": f"front rib {_nm} at the wall's face (8.1 x 1.0, rooted at every x)"}]
# base at 50 deg (PRINT_ORIENT["base"], layers tilted 50 deg to z): the posts of the keel and the front screws on the same hand load, each plane at
# the free part of the boss, where it rises from the floor / the wall (above, the polygon is the boss alone; below it merges with the base and the
# plane would measure the whole base). The leg-guide cups and wedges are NOT here: cup, wedge and wall form one polygon at every plane (areas 200-400 mm2
# over the whole bowl), so check 20 cannot isolate them; g5's 2 kg test on its cup pieces (printed on their side, other layers) is their only evidence.
SECTION_MIN += [{"part": "base", "origin": [0.0, 0.0, 0.0], "axis": [0.0, 0.0, 1.0], "s0": 3.0, "s1": 4.5, "min": 8.0,
                 "why": "the two keel screw bosses (x 0, y +-4.57; merged pair) between the floor's fillets and the keel block, printed at 50 deg"}]
for _sx, _xy, _d in JT.front_xy(SH):
    SECTION_MIN += [{"part": "base", "origin": [float(_xy[0]), float(_xy[1]), 0.0], "axis": [0.0, 0.0, 1.0], "s0": 12.1, "s1": 12.8, "min": 8.0,
                     "why": f"front screw boss {'+x' if _sx > 0 else '-x'} (Ø8.4) above the wall, printed at 50 deg"}]
import power as _PWT, drive as _DS   # a hand on the holder bends its front wall under the tab; a leg pulled askew bends its pin at the groove
_tw = _PWT.TAB_X[1] - _PWT.TAB_X[0]
SECTION_MIN += [{"part": "cell-holder", "origin": [sum(_PWT.TAB_X) / 2, _PWT.YF + _PWT.W / 2, 0.0], "axis": [0.0, 0.0, 1.0], "s0": _PWT.ZW + 0.3, "s1": _PWT.ZW + 0.8, "min": 20.0,
                 "why": f"the holder's front wall raised to its tab ({_tw:.1f} x {_PWT.W:.1f})"},
                {"part": "cell-holder", "origin": [0.0, _PWT.YF - 0.06, _PWT.ZTB + 1.0], "axis": [0.0, 1.0, 0.0], "s0": -0.05, "s1": 0.05, "min": 20.0,
                 "why": f"the tab's root ({_tw:.1f} x {_PWT.W:.1f})"}]
SECTION_MIN += [{"part": f"crank-{k % 4 + 1}", "origin": [0.0, *[float(v) for v in SH.A_ALL[k, 0][1:3]]], "axis": [1.0 if k < 4 else -1.0, 0.0, 0.0],
                 "s0": SH.snap_groove(k % 4)[0] + 0.2, "s1": SH.snap_groove(k % 4)[1] - 0.2, "min": 8.0, "why": f"pin of leg {k} at its groove (neck r {_DS.NECK_R})"} for k in range(8)]
# post under a hand estimate (cad-fixer 2026-12-18; legguide post sections z 13.9: area 18.3 mm2, Z 15.2 mm3): 20 N sideways at the lands (lever ~14.6 to
# the mouth: 292 N mm) + 9.1 N pull from the screw: 19.7 MPa; Bambu PLA allow 39 MPa in-plane (SF 2.0), 19.5 across layers (SF 1.0): the plater lays the post on its flat
POST_LOAD = {"side_N": 20.0, "up_N": 9.1, "lever_mm": 14.6, "sigma_MPa": 19.7, "sf_in_plane": 2.0, "sf_across_layers": 1.0}
SECTIONS = [([0, 0, 12], [0, 0, 1]), ([0, 0, 0], [1, 0, 0]),
            *[([float(LG.PIV[k][0]), float(LG.PIV[k][1]), 20.0], [float(v) for v in LG.frame(k)["sw"]]) for k in (0, 3)]]   # leg guide at P: post, socket, slot, lands (legs 0 and 3)
if IV is not None:
    PARTS.update(getattr(IV, "PARTS", {}))
    for nm in ("RETAIN", "JOINTS", "MARKS", "PRINT_ORIENT", "ALLOWED_CONTACT"):
        globals()[nm].update(getattr(IV, nm, {}))
    for _l, _d in getattr(IV, "LABELS", {}).items():
        LABELS.setdefault(_l, {}).update(_d)
    SUBASSEMBLY.update(getattr(IV, "SUBASSEMBLY", {})); WIRING.update(getattr(IV, "WIRING", {}))
    GEARS = list(getattr(IV, "GEARS", []))
    if getattr(IV, "PAIR_GAP", None): PAIR_GAP = dict(IV.PAIR_GAP)
    if getattr(IV, "KEEP_OUT", None): KEEP_OUT = dict(IV.KEEP_OUT)
    for nm in ("MINIMUMS", "GEAR_GEOM", "MARK_GEOM"):
        if getattr(IV, nm, None) is not None: globals()[nm] = getattr(IV, nm)
    MEASURE += getattr(IV, "MEASURE", [])
    ACCESS += getattr(IV, "ACCESS", [])
    OPERATE = getattr(IV, "OPERATE", [])
    ia = [s for s in getattr(IV, "ASSEMBLY", []) if s[0] != "base"]
    _st = lambda e: (e[2] if len(e) > 2 else {}).get("step", 99)
    _cut = getattr(IV, "LEGS_AFTER_STEP", 99)
    ASSEMBLY = ([ASSEMBLY[0]] + [s for s in ia if _st(s) <= _cut] + ASSEMBLY[1:-1]   # interior to step 9, then legs
                + [s for s in ia if _st(s) > _cut] + ASSEMBLY[-1:])                  # holder, motor…, body last
    if any(s[0] == "ss12d00-switch" for s in ia):                                        # switch and LEDs are fitted to the body on the bench: they go on with it
        ASSEMBLY[-1] = (("body", "ss12d00-switch", "leds"), [0, 0, 1], {"note": "body with its switch and LEDs: the back hook under the cup's rib, front tipped down, pressed on (two front clicks); then the two front screws from below", "at": SH.KC,
                                                                     "path": JT.way_on_path(), "except": {"base": _HOOKS}})
ASSEMBLY += [(n, [0, 0, -1], {"note": "robot on its back on a folded cloth, legs up: M3x6 button head from below through the base's front boss into the finger's foot, snug (2 mm hex screwdriver); out first to take the body off"})
             for n in FSCREWS]          # j9: after the body (the interior merge above keeps the body as its last step)
# the builder's text of each MARKS line for the manual (rh kit --manual): the robot's right is +x, front is -y; no axis names here
_IDL = ("idler-1", "idler-2", "idler-3")
MARK_TEXT = {"en": {"body": "put the body on with the cranks at pose 12",
                    **{f"crank-{i}": f"{i} dot{'s' if i > 1 else ''} on the web on the robot's right side: it is crank {i}" for i in range(1, 5)},
                    **{n: "any tooth: it drops in with the pins of its two cranks level; its ring side to the left" for n in _IDL},
                    **{f"crank-gear-{i}": f"{i} dot{'s' if i > 1 else ''} beside the key: it goes on crank {i} only, dots on the same side as the crank's" for i in range(1, 5)},
                    "pinion": "any tooth; its disc towards the gearbox",
                    "front-cap": "the cap with no groove on top", "rear-cap": "the cap with a groove on top; the groove goes to the back",
                    "motor-holder": "it goes on one way: the flange towards the shaft, the feet down over idler 2's screw head",
                    "cell-lid": "legs and the two stays under the lid go to the front, over the springs (turned round it does not shut); to open, pull the two leg ends outward, never lift the lid",
                    "ag13-cells": "the + face toward the nickel strip (the back); a + is engraved on the holder's back wall"}}
SUBASSEMBLY[("body", "ss12d00-switch", "leds")] = {"en": "body with its switch and LEDs"}
# the filament each printed part is made of (print/README.md: blue base and leg posts; yellow mechanism, cell holder and lid; red body and legs)
PRINT_COLOUR = {n: ("blue" if n == "base" or n.startswith("leg-post-") else "red" if n == "body" or n in LEGS else "yellow")
                for n, p in PARTS.items() if not p.get("hardware")}
# Gap Morante accepted under 0.2 (2026-11-23): the snap bead against its groove's neck on crank 4 (0.19 at poses 19/7,
# a turning part). The body's hairlines to the fixed parts inside are the coarse class now (cad_verify COARSE).
PAIR_GAP = {**globals().get("PAIR_GAP", {}), ("crank-4", "leg-3"): 0.18, ("crank-4", "leg-7"): 0.18}


# --- checks ask exactly their pair's fit (2026-11-27; datasheet «Parked: leg <-> crank joint») ---
# (a) leg k turns on crank k%4+1: pin in its bore and the mouth against the web are a turning joint (fits.TURN): contact
# is the joint, not MIN_GAP. Morante's accepted 0.18 on crank-4 / leg-3, 7 (above) stays the asked gap for those two.
_ACCEPTED = {("crank-4", "leg-3"): 0.18, ("crank-4", "leg-7"): 0.18}
for _k, _n in enumerate(LEGS):
    _c = f"crank-{_k % 4 + 1}"
    JOINTS[(_n, _c)] = {"fit": _ACCEPTED.get((_c, _n), fits.TURN), "why": "leg pin in its bore and mouth on the web: a turning joint (fits.TURN)"}
    ALLOWED_CONTACT[(_n, _c)] = "turning joint: the JOINTS row asks its fit (fits.TURN), not MIN_GAP"
# (b) a leg to every part it sweeps past (other legs, body, the interior; its own crank is the joint above, the base the
# LEG_OPEN window in JOINTS): fits.MOVING_PATH, not MIN_GAP
for _n in LEGS:
    for _m in PARTS:
        if _m != _n and _m != "base" and not ((_m.startswith("crank-") or _m.startswith("leg-post-")) and (_n, _m) in JOINTS) and not PARTS[_m].get("hardware"):
            PAIR_GAP.setdefault((_n, _m), fits.MOVING_PATH.side)
# (c) check 13 reads the legs' joint region only: the end tube and its closed end (bore, snap groove/bead, slit), boxed from
# shells.py (x: tail .. closed end, radius END_R + flare, + 1 mm); the arms, claws and foot tips are the looks' shape (printed at 0.70).
# Everything else of the leg is an except box (the complement of the tube box, in the leg's STL frame). The wall is fits.WALL_MIN.
STEP_X = 2.6    # the neck blend's step meets the tilted tube's outer cone up to here past the pin point (1.4 with the tube about x: the tilt lowers the cone's flank by 0.1-0.2 at x 2)
def _leg_except():
    motion = SH.motion      # the copy shells.py builds with (a second import, cad.motion, resolves leg 1 and 2 to other pins)
    import math
    out, B = [], 300.0
    for k, n in enumerate(LEGS):
        P_, A0, *_ = motion.neutral_leg(k % 4, SH.P, n=13)
        sx = 1.0 if k < 4 else -1.0
        x0 = A0[0] - SH.CL.TAIL; xe = SH.TUBE_X1[k % 4] + SH.SNAP_WALL
        r = SH.END_RS[k % 4] + (xe - A0[0]) * math.tan(math.radians(SH.CONE_FLARE[k % 4])) + 1.0
        cy = float((xe - A0[0]) * SH.CONE_AXIS[k % 4][1] / SH.CONE_AXIS[k % 4][0]); cz = float((xe - A0[0]) * SH.CONE_AXIS[k % 4][2] / SH.CONE_AXIS[k % 4][0])     # the tilted axis at the closed end
        xa, xb = sorted((sx * (x0 - 1.0), sx * (xe + 1.0)))
        ya, yb, za, zb = float(A0[1] - r + min(0, cy)), float(A0[1] + r + max(0, cy)), float(A0[2] - r + min(0, cz)), float(A0[2] + r + max(0, cz))
        why = "leg looks outside the joint (jenscolt's shape, printed at 0.70): only the end tube is asked"
        for lo, hi in (([-B, -B, -B], [xa, B, B]), ([xb, -B, -B], [B, B, B]), ([xa, -B, -B], [xb, ya, B]),
                       ([xa, yb, -B], [xb, B, B]), ([xa, ya, -B], [xb, yb, za]), ([xa, ya, zb], [xb, yb, B])):
            out.append({"part": n, "box": [lo, hi], "why": why})
        # the mouth: the outer chamfer (FACE_CHAMFER, 45 deg) thins the rim edge to 1.4-1.5 over 0.5 mm, and the neck's blend cone meets the tube in a 0.27 high step
        # at xrel 0.7: sharp edges, where the inward ray meets the neighbouring face within 0.0-0.2. Measured on the exact BREP (0.004 tessellation, section at
        # four angles): bore-to-outer wall >= 2.0 everywhere along the tube from x = A0x + 0.7 on; at the chamfer edge 1.43 (rim edge, a chamfer, not a wall)
        xm_ = sorted((sx * (A0[0] - SH.TAIL - 0.2), sx * (A0[0] + STEP_X)))
        out.append({"part": n, "box": [[xm_[0], float(A0[1] - r), float(A0[2] - r)], [xm_[1], float(A0[1] + r), float(A0[2] + r)]],
                    "why": "tube mouth: the outer chamfer edge (rim 1.43 over 0.5 mm) and the neck blend's 0.27 step: sharp edges the inward ray reads as thin; bore-to-outer wall measured on the exact BREP (legs 0 and 3, x A0 + 1.4 .. 2.6, every 30 deg sector but the slit's): min 1.98 (>= WALL_MIN - 0.05)"})
        # the slit's two outer chamfers (SLIT_CHAMFER x 45 deg): the inward ray from a chamfer face leaves through the slit's side face within 1.4-1.9 mm. Not a wall: the wall
        # across (radial from the bore to the outer cone, normal to the cone) is WALL_MIN everywhere at the slit (BORE_R + WALL_MIN / cos(flare) by construction; sections at
        # x A0 + 1.7 and 2.2: outer - bore radius >= 2.0 on every 30 deg sector). The box is the slit's radial strip, bore side excluded (r from BORE_R + 0.9).
        P_n = np.asarray(P_, float); u_ = P_n - np.asarray(A0, float); u_[0] = 0.0; u_ = -u_ / np.linalg.norm(u_)     # the slit's direction, as shells.py
        ca_ = SH.CONE_AXIS[k % 4]; xe_ = SH.TUBE_X1[k % 4] + SH.SLIT_END; xs0 = A0[0] - SH.TAIL
        r_in = SH.BORE_R[k % 4] + 0.9; r_out = SH.END_RS[k % 4] + (xe_ - A0[0]) * math.tan(math.radians(SH.CONE_FLARE[k % 4])) + 0.3
        w_ = SH.SNAP_SLIT / 2 + SH.SLIT_CHAMFER + 0.2; tg_ = np.array([-u_[2], u_[1]])
        pts_ = [np.asarray(A0[1:3], float) + (xx - A0[0]) * np.array([ca_[1], ca_[2]]) / ca_[0] + rd * u_[1:3] + td * tg_
                for xx in (xs0, xe_) for rd in (r_in, r_out) for td in (-w_, w_)]
        pts_ = np.array(pts_); xr_ = sorted((sx * (xs0 - 0.7), sx * (xe_ + 0.5)))
        out.append({"part": n, "box": [[xr_[0], float(pts_[:, 0].min()), float(pts_[:, 1].min())], [xr_[1], float(pts_[:, 0].max()), float(pts_[:, 1].max())]],
                    "why": "the slit's outer chamfers (45 deg, SLIT_CHAMFER): inward rays leave through the slit's side face at 1.4-1.9 mm; the wall across is WALL_MIN (exact BREP sections at x A0 + 1.4 .. 2.6, legs 0 and 3: wall min 1.98 all round but the slit)"})
        # the snap bead: a deliberate ring SNAP_BW (0.72) wide, a ridge on the bore that flexes over the pin (fits.PRESS, coupon c1); it is not a wall
        xs = sorted((sx * (A0[0] - SH.SNAP_BW / 2 - 0.15), sx * (A0[0] + SH.SNAP_BW / 2 + 0.15))); rr = SH.BORE_R[k % 4] + 0.5
        out.append({"part": n, "box": [[xs[0], float(A0[1] - rr), float(A0[2] - rr)], [xs[1], float(A0[1] + rr), float(A0[2] + rr)]],
                    "why": "the snap bead: a deliberate ring SNAP_BW wide on the bore, flexing over the pin tip (fits.PRESS, coupon c1)"})
    return out
import drive as _DC
MINIMUMS = dict(MINIMUMS or {"module": 1.0, "mark": 3.0}, parts=list((MINIMUMS or {}).get("parts", [])) + LEGS, wall=fits.WALL_MIN,
                **{"except": list((MINIMUMS or {}).get("except", [])) + _leg_except() + [
                    {"part": "spine", "box": [[-5.5, min(y0, y1) - 0.1, _DC.Oz], [5.5, max(y0, y1) + 0.1, _DC.FINGER_Z + 0.1]],
                     "why": f"the walls' {n} ends beside slot {k}: 2.0 x {abs(y1 - y0):.2f}, only {_DC.FINGER_Z - _DC.Oz:.0f} tall over the slot's middle, 10 N by hand asserted in drive_verify.finger_safety"}
                    for n, k, y0, y1 in (("front", 1, _DC.Y0, _DC.Oy[0] - _DC.SLW), ("rear", 4, _DC.Oy[3] + _DC.SLW, _DC.Y1))]})

# designed features fused into a part must be in its solid (cad_verify check 15): the front snap ribs (base), fingers and hooks (body), from
# shells.snap_boxes (the same numbers the parts are built from; STL frame = robot frame)
import joint as JT, trimesh as _tm
FEATURES = {"base": [{"name": f"snap rib {i + 1}", "box": d["rib"]} for i, d in enumerate(SH.snap_boxes())]
                    + [{"name": "back rib", "box": JT.rib_box(SH)}]
                    + [{"name": f"socket boss {'+x' if s > 0 else '-x'}", "box": JT.boss_box(s)} for s in (1, -1)]
                    + [{"name": f"front screw boss {'+x' if sx > 0 else '-x'}", "box": [[xy[0] - 3.95, xy[1] - 0.7, JT.BOSS_FZ0 + 0.2], [xy[0] - 3.2, xy[1] + 0.7, JT.BOSS_FZ1 - 0.1]]}
                       for sx, xy, _ in JT.front_xy(SH)]     # the boss's -x wall (the teardrop roofs point +x)
                    + [{"name": f"wedge support {k} {w}", "box": LG.wedge_feature_boxes(k)[w]} for k in range(8) for w in ("support", "floor")],
            **{POSTS[k]: [{"name": f"post {k} core", "box": LG.wedge_feature_boxes(k)["post"]}] for k in range(8)},
            "body": [{"name": f"snap {w} {i + 1}", "box": d[w]} for i, d in enumerate(SH.snap_boxes()) for w in ("finger",)]
                    + [{"name": f"snap hook {'+x' if sx > 0 else '-x'}", "box": [[sx * 5.2 if sx > 0 else -9.8, -42.75, JT.HOOK_Z0 + 0.05], [9.8 if sx > 0 else -5.2, -42.1, 13.0]]}
                       for sx in (1, -1)]       # the full-depth hook (x 5.0..10.4 at +x: the bowl wall rises under its outer end, it stops short there)
                    + [{"name": f"finger foot {'+x' if sx > 0 else '-x'}", "box": [[5.2 if sx > 0 else -7.0, -41.9, JT.FOOT_Z0 + 0.1], [7.0 if sx > 0 else -5.2, -37.1, 17.3]]}
                       for sx in (1, -1)]       # the foot beside its pilot (x 7.17..9.97)
                    + JT.feature_boxes(SH)}

# the mouth is closed at the front by the panel (shells.front_panel): rays +y over the panel's x, from the base's front-wall top to the arch top
_PZ0 = min(b for _, b in SH.PANEL_BASE_TOP) - 2.0                # 2 mm into the base's front wall: the panel's seam to the base is checked too
_PZ1 = SH.RIMR + SH.BO.CHIN[1] * SH.S
CLOSED = [{"part": ["body", "base"], "dir": [0, 1, 0], "window": (-SH.PANEL_XW, SH.PANEL_XW, _PZ0, _PZ1), "max_depth": 16.0, "max_step": 2.0,   # the skin falls 14.6 mm back by |x| 25.7 (rounded front); an open mouth steps 10+ mm and misses
           "why": "Morante 2026-11-24: the mouth closed at the front"}]


# --- added after the printed body rocked on the base (2026-12-15): the checks that would have caught it ---
# SEAT (check 16): body and base touch (gap 0) or leave a gap, they do not interpenetrate: printed, the shared volume over curved faces is high
# spots the body rides on (it rocked). The only designed interference is each snap hook in its rib (shells.snap_boxes, grown 0.3).
SEAT = [{"pair": ("body", "base"), "max": 0.05,
         "allow": [((d["finger"][0][0] - 0.3, JT.rib_tip(d) - JT.HOOK_OVER - 0.3, JT.HOOK_Z0 - 0.3), (d["finger"][1][0] + 0.3, d["finger"][0][1] + 0.3, d["rib_z0"] + 0.3))
                   for d in SH.snap_boxes()]}]     # the hook under its rib (0.2 apart at rest: kept as the one place a print's sag could touch)
# OPENINGS (check 17): every through-opening of body + base (rays from the cavities, see cad_verify.check_openings)
_WIN = "open-top window in the base wall with its notch in the body rim: the leg's neck and arm pass (cutters.py); sphere over the pivot and the sweep of the neck"
OPENINGS = {"parts": ["body", "base", *POSTS, *PSCREWS, *FSCREWS], "known": [
    *[{"name": f"front screw hole {'+x' if _FXY[n][0] > 0 else '-x'}", "centre": (_FXY[n][0], _FXY[n][1], 11.0), "radius": 5.0,
       "function": "M3x6 front screw through the base's boss (Ø6.0 counterbore + Ø3.3 hole) into the finger's foot (joint.front_base)"} for n in FSCREWS],
    *[{"name": f"leg window {k}", "centre": (float(SH.PIV[k][0]), float(SH.PIV[k][1]), 30.0), "radius": 22.0, "function": _WIN} for k in range(8)],
    *[{"name": f"keel screw hole {i + 1}", "centre": (0.0, y, 3.0), "radius": 6.5, "function": "M3x5 keel screw through the base floor (keel-1, keel-2)"}
      for i, y in enumerate((-4.55, 4.55))],
    *[{"name": f"LED tip hole {'+x' if sx > 0 else '-x'}", "centre": (sx * 13.0, -55.0, 56.0), "radius": 6.0,
       "function": "LED tip hole: the big eye's dome passes the LED's dome, glued (shells.LED_HOLE_R, seat tube LED_SEAT_R)"} for sx in (1, -1)],
    # the cups' Ø3.3 screw holes are closed by the posts and their M3 button heads (parts below); the cups and supports hang under
    # the bowl (its bottom is at z ~13.7 beside P): a ray leaving through leg window k downward grazes them and the check reads
    # its waist there, outside the window sphere (probe scratchpad m4/op3.py 2026-12-16: 278 of the 279 rays waisted there
    # crossed the window sphere first, narrowest at z 15.3, the window's bottom). After the lead-in/where edit the check read 4 more clusters,
    # centres 11.8 / 14.7 / 13.7 / 12.3 from legs 6 / 7 / 3 / 2's P at z 4 (-45.0 16.7 7.4, -24.4 40.3 6.9, 25.4 39.7 7.3, 42.6 17.3 6.7):
    # 175 of the 177 rays waisted there crossed a window sphere first (m4/op4.py), so the radius is 16 (was 11)
    *[{"name": f"leg window {k} seen under the bowl", "centre": (float(SH.PIV[k][0]), float(SH.PIV[k][1]), 4.0), "radius": 16.0,
       "function": _WIN + "; the rays leave it downward past the cup and wedge support hanging under the bowl (legguide.wedge_add)"} for k in range(8)],
    {"name": "switch lever slot", "centre": (0.0, 54.0, 33.0), "radius": 10.0, "function": "SS12D00 lever opening through the back wall, flared for a finger from outside (shells.SW_OPEN_W, SW_MOUTH)"}]}
# LED_VISIBLE (check 17): each big eye's LED seen from the front (-y) along the eye's axis (shells.led_pos, axis along y)
LED_VISIBLE = [{"part": "leds", "before": ["body"], "from": [float(SH.led_pos(sx)[0]), -100.0, float(SH.led_pos(sx)[2])], "dir": [0, 1, 0],
                "why": f"big-eye LED {'+x' if sx > 0 else '-x'} visible from the front"} for sx in (1, -1)]
# NOZZLE (check 18): no connected region over 5 mm2 thinner than the 0.4 nozzle line (MINIMUMS["except"] boxes skipped)
NOZZLE = {"min": 0.4, "area": 5.0}
# STRENGTH (check 20, rh strength): the snaps against their coupons, the gear teeth at the N20's stall, a hand on
# every SECTION_MIN plane, and FEA of each leg's tube -> rod -> arm junction (legs 4-7 mirror 0-3)
from robotics_harness.cad import strength as ST
from cad.cots import n20 as _N20
import drive as _D, power as _PWS
def _leg_hoop(i):
    """unit direction of the leg snap's hoop stress opposite its slit (the C-ring's most bent fibre), leg frame
    (shells._leg_right: the slit on the side away from the arm, radial rh about the cone axis c)."""
    P_, A0, *_ = SH.motion.neutral_leg(i, SH.P, n=13)
    u = (P_ - A0) / np.linalg.norm(P_ - A0); c = np.asarray(SH.CONE_AXIS[i], float)
    up_ = -(u - u[0] * np.array([1.0, 0, 0])); up_ /= np.linalg.norm(up_)
    rh = up_ - (up_ @ c) * c; rh /= np.linalg.norm(rh)
    return np.cross(c, rh)
def _rx(deg):
    t = np.radians(deg); M = np.eye(4); M[1:3, 1:3] = [[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]; return M
# the legs as the plater lays them (print/README.md: all eight @-130,0,0, 2026-12-20: legs 3, 7 at +130 bent their snap ring across the layers, x0.54); PRINT_ORIENT has no legs
# (check 5 works them as their STL lies), so these live here for the layer direction only
_LEG_ORIENT = {n: _rx(-130.0) for k, n in enumerate(LEGS)}
_PO = lambda n: _LEG_ORIENT.get(n, PRINT_ORIENT.get(n))
_BODY_UP = ST.cos_to([0, 0, 1.0], ST.print_up(_PO("body")))      # the front fingers hang along z: printed rim up, across the layers
try:
    import power as _PW
    _LID = [{"name": "cell lid legs", "parts": ["cell-lid"], "kind": "cantilever", "cal": None,
             "cos_up": ST.cos_to([0, 0, 1.0], ST.print_up(_PO("cell-lid"))),
             "geom": {"t": _PW.LIP_T, "length": _PW.LIP_L, "deflection": _PW.HOOK},
             "why": "leg bends out over the holder's ridge (power.py EPS_SNAP); printed on its side, it bends along the layers"}] if "cell-lid" in PARTS else []
except ModuleNotFoundError as e:
    if e.name != "power": raise
    _LID = []
# the finger is a beam from its root (z 35) to the foot's top (z 18.6) and the foot a rigid lever to the catch (z 13.71): the hook's
# HOOK_OVER at the catch gives the beam strain eps = d (L + a) (t/2) / D, D = L^3/3 + a L^2 + a^2 L (scratchpad j15/p5.py: 0.33 %);
# strength.py's cantilever is Bayer's 1.5 t d / L^2, so it gets the beam-end deflection that gives the same strain
_L, _a = SH.FING_Z0 - JT.FOOT_Z1, JT.FOOT_Z1 - (SH.SNZ + 0.9 - 0.05)
_FING_EPS = JT.HOOK_OVER * (_L + _a) * (JT.FING_T / 2) / (_L ** 3 / 3 + _a * _L ** 2 + _a ** 2 * _L)
_FING_DEFL = _FING_EPS * _L ** 2 / (1.5 * JT.FING_T)
STRENGTH = {
    "snaps": [*[{"name": f"leg tube on the crank pin, legs {i} and {i + 4}", "parts": [LEGS[i], LEGS[i + 4]], "kind": "c-ring", "cal": "c1",
                 "cos_up": ST.cos_to(_leg_hoop(i), ST.print_up(_PO(LEGS[i]))),
                 "geom": {"r_in": SH.snap_bead_r(i), "r_out": SH.END_RS[i], "interference": -fits.SNAP_PIN.side},
                 "why": ("tilted 11-13 deg at its assembly pose it went on in Morante's hands too (c1 v2)" if i == 0 else
                         "the plater lays this leg so its ring bends partly across the layers, unlike the coupon's" if i == 2 else "")}
                for i in range(4)],
              {"name": "body front fingers over the base's ribs", "parts": ["body", "base"], "kind": "cantilever", "cal": "c15", "cos_up": _BODY_UP,
               "geom": {"t": JT.FING_T, "length": SH.FING_Z0 - JT.FOOT_Z1, "deflection": _FING_DEFL},
               "why": "coupon c15 (the real finger, 2.0 x 7.14, 0.33 %, printed roof-down like the body: it bends across the layers) went on twice, held 2 kg and 10 N (fits.SNAP_CAL)"},
              *_LID],
    # the gears are not here: Lewis's table starts at 10 teeth, these have 8 and 9 and roots cut by their partners (drive_verify.tooth_safety asserts them)
    "hand": True,
    "orient": _LEG_ORIENT,
    "fea": [{"part": LEGS[i], "step": f"out/{LEGS[i]}.step", "origin": SECTION_MIN[2 * i]["origin"], "axis": SECTION_MIN[2 * i]["axis"],
             "s_load": 0.0, "s_fix": 14.0, "radius": 6.0, "why": f"tube -> rod -> arm junction (leg {i}, mirror leg {i + 4})"} for i in range(4)],
}


# ---- check 21 «walk» (rh walk, MuJoCo; the model is rh mjcf's): the mechanism and the estimates
import drive as _DR
import power as _PW
from cad.cots import ag13 as _ag13, jst_xh as _jst, led5 as _led5, m3 as _m3, n20 as _n20, ss12d00 as _ss
_STEEL = (_m3.DENSITY, "estimated: modelled volume x steel 7.85 g/cm³ (cad/cots/m3.py)")
# the motor on the holder's cells, not on a firm 3 V: 3 V behind the cells' resistance. The walk takes the hungry motor
# (0.67 A stalled: the least torque left), the teeth the frugal one (0.17 A: the most)
_STALL, _RPM = _n20.line(_PW.SUPPLY_V, _PW.SUPPLY_OHMS, _n20.STALL_AMPS[1])
WALK = {
    # the walking turn: about +x, i.e. motion.py's crank angle FALLS (pose 23, 22, ...): the other way the robot walks
    # backwards (+Y), 26 mm a turn (walk.py --reverse, 2026-12-18). Seen from the robot's right side the cranks turn
    # counter-clockwise: their pins go down at the front. The N20's two leads decide it (swap them if it backs off).
    # Confirmed on the real robot, motor powered (Morante, 2026-12-18): it walks forward turning this way.
    "axis": [1.0, 0.0, 0.0],
    "forward": [0.0, -1.0, 0.0],           # cad/README.md: forward = -Y
    "cranks": {f"crank-{i + 1}": {"centre": _DR.CENTRE[f"crank-{i + 1}"]} for i in range(4)},
    "gears": {**{n: {"centre": _DR.CENTRE[n], "ratio": _DR.RATIO[n]} for n in ("idler-1", "idler-2", "idler-3", *(f"crank-gear-{i + 1}" for i in range(4)))},
              "pinion": {"centre": _DR.CENTRE["pinion"], "ratio": _DR.RATIO["pinion"], "with": ["n20-shaft"]}},
    "legs": {n: {"pivot": SH.FE.PIV[k], "pin": SH.FE.A_ALL[k, 0], "crank": f"crank-{k % 4 + 1}", "pose0": SH.leg_frame(k, 0)}
             for k, n in enumerate(LEGS)},
    "motor": {"part": "pinion", "stall": _STALL, "free_rpm": _RPM, "rotor": _n20.ROTOR_INERTIA,
              "gearbox": _n20.GEARBOX, "source": f"{_n20.TORQUE_SOURCE}; free speed {_n20.FREE_RPM:g} rpm at 3 V (listings); on {_PW.SUPPLY_V:g} V behind {_PW.SUPPLY_OHMS:g} ohm, motor {_n20.STALL_AMPS[1]:g} A stalled"},
    "mass": {"n20-motor": (_n20.MASS, _n20.MASS_SOURCE), "ag13-cells": (_PW.N_CELLS * _ag13.MASS, f"{_PW.N_CELLS} x " + _ag13.MASS_SOURCE),
             "ss12d00-switch": (_ss.MASS, _ss.MASS_SOURCE), "leds": (2 * _led5.MASS, "2 x " + _led5.MASS_SOURCE),
             "jst-xh": (_jst.MASS, _jst.MASS_SOURCE)},
    "density": {"post-screw": _STEEL, "axle-": _STEEL, "motor-screw-": _STEEL, "front-screw-": _STEEL, "keel-": _STEEL,
                "holder-screw": _STEEL, "n20-shaft": _STEEL, "cell-springs": _STEEL,
                "nickel-strip": (8.9e-3, "estimated: modelled volume x nickel 8.9 g/cm³")},
    "sliced": ["print/robot/robot-red-1.3mf", "print/robot/robot-red-2.3mf", "print/robot/robot-yellow.3mf", "print/robot/robot-blue.3mf"],   # printed parts
    # weigh what the slicer lays down (rh mjcf: mjcf.sliced)
    "extra_mass": {"wires": (2.0, "estimated: ~30 cm of thin leads and solder, not weighed")},
    "extra_at": [0.0, 0.0, 30.0],          # the leads lie round the cell holder (robot frame, mm)
    "friction": 0.35,                      # mjcf.MU_TABLE: PLA on a table, estimated
    "train_efficiency": 0.7,               # printed train, 4 meshes to the far crank (estimated 0.9 a mesh, greased); not modelled in the sim
    "seconds": 4.0, "settle": 0.4,         # simulated time; the motor starts after `settle` s on the floor
    "scale": SH.FE.S,                      # robot scale vs jenscolt (sim/toy_leg_3d.py works at 1.2)
    # the walk's yardstick: sim/toy_leg_3d.py measure() on its CAD geometry (toy_leg_3d_rows_cad.json[0]), 2 x stride x
    # S / 1.2, 16.08 mm a crank turn at S 1.0 (2026-12-20, as check 21 reported it before). Compute again if the leg changes.
    "reference_stride": 16.08,
}
# Behaviour in use (check 22, `rh sim`, harness v0.6.0): what coupons c14, c15 and g5 tested that is not print-dependent
# (their fits, snap catch and screw threads stay with the coupons, measured). Robot batch 1b: nothing guided the legs
# and they spun about their crank pins, while check 21's ideal pivot held them; here each leg keeps only its crank pin
# and what touches it. The front screws are rigid in the model: how their thread grips the plastic is c15's (thread).
_BODY_GROUND = ["base", *FSCREWS]
# each leg tilts on its crank pin as it walks (its bore is a cone, shells.CONE_FLARE): free tilt from the cone's axis measured on the exported
# STLs, the least of 12 directions (cad/train/probes/pin_tilt.py, 2026-12-28)
_FREE_TILT = [12.0, 11.0, 11.0, 13.5]
_TILT = {n: {"axis": (np.asarray(WALK["legs"][n]["pose0"], float)[:3, :3] @ (np.asarray(SH.CONE_AXIS[k % 4], float) * [1.0 if k < 4 else -1.0, 1.0, 1.0])).tolist(),
             "deg": _FREE_TILT[k % 4]} for k, n in enumerate(LEGS)}
SIM = {"scenarios": [
    {"name": "legs guided while walking", "why": "each leg's post holds its line through the pivot (g5 test 3)",
     "walk": {"release": LEGS, "guides": {n: [POSTS[k]] for k, n in enumerate(LEGS)}, "pin_tilt": _TILT},
     "seconds": 1.4, "budget_s": 3000.0, "limit": {"turn_deg": 10},      # one crank turn after the 0.4 s of settling
     "accepted": {"leg-3": "Morante, 2026-12-21: the 10° limit stays, judged at the first walk",
                  "leg-7": "Morante, 2026-12-28: as leg 3, its twin, judged at the first walk"}},
    {"name": "corner legs as built", "why": "legs 0 and 3 held by their post, the body and the base together",
     "walk": {"release": ["leg-0", "leg-3"],
              "guides": {"leg-0": ["leg-post-0", "body", "base"], "leg-3": ["leg-post-3", "body", "base"]},
              "pin_tilt": {n: _TILT[n] for n in ("leg-0", "leg-3")}},
     "seconds": 1.4, "budget_s": 3000.0, "limit": {"turn_deg": 10},      # one crank turn after the 0.4 s of settling
     "accepted": {"leg-3": "Morante, 2026-12-21: the 10° limit stays, judged at the first walk"}},
    {"name": "body on the base, upside down", "why": "pins, hooks and front screws keep it on (c14, c15)",
     "free": ["body"], "ground": _BODY_GROUND, "gravity": [0, 0, 1], "seconds": 0.6,
     "limit": {"move_mm": 0.3, "turn_deg": 1.0}},
    {"name": "body on the base, pushed 10 N at the front", "why": "c15 test 7: the seam shifts 0.1 or less under 10 N",
     "free": ["body"], "ground": _BODY_GROUND, "push": [{"part": "body", "N": [0, 10, 0], "at": [0, -40, 40]}],
     "seconds": 0.6, "limit": {"move_mm": 0.3, "turn_deg": 1.0}},
]}
