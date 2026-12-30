# Robot datasheet

The robot as it stands: status, where each topic lives, the commands. Every number is read from
the file named next to it. How it got here: [Top-down redesign, phases 1–3](../../build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) and
[the leg ↔ crank joint](../../build-log/4-looks-first.md#top-down-redesign-phase-3-simplify-and-the-leg-joint). What is left: [Open items](../../build-log.md#open-items).

## 0. Where we stopped (2026-12-18, start here; the 2026-11-28 notes follow)

**Decided, not planned yet (Morante, 2026-12-20, robot batch 2).** (1) Base printed tilted 50° (`@0,50,0`), all four
plates in one go: «50°, todo de una vez» (offered: base first and re-test g5 on it; on its side like the coupons, 38 %
support; 55°). Follows: the base's cups, pin sockets and rib catches print with layers c15/g5 did not test; watch the
blue plate's first layers (edge contact, held by the tree support). (2) «Todas las placas se preparan con todas las
piezas. Después me dices lo que tengo que seleccionar para imprimir. Reutilizaré lo que ya tenga. Pero las placas tienen
que ser únicas por color, o las mínimas posibles»: full plates, one per colour (red two: the bed is too small); the
manual names the objects to select.
(3) Looks of batch 2, on round r01's views next to jenscolt and r00 (judge 0.65; the base's leg-post cups stand 4 mm out
of the bowl under the mouth, a flat strip in the front view) and the MuJoCo viewer: «Tal cual» (offered: round the bowl
over the cups first, not evaluated). Follows: p1 accepted by Morante; print batch 2 as plated.
(4) Morante, 2026-12-21: «Mueve los postes a la placa azul. Los quiero en azul». Follows: `leg-post-0..7` print in blue on
`robot-blue.3mf` with the base; `robot-yellow.3mf` keeps only the mechanism and the cell holder; `PRINT_COLOUR` says so.
(5)-(8), 2026-12-22 to 29 (motor clamp, nine-cell holder, jam tests, new train, bench and first walk): told in the [entry](../../build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed). Still in force:

- **Train** (approved by Morante, 2026-12-28; [`cad/train`](../train/), `plan.json`): m 1.4, helix 40°, crank 10 / idler 9 / pinion 8 T; crank and gear two
parts; motor + holder + pinion one unit on 2 M3 × 6. Greased with petroleum jelly. Ruled out: cranks meshing each other (the robot does not walk); no idler 2
(40 % less torque). Gear wedging analysis is a gate. No coupon k1. Spare thin-toothed gears removed (2026-12-30: the present gears work). Yellow plate 34.1 g,
1 h 52 min. Teeth, simulated: safety 1.7 dry, 3.5 at friction 0.2, 1.3 stalled at 3 V, so about 0.9 on three AAA (scaled by the voltage, not run). Never hold the motor stalled at 4.5 V.
- **Cells:** 6 AG13 2S3P, 3 V, LEDs red or yellow (blue need ≈ 3.2 V); LED resistors 220 Ω at 4.5 V. Walk and teeth are checked on the cells (`n20.line`).
Each cell 3-9 Ω fresh (AAA 0.15-0.3). Two stacked LR44 measure 11.0; spring room 2.8, the cells slide 1.1 into the springs before the step (a weak spring is pulled longer by hand).
- **Lid:** opened by pulling its leg ends outward, never up (20 N up: 29-67 MPa on the tab root, allow 39); close 10-27 N, hold 20-54 N (FEA, E 3 GPa assumed);
holder printed floor down, lid on its front edge (`@90,0,0`).
- **Fits:** pinion bore Ø3.3 with a short Ø3.2 land (the fitted pinion stays); crank keys: `fits.KEY` measured, working parts not changed; caps' ears thicker.
- **Torque estimate** (2026-12-29, stall about 62 N mm on the cells, sellers' figure): dry train 24 N mm at the motor, greased 6-9; walk's peak 21.5; greased margin 1.6.
- **Simulation and check:** pin tilt 11-13.5° free, walking takes 8.5 (`pin_tilt`); hulls within 0.20 of the parts against 0.25 of clearance; `mjcf.CCD`
(robotics-harness 0.10.0). Full check on the final parts: PASS, 0 FAIL, 96 WARN; walk 32.5 mm/s, motor margin 2.99; legs 3 and 7 leave their line by 10.2° and
10.3° (limit 10°, accepted by Morante 2026-12-21 and 28, judged at the first walk); the trap (posts 0.63 fatter a side) stops at 0.03 turns.

(8)'s «Me quedo con las lr44 como están ahora» is replaced by (9).

(9) Morante, 2026-12-30, whole robot closed, on 6 LR44: **in the air the legs turn; on the floor it stops** («funciona bien en vacío pero al apoyarlo no tiene
fuerza»). In the video the red eyes go out as it stops: under about 1.8 V, from cells of about 1.4 V each loose. The supply sags; that it is the only cause is not proved yet.
**Decided: SR44 first; if they fall short, his 3 x AAA holder inside in the LR44 holder's place** («Primero las sr44, luego si no funciona, meter el portapilas aaa dentro
quitando el existente para tener más hueco»). This replaces (8). Follows: **SR44W / 357** (KOH, high drain; not SR44SW / 303): 1.55 V flat over about 70 % of the charge
(Maxell, Seiko sheets), 3.1 V against 2.8 V; impedance 2-8 ohm a cell (Energizer; its LR44 1-5), so how far they sag is known only by trying.
Force when held back, against the video's, estimated (motor current not measured): SR44W x 1.1-1.6, 3 AAA x 2.2-2.5 (+ 23 g). Ruled out: new LR44 and CR1/3N (x 0.9-1.5),
less infill (about 20 g of 279), 2 AAA (not tried by him, 3 were). A slower motor stays as the last resort.
**If AAA:** first his own holder (63 x 37 x 16, he tried it: it goes in) held with a rubber band, LR44 holder out, cells never both connected; if it walks, a printable one on the
same M3 x 6 and rear-cap groove, the robot's switch kept. Room measured on the STLs with the body's way on: flat, leaning back, 54 x 35 x 13 (2.5 free), or two and one on
top, 54 x 25 x 23 (3 free). 4.5 V accepted by Morante; stalled teeth come out at about 0.9 there (sellers' highest stall), so it is switched off if it jams.
**Switch, reached from outside only after he scraped the hole** («Por dentro el hueco es correcto y encaja bien el rectángulo, el problema es por fuera»). Follows: the pocket stays; the outer
opening widens at the lever's sides and flares to the skin; a check with a finger from outside (there was only one from inside; now check 23, `OPERATE` in `power_verify.py`). His printed body stays as it is.
Built 2026-12-30 (`shells.SW_*`; reviewed, APPROVE): 6.6 wide, from 1.3 over the lever's axis down to the pocket floor, 75° flare to 12-16 at the skin; side ledges 0.72-0.96 thick,
top 0.82, floor lip cut square. 45° gave only 8.6 at the skin. The lands cannot be thicker: over 0.72 the flare meets the nail of the check. On the plate, `max_bridge_length` 12. Not printed.

(10) Morante, 2026-12-30: **a lighter body** («Esa pieza es la más pesada y no hace trabajo ninguno salvo los clics»; «Adelante» to the two changes). **Built, not printed:** 68.8 -> 51.6 g sliced.
(a) `cad/body`: the hidden blocks behind the eyes, the side plates and the chin bridge are gone (102.9 -> 92.5 cm3), and with them the old train's strap-screw relief in `joint.py`; the LEDs
sit on the eyes' seat tubes as before. The leg-window edges at the rim move by slivers (≤ 12 mm3, up to 2 mm). (b) `robot-red-1.3mf`: light settings from the roof to z 38, standard from
there to the rim (print/README.md «the light body»). Walk torque need 21.5 -> 20.1 N mm (check 21). **Ruled out:** a thinner wall (4.6 prints as two 0.9 skins and infill; 2.0 prints solid: 67.5 g, and
53.7 against 46.7 with the light settings; it pays only under 1.0); lightning infill (5 g less, the roof left almost unsupported). A thinner wall stays open only as a way to more room inside.
**On the first print look at:** the roof under a thumb, the dome near the crown (pillowing), the two front clicks.

**Modelled 2026-12-18 (plan.json, PLAN gate passed; `joint.py`; full check PASS, 0 FAIL, 93 WARN): body-on-base joint A + C** (Morante, 2026-12-16; c14 came off with
one finger). **A** front hooks 2.0 thick (grown backward), catch face at 45° on hook and rib, overlap cut to 0.50 over the
rib (0.33 % strain, ≈ 4.9 N per hook; the screws carry the load); the base's front ribs rooted to the wall at every x.
**C** two **M3×6** ISO 7380 from below into a foot under each finger (7.14 × 5.2, z 12.9–18.6, flat top to y −38.0 then
45°), Ø2.8 pilot at (±8.57, −39.46), 3.9 thread; base boss Ø8.4 z 9.0–12.9 with a Ø6.0 counterbore (teardrop roof to +x);
feet 0.1 over their bosses (the screw closes it); datum stays the pins + back pad. Back tab (B) unchanged. Morante
2026-12-18: the heads stand up to 1.24 below the skin («(a) Que asomen 1.2 mm», `images/plan-joint-heads-es.png`); the pin
sockets r PIN_R + 0.20 (c14 test 5, «Fila 20»); go-ahead to model and print c15 + g5 («Sí, sigue»). Coupon plate:
c15 (the joint's front, 7 tests) with g5 (the leg guide). Plan text: `design-plan.md`; diagram `images/plan-joint-front-es.png`.

**Body-on-base joint (`joint.py`; c14 tested 2026-12-16, to change as above).** Two Ø4 pins on the body's front wall at ±27°
(`PA`), radius 39.8 about C (0, −5) = (±18.07, −40.46), 3.5 long (`PIN_R` 2.0, 0.6 tip chamfer), each on a Ø8 × 2.0 pad whose
underside is the seat at z 21.5 (`ZS`). Base sockets on Ø8.5 wall bosses: bore r 2.25 (`fits.TURN`, 0.25 a side), 4.2 deep,
0.6 lead-in; +x round, −x a slot ±0.5 in x. Three flat seats: the two pin shoulders and a back pad on the cup top (z 25.7,
±7 in x). Front: two snap hooks (`shells.snap_geometry`, c11). Back: the tab foot (front face y 36.5) under a rib on the cup's
outer face (catch z 21.0, 1.5 proud, 16 wide, gap `TURN`). Seam lips: a skirt 1.4 thick, `LOCATOR` 0.2 inside the base's inner
face, behind each rim seam the front window sees. Way on (`joint.way_on_path()`, crank pose 12): up 0.25, tilt 6° about the
back catch (limit 8°), slide 1.4 back, lift 20. LED seat made; small eyes and the roof holes without a function closed.

**Leg guide at P (`legguide.py`, plan `legs-on-pins`; r00 approved 2026-12-16, not reviewed).** Each leg slides on a printed
post screwed from below into a cup on the base. Base: 8 wedge supports (cup to bowl wall, `shells.CAV_IN` 0.3 short of the inner
face); cup r 5.05 (5.25 at legs 5/6, flat at x −49.53), z 6–13.9; D socket r 3.05 (flat at u −2.7, `fits.LOCATOR`) with a 90°
cone seat z 8.0–9.3; floor 2.0, Ø3.3 hole; two pads per cup at the lowest lower land z − `TURN` (14.76 / 14.95 / 14.93 / 15.12
for legs 0–3, mirrored 4–7). Posts `leg-post-0..7`: one shape, 0.594 g, any post in any socket; D Ø5.7 (flat at u −2.5), z
8.3–28.4, cap 3 × 9.2 × 1.2 to z 29.6, Ø2.6 pilot 8 deep; held by `post-screw-0..7` (M3×10 ISO 7380; RETAIN `"with"`), spin ±10°
(RETAIN `"spin"`). Legs: slot 6.2 wide swept over the 24 poses (pitch 2.8–19.5°), upper lands z 27.62 (legs 3/7 lowered by
`LAND_DROP` 0.20), lower lands 15.5; every leg ≥ 0.25 from its post at the 24 poses and ±10° spin. Body: notches to z 30.5 from
u −7.5 (`NOTCH_U`). Grams (PLA 1.24 g/cm³): base 30.6, body 126.5, posts 4.8.

**Checks added with them** (`verify.py`): RETAIN `"by"` (check 4), SEAT 16, OPENINGS / LED_VISIBLE 17, NOZZLE 18 (no region over
5 mm² under 0.4 mm), and the rotation assembly paths. Full check 2026-12-18: PASS, 0 FAIL, 85 WARN.

**Leg guide after its review (2026-12-18, CHANGES, fixed in code):** post pilot Ø2.8 (`m3.PILOT_R`; was Ø2.6, c4) 9.0 deep, teardrop cut flat at u 1.7 (wall ≥ 1.10 above the cone); sockets of legs 0–3 get a 45° roof toward print-up +x (`ROOF_UP`); SECTION_MIN planes on the posts and leg rails; cup grown 0.75 toward the roof on legs 0–3 (`ROOF_LOBE`, wall 2.00); an island of bowl wall between leg windows 4 and 5 cut away (`WEB_LO`/`WEB_HI`). Body-pin sockets r PIN_R + 0.20 (`fits.PIN_SOCKET`, c14 test 5). Hook WARNs until c15: strain 0.33 % vs c11 derated 0.21 %, finger sections SF 1.4 across the layers. Cold builds over 60 s (base 162 s, body 89 s): run with `CAD_BUDGET=300` until fixed.

**Step state (2026-12-20):** c15 + g5 passed all 15 tests ([entry](../../build-log/5-final-assembly.md#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)); `rounds.py ready` FAILs only m14 (reference views, holds in `views.py`).

**Open.** Harness lessons (for step-close): (i) `rh rounds ready` took r00 (2026-11-23, a design that no longer
exists: before joint A + C and the leg guide) as the best round over r01 (the printed design, 0.65 vs 0.66, judge
noise) and said «run best», which would have restored November's source; rounds should be tied to the design they
scored (r00 moved to the private `archivo/rounds-robot-r00-2026-11-23`). (ii) `--owner-looks` turns every «visual» must
into the owner's word, also ones that are not looks (screw lengths, wire paths, walls). (iii) the coordinator asked for
p1 with no pictures and a stale judge score: p1 always comes with the current round's views and the walk viewer. (v) r01's score leaves j2 (check 16 seat: 0.002 mm³ ≤ 0.05) and g10 (keep-in) «pending» though the full check carries them, and marks j5, j6, j7, j11, m14 «failed» that the files verify (check 15 features 99-100 %, wire slots at x 0 vs bosses at ±8.57 r 4.2, checks 14/17 ok, Ø8.4 = 6.0 + 2 × 1.2, rib-root sections SF 147, views.py --reference); checked by hand 2026-12-20. s4 «at most 2 screw lengths» is superseded by Morante's decisions (M3×6 front screws 2026-12-18, M3×16 transfer axle). (iv) `verify.py` hard-codes the print orientations (`PRINT_ORIENT`, `_LEG_ORIENT`), so the batch-2 re-slice (2026-12-20: base @0,50,0, legs ∓130) left checks 6/19/20/21 on the old ones until synced by hand; the check should read them from the `"sliced"` plates, or fail when they differ. m14 as a code check; one WARN not traced: a sliver on the
body, 0.2 mm² section at (−40.2, −1.0), z 24.5–26.5; builds over the 60 s rule when cold (base 162 s, body 89 s); verify-result lists leg-3 × crank-4 «ok» at fit 0.18 against 0.25, to trace.

### 2026-11-28 notes


Told in [Pre-print review](../../build-log/4-looks-first.md#pre-print-review-spine-stubs-a-dropped-snap-and-the-kit) (snap scan and check 15, mouth closed and check 14, ribs' chamfer `RIB_CH` 0.9, coupons).
Kept: full check ran only with `--jobs 1` (the second process did not finish); no coupon c13 (the joint is the snap, rim on the ledge: c8).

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

Other fits: `MOVING_PATH` 0.5 (moving leg to anything), `LEG_OPEN` 0.4, `WINDOW` 0.5, `GEAR_AXIAL` 0.8; `PRESS` (snap, c11 v2 2026-12-10) is `measured`; `SNAP_PIN` (leg bead over the crank pin, interference 0.05 a side, c1 v2 tube 4) is `measured`; `GEAR_TIP` is still `assumed` (never on a coupon).

## 2. Parts

- **Gears** (`drive.py`): module 1.0; crank and idlers 10 T, pinion 14 T, transfer 17 / 13 T. The crank turns 1.07 per
  pinion turn (`RATIO`). Pitch diameters are the S 0.70 ones (comment in `drive.py`).
- **Motor**: generic GA12-N20 100:1, 3 V, Ø3 D shaft (`hardware.md`; 12 × 10 × 24 mm, shaft Ø3 × 10, 2.5 over the flat, measured 2026-12-10 as modelled; `N20_*`). Torque need ≈ 0.09 kg·cm
  at the cranks (estimate in `hardware.md`; the seller's rated 0.2 kg·cm; not measured).
- **Drive unit** A + B + F: `journal-cap` (flat, also caps crank 4), `motor-u` (U closed by a strap), `transfer-cheek`
  (the motor clamp since 2026-12-22, §0 (5): roof 4.0 over the U with two snug 1.0 ribs one layer (0.2) high, nominal press 0; sleeve floor 0.2 under the U floor;
  horizontal faces on whole 0.2 layers from the top face, sleeve x -21.7..-6.6
  with walls 2.0 and a 3.0 lead slot, stop lips 2.0 thick 0.1 behind the can, arm x 10.3..13.3 outside the pinion's room;
  prints top face down; the motor and pinion slide into it on the bench, then the four go down into the U);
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

Last full `rh verify` (`verify-result.txt`, 2026-12-30, with the lighter body, robotics-harness 0.11.0, `--jobs 4`): **PASS, 0 FAIL, 96 WARN** (listed there), 26 min,
the scenarios 20 of them (a spec must not join meshes at import: it hung the second process). Its walk (margin 3.09, robot 262 g) does not foresee the stop on the floor: the cells' real sag and the motor's current are not measured.
Run from `cad/robot/` with `uv run` (`build.py` with `python`):

| Command | What | Time last recorded |
|---|---|---|
| `build.py` | every part into `out/` (watchdog `CAD_BUDGET`) | 41–47 s cold (2026-11-26, before D) |
| `rh verify verify.py --out verify-result.txt --render images/verify` | full; add `--jobs 1` (the second process does not finish) | ≈ 4 min with `--jobs 1` (2026-11-28) |
| same with `--smoke [--only <part>]` | rest pose only | seconds (not timed) |
| same with `--quick --jobs 1` | no wall check, retention at the first step | not timed |

There is no build time limit: off on this computer since 2026-12-20 (`[compute] budget_s = 0`) and off by default from
robotics-harness 0.8.0. Builds and checks take what they take; the full check runs in about 5 min (287–339 s).

## 6. Lessons that still hold

- Rebuild `out/` (`build.py`) after switching branches and before any check: stale STLs gave false FAILs.
- One motion module: import `SH.motion` / `FE.motion`, never `cad.motion` (a second copy that the old fit check had not scaled).
- Read a feature's comment before deleting it (the `END_REL` recess brought back the FAIL it was made for).
- Each check asks its pair's own fit (leg ↔ crank `TURN`, leg ↔ other `MOVING_PATH`, base `LEG_OPEN`), not a blanket 0.2.

## 7. Open

- Grams: the check prints volumes only; `plan.json` grams are from volumes × 1.24 and nothing was weighed.
- Still saying M2: comments and names in `shells.py`, `drive.py`,
  `power.py`. `hardware.md`, `drive_verify.py` and
  `power_verify.py` are M3 (`hardware.md` as edited in the working tree, not yet committed).
- Optimizer proposals awaiting Morante: the fork failure in `--quick`, a stale-STL guard, one motion import.
- On coupons, not settled yet: `GEAR_TIP` (c3: needs the M3 screws). `DSHAFT` and `MOTOR_SEAT` measured on c10 and c2, 2026-12-10.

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
