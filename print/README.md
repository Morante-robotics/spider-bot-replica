# Print plates

Bambu Studio projects (.3mf), ready to print on the Bambu Lab P2S (0.4 mm nozzle, Textured PEI plate, Bambu PLA
Basic, 0.20 mm Standard). Open one in Bambu Studio, check it and send it: **Slice plate** → **Print plate**.

## Layout

| Folder | What |
|---|---|
| `robot/` | the robot's plates, one per colour, with their pictures in `robot/images/` (made in the next step: none yet for the current design) |
| [`coupons/`](coupons/) | the coupon plates that were printed, with their pictures in `coupons/images/` |

A plate is `print/<group>/<name>.3mf` and its picture `print/<group>/images/<name>.png`. A plate is committed once,
for the version that is printed; a re-slice replaces it.

## Robot plates

The six plates sliced on 2026-11-28 (red body, red legs 0–3 and 4–7, yellow inner, yellow motor, blue base; 11 h 25 min)
were never printed and no longer match the design (leg snap bead, cell lid, M3 pilots Ø2.8). They were removed on
2026-12-10 and stay in the [history](https://github.com/Morante-robotics/spider-bot-replica/tree/2ce7627/print). The next
plates go in `robot/`: the first one is the base and one leg, to try the leg joint before the other seven legs.

## Coupon plates

| Plate | Parts | Time | PLA | Support | Kit |
|---|---|---|---|---|---|
| [`batch-1.3mf`](coupons/batch-1.3mf) | the 12 fit coupons (c1-c12, c9 re-modelled) of [`cad/coupons`](../cad/coupons/) as modelled (no rotation, arranged by the tool): c1 / c7 tubes lie horizontal, c11 / c12 flat | 1 h 12 min | 26.6 g | 0.07 g (c5 only) | [02](../kits/02-s1-coupons-and-plates/) |
| [`batch-2.3mf`](coupons/batch-2.3mf) | c1 leg snap (4 tubes) and c11 snap, each in its print orientation as modelled | 11 min | 3.9 g | 0 g | [03](../kits/03-s1-coupons-batch-2/) |

Both are printed and their results are in the [build log](../build-log/4-looks-first.md#coupons-batch-2-results). The
coupon geometry has moved on since (c1 v2, c12 v3), so a remake slices today's STLs, not these:

```bash
uv run python tools/bambu_plate.py print/coupons/<plate>.3mf cad/coupons/out/<coupon>.stl ... --standard
```

## Standard settings

Every plate uses the same settings, so the measured fits in [`../cad/fits.py`](../cad/fits.py) stay valid from one
print to the next: P2S, 0.4 mm nozzle, Textured PEI plate, Bambu PLA Basic, **0.20 mm Standard**, supports
**tree(auto)**, **On build plate only**, X-Y hole and contour compensation left at 0.
[`bambu_plate.py --standard`](../tools/bambu_plate.py) adds them:

```bash
uv run python tools/bambu_plate.py print/<group>/<plate>.3mf <part>.stl[@rx,ry,rz][:x,y][xN] ... --standard
```

`@rx,ry,rz` turns a part into its print orientation, `:x,y` places it by hand on the bed (nothing is arranged),
`xN` repeats it. The tool writes the settings into the project as changed settings, so the GUI keeps them. A plate
that needs something else says so, with the reason.

## Earlier plates

Plates of the first design (before the looks-first redesign of 2026-11-17), kept in the
[archive](https://github.com/Morante-robotics/spider-bot-replica/tree/pre-redesign-2026-11-17/print) with their
commands and assembly notes. The [build log](../build-log/3-legs-and-drive.md) tells what each one taught.

| Plate | Parts | Time | PLA |
|---|---|---|---|
| [`test-leg-plate.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/test-leg-plate.3mf) | Test frame, one leg, fork, crankshaft, clearance block and pin | 1 h 28 min | 29.6 g |
| [`test-frame-v2.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/test-frame-v2.3mf) | Test frame v2 with the crankshaft keeper, fork and leg | 1 h 18 min | 25.6 g |
| [`gear-train-test.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/gear-train-test.3mf) | First gear train test: spine, 4 crankshafts, 3 idlers | 47 min | 16.5 g |
| [`gear-train-test-v2.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/gear-train-test-v2.3mf) | Gear train test v2: spine on a foot, cap, 4 crankshafts, 3 idlers | 1 h 19 min | 33.5 g |
| [`test-cap-v2.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/test-cap-v2.3mf) | The gear train test's cap on its own | 13 min | 6.7 g |
| [`base-v1.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/base-v1.3mf) | Base v1, its cap and the front block | 7 h 57 min | 140.4 g |
| [`legs-forks-v1.3mf`](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/print/legs-forks-v1.3mf) | The 8 legs and 8 forks for base v1 | 2 h 30 min | 46.9 g |
