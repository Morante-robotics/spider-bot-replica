# Robot datasheet

The robot as it stands (branch `phase3-s1`): status, where each topic lives, the commands. Every number is read from
the file named next to it. How it got here: [Top-down redesign, phases 1–3](../../build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) and
[the leg ↔ crank joint](../../build-log/4-looks-first.md#top-down-redesign-phase-3-simplify-and-the-leg-joint). What is left: [Open items](../../build-log.md#open-items).

## 0. Where we stopped (2026-11-28, start here)

Pipeline step 10–11 (plates and pre-print review). Done on 2026-11-28 (commit `f523368` and the working tree after it):

- Mouth closed again: at S 1.0 `front_panel()`'s clip box was still the S 0.70 one and the panel came out empty; the
  box now follows the skin. New `cad_verify` check **14 closed** (`CLOSED` in `verify.py`: body + base over the mouth;
  seams under `COARSE` are not holes): FAILs on the open body, PASS now.
- Full check after it: **PASS, 0 FAIL, 92 WARN**, only with `--jobs 1` (the default second process does not finish:
  «retention, print … did not finish»).
- Coupons (`cad/coupons/`, 12): c1/c7 lying like the legs, c9 0.40/0.50/0.60, c11 body–base snap, c12 lid lips (its
  bump was extruded the wrong way, fixed in `_prism_x`). A c13 for the body–base rim was built and dropped: the joint
  is the snap (c11) with the rim resting on the ledge, so c13 only repeated c8.
- Plates (`print/README.md`): coupon batches 1 and 2 printed (`print/coupons/`). The robot plates of 2026-11-28 were removed
  unprinted on 2026-12-10 (stale: snap bead, cell lid, pilots Ø2.8); the next ones go in `print/robot/`, base and one leg first.
- Snap ribs and fingers (bug found 2026-11-28): `shells.snap_geometry` scanned the cavity wall over y −40..−20, the S 0.70
  range; at S 1.0 the wall is at **yw −43.84**, the scan clipped it, the base ribs floated (dropped by the fuse) and the
  body finger/hook sat 3.85 mm off. The scan now grows with S (`FE.K`) and asserts it does not clip (`snap_boxes()`
  holds the designed boxes). New `cad_verify` check **15 features** (`FEATURES` in `verify.py`: rib core, finger, hook ≥ 95 %
  inside the part's solid): 6 FAIL on the old STLs, 6 ok now. Gap hook top to the rib's catch face 0.10 (`SNG`), finger
  and hook 100 % fused in the body.
- Base rib chamfer: printed `@−90,0,0` the rib's end face (8.1 mm² per rib) hung in the air under the support; now a 45°
  chamfer on the end/ramp edge only (`shells.rib_profile`, `RIB_CH` 0.9, 0.1 flat left; catch face untouched), the same
  section in coupon c11. Flat overhang at the ribs 8.1 → 0 mm² each (total base overhang 1743 → 1749 mm²).
- Spine stubs: −y stubs +4.2 (12.8 mm², pass Ø4); the two +y stubs +1.5 below z 23.45, +1.0 above (7.4 mm² lower,
  2.0 × 3.2 top 2.7 mm): 59 % of Ø4. Lowering the spine set past the base's rear lip blocks +2.1 and more (assembly
  check, step 11); +3.5 would need a 3.6 mm slide and slotted keel pockets (Morante 2026-11-28, «Opción 1»); `MINIMUMS["except"]` box in `verify.py`, which `check 6 print` now also reads.
- Wall check (check 1) made repeatable: `wall_thickness` sampled unseeded, so unchanged crank-3 and leg-2 crossed the
  1 % FAIL line on some runs; now `seed=1`. Full check after all of the above (`--jobs 1`, twice, same result):
  **PASS, 0 FAIL, 88 WARN**.
- For the pre-print review: the spine's slot-wall tops (8.9–9.9 mm², z 21–23.8, 2.8 mm tall, at [3.4, −22.9] …) were
  always there; the print check lists only the 3 worst per part.
- Pre-print review 2026-11-28 (second): **CHANGES**, small: snap OK (gap 0.10, overlap 0.79, ramp on the entry side,
  c11 the same section; print c11 first), spine OK; base support 33 % accepted over the 20–30 % rule (Morante 2026-11-28: «Acepto el 33%»); support
  fills the finger slots and the back pocket: a cleaning step in the kit. Full check re-run on the rebuilt STLs: PASS,
  0 FAIL, 88 WARN. First review: Done: keel screw M3×5 in
  `plan.json`, c9 steps, yellow split.

- Looks at S 1.0: Morante judged them himself on `views.py` (jenscolt above, the robot below, same four views):
  «Se parece, adelante con lo siguiente» (2026-11-28). Differences shown to him and accepted: legs splay wider, dome a
  little smaller and smooth, no front shoulder discs, flatter eyes and a wider mouth. `rounds.py ready --morante-looks`
  records it (m14 visual: HAND).
- Workshop kit `kits/02-s1-coupons-and-plates/`: sent to Morante; he prints the coupon plate first (c11 before the
  others). Entry: [Pre-print review](../../build-log/4-looks-first.md#pre-print-review-spine-stubs-a-dropped-snap-and-the-kit).

## 1. Scale and minimums

Scale **S 1.0** (`spec.json` `S_start`; Morante: «S 1.0 máximo»): jenscolt's size (225 mm across the legs, not in code). Below 1.0 the
crank gear falls under 9 T. Printable minimums, measured on prints (`fits.py`, `measurements.csv`), checked by
`cad_verify` check 13 (`MINIMUMS`, `GEAR_GEOM`, `MARK_GEOM` in `verify.py`):

| Feature | Minimum | Where |
|---|---|---|
| gear module | 1.0 | `fits.MODULE_MIN` |
| wall / plate | 2.0 | `fits.WALL_MIN`, `drive.DU_W` |
| crank journal / turning fit | Ø4 journal, `TURN` 0.25 a side | `fits.TURN` |
| screw | M3 in Ø3.3 holes, `STEEL` 0.15 a side | `fits.STEEL` |
| mark | engraved number, 3 mm | `MINIMUMS["mark"]` |

Other fits: `LEG_PATH` 0.5 (moving leg to anything), `LEG_OPEN` 0.4, `WINDOW` 0.5, `GEAR_AXIAL` 0.8; `PRESS` (snap, c11 v2 2026-12-10) is `measured`; `SNAP_PIN` (leg bead over the crank pin, interference 0.05 a side, c1 v2 tube 4) is `measured`; `GEAR_TIP` is still `assumed` (never on a coupon).

## 2. Parts

- **Gears** (`drive.py`): module 1.0; crank and idlers 10 T, pinion 14 T, transfer 17 / 13 T. The crank turns 1.07 per
  pinion turn (`RATIO`). Pitch diameters are the S 0.70 ones (comment in `drive.py`).
- **Motor**: generic GA12-N20 100:1, 3 V, Ø3 D shaft (`hardware.md`; 12 × 10 × 24 mm, shaft Ø3 × 10, 2.5 over the flat, measured 2026-12-10 as modelled; `N20_*`). Torque need ≈ 0.09 kg·cm
  at the cranks (estimate in `hardware.md`; the seller's rated 0.2 kg·cm; not measured).
- **Drive unit** A + B + F: `journal-cap` (flat, also caps crank 4), `motor-u` (U closed by a strap), `transfer-cheek`;
  idlers and transfer on M3 shanks, no sleeves; the cell holder comes out without freeing crank 4.
- **Screws** (`hardware.md`): 2 × M3×5 (keel, `KEEL_LEN`), 2 × M3×10 (strap, holder), 3 × M3×10 and 1 × M3×16 ISO 7380
  button heads (axles 1–3, transfer axle). No nuts, no steel pins.
- **Counts** (`plan.json`): 13 printed rows (8 legs, 4 cranks, 3 idlers inside them), 7 hardware rows, 24 assembly steps.
  Mass: `plan.json` grams (solid volume × 1.24, 100 % infill) add to ≈ 405 g printed, of which legs 234, body 128.
- Marks: crank numbers 1–4 engraved on the +x web hub.

## 3. Leg ↔ crank joint (option D, as built)

The leg rides with its pin point on the crank pin (`leg_frame`); its end tube follows the pin's real swing cone
(`pin_cone(i)` in `shells.py`, fitted over the 24 poses; the pin tilts only towards +y).

- `CONE_TILT` 6.44 / 5.49 / 5.52 / 7.96° and `CONE_FLARE` 7.46 / 6.51 / 6.52 / 8.98° (swing + 1°) for leg classes
  0/4, 1/5, 2/6, 3/7; `BORE_R` 2.416 / 2.412 / 2.412 / 2.422; outer wall = bore + `WALL_MIN`/cos(flare).
- Closed end revolved about the tilted axis, `END_PAD` 0.05, slit stops `SLIT_END` 0.03 past the floor, slit edges
  chamfered 0.5 × 45° (`SLIT_CHAMFER`); snap groove margin `SNAP_MARGIN` = `TURN` + 0.05; body notch `NOTCH_GROW` 0.35
  (`cutters.py`), body rim `BRELD` 0.65; hub-plate rim kept to `HUBFLANGE_L/R` 5 / 6.
- Gaps (last full check): base ≥ 0.49, legs / transfer / body ≥ 0.60, `TURN` 0.25–0.26; 36 retention rows ok.
- Deliberately thin spots are `MINIMUMS["except"]` boxes in `verify.py` with measured walls: tube mouth and slit
  chamfers (exact BREP wall ≥ 1.98), snap bead. Only the end tube is asked for 2.0; the rest of the leg is jenscolt's looks.

## 4. Assembly

`cutters.ASM_POSE`: legs 1, 2, 4–7 go on at crank pose 0; then the cranks turn half a turn (pose 12) for legs 0 and 3
and the body (`"at"` in the `cad_verify` ASSEMBLY step). Forward is −y: the robot walks forward with the crank pose
falling (k 23, 22, …; the cranks turn −15° a pose, `crank_angle`), so the motor's leads must turn the cranks that way.

## 5. Check

Last full `cad_verify` (`verify-result.txt`, 2026-11-28, `--jobs 1`): **PASS, 0 FAIL, 88 WARN** (listed there).
Run from `cad/robot/` with `../../.venv/bin/python`:

| Command | What | Time last recorded |
|---|---|---|
| `build.py` | every part into `out/` (watchdog `CAD_BUDGET`) | 41–47 s cold (2026-11-26, before D) |
| `../../tools/cad_verify.py verify.py --out verify-result.txt --render images/verify` | full; add `--jobs 1` (the second process does not finish) | ≈ 4 min with `--jobs 1` (2026-11-28) |
| same with `--smoke [--only <part>]` | rest pose only | seconds (not timed) |
| same with `--quick --jobs 1` | no wall check, retention at the first step | not timed |
| `fitcheck/n1.py` | whole robot, 24 poses at 1 mm (41 parts) | 18 s (2026-11-26) |

A build or check over 60 s is a bug (`tools/timebudget.py`, `CAD_BUDGET` default 60, commit 3794e1a; `cad/README.md` «Time budget» still says 40): the full check is over it.
`fitcheck/check.py` (19 min) is the old layout planner, not a gate.

## 6. Lessons that still hold

- Rebuild `out/` (`build.py`) after switching branches and before any check: stale STLs gave false FAILs.
- One motion module: import `SH.motion` / `FE.motion`, never `cad.motion` (a second copy that fit_env had not scaled).
- Read a feature's comment before deleting it (the `END_REL` recess brought back the FAIL it was made for).
- Each check asks its pair's own fit (leg ↔ crank `TURN`, leg ↔ other `LEG_PATH`, base `LEG_OPEN`), not a blanket 0.2.

## 7. Open

- Grams: the check prints volumes only; `plan.json` grams are from volumes × 1.24 and nothing was weighed.
- Still saying M2: `cad/robot/README.md` (70 %, sleeves,
  «M2 screws»); comments and names in `shells.py`, `drive.py`,
  `power.py`. `hardware.md`, `drive_verify.py` and
  `power_verify.py` are M3 (`hardware.md` as edited in the working tree, not yet committed).
- `cad/README.md` «Time budget» says 40 s; the rule and `timebudget.py` are 60 s.
- Optimizer proposals awaiting Morante: the fork failure in `--quick`, a stale-STL guard, one motion import.
- On coupons, not settled yet: `PRESS` lid lips (c12), `GEAR_TIP` (c3: needs the M3 screws). `DSHAFT` and `MOTOR_SEAT` measured on c10 and c2, 2026-12-10.

## Leg snap push-on interference (2026-12-10, closed)

`shells.snap_bead_r` = PINR - 0.05 (`fits.SNAP_PIN`, as c1 v2 tube 4, untilted) for every leg: retention overlap 0.05 at tilt 0. A tube tilted t to the pin has its
bead corner at r cos t - SNAP_BW/2 sin t, so at the assembly pose (`cutters.ASM_POSE`) the push-on interference is, per leg
(tilt from `shells.leg_frame`: the left legs 4-7 run 12 poses out of phase with the right legs 0-3; the first table, by k % 4, was wrong):

| leg | assembly pose | tilt there | push-on interference |
|---|---|---|---|
| 0, 4 | 12, 0 | 12.88 deg | 0.184 |
| 1, 6 | 12 (was 0: 10.99 deg, 0.157) | 0 | 0.050 |
| 2, 3, 5, 7 | 0, 12, 0, 0 | 0 | 0.050 |

Legs 1 and 6 moved to pose 12 (2026-12-10; their tilt-0 pose; path gaps 0.75 / 1.21 to the base, full check PASS). Legs 0 and 4
have no tilt-0 pose whose path clears the base: at pose 0 (leg 0) / 12 (leg 4) the tube grazes the base front on the way out
(gap 0.00, about 1.1 mm deep at the end of the slide); poses with a gap >= 0.35 are tilted >= 7.6 deg. Hand alignment gives
about 1 deg before the leg meets the window. A per-leg bead pushed on at 0.05 leaves -0.086 overlap at tilt 0. Closed by Morante
(2026-12-10): legs 0 and 4 stay as they are; on c1 v2 tube 4 went on by hand both straight and tilted, and he files the bead
if one sticks. Coupon c1t was dropped unprinted.
