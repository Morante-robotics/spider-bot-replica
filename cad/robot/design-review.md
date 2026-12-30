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

# Design review, pre-print gate (2026-12-20, robot batch 2)

**CHANGES -> fixed (items 1-3).** First read of `verify-result.txt` (18:27): PASS, 0 FAIL, 91 WARN; `verify.py` orientations
match the plates (base `@0,50,0`, legs `@-130,0,0`). Morante, 2026-12-20: «50°, todo de una vez» (all four plates at once;
offered: base first and re-test g5 on it, on its side like the coupons at 38 % support, or 55°). Plates carry every part
and are one per colour (red two); he reuses the printed parts he has.

Items and what was done:
1. Base at 50° makes c15/g5's base-side proof (printed `@0,-90,0`) partial: cups, wedges, Ø4 pin sockets (TURN 0.25) and the
   45° rib catch faces print with other layers. `verify.py` now has `SECTION_MIN` planes on the base at the keel screw bosses
   and the two front-screw bosses, judged with `PRINT_ORIENT["base"]` (check 20). The leg-guide cups and wedges could NOT be
   isolated: cup, wedge and bowl wall are one polygon at every plane, so check 20 would measure the whole bowl. Their only
   evidence is g5's 2 kg test on its sideways cup pieces; the base-alone step in the manual (dry-fit every post) is the test.
2. Blue plate: first layer is a ~15 mm edge contact (4 mm of part wall, no brim laid, 2273 mm of tree-support base; centre of
   mass 29 mm beyond the contact at 41 mm). Print blue first, watch layers 1-30 (`print/README.md`).
3. Ream sockets 0-3: D socket r 3.05, flat at 2.7 (`legguide.py:48-49`), post corners r 2.85; a Ø6 drill removes the flat and
   cuts the 90° cone seat. Pick or a small bit by hand, never to the bottom, at the base-alone step; dry-fit each post.
4. Finger-snap WARN was stale: coupon c15 (cut from the real body STEP, same 2.0 x 7.14 finger, 0.33 %, roof-down) passed two
   clicks, 2 kg at the rim, 10 N on the seam, off only when unscrewed. `fits.SNAP_CAL["c15"]` added; the snap is `ok`. The four
   finger SECTION_MIN WARNs (SF 1.4 at 10 N across the layers) stay (thresholds untouched); their why cites c15's 10 N test.
   Cycle life not recorded; the screws retain the body after the click.
   Second pass (design-reviewer, sonnet, 2026-12-20): CHANGES, documentation only, done: the manual's tools line names no drill
   for the sockets; a sideways hand push on each seated post (cups at 50°, untested layers) after the dry-fit; the slivers
   below get a first-print check. Its note that the finger section WARNs are now ok reads check 9b's area minimum (14.3 vs 14,
   2 % margin); check 20 still WARNs them at SF 1.4 under 10 N, which c15 held.
5. Stale comment: the leg snap's «ring bends partly across the layers» now applies to leg 2 only (legs 3/7 at -130).
6. This entry (item 5 of the review).

7. New train, pre-print, 2026-12-28 (design-reviewer: opus, then sonnet on the changes): APPROVE for the yellow plate without cell holder and lid. The
   leg-post failure was the simulator's (datasheet §0 (6)). First tries on the print: gear on key (`fits.KEY`, assumed) and leg on the new pin.

WARN groups explained:
- New train, check 6 thin uprights: the spine's walls and both caps' tongues (4-8 mm², 3-5 mm tall): held by the part they slide into; the risk is in
  the hand, taking brim and support off (the manual says how to hold them). Crank gear × crank: assumed fit, tried on the bench before anything is cut.
- Check 1: thin-surface mesh chord noise; check 18 (nozzle) clean.
- Check 2: coarse gaps between fixed parts (n20 × cheek 0.10, body × switch 0.20).
- Check 6 thin uprights: spine, cranks, cap, holder explained before; base slivers 0.1-0.3 mm² at new places at 50°, body
  slivers 0.1-0.8 mm² remain (base [-0.1, 37.2] z 33.7-37.3, [46.5, -15.9] z -21.5..-19.1, [-4.7, -34.3] z 39.7-43.7; body
  [25.1, 29.3], [38.5, 15.4], [-22.2, 38.0], print orientation). Not traced to a feature; at 0.1-0.8 mm² over 2-4 mm they are
  hairs on an edge, not posts that carry load. First-print check (second pass, 2026-12-20): look at the printed base and body
  for a broken or stringy hair at those places; trim it and note where, and trace it in code if it marks a visible edge.
- Check 6 support over the part: base 358 mm² (was 720); body 2260 (bridges, explained 12-13); legs (tube and window); posts
  5-14 mm² (the slicer's 30° threshold lays none; g5's posts printed the same way and passed).
- Check 14: under-2 mm noise.
- Gears: SF 1.53 / 1.98 only at the sellers' top stall figure; walking SF ≥ 20; a jam strips a 10-tooth idler or crank first.
- Cell lid at 1.37 %: no coupon calibrates it (open item: try it on the robot).
- Finger sections SF 1.4 (4): 10 N hand load across the layers; c15 held 10 N and 2 kg.

Checked and fine: legs at -130 (snaps ok, FEA SF ≥ 4.9, red-2 gets some brim), posts on their flat, bed chamfer on all 9 gear
parts, access 8, joints 9, walk 21, counterbores free of support, assembly steps 1-58.

Risks to watch: legs 2/6 snap within tolerance only (0.55 vs 0.50 at ×0.91): snap leg 2 on first; g5's stub printed at -110,
legs now -130: check the slot slides free; base seats at 50° stair-step: repeat the 0.1 feeler test under the seats; leg-3 ×
crank-4 ≥ 0.25 (meets TURN), only its «fit 0.18» label is odd.

## 2026-12-30 · Pre-print gate, the lighter body (`robot-red-1.3mf`): APPROVE

The diff only: hidden blocks behind the eyes removed, light height range on the body. Read in the G-code: gyroid up to 42.4 mm over the bed, the standard grid above; legs as before; no
support in the switch opening. The roof's 0.6 skin spanned gaps of about 10.5 mm: about 22 MPa under a 30 N fingertip (hand estimate, not FEA), near the limit under a nail; fixed after
the review with a fourth bottom layer (0.8, about 12 MPa; +1.7 g). Hooks, pins, feet and switch keep the settings of c15. No new thin tongue at the leg windows. Full check on the final
plate: PASS, 0 FAIL, 96 WARN, the same ones as the body before. First print: press the roof with a thumb, look at the dome near the crown, count the two front clicks.
