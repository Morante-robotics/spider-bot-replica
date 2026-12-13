"""Robot layout numbers: the S scale, the printed-layout constants CL, the patched crank pivots (motion.pivot), the
legs' pivots/crank pins, and the shell-cavity test inside(). Plain numbers, imported by shells, drive, power, verify.
Robot frame, mm. Numbers at S 0.70 are scaled by K = S / 0.70 in CL (walls: fits.WALL_MIN)."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (ROOT, ROOT + "/cad"):
    if p not in sys.path: sys.path.insert(0, p)
import motion
from cad import design, fits as F
BO, BA = design("body"), design("base")
_sd = json.load(open(os.path.join(HERE, "spec.json")))["dims"]
S = float(_sd["S_start"]["value"])    # Morante 2026-11-21: «Prueba 0.70»
_LEN = ("r", "XC", "H", "DY", "knee_r", "knee_z", "foot_r", "foot_z", "up_arch", "blade_top", "blade_bow",
        "r_upper", "r_root", "r_blade", "r_inner")
K = S / 0.70    # printed layout numbers were set at S 0.70: they grow with S
P = dict(motion.P0, S=S, **{k: motion.P0[k] * S / motion.P0["S"] for k in _LEN})   # every P0 length x S/0.60
BASE_WALL_R = max(F.WALL_MIN, BA.WALL * S)   # robot mm: base wall, no pads round the open-top leg windows (2026-11-23)
BODY_WALL_J = BO.WALL                        # spec body_wall 1.6 robot mm (Morante 2026-11-21)
def r2j(q): return np.asarray(q, float) / S + motion.ORIGIN
# crank 2/3 spread (spec dims crank_2_3_extra_dy / crank_2_3_shift): cranks 2 and 3 D23 further apart along Y than the
# uniform DY, split about their midpoint shifted by D23C; motion.py untouched (patched here only)
D23 = float(_sd["crank_2_3_extra_dy"]["value"]); D23C = float(_sd["crank_2_3_shift"]["value"])
PKT = tuple(float(v) for v in _sd["back_sheet_pocket"]["value"])   # back-sheet pocket (depth, |x| <=, z0, z1) robot mm
_piv0 = motion.pivot
def _pivot(i, p=motion.P0):
    P_, O = _piv0(i, p); O = O.copy()
    if i == 1: O[1] += -D23 / 2 + D23C
    if i == 2: O[1] += D23 / 2 + D23C
    return P_, O
motion.pivot = _pivot
LEG_PTS, LEG_RAD, LEG_NI, PIV, A_ALL = motion.legs(P)

# ---- shell cavity (jenscolt frame -> robot frame): body inner rows, base meridians
BACK_Y_J = BA.BACK_Y + 0.0
A_L = BA.meridian(BA.X_W, BA.X_ZE, BA.X_H, BA.X_P, BA.Z_LEDGE); B_L = BA.meridian(BA.Y_W, BA.Y_ZE, BA.Y_H, BA.Y_P, BA.Z_LEDGE)
EAR = np.array(BA.RIM_EAR, float)
def band_top(x, y):
    """upper edge of the base's band (jenscolt): the ear polyline on the side walls (|x-CX| > EAR_DX), RIM_Z elsewhere."""
    e = np.interp(y, EAR[:, 0], EAR[:, 1], left=BA.RIM_Z, right=BA.RIM_Z)
    return np.where(np.abs(np.asarray(x) - BA.CX) > BA.EAR_DX, e, BA.RIM_Z)
_rows = np.array(BO.inner_rows(BODY_WALL_J)); _zs = np.arange(_rows[0, 0], _rows[-1, 0], 0.4)
BODY_ROWS = (_zs, np.array([np.interp(_zs, _rows[:, 0], _rows[:, k]) for k in range(1, 6)]).T)
def base_hw(z, d):
    return (BA.meridian(BA.X_W - d, BA.X_ZE, BA.X_H - d, BA.X_P, z), BA.meridian(BA.Y_W - d, BA.Y_ZE, BA.Y_H - d, BA.Y_P, z), BA.plan_n(z))
_OR = np.array(BO.inner_rows(0.3))
def in_body_outer(J):
    x, y, z = J.T; a, bf, bb, nf, nb = [np.interp(z, _OR[:, 0], _OR[:, k]) for k in range(1, 6)]
    b, e = np.where(y > 0, bb, bf), np.where(y > 0, nb, nf)
    return (z >= BO.Z_RIM) & (z <= _OR[-1, 0]) & ((np.abs(x - BO.CX) / a) ** e + (np.abs(y) / b) ** e < 1)
_ZG = None
def inside(q):
    """robot points inside the cavity (base inner below the ledge minus the back scoop, body inner above the rim)."""
    J = r2j(q); x, y, z = J.T; zs, R = BODY_ROWS; d = BASE_WALL_R / S
    a, bf, bb, nf, nb = [np.interp(z, zs, R[:, k]) for k in range(5)]
    b, e = np.where(y > 0, bb, bf), np.where(y > 0, nb, nf)
    ok = (z >= zs[0]) & (z <= zs[-1]) & ((np.abs(x - BO.CX) / a) ** e + (np.abs(y) / b) ** e < 1)
    global _ZG
    if _ZG is None: _zg = np.linspace(BA.Z_FOOT + d, BA.Z_LEDGE, 400); _ZG = (_zg, np.array([base_hw(zz, d) for zz in _zg]))
    zg, HW = _ZG; Rb = BA.BACK_R + d
    zc = np.clip(z, BA.Z_FOOT + d, BA.Z_LEDGE); A, B, N = [np.interp(zc, zg, HW[:, k]) for k in range(3)]; A = np.maximum(A, 1e-6); B = np.maximum(B, 1e-6)
    okb = (z >= BA.Z_FOOT + d) & (z <= BA.Z_LEDGE) & ((np.abs(x - BA.CX) / A) ** N + (np.abs(y - BA.CY) / B) ** N < 1)
    okb &= np.hypot(x - BA.CX, y - BACK_Y_J) > Rb
    # upper band: inside the band's inner face, from the ledge up to the ear top (side walls) or RIM_Z, and outside the
    # body's outer skin (the gap between the body's skirt and the ears; the body's own inside is `ok`)
    n = BA.N_TOP; okc = (z >= BA.Z_LEDGE) & (z <= band_top(x, y)) & (
        (np.abs(x - BA.CX) / (A_L - 0.5 * d)) ** n + (np.abs(y - BA.CY) / (B_L - 0.5 * d)) ** n < 1)
    okc &= np.hypot(x - BA.CX, y - BACK_Y_J) > Rb
    okc &= ~in_body_outer(J)
    return ok | okb | okc

# ---- CL: the printed layout numbers, from the retired fit check (its LAYOUT and E() defaults), at S 0.70
_RAW = dict(SPF=3.2, SPB=3.2, KY=5.0, KEELFIX=1.0, TI=1.0, TANG=107.5, MANG=78.0, N20_L=24.0, DSY=8.0, DZT=26.0, DBH=2.45,
            HSINK2=0.3, DSCREW=0.0, EARH2=1.0, PY=14.4, PZ=31.0, SPR=2.0, LIDT=1.2, HNOTCH=1.0, HNS=1.2, HOPEN=1.0, HSY=0.0,
            HSZ=1.0, POSTSPINE=0.0, TABHW=2.6, HSL=8.0, PHW=4.0, BOSSR=3.0, BOSSD=1.6, BSA=44.0, SNX=6.0, SNW=5.0, SNT=0.8,
            SNZ=9.0, RIBD=1.04, SNG=0.3, LEDB=1.5, RYO=1.3, SWY=0.0, SWZ=22.0, JX=0.0, JY=12.0, JZ=43.5, PINX=3.0, WEBW=0.55,
            LEGLEG=1.0, WR=0.9, RN=8.0, LEGSONLY=0.0, LIFTC=0.05, LIFTD=8.0, PSOLID=1.0, NRW=5.4, RNEAR=16.0, LWR=0.85,
            LUP=14.0, N=70.0, SEATS=0.0, FIG=0.0, FIGLEG=1.0, PINR=1.5, W=1.2, HUBCUT=11.5, GW=3.0, WEB_T=1.2, DSY1=8.3,
            DSY2=8.075, CLX1=-2.1, CTX0=-7.0, NSX=18.5, PR=2.35)
class _Layout:
    FIXED = {"MANG", "TANG", "BSA", "KEELFIX", "HSZ", "N", "TI", "HNOTCH", "HOPEN", "DSCREW", "POSTSPINE", "LEGLEG",
             "LEGSONLY", "PSOLID", "SEATS", "FIG", "FIGLEG", "SNG", "WR", "LIFTC", "SPR", "HSINK2"}   # angles, flags, fits, bought spring
    WALLS = {"W", "WEB_T", "LIDT", "HNS", "SNAP_WALL"}                                         # walls / plates: fits.WALL_MIN
    def __init__(self):
        for k, v in _RAW.items():
            setattr(self, k, v if k in self.FIXED else max(F.WALL_MIN, v) if k in self.WALLS else v * K)
        self.TAIL_CUT = 1.5                # the tube's mouth stops this much short of a wall's tail (tilt + axial drift put its rim 0.0-0.75 into the crank webs)
        self.TAIL = self.W - self.TAIL_CUT  # tube face XC - TAIL
        TH = F.GEAR_THRUST_CRANK.side; wb1 = self.GW / 2 + TH + self.W + TH + self.WEB_T
        self.LSL = (P["XC"] + self.PINX) - wb1 + 1.0
CL = _Layout()
