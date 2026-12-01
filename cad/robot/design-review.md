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
