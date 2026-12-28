# train · plan

Generated from `plan.json` by `rh rounds validate`: edit the JSON, never this page.

**New Spider-Bot train, re-planned after its review: the N20's 8 T pinion drives idler 2 directly and goes in and out with the motor as one unit; four one-piece cranks with slid-on helical gears (module 1.4, 10/9 T, helix 40), three idlers on M3 screws, one spine with two caps; numbers from cad/train/probes/*.py on layout3d.py**

Level N2 · purpose: New gear train of the Spider-Bot, same envelope: the N20 drives idler 2 directly (no double gear), bigger teeth that cannot wedge, legs that come off without breaking a crank. Replaces the drive parts of cad/robot/drive.py (spine, cranks, idlers, pinion, journal cap, motor holder, motor clamp) and moves the unprinted cell holder's fixing (cad/robot/power.py). · pass: With no leg on, the assembled train turns by hand with a fingertip on a gear, 3 full crank turns each way, with no hard stretch and no sanding of shafts; then the motor turns it at 3 V in the air without a jerk; only then the legs go on

## Part list

| Part | Role | Why separate | g | Print orientation |
|---|---|---|---|---|
| base | the printed base, unchanged (shown because the unit screws to it) | already printed | 30.6 | already printed |
| spine | ground of the train: two 2.0 walls with four open-top journal slots, thrust rings, keel, and a tower on the +x wall (5.0 thick) with the bridge the motor holder and the cell holder screw to | one piece puts every axis in one print | 7.6 | keel down; support under the wall ends and the bridge, both open to the sides |
| crank-1 | one-piece crank: two pins, two webs, two journals and the gear's key; lies on a flat 1.9 under its axes, edges chamfered; 1 dots on the +x web | one piece so the hand force on a pin runs along the layers | 0.5 | lying on its flat, axes horizontal; no support |
| crank-2 | as crank-1; 2 dots on the +x web | one piece so the hand force on a pin runs along the layers | 0.5 | lying on its flat, axes horizontal; no support |
| crank-3 | as crank-1; 3 dots on the +x web | one piece so the hand force on a pin runs along the layers | 0.5 | lying on its flat, axes horizontal; no support |
| crank-4 | as crank-1; 4 dots on the +x web | one piece so the hand force on a pin runs along the layers | 0.5 | lying on its flat, axes horizontal; no support |
| crank-gear-1 | 10 T gear of crank 1 only, helical 40 deg; 1 dots on the hub, the side that faces +x | slid over the crank's end so that its teeth print upright | 0.7 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| crank-gear-2 | 10 T gear of crank 2 only, helical 40 deg; 2 dots on the hub, the side that faces +x | slid over the crank's end so that its teeth print upright | 0.7 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| crank-gear-3 | 10 T gear of crank 3 only, helical 40 deg; 3 dots on the hub, the side that faces +x | slid over the crank's end so that its teeth print upright | 0.7 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| crank-gear-4 | 10 T gear of crank 4 only, helical 40 deg; 4 dots on the hub, the side that faces +x | slid over the crank's end so that its teeth print upright | 0.7 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| idler-1 | 9 T idler, all three alike, opposite hand to the cranks | turns the other way | 0.6 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| idler-2 | 9 T idler, all three alike, opposite hand to the cranks | turns the other way | 0.6 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| idler-3 | 9 T idler, all three alike, opposite hand to the cranks | turns the other way | 0.6 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| pinion | 8 T pinion pressed on the motor shaft, over idler 2 | pressed on the shaft once the motor is in its holder: it keeps the motor in | 0.7 | gear teeth up on its 0.8 disc, axis vertical; no support, no tooth on the bed |
| front-cap | closes journal slots 1 and 2 with tongues, held by idler 1's screw | the cranks drop in from above | 1.2 | top face down; no support |
| rear-cap | closes journal slots 3 and 4, held by idler 3's screw; seat of the cell holder's foot | the cranks drop in from above | 1.3 | top face down; no support |
| motor-holder | square tube round the N20, lips behind it, flange with two feet on the -x wall; motor, holder and pinion go in and out as one unit | the motor unit comes off with 2 screws: legs 5 and 6 do not go on with it fitted | 3.5 | flange down, tube up; no support but two 1.2 lips |
| cell-holder | the 9 AG13 holder of power.py: same box, lid and switch; new foot and tab | designed, not printed | 9.0 | as modelled, floor down; support under the floor and the tab, open |
| axle-1 | M3 x 16 button head, idler 1 and front cap |  |  |  |
| axle-2 | M3 x 10 button head, idler 2 |  |  |  |
| axle-3 | M3 x 16 button head, idler 3 and rear cap |  |  |  |
| motor | N20 3 V 100 rpm |  |  |  |
| motor-screw-1 | M3 x 6 button head |  |  |  |
| motor-screw-2 | M3 x 6 button head |  |  |  |
| keel-1 | M3 x 5 socket head, as now |  |  |  |
| keel-2 | M3 x 5 socket head, as now |  |  |  |
| holder-screw | M3 x 6 button head |  |  |  |
| leg-ends | the eight printed legs and their posts, unchanged | already printed | 122 | already printed |
| body | the printed body, unchanged | already printed | 126.5 | already printed |

## Joint table

| Joint | Parts | Type | Held | Fit | In from | Apart by |
|---|---|---|---|---|---|---|
| spine-on-base | spine ↔ base | screwed | +x 2 keel screws · -x 2 keel screws · +y 2 keel screws · -y 2 keel screws · +z keel screw heads · -z keel on the base's bosses | fits.STEEL | +z fully forward (2.5 to 4.5), back at the end, crank pose 12 | 2 keel screws from below |
| journal-1 | crank-1 ↔ spine | turning | +x -x web on the wall · -x +x web on the wall · +y slot wall · -y slot wall · +z front-cap tongues · -z slot bottom | fits.TURN | +z | front-cap off, lift out |
| gear-1-on-key | crank-gear-1 ↔ crank-1 | slide on a key, crush ribs, 0.10 a side: proposed fits.KEY, assumed until k1 | +x spine wall · -x spine wall · +y key · -y key · +z key · -z key | fits.LOCATOR | +x, over the pin | slides back over the +x pin |
| journal-2 | crank-2 ↔ spine | turning | +x -x web on the wall · -x +x web on the wall · +y slot wall · -y slot wall · +z front-cap tongues · -z slot bottom | fits.TURN | +z | front-cap off, lift out |
| gear-2-on-key | crank-gear-2 ↔ crank-2 | slide on a key, crush ribs, 0.10 a side: proposed fits.KEY, assumed until k1 | +x spine wall · -x spine wall · +y key · -y key · +z key · -z key | fits.LOCATOR | +x, over the pin | slides back over the +x pin |
| journal-3 | crank-3 ↔ spine | turning | +x -x web on the wall · -x +x web on the wall · +y slot wall · -y slot wall · +z rear-cap tongues · -z slot bottom | fits.TURN | +z | rear-cap off, lift out |
| gear-3-on-key | crank-gear-3 ↔ crank-3 | slide on a key, crush ribs, 0.10 a side: proposed fits.KEY, assumed until k1 | +x spine wall · -x spine wall · +y key · -y key · +z key · -z key | fits.LOCATOR | +x, over the pin | slides back over the +x pin |
| journal-4 | crank-4 ↔ spine | turning | +x -x web on the wall · -x +x web on the wall · +y slot wall · -y slot wall · +z rear-cap tongues · -z slot bottom | fits.TURN | +z | rear-cap off, lift out |
| gear-4-on-key | crank-gear-4 ↔ crank-4 | slide on a key, crush ribs, 0.10 a side: proposed fits.KEY, assumed until k1 | +x spine wall · -x spine wall · +y key · -y key · +z key · -z key | fits.LOCATOR | +x, over the pin | slides back over the +x pin |
| idler-1-on-screw | idler-1 ↔ axle-1 | turning on a steel screw | +x spine wall · -x spine wall · +y screw shank · -y screw shank · +z screw shank · -z screw shank | fits.STEEL | +z, then the screw along +x | screw out, lift out |
| idler-2-on-screw | idler-2 ↔ axle-2 | turning on a steel screw | +x spine wall · -x spine wall · +y screw shank · -y screw shank · +z screw shank · -z screw shank | fits.STEEL | +z, then the screw along +x | screw out, lift out |
| idler-3-on-screw | idler-3 ↔ axle-3 | turning on a steel screw | +x spine wall · -x spine wall · +y screw shank · -y screw shank · +z screw shank · -z screw shank | fits.STEEL | +z, then the screw along +x | screw out, lift out |
| axle-2-in-spine | axle-2 ↔ spine | screwed | +x head on the -x wall · -x thread in the -x wall · +y both walls · -y both walls · +z both walls · -z both walls | fits.STEEL | -x | 2 mm hex key |
| front-cap-on-spine | front-cap ↔ spine | tongues and screw | +x rails and lugs outside the walls · -x rails and lugs outside the walls · +y tongues in slots 1, 2 · -y tongues in slots 1, 2 · +z axle-1 through both lugs · -z rails on the wall tops | fits.TONGUE_SHORT | +z | axle-1 out, lift |
| rear-cap-on-spine | rear-cap ↔ spine | tongues and screw | +x rails and lugs outside the walls · -x rails and lugs outside the walls · +y tongues in slots 3, 4 · -y tongues in slots 3, 4 · +z axle-3 through both lugs · -z rails on the wall tops | fits.TONGUE_SHORT | +z | axle-3 out, lift |
| pinion-on-shaft | pinion ↔ motor | pressed on the D shaft | +x press; ring on the +x wall · -x press · +y shaft · -y shaft · +z shaft · -z shaft | fits.DSHAFT | +x, on the bench, motor in its holder | pulled off the shaft |
| shaft-in-wall | motor ↔ spine | shaft end turning in the +x wall | +x pinion ring on the +x wall · -x motor holder's lips · +y bearing, holder · -y bearing, holder · +z bearing, holder · -z bearing, holder | fits.STEEL | -x, with the motor unit | motor unit off |
| motor-in-holder | motor ↔ motor-holder | seated | +x pinion ring on the +x wall · -x lips · +y tube wall · -y tube wall · +z tube wall · -z tube wall | fits.MOTOR_SEAT | +x, through the flange, on the bench | pinion off, slide out |
| motor-holder-on-spine | motor-holder ↔ spine | screwed | +x flange on the bridge, feet on the -x wall · -x 2 M3 x 6 heads · +y 2 M3 x 6 · -y 2 M3 x 6 · +z 2 M3 x 6 · -z 2 M3 x 6 | fits.STEEL | from above 14 out, then +x | 2 screws |
| holder-on-bridge | cell-holder ↔ spine | screwed | +x screw; foot rib in the rear cap's groove · -x screw; foot rib in the rear cap's groove · +y screw · -y screw · +z screw head · -z tab on the bridge, foot on the rear cap | fits.STEEL | +z | 1 screw from above, body off |
| holder-foot | cell-holder ↔ rear-cap | rib in a groove | +x groove · -x groove · +y holder-screw · -y holder-screw · +z holder-screw · -z foot on the cap | fits.LOCATOR | +z | lifts out |
| legs-on-pins | leg-ends ↔ crank-1 | snap bead in a ramped groove (each leg on its own crank) | +x bead on the groove's 20 deg side · -x groove's inner side · +y pin · -y pin · +z pin · -z pin | fits.SNAP_PIN | along the pin | pulled along the pin, 0.05 a side of stretch |
| body-on-base | body ↔ base | hooks and tab, unchanged | +x pins · -x pins · +y pins · -y pins · +z hooks, tab, 2 front screws · -z three seats | fits.PRESS | joint.way_on_path() | as now |

## Assembly sequence

| Step | Part | From | Hand or tool | Already in | How you know |
|---|---|---|---|---|---|
| 1 | base | None | hand |  | aside until TEST 2 is passed |
| 2 | spine | table | hand | nothing | keel down, tower on the right |
| 3 | crank-1 | table | hand | nothing | 1 dots, dotted end to the right |
| 4 | crank-gear-1 | +x, over the pin | fingers | crank-1 | 1 dots on the gear and on the crank, same side; snug on the key; then into slot 1, pins one above the other |
| 5 | crank-2 | table | hand | nothing | 2 dots, dotted end to the right |
| 6 | crank-gear-2 | +x, over the pin | fingers | crank-2 | 2 dots on the gear and on the crank, same side; snug on the key; then into slot 2, pins one above the other, from the front under the bridge |
| 7 | crank-3 | table | hand | nothing | 3 dots, dotted end to the right |
| 8 | crank-gear-3 | +x, over the pin | fingers | crank-3 | 3 dots on the gear and on the crank, same side; snug on the key; then into slot 3, pins one above the other, from behind under the bridge |
| 9 | crank-4 | table | hand | nothing | 4 dots, dotted end to the right |
| 10 | crank-gear-4 | +x, over the pin | fingers | crank-4 | 4 dots on the gear and on the crank, same side; snug on the key; then into slot 4, pins one above the other |
| 11 | idler-2 | -y, then down between the walls | fingers | cranks 2 and 3, pins level | pins of cranks 2 and 3 still level: 2 to the back, 3 to the front |
| 12 | axle-2 | -x | 2 mm hex key | idler-2 | idler 2 spins on it |
| 13 | idler-1 | +z | fingers | its two cranks, pins level | pins still level |
| 14 | front-cap | +z | fingers | idler-1 | rails down on the wall tops |
| 15 | axle-1 | -x | 2 mm hex key | front-cap | head touches, no more |
| 16 | idler-3 | +z | fingers | its two cranks, pins level | pins still level |
| 17 | rear-cap | +z | fingers | idler-3 | rails down on the wall tops |
| 18 | axle-3 | -x | 2 mm hex key | rear-cap | head touches, no more; PHASE CHECK: crank 1's right pin level to the front, then 3 to the front, 2 and 4 to the back, all four level (one tooth wrong puts a pin 2 mm out); TEST 1: 3 turns each way with a fingertip, also with the gears pushed to either side |
| 19 | motor-holder | table | hand | nothing | flange towards the shaft |
| 20 | motor | +x, into its holder, on the bench | hand | motor-holder | leads out behind, can against the lips |
| 21 | pinion | +x, pressed on the shaft | hand, a finger on the can | motor in its holder | gap of a sheet of card to the gearbox; the motor no longer slides out |
| 22 | motor-screw-1 | -x | 2 mm hex key | the motor unit on the train: from above, then in, crank 1 turned a little until the teeth enter | feet flat on the wall |
| 23 | motor-screw-2 | -x | 2 mm hex key | the motor unit on the train: from above, then in, crank 1 turned a little until the teeth enter | feet flat on the wall; TEST 2: 3 V in the air, no jerk; then the 2 screws out and the motor unit off, pinion with it |
| 24 | keel-1 | -z | 2.5 mm hex key | the train in the base at pose 12: down fully forward, then back | snug, train still turns by hand |
| 25 | keel-2 | -z | 2.5 mm hex key | the train in the base at pose 12: down fully forward, then back | snug, train still turns by hand |
| 26 | leg-ends | along each pin | hand | train in the base, motor off | each bead clicks; posts as now; then the motor unit back at pose 12 (3.7 to spare) with its 2 screws |
| 27 | cell-holder | +z | hand | motor unit back | foot rib in the groove, tab on the bridge; the lid opens with the holder in place |
| 28 | holder-screw | +z | 2 mm hex key | cell-holder | head on the tab |
| 29 | body | joint.way_on_path() | hand | everything | as now; clears the train by 1.5 or more on the way and on its seat |

## Alternatives

- **(a) teeth**: m 1.25 11/9 T spur (the brief) / m 1.4 10/9 T, 22.5 deg, helix 35 / m 1.4 10/9 T, 22.5 deg, helix 40 / m 1.5 9/9 T, 25 deg, helix 35 → **m 1.4 10/9 T, 22.5 deg, helix 40, pinion 8 T**, with every play, the key, the skew and teeth 0.05 fatter it keeps 0.14 free and contact 1.14 (1.04 with the axial play); helix 35 left 0.02 and 0.98 (wedge.py, teeth_final2.py); spur forms stay under 1; 8 T on the motor keeps the torque over today's with friction 0.3 (x 1.06, mesh_strength.py), 9 T did not (x 0.97)
- **(b) crank with good teeth**: one piece printed lying, as now / one piece standing / crank in two halves screwed through the gear / one-piece crank on a flat + gear slid over its end → **one-piece crank on a flat + gear slid over its end**, standing puts layers across the pins; two halves need a joint in a 4.3 journal; the pin and web pass through the gear's slot-shaped bore (gap 0.05 on the path, probes/paths.py)
- **(c) leg off its pin**: pin unscrews / plain pin, no groove / same bead, groove with a 20 deg side, neck 3.6 / same bead, groove with a 20 deg side, neck 3.3 → **same bead, groove with a 20 deg side, neck 3.3**, with 3.6 the bead rode on the neck; with 3.3 every leg keeps today's 0.25 to its crank over the 24 poses; the neck breaks at 28 N at the tip, 18 now
- **(d) motor**: motor-u and clamp as now / motor slid into the spine, pinion left between the walls / motor, holder and pinion as one unit, 2 M3 x 6 → **motor, holder and pinion as one unit, 2 M3 x 6**, the pinion is never loose, TEST 1 runs without it, and the unit goes in from above with all legs on at any pose (2.6 to 3.7, paths.py)
- **(e) cell holder**: tab on an ear by crank 3 / two screws from below / tab over the bridge + foot rib on the rear cap → **tab over the bridge + foot rib on the rear cap**, the ear blocks slot 3, the screws from below have no room for a key over crank 4
- **(f) keel screw under crank 3**: move the screws / blind pilot / through pilot, same M3 x 5 → **through pilot, same M3 x 5**, the base stays; crank 3's gear passes 1.11 from the screw (clear.py)
- **(g) idler screws**: M3 x 10 for the three / M3 x 16 for 1 and 3, M3 x 10 for 2 → **M3 x 16 for 1 and 3, M3 x 10 for 2**, M3 x 16 reaches both lugs of each cap; heads clear every leg by more than 1.5 (clear.py)
- **journal slots**: open below with a keel bar / open above with two caps → **open above with two caps**, a bar below has no room for a screw outside the gears; the caps' tongues are straight under their bars
- **idler side gap**: 0.45 (fits.GEAR_THRUST_IDLER) / 0.25 (fits.GEAR_THRUST_CRANK) → **0.25 (fits.GEAR_THRUST_CRANK)**, 0.45 costs 0.4 of tooth overlap; k1 proves it with the gears pushed to either side
- **helix thrust**: whole disc faces on the walls / rings: r 3.6 on idlers and pinion, r 4.9 round the crank's key → **rings: r 3.6 on idlers and pinion, r 4.9 round the crank's key**, on the wall towards a disc, on the hub at the other side; walking forward the pinion's thrust goes into the gearbox and an idler's two thrusts cancel
- **leg for k1**: take one off the old cranks (breaks the crank) / a whole leg printed alone, about 15 g and 50 min / leg 1's own end cut 32 mm out → **leg 1's own end cut 32 mm out**, same tube, bead, slit and print orientation as the real leg, 1.2 g, on the k1 plate

## Acceptance

| Id | Item | How | Check | Priority |
|---|---|---|---|---|
| m1 | the printed legs, leg posts, body and base stay as they are (red and blue parts are not reprinted): crank centres, crank pins' place, throw and phases, keel seats and the legs' motion unchanged | verify | motion | must |
| m2 | no gear pair wedges at the worst case together: both axes' full play towards each other, teeth printed fatter (state the value and its source) and centre error; and none loses contact with the play the other way (contact ratio stays above 1) | verify | gears | must |
| m3 | every moving part clears every fixed part by more than the sum of the plays of its joints, not by MIN_GAP only (cranks 1-3 passed 0.20 from motor-u with 0.25 of journal play) | verify | motion | must |
| m4 | no support and no bed face on gear teeth, the cranks' included (now printed lying down, support under the teeth) | verify | print | must |
| m5 | a leg goes on and comes off its crank by hand without breaking the crank or the leg, at least 5 times | print |  | must |
| m6 | the motor drives the train without the double gear (Morante, 2026-12-28); the motor held in all 6 directions, its shaft or pinion supported so that it cannot tilt | verify | retention | must |
| m7 | the train is assembled and tried by hand on the bench as one unit, motor out, before any leg goes on; every part comes apart again with a hex key | verify | assembly | must |
| m8 | crank torque at 3 V not below today's; stalled teeth checked on the holder's cells (n20.line) | verify | strength | must |
| m9 | the cell holder (9 AG13, designed and not printed) keeps its size, lid and switch; only its fixing and place may change | verify | motion | must |
| k1 | coupon k1, before anything else is printed: the front half of the real train (spine cut after slot 2, cranks 1 and 2 with their gears, idler 1, front cap, M3 x 16), the pinion on the real N20 shaft and leg 1's end. Pass: unsanded, 3 turns each way with a fingertip, also with the gears pushed to either side; the pinion pressed on by hand and fast; tooth thickness read with the caliper (0.05 a flank assumed); then the leg end on and off a pin 5 times | print |  | must |
| p1 | With no leg on, the assembled train turns by hand with a fingertip on a gear, 3 full crank turns each way, with no hard stretch and no sanding of shafts; then the motor turns it at 3 V in the air without a jerk; only then the legs go on | owner |  | must |
| n1 | not: cranks meshing each other (neighbours would turn opposite ways and the robot does not walk) | verify | gears | must |
| n2 | not: tests that ask to take the legs off the present cranks: they do not come off without breaking | visual |  | must |

## Diagram

<img src="images/plan-steps.png" alt="Plan diagram">
