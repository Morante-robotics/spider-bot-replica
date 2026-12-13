# Design review, pre-print gate (2026-11-28, second pass)

**Verdict: APPROVE.**

Closed from the first pass (CHANGES, 3 items):
1. `print/README.md` base-support sentence: support fills the two finger slots and the back pocket (cleaning step); 33 % accepted.
2. `verify-result.txt` (14:07) is newer than every printed-part STL in `out/` (13:52-13:56); first line PASS, 0 failures, 88 warnings. Only `robot-view`, `reference`, `jenscolt-assembled` (views, not printed) are newer.
3. `datasheet.md` section 0 no longer mentions open FAILs; it holds the review line and both decisions.
Kit `kits/02-s1-coupons-and-plates/kit.html`: cleaning step for the base, c11 first, spine handling note present. `rounds.py ready ... --coupons` prints PASS (HAND items left to Morante).

WARN classes let pass (88 in `verify-result.txt`):
- Assumed fits (DSHAFT, MOTOR_SEAT, PRESS): their coupons (c2, c10, c11) are in this print; c2/c10 wait for the motor (N20 since 2026-12-01).
- Thin print features (spine slot-wall tops 8.9-9.9 mm2, spine stubs 59 % of the pin hole): old, trimmed to the printable minimum, kit says handle with care.
- Support over the part itself in the base: the snap ribs and catch faces are clear; the support sits in the finger slots and the back pocket, cleanable with tweezers.
- Overhang/bridge listings on crank pins and legs: printed lying down; the kit says hold legs by the arm.

Morante's decisions (2026-11-28):
- Base support 33 %, over the 20-30 % rule: «Acepto el 33%».
- Looks at S 1.0: «Se parece, adelante con lo siguiente».

Residual risks: the c11 finger may crack (then print it lying down); the base support may leave marks in the slots; the motor fits (N20) are still assumed.

# Design review, pre-print gate (2026-12-10, robot plates in print/robot/)

**CHANGES (small), answered by Morante; first batch = robot-blue-base + robot-yellow + robot-red-leg-0 (3 h 30, 65 g).**

- WARN (75): mesh chord noise and edge thinning as before; short uprights (crank tabs, journal-cap tongues, holder posts)
  low risk, handle the cap gently; the base's 0.1 mm² sections at z 17–26 are the 0.1 flat left by the rib chamfer
  (`shells.RIB_CH`, catch face untouched). Support over the part: crank pin underside (below), leg tube/window, base finger
  slots and back pocket (cleaning step), cell-holder pockets, transfer. Body 2338 mm² (Bambu warns «overhangs without support»):
  explained 2026-12-13 from the plate's G-code, every region is a Bridge anchored at both ends or short overhang-wall
  arcs, none a cantilever, all hidden: front-cavity ceiling (model z 67, span up to ~50 mm along x, may sag 0.5–1 mm
  into the empty roof space; the LEDs sit 2.7 mm below it, nothing rests on it), back-pocket ceiling (z 26, ~38 mm),
  front pocket ceilings (z 45, 8–10 mm), eye bores (round ceilings), side strips (z 59, ~5 mm). Print as is; no support
  enforcer (it would stand inside pockets out of reach).
- Base on its flank (`@0,-90,0`, 28 %): the keel counterbores print horizontal (no support inside, plater's G-code map);
  if an M3×5 binds, ream with a 3 mm drill.
- Crank pin: support lies on the pin underside (no pin-horizontal orientation avoids it; coupon c1 printed its pin on the
  bed). Pin vertical rejected (layers across the bending load).
- Leg tilted ±110°: hairline first layer held by the tree support base; Bambu lays no brim.
- Lid tested without cells proves the click, not the stiffness with the stacks and springs.

Morante's decisions (2026-12-10):
- Crank pins: «Probar tal cual» (scrape and sand, photo before the leg; if it fails, a break-off foot and reprint the cranks).
- Leg 0: «Imprimir y vigilar» (if it lifts, mouse ears on the plate).
- Screws: «No los marques como que los tengo, pero me apañaré con otros tornillos que tengo para probar» (Have stays «?»).
