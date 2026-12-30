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
(5) Morante, 2026-12-22, whole mechanism assembled, N20 on AA/AAA cells: it turns in jerks or not at all; the motor tilts in
its U (the U stays), held straight with a finger it runs well, and the shaft's tip touches the cheek. «Repensar solamente una
pieza, la de la brida, conservando incluso el agujero y el tornillo», wrapping the motor, with a way out for the leads.
Follows: only `transfer-cheek` changes. Tail sleeve (x -21.7..-6.6, walls 2.0, floor slot 3.0 for the leads, rear stop lips top
and bottom), roof 4 thick over the whole U with two snug ribs (one layer, nominal press 0), arm beside the pinion so the real
10 mm shaft passes, same M3×10 at the same place (head counterbored 2.0). The model drew the shaft 5.1 long: no check saw it.
Pre-print review 2026-12-22, APPROVE: the real can has rounded sides (flat |y| ≤ 3.3 from its axis, estimated from the photos),
so the ribs at ±4.5 bear on the gearbox plates only (x −4.6..4.4, at the nose, where the pinion lifts) and the sleeve floor on
the can's flat beside the slot. The tilt limit (0.53°) is computed, not a check on the mesh: the proof is the robot. To
measure on it: where the terminals and solder sit against the rear stop lips (|y| ≤ 3.5).

(6) Morante, 2026-12-27: the 6-cell holder gives 2.4-2.7 V with no load and does not move the legs; two AAA outside (3 V) still
drive it in jerks, better than the AG13. Two faults: the train rubs somewhere, and the cells are too weak (3-9 Ω each
fresh, an AAA 0.15-0.3) or shorted. Morante wants to try several options, three cells in series first. **Modelled, not printed:**
`cell-holder` and `cell-lid` for 3 columns of 3 (`power.N_STACK`; 4.5 V; 6 cells work too, one column empty). Post, tab
and screw stay; the front wall comes 2.0 forward (y 9.86) and the back goes to y 34.2, short of the body's back foot, which
rises at y 35.0 as the body lifts. Spring room 2.0 → 3.2; ribs between the columns up to the lid. The springs are soldered on a
second metal strip (the − bus). The raised rings round their places were in the way of that strip (Morante, 2026-12-27): now a
1.6 × 0.8 groove in the front wall over each place, a mark only; a step low in each cradle, under the strip, keeps a cell's rim off it.
**Lid redesigned (its lips broke twice):** they were four, 1.1 thick, 3.1 wide, printed standing, so they bent across the
layers. Now two legs, 2.0 × 10, down the side walls (the only place the body leaves room), hooked 0.5 under a ridge: 1.0 %
strain, along the layers, because the lid prints standing on its front edge, no support. The front and back walls rise to the lid's top and hold it
in y; two stays under it keep the spring strip down, and turned round it does not shut. Not tried in plastic yet.
**Not printed until the jam is found** (Morante, 2026-12-27, plan approved): on three AAA outside (4.5 V firm, motor firm
in its clamp) the robot already jerked and jammed on 2026-12-24, so weaker cells alone cannot cure it. If
the AG13 still fall short: a printed 2 × AAA box in the same place (≈ 56 × 27 × 15; ≥ 6 free under the body's roof, measured
on the printed mesh, not modelled). LED resistors 220 Ω at 4.5 V. Never hold the motor stalled at 4.5 V.
The walk and the gear teeth are now checked on the cells (`n20.line`), not on a firm 3 V.
**Design review 2026-12-27: CHANGES** (after the cloud session, by the harness's reviewer): lid opened by pulling its leg ends
outward, never up (20 N up puts 29-67 MPa on the tab root, allow 39); holder printed floor down, lid on its front edge
(`@90,0,0`); ribs cut so the cells come out. Close 10-27 N, hold 20-54 N (FEA, E 3 GPa assumed). Spring room = 19.7 less the
stack of 3 (3.5-4.7): to measure. Stalled teeth: SF 1.02 on three AAA, so jam tests run on 3 V only.
Applied the same day: leg ends 3.0 under the floor, ribs cut to 3.0 over the cells' axis between their ends, bed chamfer 0.4 on
the lid; snap unchanged. Full check after it: 1 FAIL (the legs, below), 91 WARN; new ones: the ribs' four thin ends (2.8-3.6 mm²,
2.4 tall), which only stop a turned-round lid. To do before printing: plate, pre-print review.
**The legs jam on their posts in the simulation (2026-12-27; full check FAIL, «legs guided while walking»).** On nine cells
(75 N mm, 150 rpm) the crank stops after 0.2 turns; on a firm 3 V it turns in jerks (16-100 rpm, 98 of 118 N mm), as the
robot does. The check had passed since it only fails under 0.5 turns. Halving the step or friction 0.1 does not free it; with stiffer
contacts it is worse. Per leg alone it turns. In the air at 3 V: all posts 111 N mm mean; without the four corner posts
(legs 0, 3, 4, 7) 29; without the four middle ones 44. On the real meshes every leg clears its post by 0.25 on the ideal
line, but a corner leg touches when turned 1° about its pin at some poses. Not proved on the robot: the contact patches
are within 0.19 mm of the surface and the clearance is 0.25; `rh sim` also gives leg-post contacts MuJoCo's default friction
(1.0), not the robot's 0.35 (0.3 still jammed). The new motor clamp is a suspect too: on 2026-12-22, before it, the motor held
by a finger ran well. **Next: jam tests** (supply, clamp, corner posts,
middle posts, train by hand); its result decides what is redesigned and when the holder is printed.
**Jam tests, first round (Morante, 2026-12-28).** 3 V outside: 2.5-3.0 V at the motor while it jerks, worst in one stretch of the
turn: friction, not supply. Clamp loose: the same. Without the corner or the middle posts the legs catch each other: A3 and A4
say nothing (a bad test, the legs need their posts). By hand, motor out: a stretch blocks, and a crank seems to rub (photo).
Columns of 3 AG13: 4.4-4.6 V. Not done: A5 without posts, A5b, the caliper readings of A6 (still needed for the spring room).
**Two rubs found from the photo, not proven yet:** (a) the axle screws are socket heads (3.0 tall), not the button heads
(1.65) of `hardware.md`: a left leg's tube then passes 0.20 from axle 1 (leg 5, pose 2), 0.20 from axle 2 (leg 6, pose 14) and
0.14 from axle 3 (leg 7, pose 2), against 0.5 of play (journal 0.25 + leg on its pin 0.25); with button heads every leg
passes at ≥ 1. (b) Design fault: cranks 1-3 pass 0.20 from `motor-u`'s lugs (`drive.py motor_u`, WEB_SWEEP + 0.2; crank 2 at
poses 2 and 10), less than the journal's own 0.25 play, before the holder's 0.15 on its screws, its first-layer flare (no bed
chamfer there) and the sanded journals. `rh verify` accepted it: it compares the gap with MIN_GAP 0.2, not with the play.
**Morante, 2026-12-28, after looking: the screws do not rub** ((a) dropped as the cause); they think it is the gears. The numbers
back it: (c) design fault: on the built STLs a crank and an idler wedge when their axes come 0.4 closer, which is their own
play (journal 0.25 + idler on its screw 0.15); with teeth 0.05 fatter a side they wedge at 0.2, with 0.1 at any distance. Sanding the
journals adds play, so it makes it worse. Cranks and idlers have 10 teeth each: the same teeth meet every turn, so one bad
tooth is one hard stretch per turn. The cranks print lying down, with support on the teeth of one side (`print/README.md`), and
check 19's bed chamfer does not reach those teeth. Moving the axes apart is not enough (contact ratio 1.27 now, about 1.0 at + 0.3): thinner teeth or less play.
**Morante, 2026-12-28: the jam is in the train.** While it is jammed every leg moves freely and the cranks are hard; and the legs
cannot come off the crank pins without breaking the cranks, so the second round of jam tests is dropped: no more dismantling. The
simulation's leg-post jam is not what the robot shows. Asked to study, in the same envelope: stronger gears, fewer stages, the motor straight onto the train.
**Approved by Morante, 2026-12-28: prepare the plan** (3D design and independent review, shown before the final parts): [`cad/train`](../train/). Study behind it (numbers only): the double gear gives 0.93 turns of pinion per crank turn: it only carries the motion. Without it:
module 1.25, cranks 11 T, idlers 9 T, pinion 9 T on idler 2, motor at y -2.24, z 37.55 (now 48.6), gearbox face at the -x wall, shaft held in both walls.
Whole turn: legs ≥ 5.5 from the motor, base ≥ 0.7 and body ≥ 3.6 from the gears; pinion 1.22 turns per crank turn (torque + 31 %, speed - 24 %).
Teeth thinned 0.3-0.4 a pair still have backlash with the axes 0.3 closer (9 T needs profile shift). To solve: the holder's tab and foot cross
the pinion and idler 3; keel screw under crank 3; cranks' teeth printed over support; legs that come off without breaking the
cranks; the train tried by hand before any leg goes on. **Approved by Morante, 2026-12-28 (plan mode):** the new train below; **no coupon k1** («la fase 1 nos la saltamos. Haz los análisis y
simulaciones que necesites»): sliced tooth width, random trains, the train in MuJoCo, strength, the walk; and a second set of gears with thinner teeth
on the same plate. The old robot is not taken apart until the new train turns on the bench by hand and at 3 V. **Cells back to the original: 6 AG13, three
blocks of two in parallel, 3 V; LEDs red or yellow** (blue ones need ≈ 3.2 V: asked and dropped the same day). This replaces the 9 cells and 4.5 V of (6); its
lid, grooves and spring strip stay. At 3 V: motor margin 3.1 (0.67 A motor, fresh cells) on the walk's need.
**Analyses in place of k1 (2026-12-28, `cad/train/probes/`):** sliced flanks within 0.005 of the CAD (bead spread not shown); 4000 random
trains, none wedged with teeth 0.05 fatter (at 0.10, 4 of 2000 at the limit). In MuJoCo at 3 V
(stall 118 N mm) **the present train stops within 0.3 turns at friction 0.35, as the robot does; the new one gives 10 turns each way**: peak 90 N mm
dry (0.35: margin 1.3, over the limit of half the stall), 43 at 0.2, 56 at 0.25. So the train is to be greased (friction with
grease assumed, not measured); dry it turns with little to spare. Teeth walking: safety 1.7 dry, 3.5 at 0.2; stalled 1.3.
**Built and checked, 2026-12-28:** the train is in `drive.py`. Full check then: 1 FAIL, 99 WARN; walk 32.5 mm/s, motor margin 2.99.
**«legs guided while walking» failed (0.34 turns) for two errors of `rh sim` 0.9.0**, corrected in 0.10.0:
a released leg turned on its pin like a hinge, with no tilt; and its contact with the post took MuJoCo's own friction (1.0) and a far softer contact. Measured on the
STLs (`cad/train/probes/pin_tilt.py`) the bores leave 11-13.5° of tilt free and walking takes 8.5° at most (`pin_tilt` in the spec). With both corrected the
crank turns 1.13 times without stopping, and the trap, posts 0.63 mm fatter a side (`legs_ball.py 0.63`), stops at 0.13 (0.26 in the reviewer's repeat; under 0.5 fails).
Hulls are within 0.20 mm of the parts, against 0.25 of clearance. Legs 3 and 7 leave their line by 10.2° and 10.3° (limit 10°): both accepted by Morante
(2026-12-21 and 2026-12-28), judged at the first walk.
**`plan.json` brought up to date** with the approved train; the eight musts the picture judge could not see are measured by `facts.py` or named checks, and the
gear-wedge analysis is a gate. «At most 2 screw lengths» became «every length in `hardware.md`» (5, 6, 10, 16).
Pre-print review, second pass (2026-12-28): APPROVE for the yellow plate without cell holder and lid, which wait for two measurements (two LR44 stacked; a spring free and squashed).
The looks judge gave this round 0.54 (0.65 before, 0.6 asked) with the same outside: its own spread, on parts already printed. Plate: 38.6 g, 2 h 16 min, spares in the front row (taken off the plate and out of the CAD on 2026-12-30, Morante: the present gears work; now 34.1 g, 1 h 52 min).
**The train, `cad/train/plan.json`:** m 1.4, helix 40°, crank 10 / idler 9 / pinion 8 T; crank and gear
two parts; motor + holder + pinion one unit on 2 M3 × 6. Reviewed (CHANGES, six MUST, all redone; probes run again by the
coordinator). First print: coupon k1, the front half of the train (9.1 g). Ruled out: cranks meshing each other (neighbours turn opposite ways, the robot does not walk);
no idler 2 (pinion on cranks 2, 3: 40 % less torque).

(7) Morante, 2026-12-29, new train on the bench: **it turns without a jam** on 3 AAA (crank 86 rpm) and, slower, on 6 LR44 in the old holder
(38 rpm; 2.3-2.4 V at the motor while it turns), both from the videos, 6-7 s each, no legs. Three faults and one measurement:
**a. front cap, right ear broken** straight across a layer at its root («una pieza muy delicada y habría que hacerla más robusta»). The cap prints top
down, so the ears stand up, 2.0 thick and 7.3 wide; the right one only takes the axle screw's tip, which pushes it aside if it comes in off centre
(inferred). Follows: ears thicker and wider at the root on both caps, a lead cone where the tip enters.
**b. pinion almost impossible to press on** (sanded, opened with screws, hammered). Same bore as coupon c10 (Ø3.2 in the CAD and in both plates'
toolpaths) but 6.05 long against 4.29 and 100 % infill against 15 %: longer and it cannot give (inferred). Follows: Ø3.3 (an M3 turns free in it in the
same solid parts) with a short Ø3.2 land. The pinion on the motor stays where it is.
**c. crank gears hard to push on their keys**, all four on: `fits.KEY` measured. The parts that work are not changed.
**d. two LR44 stacked: 11.0**, not 10.8. The springs cannot be measured (soldered) and were trimmed to go in the old holder, whose room for them is 1.8 in the model with
these cells. The new one had 3.3: a trimmed spring might not reach. It was cut to 2.0, then Morante: the old one «va muy justo con muelles y
pilas. Tengo que usar calzadores para meter las pilas». Follows: room 2.8, and the cells slide 1.1 into the springs before the step. A weak spring is pulled longer by hand.
**The train brakes, the motor is sound** (Morante, 2026-12-29, motor out of the train on the same cells, filmed): 87 rpm alone, 48 in the train (crank 38),
the train assembled **without grease**. On `n20.line` (stall about 62 N mm on the cells, sellers' figure) the train takes about 24 N mm at the motor
before any leg; walking asks 21.5 at its peak (check 21): together with the motor's own 8, about 54 of 62, margin 1.15 (estimate). In MuJoCo friction
0.35 -> 0.2 halved the train's peak (90 -> 43). **Greased with petroleum jelly (same day, same cells, filmed): 62 rpm
one way and 58 the other, steady**: the motor at 78 and 73 of its 87. The train now takes about 6-9 N mm, a third of what it took dry; with the
walk's peak about 38 of 62 N mm, margin 1.6 (same estimate, legs not tried). The train passes its bench test; next, the legs.
**Cell holder's tab** (review 2026-12-29): its stem was the next weakest part (about 1.5 times the broken ear); now 3.0 thick with a gusset under the tab.
**«legs guided while walking» failed (0.07 turns, leg 3 in its post) and it was the simulator, not the robot** (2026-12-29): with a contact as shallow as
0.03 mm, MuJoCo's native collision gave its normal the wrong way round at some steps, so the force pulled the leg into the post, before the motor. Half the time
step or a gentler landing did not cure it. On the final parts, chassis -5 to +5 g: native collision lost leg 3 in 6 of 7 runs, the older one (libccd) in none of
14 (time steps 0.25 and 0.125 ms, 1.13-1.14 turns). Fixed in robotics-harness 0.10.0 (`mjcf.CCD`).
Full check on the final parts with that fix: **PASS, 0 FAIL, 96 WARN**, nothing «not evaluated»; legs 3 and 7 leave their line by 10.2° and 10.3° (limit 10°,
accepted, judged at the first walk). The trap (posts 0.63 mm fatter a side) stops at 0.03 turns, as it must.

(8) Morante, 2026-12-29, whole robot (greased, no body): **it walks, straight and without stopping, on 6 LR44 in the new holder with its lid.** Crank speed from the
videos: 79 rpm on the external AAA holder, steady; 28-29 on the LR44 with one column not in contact; 38 falling to 32 in 17 s with it repaired (cells used: 1.42-1.55 V loose,
about 2.8 V in the holder). **Decided: «Me quedo con las lr44 como están ahora»** (offered: new cells and a 1 m walk, then a 2 x AAA box if they still sag). Follows: 6 LR44 in
2S3P stay, no AAA box; next, the electronics (switch, eyes, plug) and the body.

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

**Step state (2026-12-20: c15 + g5 printed and passed all 15 tests, [entry](../../build-log/5-final-assembly.md#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)):** coupons `c15-front`, `g5-guide`, `g5-stub` built (`cad/coupons`, check 0 FAIL); plate `print/coupons/coupons-c15-g5.3mf` 18.0 g, 58 min, support 0.08 g (stub and left cup without support, c15 base piece threshold 20°); pre-print review APPROVE (risk: the bridges over the stub's slot and the left cup's socket roof may sag a little; the tests show it); its kit sent with «imprime». `rounds.py ready`: only m14 FAILs (the reference views, a code behaviour the blind judge cannot see; unverified since r00, holds in `views.py`). Next: the new body and base, robot batch 2.

**Open.** Harness lessons (for step-close): (i) `rh rounds ready` took r00 (2026-11-23, a design that no longer
exists: before joint A + C and the leg guide) as the best round over r01 (the printed design, 0.65 vs 0.66, judge
noise) and said «run best», which would have restored November's source; rounds should be tied to the design they
scored (r00 moved to the private `archivo/rounds-robot-r00-2026-11-23`). (ii) `--owner-looks` turns every «visual» must
into the owner's word, also ones that are not looks (screw lengths, wire paths, walls). (iii) the coordinator asked for
p1 with no pictures and a stale judge score: p1 always comes with the current round's views and the walk viewer. (v) r01's score leaves j2 (check 16 seat: 0.002 mm³ ≤ 0.05) and g10 (keep-in) «pending» though the full check carries them, and marks j5, j6, j7, j11, m14 «failed» that the files verify (check 15 features 99-100 %, wire slots at x 0 vs bosses at ±8.57 r 4.2, checks 14/17 ok, Ø8.4 = 6.0 + 2 × 1.2, rib-root sections SF 147, views.py --reference); checked by hand 2026-12-20. s4 «at most 2 screw lengths» is superseded by Morante's decisions (M3×6 front screws 2026-12-18, M3×16 transfer axle). (iv) `verify.py` hard-codes the print orientations (`PRINT_ORIENT`, `_LEG_ORIENT`), so the batch-2 re-slice (2026-12-20: base @0,50,0, legs ∓130) left checks 6/19/20/21 on the old ones until synced by hand; the check should read them from the `"sliced"` plates, or fail when they differ. m14 as a code check; one WARN not traced: a sliver on the
body, 0.2 mm² section at (−40.2, −1.0), z 24.5–26.5; builds over the 60 s rule when cold (base 162 s, body 89 s); verify-result lists leg-3 × crank-4 «ok» at fit 0.18 against 0.25, to trace.

### 2026-11-28 notes


Pipeline step 10–11 (plates and pre-print review). Done on 2026-11-28 (commit `f523368` and the working tree after it):

- Mouth closed again: at S 1.0 `front_panel()`'s clip box was still the S 0.70 one and the panel came out empty; the
  box now follows the skin. New `cad_verify` check **14 closed** (`CLOSED` in `verify.py`: body + base over the mouth;
  seams under `COARSE` are not holes): FAILs on the open body, PASS now.
- Full check after it: **PASS, 0 FAIL, 92 WARN**, only with `--jobs 1` (the default second process does not finish:
  «retention, print … did not finish»).
- Coupons (`cad/coupons/`, 12): c1/c7 lying like the legs, c9 0.40/0.50/0.60, c11 body–base snap, c12 lid lips (retired 2026-12-27, never printed as v3; its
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

Last full `rh verify` (`verify-result.txt`, 2026-11-28, `--jobs 1`): **PASS, 0 FAIL, 88 WARN** (listed there).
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
