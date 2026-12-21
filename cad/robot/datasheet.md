# Robot datasheet

The robot as it stands: status, where each topic lives, the commands. Every number is read from
the file named next to it. How it got here: the [build log](../../build-log.md) (from
[Top-down redesign](../../build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) on). What is left:
[Open items](../../build-log.md#open-items).

## 0. Decided, not planned yet

Nothing open. Robot batch 2's decisions (Morante, 2026-12-20) are in the plates and in [`design-review.md`](design-review.md):
the base tilted 50° (`@0,50,0`), all four plates at once («50°, todo de una vez»), one plate per colour with every part
(he reuses what he has; the manual names what to select), and the looks of round r01 as they are («Tal cual»; offered:
round the bowl over the leg-post cups first). They go into batch 2's build-log entry once it is printed.

## 1. Scale and minimums

Scale **S 1.0** (`spec.json` `S_start`; Morante: «S 1.0 máximo»): jenscolt's size (225 mm across the legs, not in code). Below 1.0 the
crank gear falls under 9 T. Printable minimums, measured on prints (`fits.py`, `measurements.csv`), checked by
`rh verify` check 13 (`MINIMUMS`, `GEAR_GEOM`, `MARK_GEOM` in `verify.py`):

| Feature | Minimum | Where |
|---|---|---|
| gear module | 1.0 | `fits.MODULE_MIN` |
| wall / plate | 2.0 | `fits.WALL_MIN`, `drive.DU_W` |
| crank journal / turning fit | Ø4 journal, `TURN` 0.25 a side | `fits.TURN` |
| screw | M3 self-tapping into a Ø2.8 pilot | `cots/m3.PILOT_R` |
| mark | engraved number, 3 mm | `MINIMUMS["mark"]` |

Other fits (`fits.py`, each `measured` or `assumed` there): `MOVING_PATH` 0.5, `LEG_OPEN` 0.4, `WINDOW` 0.5,
`GEAR_AXIAL` 0.8, `PRESS`, `SNAP_PIN`, `PIN_SOCKET`; `GEAR_TIP` is still `assumed` (never on a coupon).

## 2. Parts

- **Gears** (`drive.py`): module 1.0; crank and idlers 10 T, pinion 14 T, transfer 17 / 13 T. The crank turns 1.07 per
  pinion turn (`RATIO`). Bed-side chamfers on every gear and journal (check 19, `dfm.bed_chamfer`).
- **Motor**: GA12-N20 100:1, 3 V, Ø3 D shaft (`hardware.md`, `N20_*`; measured as modelled 2026-12-10). Torque need
  ≈ 0.09 kg·cm at the cranks (estimate in `hardware.md`, not measured).
- **Drive unit** A + B + F: `journal-cap`, `motor-u` (U closed by a strap), `transfer-cheek`; idlers and transfer on M3
  shanks, no sleeves; the cell holder comes out without freeing crank 4.
- **Body on base** (`joint.py`, joint A + C): two Ø4 pins at the front in sockets (`fits.PIN_SOCKET`), three flat seats,
  two front snap hooks plus two M3×6 from below (heads up to 1.2 below the skin, Morante 2026-12-18), the back tab under
  a rib. Way on: `joint.way_on_path()`. Proved on coupon c15 (c14, the joint before, came off with one finger).
- **Leg guide** (`legguide.py`): each leg slides on a printed post (`leg-post-0..7`, one shape) screwed from below
  (M3×10 ISO 7380) into a cup on the base; every leg ≥ 0.25 from its post over the 24 poses and ±10° spin. Proved on g5.
- **Screws, counts, mass**: `hardware.md` (all M3, no nuts or steel pins); `plan.json` for parts, steps and grams
  (volume × 1.24; nothing weighed yet). Crank numbers 1–4 engraved on the +x web hub.

## 3. Leg ↔ crank joint (option D, as built)

The leg rides with its pin point on the crank pin (`leg_frame`); its end tube follows the pin's swing cone (`pin_cone(i)`
in `shells.py`, fitted over the 24 poses) and snaps over the pin (`shells.snap_bead_r`, `fits.SNAP_PIN`). Per-class
constants (`CONE_TILT`, `CONE_FLARE`, `BORE_R`, `SLIT_*`, `SNAP_MARGIN`) are in `shells.py`. Deliberately thin
spots are `MINIMUMS["except"]` boxes in `verify.py`. Push-on: legs 0 and 4 go on tilted 12.9° (0.18 interference), the
rest at 0.05; Morante files the bead if one sticks (2026-12-10).

## 4. Assembly

`cutters.ASM_POSE`: legs 1, 2, 4–7 go on at crank pose 0; then the cranks turn half a turn (pose 12) for legs 0 and 3
and the body (`"at"` in `verify.py` `ASSEMBLY`). Forward is −y: the robot walks forward with the crank pose falling
(k 23, 22, …; −15° a pose, `crank_angle`), so the motor's leads must turn the cranks that way. Every step with its
picture: the [assembly manual](../../kits/assembly-manual/).

## 5. Check

Last full `rh verify`: [`verify-result.txt`](verify-result.txt) (first line: PASS or not, and the WARN count). From
`cad/robot/`: `uv run python build.py`, then `uv run rh verify verify.py --smoke` after a fix (seconds) and
`uv run rh verify verify.py --out verify-result.txt --render images/verify` before a push (about 5 min; CI runs it
too). No build time limit (`[compute] budget_s = 0`).

## 6. Lessons that still hold

- Rebuild `out/` (`build.py`) after switching branches and before any check: stale STLs gave false FAILs.
- One motion module: import `SH.motion` / `FE.motion`, never `cad.motion` (a second copy the old fit check had not scaled).
- Read a feature's comment before deleting it (the `END_REL` recess brought back the FAIL it was made for).
- Each check asks its pair's own fit (leg ↔ crank `TURN`, leg ↔ other `MOVING_PATH`, base `LEG_OPEN`), not a blanket 0.2.

## 7. Open

- `verify.py` hard-codes the print orientations (`PRINT_ORIENT`, `_LEG_ORIENT`): after a re-slice they must be synced
  by hand with the plates (batch 2 was).
- Not traced: slivers of 0.1–0.8 mm² on the base and body (check 6, listed in `design-review.md`); `verify-result.txt`
  labels leg-3 × crank-4 «fit 0.18» although the gap meets `TURN`.
- Comments in `shells.py` and `power.py` still say M2 where the screws are M3.
- For the harness, not sent yet (each needs a change in `rh rounds` or `rh verify` with its test): rounds should be
  tied to the design they scored (`rh rounds ready` picked r00, a design that no longer exists); `--owner-looks` turns
  every «visual» must into the owner's word, also ones that are not looks; r01's score left j2 and g10 «pending» and
  j5–j7, j11, m14 «failed» though the full check verifies them (checked by hand 2026-12-20); `verify.py`'s print
  orientations should be read from the sliced plates. On branch `lessons/spider-bot-replica-housekeeping` of
  the harness: p1 shown with the round to print, its views and the walk viewer.
