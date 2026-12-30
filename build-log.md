# Spider-Bot · Build log

The story of the build, step by step, so that anyone can follow it and repeat it. Every entry opens with an
**In short** box: read only those and you have the whole story. Entries are grouped by topic, oldest first; what is left
to do and a glossary are at the end.

<table>
<tr>
<td width="50%"><img src="cad/carcass-jenscolt/images/jenscolt-photo-1.jpg" alt="Spidey-Bot by jenscolt, three-quarter view"></td>
<td width="50%"><img src="cad/carcass-jenscolt/images/jenscolt-photo-2.jpg" alt="Spidey-Bot by jenscolt, eyes lit"></td>
</tr>
<tr>
<td colspan="2"><em>The goal. <a href="https://www.thingiverse.com/thing:5196618">Spidey-Bot by jenscolt</a>, the static
display model this replica starts from (photos: jenscolt, CC BY-NC-SA). Ours keeps its look, and adds legs that
walk, driven by one motor, and lit eyes.</em></td>
</tr>
</table>

## Contents

1. **[Workshop](build-log/1-workshop.md#workshop)**: getting the printer ready.
   - [Printer calibration](build-log/1-workshop.md#printer-calibration) · 2026-10 · ✅ done
   - [First print: purge waste bin](build-log/1-workshop.md#first-print-purge-waste-bin) · 2026-11-09 · ✅ done
2. **[Carcass](build-log/2-carcass.md#carcass)**: the robot's outer shell, and what has to fit inside it.
   - [Carcass base model](build-log/2-carcass.md#carcass-base-model) · 2026-11-08 · ✅ done
   - [Motor, battery holder and print scale](build-log/2-carcass.md#motor-battery-holder-and-print-scale) · 2026-11-09 · ↩️ 120 %, replaced by S 1.0
   - [Mesh repair](build-log/2-carcass.md#mesh-repair) · 2026-11-09 · ✅ done
3. **[Legs and drive](build-log/3-legs-and-drive.md#legs-and-drive)**: how one motor moves eight legs.
   - [Leg simulator and comparison](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) · 2026-11-09 · ✅ toy leg chosen
   - [Toy leg in 3D](build-log/3-legs-and-drive.md#toy-leg-in-3d) · 2026-11-09 · ✅ lateral axle
   - [Toy leg on one crankshaft](build-log/3-legs-and-drive.md#toy-leg-on-one-crankshaft) · 2026-11-09 · ↩️ reversed
   - [Crankshaft against real parts](build-log/3-legs-and-drive.md#crankshaft-against-real-parts) · 2026-11-09 · ❌ ruled out
   - [Two side crankshafts](build-log/3-legs-and-drive.md#two-side-crankshafts) · 2026-11-09 · ❌ ruled out
   - [Four lateral crankshafts](build-log/3-legs-and-drive.md#four-lateral-crankshafts) · 2026-11-09 · ✅ chosen
   - [Legs and drive in CAD](build-log/3-legs-and-drive.md#legs-and-drive-in-cad) · 2026-11-10 · ✅ done
   - [Onshape assembly](build-log/3-legs-and-drive.md#onshape-assembly) · 2026-11-10 · ✅ done
   - [Clearance test and test leg print plate](build-log/3-legs-and-drive.md#clearance-test-and-test-leg-print-plate) · 2026-11-10 · ✅ printed
   - [Test leg: first assembly and clearance result](build-log/3-legs-and-drive.md#test-leg-first-assembly-and-clearance-result) · 2026-11-11 · ✅ v2 designed
   - [Test leg v2: turning by hand](build-log/3-legs-and-drive.md#test-leg-v2-turning-by-hand) · 2026-11-11 · ✅ the leg turns
   - [Base v1 in CAD](build-log/3-legs-and-drive.md#base-v1-in-cad) · 2026-11-11 · ✅ printed
   - [Gear train test](build-log/3-legs-and-drive.md#gear-train-test) · 2026-11-11 · ✅ faults found
   - [Gear train v2 in CAD](build-log/3-legs-and-drive.md#gear-train-v2-in-cad) · 2026-11-11 · ✅ printed
   - [Gear train test v2: the cap](build-log/3-legs-and-drive.md#gear-train-test-v2-the-cap) · 2026-11-12 · ✅ the train turns
   - [Base v1: print and first fitting](build-log/3-legs-and-drive.md#base-v1-print-and-first-fitting) · 2026-11-13 · ✅ faults found
   - [Whole robot first: motor sizing and chassis plan](build-log/3-legs-and-drive.md#whole-robot-first-motor-sizing-and-chassis-plan) · 2026-11-14 · ✅ plan approved
   - [Chassis Part A: master model and drive module](build-log/3-legs-and-drive.md#chassis-part-a-master-model-and-drive-module) · 2026-11-15 · ✅ modelled
   - [Chassis Part B1, Part C check and the friction clutch](build-log/3-legs-and-drive.md#chassis-part-b1-part-c-check-and-the-friction-clutch) · 2026-11-16 · ✅ modelled
   - [Chassis Part D: the weight review](build-log/3-legs-and-drive.md#chassis-part-d-the-weight-review) · 2026-11-17 · ✅ 459 g
   - [Chassis Part B2: the looks parts](build-log/3-legs-and-drive.md#chassis-part-b2-the-looks-parts) · 2026-11-17 · ↩️ replaced by Looks first
   - [Chassis Part E: the looks pass, planned and paused](build-log/3-legs-and-drive.md#chassis-part-e-the-looks-pass-planned-and-paused) · 2026-11-17 · ↩️ replaced by Looks first
   - [Legs v2: three plan rounds, paused](build-log/3-legs-and-drive.md#legs-v2-three-plan-rounds-paused) · 2026-11-17 · ↩️ replaced by Looks first
4. **[Looks first](build-log/4-looks-first.md#looks-first)**: the second design, from the toy's looks inwards.
   - [Redesign: looks first](build-log/4-looks-first.md#redesign-looks-first) · 2026-11-17 · ✅ done
   - [N0 mock-up: the looks robot in simple shapes](build-log/4-looks-first.md#n0-mock-up-the-looks-robot-in-simple-shapes) · 2026-11-18 · ✅ look approved
   - [N1 form: the real looking parts as light meshes](build-log/4-looks-first.md#n1-form-the-real-looking-parts-as-light-meshes) · 2026-11-19 · ✅ look approved
   - [N2 rev 5: the inside does not fit at 65 %](build-log/4-looks-first.md#n2-rev-5-the-inside-does-not-fit-at-65-) · 2026-11-19 · ↩️ restarted from scratch
   - [Meshes become parameters](build-log/4-looks-first.md#meshes-become-parameters) · 2026-11-20 · ✅ parts converted
   - [Only the parametric parts measure](build-log/4-looks-first.md#only-the-parametric-parts-measure) · 2026-11-20 · ✅ done
   - [N2 round r00: the inside and the leg hold](build-log/4-looks-first.md#n2-round-r00-the-inside-and-the-leg-hold) · 2026-11-23 · ✅ done
   - [Fast shells: clearances designed, not computed](build-log/4-looks-first.md#fast-shells-clearances-designed-not-computed) · 2026-11-23 · ✅ under 40 s
   - [Front sensor removed, mouth closed](build-log/4-looks-first.md#front-sensor-removed-mouth-closed) · 2026-11-24 · ✅ done
   - [Print plates by colour](build-log/4-looks-first.md#print-plates-by-colour) · 2026-11-24 · ✅ plates made
   - [Batch 1 result: the mechanism is not printable at this size](build-log/4-looks-first.md#batch-1-result-the-mechanism-is-not-printable-at-this-size) · 2026-11-24 · ❌ not printable
   - [Top-down redesign, phase 1: size S 1.0](build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) · 2026-11-26 · ✅ S 1.0 chosen
   - [Top-down redesign, phase 2: the whole mechanism turns at S 1.0](build-log/4-looks-first.md#top-down-redesign-phase-2-the-whole-mechanism-turns-at-s-10) · 2026-11-26 · ✅ it turns
   - [Top-down redesign, phase 3: simplify, and the leg joint](build-log/4-looks-first.md#top-down-redesign-phase-3-simplify-and-the-leg-joint) · 2026-11-28 · ✅ design passes
   - [Pre-print review: spine stubs, a dropped snap and the kit](build-log/4-looks-first.md#pre-print-review-spine-stubs-a-dropped-snap-and-the-kit) · 2026-11-28 · ✅ printed
   - [Motor change: N10 07 to GA12-N20 3 V 100:1](build-log/4-looks-first.md#motor-change-n10-07-to-ga12-n20-3-v-1001) · 2026-12-01 · ✅ done
   - [Where to buy: AliExpress dropped, EU shops only](build-log/4-looks-first.md#where-to-buy-aliexpress-dropped-eu-shops-only) · 2026-12-03 · ✅ bought
   - [Coupons batch 1: results and the motor](build-log/4-looks-first.md#coupons-batch-1-results-and-the-motor) · 2026-12-10 · ✅ leg snap failed, the rest set
   - [Coupons batch 2 results](build-log/4-looks-first.md#coupons-batch-2-results) · 2026-12-10 · ✅ leg snap set
5. **[Final assembly](build-log/5-final-assembly.md#final-assembly)**: the robot printed and put together, after the coupons.
   - [Robot batch 1: the train jams until it is sanded](build-log/5-final-assembly.md#robot-batch-1-the-train-jams-until-it-is-sanded) · 2026-12-13 · ✅ works after sanding
   - [Robot batch 1b: body and legs on the base](build-log/5-final-assembly.md#robot-batch-1b-body-and-legs-on-the-base) · 2026-12-15 · ❌ body rocks, legs spin
   - [Coupon c14: the body-base joint](build-log/5-final-assembly.md#coupon-c14-the-body-base-joint) · 2026-12-16 · ❌ too weak at the front
   - [Process: lessons from a physics-verified robot](build-log/5-final-assembly.md#process-lessons-from-a-physics-verified-robot) · 2026-12-18 · ✅ walks in simulation
   - [Coupons c15 and g5: the joint front and the leg guide](build-log/5-final-assembly.md#coupons-c15-and-g5-the-joint-front-and-the-leg-guide) · 2026-12-20 · ✅ all 15 tests pass
   - [The jam, the new drive train and the whole robot closed](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) · 2026-12-30 · 🔄 stops on the floor
6. **[Open items](#open-items)**: everything still to do.
7. **[Glossary](#glossary)**: the terms used in the entries.

Status: ✅ done · 🔄 in progress · ❌ ruled out · ↩️ reversed by a later entry.

## Open items

Everything still to do on the build. Each row links to the entry where it came up; a finished item's row is removed.

| Pending | Came up in | Phase |
|---|---|---|
| Walk 1 m on the floor, closed and complete (closes phase 5) | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) | 5 |
| Try SR44W / 357 cells; if they fall short, three AAA inside in place of the LR44 holder | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) | 5 |
| Next body: try the wider switch opening with a finger; look that the bridge over its pocket has not sagged and the switch does not creep inwards. It is also lighter (51.6 g, was 68.8): press its roof with a thumb and look at the dome near the crown | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) | 5 |
| Judge the play of legs 3 and 7 at the first walk of the closed robot (simulated: 10.2° and 10.3°, limit 10°) | [Physics-verified robot](build-log/5-final-assembly.md#process-lessons-from-a-physics-verified-robot) | 5 |
| Measure the walking speed on the floor against the simulated 32.6 mm/s | [Physics-verified robot](build-log/5-final-assembly.md#process-lessons-from-a-physics-verified-robot) | 5 |
| Coupons for the parts that bend across the print layers: legs 2, 3, 6, 7 and the body's snap fingers | [Physics-verified robot](build-log/5-final-assembly.md#process-lessons-from-a-physics-verified-robot) | 5 |
| Screw seats printed on the bed came out filled with support on coupon c5: check the ones not reported | [Coupons batch 2](build-log/4-looks-first.md#coupons-batch-2-results) | 5 |
| Measure how much wider the first layer prints (`fits.FIRST_LAYER`, still assumed) | [Robot batch 1](build-log/5-final-assembly.md#robot-batch-1-the-train-jams-until-it-is-sanded) | 5 |
| Measure battery life | [Motor, battery holder…](build-log/2-carcass.md#motor-battery-holder-and-print-scale) | 4 |
| Body: the curved top panels and the chin grille, if Morante wants them | [Meshes become parameters](build-log/4-looks-first.md#meshes-become-parameters) | 3 |
| Calibrate X-Y hole and contour compensation; save the settings as a Bambu Studio preset | [Standard settings](print/README.md#standard-settings) | 2 |

[↑ Contents](#contents)

## Glossary

Terms used in the entries, in the order they first appear, with a link to that entry.

| Term | Meaning | First in |
|---|---|---|
| **STL / STEP** | 3D file formats: STL is a triangle mesh (for printing), STEP is exact geometry (for CAD). | [Carcass base model](build-log/2-carcass.md#carcass-base-model) |
| **Bambu Studio** | The printer's slicer: it turns a 3D model into printer instructions. | [Carcass base model](build-log/2-carcass.md#carcass-base-model) |
| **Clearance** | Free space left around a part: how much bigger a hole or a space is than the part in it. | [Motor, battery holder…](build-log/2-carcass.md#motor-battery-holder-and-print-scale) |
| **Watertight (manifold)** | A mesh with no holes or loose edges, which slicers and CAD tools need. | [Mesh repair](build-log/2-carcass.md#mesh-repair) |
| **Crank** | An arm fixed to a turning shaft; its far end goes round in a circle. | [Leg simulator…](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) |
| **Crank pin** | The pin (here a small ball) at the end of the crank, where the leg is attached. | [Leg simulator…](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) |
| **Stride** | How far the robot moves forward per half turn of the crank. | [Leg simulator…](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) |
| **Bob** | How much the body goes up and down while walking. | [Leg simulator…](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) |
| **Gait groups** | The legs move in two groups of four (left 1 and 3 + right 2 and 4, and the other four), half a turn apart. | [Leg simulator…](build-log/3-legs-and-drive.md#leg-simulator-and-comparison) |
| **Crankshaft** | One shaft with one or more cranks on it, so one motor turns them all. | [Toy leg on one crankshaft](build-log/3-legs-and-drive.md#toy-leg-on-one-crankshaft) |
| **Idler** | A gear between two others, so they turn the same way. | [Four lateral crankshafts](build-log/3-legs-and-drive.md#four-lateral-crankshafts) |
| **build123d** | A Python library for CAD: parts are written as code. | [Legs and drive in CAD](build-log/3-legs-and-drive.md#legs-and-drive-in-cad) |
| **Journal** | The round part of a shaft that turns inside a hole (its bearing). | [Legs and drive in CAD](build-log/3-legs-and-drive.md#legs-and-drive-in-cad) |
| **Fork (pivot)** | The small block on the body's edge that the leg passes through. It swivels, and the leg tilts in it. | [Legs and drive in CAD](build-log/3-legs-and-drive.md#legs-and-drive-in-cad) |
| **Onshape** | CAD in the browser, used to assemble the parts and animate them. | [Onshape assembly](build-log/3-legs-and-drive.md#onshape-assembly) |
| **Band** | The ring added between the base and the body, 18.7 mm tall, that holds the forks' upper screws. | [Base v1 in CAD](build-log/3-legs-and-drive.md#base-v1-in-cad) |
| **Backlash** | The small play between meshing teeth. Without it, printed gears bind. | [Gear train test](build-log/3-legs-and-drive.md#gear-train-test) |
| **Keel** | A narrow ridge under the bowl that covers the gears where they go lower than the bowl. | [Base v1 in CAD](build-log/3-legs-and-drive.md#base-v1-in-cad) |
| **Keeper** | A cover that holds the crankshaft down in its slots. | [Test leg…](build-log/3-legs-and-drive.md#test-leg-first-assembly-and-clearance-result) |
| **Margin (motor)** | How many times the motor's stall torque exceeds the worst torque it has to give; 3 or more here. | [Whole robot first…](build-log/3-legs-and-drive.md#whole-robot-first-motor-sizing-and-chassis-plan) |
| **Pinion** | The small gear on the motor's shaft. | [Whole robot first…](build-log/3-legs-and-drive.md#whole-robot-first-motor-sizing-and-chassis-plan) |
| **Coupon** | A small test piece cut from a part's design, printed to test one fit before the whole part. | [Whole robot first…](build-log/3-legs-and-drive.md#whole-robot-first-motor-sizing-and-chassis-plan) |
| **Master model** | One file with the robot's reference heights, the joints between its designs and the sizes of the bought parts; every design takes its shared numbers from it. | [Chassis Part A](build-log/3-legs-and-drive.md#chassis-part-a-master-model-and-drive-module) |
| **Drive module** | The gearbox that carries the crankshafts, the idlers and the motor, assembled on the bench and screwed into the chassis as one piece. | [Chassis Part A](build-log/3-legs-and-drive.md#chassis-part-a-master-model-and-drive-module) |
| **D-shaft** | A motor shaft with one flat side, so a part pressed on it cannot turn. | [Chassis Part A](build-log/3-legs-and-drive.md#chassis-part-a-master-model-and-drive-module) |
| **Friction clutch** | A joint that transmits torque by friction and slips when the torque is too high, so a jam cannot break a gear. | [Part B1 and the clutch](build-log/3-legs-and-drive.md#chassis-part-b1-part-c-check-and-the-friction-clutch) |
| **Wave washer** | A thin steel ring bent in waves, used as a spring that presses with a steady force. | [Part B1 and the clutch](build-log/3-legs-and-drive.md#chassis-part-b1-part-c-check-and-the-friction-clutch) |
| **Shim** | A very thin flat washer added or taken away to set a gap or a spring's force. | [Part B1 and the clutch](build-log/3-legs-and-drive.md#chassis-part-b1-part-c-check-and-the-friction-clutch) |
| **Mock-up (N0)** | The whole robot drawn and checked in simple shapes (tubes and boxes), so a change costs seconds. | [N0 mock-up](build-log/4-looks-first.md#n0-mock-up-the-looks-robot-in-simple-shapes) |
| **N1 form** | The real looking parts (body, base, eyes, legs) as light meshes of at most 25k triangles, checked over 24 crank poses. | [N1 form](build-log/4-looks-first.md#n1-form-the-real-looking-parts-as-light-meshes) |
| **Window** | The opening cut in the body and base where a leg root passes, sized by the root's swing over a turn. | [N1 form](build-log/4-looks-first.md#n1-form-the-real-looking-parts-as-light-meshes) |
| **Spine and sections** | A part's skin described by a curve of 5 points (spine) and a few cross-sections along it; changing the spine bends the part. | [Meshes become parameters](build-log/4-looks-first.md#meshes-become-parameters) |
| **Fidelity (p95, max)** | How far a rebuild's surface is from its reference, both ways: 95 % of points within p95, the max on the 99.9th percentile. | [Meshes become parameters](build-log/4-looks-first.md#meshes-become-parameters) |
| **Seat** | A flat face of one part that rests on a flat face of another, so the pair cannot rock. | [Robot batch 1b](build-log/5-final-assembly.md#robot-batch-1b-body-and-legs-on-the-base) |
| **Leg post** | A printed post, screwed from below into the base, that a leg slides on so it cannot spin about its crank pin. | [Robot batch 1b](build-log/5-final-assembly.md#robot-batch-1b-body-and-legs-on-the-base) |
| **LR44 (AG13)** | A 1.5 V alkaline button cell; the robot's six give 3 V. | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) |
| **Helical gear** | A gear with slanted teeth: they engage gradually, one after another. | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) |
| **SR44W (357)** | A 1.55 V silver-oxide button cell of the LR44's size, made for higher current. | [New train](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed) |

[↑ Contents](#contents)
