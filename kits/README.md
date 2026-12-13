# Workshop kits

One kit per print-and-assemble step: what the print tests, what to print (and what not yet), every part and screw,
one picture per assembly step with what to do and how to know it is right, what to measure and what to film. It is
the page Morante has open on his phone at the bench. Since 2026-12-13 the whole robot has one public
[assembly manual](assembly-manual/) (`workshop_kit.py --manual`); the step kits before it are archived at tags.

| Kit | Step | Open |
|---|---|---|
| [01-batch-1-test-leg](https://github.com/Morante-robotics/spider-bot-replica/tree/batch-1-kit-2026-11-24/kits/01-batch-1-test-leg) | Batch 1 (scale 0.70, M2): the blue and yellow plates and leg-3, to test the leg snap and the M2 pilots; then the whole robot's assembly. The batch failed; the kit is archived at tag `batch-1-kit-2026-11-24` | archived |
| [02-s1-coupons-and-plates](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates) | First print at S 1.0: the 12-coupon fit plate (`print/coupons/batch-1.3mf`) tried and measured by hand first, then the five robot plates. Built by `make_kit.py` in its folder (no assembly order, so not `workshop_kit.py`) | archived at tag `kits-archive-2026-12-13` |
| [03-s1-coupons-batch-2](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/03-s1-coupons-batch-2) | Coupons batch 2 (`print/coupons/batch-2.3mf`, 3.9 g, 11 min, no support): c1 leg snap and c11 body-base snap, redesigned after batch 1; c12 cell lid on hold (the robot lid's two bumps push the same way; redesign being studied). Built by `make_kit.py` in its folder | archived at tag `kits-archive-2026-12-13` |
| [04-s1-robot-batch-1](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/04-s1-robot-batch-1) | First robot print at S 1.0, batch 1 (`print/robot/`: `robot-blue-base`, `robot-yellow`, `robot-red-leg-0`; 65 g, 3 h 30): leg 0 snapped on crank 1 (tilted push-on), crank in the spine, keel screws, cell lid click, gear train by hand and with the N20. Body and legs 1-7 wait. Built by `workshop_kit.py` | archived at tag `kits-archive-2026-12-13` |
| [assembly-manual](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html) | The public assembly manual of the whole robot: what to print (6 plates, 251 g), the parts and screws, 40 steps with a picture each, when to solder, the wiring diagram and the first run. Status: base, mechanism and leg 0 built; legs 1-7, body and electronics not yet built. Built by `workshop_kit.py --manual` | current |

Each folder holds `notes.json` (the text, written by hand), `kit.html` and its pictures (made by the tool). To remake
one after a design change:

    uv run python tools/workshop_kit.py cad/robot/verify.py kits/<NN-step> --notes kits/<NN-step>/notes.json

It prints `complete`, or the number of MISSING lines the notes still have to fill. `--embed` puts the pictures inside
the page, for a single file to send.
