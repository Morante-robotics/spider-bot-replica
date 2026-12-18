# Robot datasheet

The robot as it stands: status, where each topic lives, the commands. Every number is read from
the file named next to it. How it got here: [Top-down redesign, phases 1–3](../../build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) and
[the leg ↔ crank joint](../../build-log/4-looks-first.md#top-down-redesign-phase-3-simplify-and-the-leg-joint). What is left: [Open items](../../build-log.md#open-items).

## 0. Where we stopped (2026-12-15, start here; the 2026-11-28 notes follow)

**2026-12-16: leg guide at P modelled (`legguide.py`, plan `legs-on-pins`, `post-in-bracket`, `leg-posts`; approved by
Morante the same day, r00, not reviewed yet).** Base: 8 wedge supports (loft from the cup to inside the bowl wall, stopped
`shells.CAV_IN` 0.3 short of the inner face; cached stage), cup r 5.05 (5.25 at legs 5/6, cut flat at x −49.53), z 6–13.9,
D socket r 3.05 (flat at u −2.7, `fits.LOCATOR`) with a 90° cone seat from z 8.0 to 9.3 (the post's 0.8 cone lies on it, 0.3
under the post's end), floor 2.0 with an Ø3.3 hole, two pads per cup at the lowest lower-land z − TURN (14.76 / 14.95 / 14.93
/ 15.12 for legs 0/1/2/3, mirrored 4–7; legs 3/7 pads outboard u +0.5..+2.0). Posts `leg-post-0..7` (own STLs, 0.59 g each):
D Ø5.7 (flat at u −2.5), z 8.3–28.4, cap 3 × 9.2 × 1.2 top 29.6 with 1.0 corner chamfers, Ø2.6 teardrop pilot 8 deep;
screws `post-screw-0..7` (M3×10 ISO 7380) are hardware parts in `verify.py`. Legs: rails to 10.2 across, a slot 6.2 wide
swept from the post axis over the 24 poses in the leg frame (pitch 2.8–19.5°; 7.2–7.9 long at the root's mid height), upper
lands at 27.62, lower lands at 15.5 (pose 12). Body: notch boxes to z 30.5 (12 / 13.5 at legs 2/6 / 16 at legs 3/7).
Grams: base 30.6 (was 19.0; the plan's +6.1 g is exceeded), body 126.5, posts 4.8. Build times over the 60 s rule (a bug):
base 137 s (wedge fuse 46 s, leg gaps 45 s, load average 8), body 122 s. Not done yet: leg number on the caps, coupon g5.

**2026-12-16 (later): leg guide fixed after the FAIL 48 run.** The slot was mirrored about P (`Plane(x_dir=un, z_dir=sn)` has
y = -upn): it leaned against the pitch, the post cut the root at its top +u and bottom -u, and on legs 1/5 the cut failed
outright (no slot, 297 mm³ of post in the root; the screw's shank tip at z 16 in the root was the «post-screw × leg-1/5 3.9 mm³»,
not the head: head-to-leg gap 1.60 now, no counterbore needed). Fixed in `leg_cutters` (outline (a, -b), reversed). Legs 3/7: the
upper lands 0.15 lower (`LAND_DROP`; the cap's -u corners came to 0.12 at poses 18-19). Every leg to its post ≥ 0.25 (TURN) at the
24 poses (scratchpad m4/p3.py). Body: notch boxes start at u -7.5 (`NOTCH_U`; -6 left the rails' inboard end 0.00-0.41 from the box
face, legs 1/5). Posts: held through their screw (`RETAIN["with"]`, new opt-in key in `tools/cad_verify.py`: the screw moves with
the part its thread is in, its head then bears under the cup floor; coordinator decision 2026-12-16); post × base JOINTS read the D
bore only (`where`: z SEAT_Z1 + 0.3 .. CUP_TOP + 0.5), the cone seat stays an ALLOWED_CONTACT. The 8 posts are one shape (0.594 g,
same extents in their frames): any post fits any socket, so no number on the caps. Openings: the posts and screws close the cups'
holes (they are in OPENINGS' parts); the cups and wedges hang under the bowl (its bottom is at z ~13.7 beside P), so a ray leaving a
leg window downward grazes them and the check read its waist there (278 of 279 such rays crossed the window sphere first,
scratchpad m4/op3.py): declared as «leg window k seen under the bowl» (centre P at z 4, r 11). Speed: base 137 → 31 s warm (cached
stages: skin + adds + supports, keyed by the supports' own sources and numbers; the window/hole cut keyed by the window outlines;
leg gaps on the base cut to each leg's swept box, 45 → 17 s); body 122 → 55 s warm; legs keyed by what they read from legguide.py
(a notch edit no longer rebuilds them). Cold builds are still over 60 s (base 65-79 s, body 98 s when base.stl changes: the joint
stage is keyed by base.stl's bytes). Probes (m3/g.py): g9 legs 0-2/4-6 swing foot ≥ -0.00, legs 3/7 -0.17 at 1 of 20 swing poses;
g10 base 30.56 g (plan +6.1 g over 27.5 exceeded by 3 g, reported), cups z 6.00 .. pads 14.95; g11 bed flats at x -49.53, bore wall
2.16 / 2.00.

**2026-12-16 (spin, LAND_DROP, base speed).** The D socket lets a post spin ±10° (0.2 a side), so the 8 posts' RETAIN now has
`"spin": [0, 0, 1]` (the post's round faces carry the leg, spin does not let it roll; a spun cap clears the lands ≥ TURN and the body
≥ 0.9, m4/s1.py). At ±10° legs 3/7 came to 0.2096 < TURN 0.25: `legguide.LAND_DROP[3]` 0.15 → 0.20, every leg now ≥ 0.25 at ±10°
(s1.py: legs 0.2500, body 0.25-1.5 at legs 3/7). Base sockets: cut from the bare skin before the fuse (all 8: legs 0/6 left post × base
0.10 / 0.025 when only 1/3/5/7 were cut), not from the whole base in the last stage (that was +100 s); post × base ≥ 0.1996 at all 8
(d4.py). Base build: warm 42 s (window outlines 6 s, leg gaps 20 s); cold ~150 s (sockets on the skin 28 s, fuse 44 s, windows
cut 50 s: the three are cached stages, over the 60 s rule when a window or a socket number changes: open).

**2026-12-15: body-on-base joint rebuilt (`joint.py`, plan `body-on-base`, approved the same day).** What failed on the printed body:
the LED was hidden behind the skin, four holes in the body had no function, and the body rocked on the base. Causes: the
retention check let a part count as held by a neighbour it only touched (RETAIN needed a named «by»); nothing demanded that
fixed parts seat on flat faces; no check asked what an opening is for or whether an LED is seen; thin plastic regions below one
nozzle line passed; and the way on/off was checked as one straight move, not as the tilt-slide-lift it is. New checks in
`verify.py`: **RETAIN «by»** (check 4: a part is held only by the named part, within 0.3 mm / 1.0°), **SEAT 16** (fixed parts
touch, they do not interpenetrate: 0.002 mm³ shared outside the snap boxes, limit 0.05), **OPENINGS / LED_VISIBLE 17** (every
opening inside a declared one, 13 of 13; both big-eye LEDs hit first by a ray from the front), **NOZZLE 18** (no region over
5 mm² thinner than 0.4 mm), and the **rotation assembly paths** (`joint.way_on_path()`: catch gap taken up, front raised about
the back catch 6°, slid 1.4 back, lifted 20).

The joint as built (every number a named parameter in `joint.py`): two Ø4 pins (`PIN_R` 2.0, 3.5 long under the shoulder, 0.6
tip chamfer) on the body's front wall at ±27° (`PA`), radius 39.8 about C (0, −5), i.e. (±18.07, −40.46); each on a Ø8 × 2.0
pad whose underside is the seat at z 21.5 (`ZS`). Base sockets on wall bosses (Ø8.5): bore r 2.25 (`fits.TURN` 0.25 a side),
4.2 deep, 0.6 lead-in; the +x socket round, the −x one a slot ±0.5 in x (two located pins would over-constrain). Three flat
seats: the two pin shoulders and a back pad on the cup top (z 25.7, ±7 in x). The two front snap hooks are unchanged
(`shells.snap_geometry`, PRESS, coupon c11). Back hook: the tab's foot (front face y 36.5) under a rib on the cup's outer
face (catch z 21.0, 1.5 proud, 16 wide, catch gap `TURN`). Seam lips (check 14): a skirt 1.4 thick on the body hanging
`LOCATOR` 0.2 inside the base's inner face behind every rim seam the front window sees; rim fills at the leg-0/4 notch
corners. Way on at crank pose 12: up 0.25, tilt 6° about the back catch (limit 8°), slide 1.4 back, lift. The LED seat, the
small eyes closed and the roof holes without a function closed are in the same body build.

Verify (`verify-result.txt`, 2026-12-15): **PASS (0 failures, 75 warnings)**. Grams (PLA 1.24 g/cm³): body 129.3, base 19.0.
New WARN with no explanation yet: body, upright feature thinner than Ø4, 0.2 mm² section, at (−40.2, −1.0), z 24.5–26.5 (robot
frame; z −26.5 to −24.5 in print orientation): a sliver, not traced to a feature. The legs spin about their pins (the leg-guide
plan is in progress). Coupon **c14** (`cad/coupons/`) prints rings cut from these two parts to test the joint before the full
body and base are printed again.

### 2026-11-28 notes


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

A build or check over 60 s is a bug (`tools/timebudget.py`, `CAD_BUDGET` default 60, commit 3794e1a; `cad/README.md` «Time budget» still says 40): the full check is over it.

## 6. Lessons that still hold

- Rebuild `out/` (`build.py`) after switching branches and before any check: stale STLs gave false FAILs.
- One motion module: import `SH.motion` / `FE.motion`, never `cad.motion` (a second copy that the old fit check had not scaled).
- Read a feature's comment before deleting it (the `END_REL` recess brought back the FAIL it was made for).
- Each check asks its pair's own fit (leg ↔ crank `TURN`, leg ↔ other `LEG_PATH`, base `LEG_OPEN`), not a blanket 0.2.

## 7. Open

- Grams: the check prints volumes only; `plan.json` grams are from volumes × 1.24 and nothing was weighed.
- Still saying M2: comments and names in `shells.py`, `drive.py`,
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
