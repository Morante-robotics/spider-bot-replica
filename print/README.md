# Print plates

Bambu Studio projects (.3mf), ready to print on the Bambu Lab P2S (0.4 mm nozzle, Textured PEI plate, Bambu PLA
Basic, 0.20 mm Standard). Open one in Bambu Studio, check it and send it: **Slice plate** → **Print plate**.

## Layout

| Folder | What |
|---|---|
| [`robot/`](robot/) | the robot's plates, one per colour (red needs two), with their pictures in `robot/images/` |
| [`coupons/`](coupons/) | the coupon plates that were printed, with their pictures in `coupons/images/` |

A plate is `print/<group>/<name>.3mf` and its picture `print/<group>/images/<name>.png`. A plate is committed once,
for the version that is printed; a re-slice replaces it. Every part is its own object: to print only some of them,
select them in Bambu Studio and slice that selection.

## Robot plates

Sliced 2026-12-13 from `cad/robot/out/*.stl`, standard settings, as many parts of one colour on a plate as the bed
takes. Orientations chosen by slicing the candidates and keeping the least support (support in % of the part's own
grams). The base, the yellow plate and leg 0 were printed on 2026-12-13 from the same parts
([robot batch 1](../build-log/5-final-assembly.md#robot-batch-1-the-train-jams-until-it-is-sanded)); the split plates
used then are in the [history](https://github.com/Morante-robotics/spider-bot-replica/tree/0900d34/print/robot).

| Plate | Parts (orientation `@rx,ry,rz`) | Time | PLA | Support |
|---|---|---|---|---|
| [`robot-red-1.3mf`](robot/robot-red-1.3mf) | body, roof on the bed (`@180,0,0`); legs 0, 4 (`@-110,0,0`) and 3, 7 (`@110,0,0`), tilted on their side; brim 5 mm set | 6 h 20 min | 135.2 g | 12.4 g (10 %): body 9 %, legs 11 % |
| [`robot-red-2.3mf`](robot/robot-red-2.3mf) | legs 1, 2, 5, 6 (`@-110,0,0`); brim 5 mm set | 3 h 41 min | 64.1 g | 12.7 g (25 %): each leg 24–26 % |
| [`robot-yellow.3mf`](robot/robot-yellow.3mf) | spine (as modelled), cranks 1-4 (`@-90,0,0`), idlers 1-3, transfer, pinion (`@0,90,0`), motor U (`@0,-90,0`), transfer cheek (`@0,90,0`), journal cap, cell lid (`@180,0,0`), cell holder (as modelled, counterbore up) | 1 h 37 min | 27.5 g | 3.3 g (14 %): holder 22 %, spine 17 %, transfer 29 %, cranks 27-33 %, the rest 0 |
| [`robot-blue.3mf`](robot/robot-blue.3mf) | base on its side (`@0,-90,0`) | 1 h 03 min | 23.2 g | 5.1 g (28 %) |

Total: 12 h 41 min, 250 g (34 g support). The red parts need about 74 000 mm² of bed and the P2S has 65 000, so red
is two plates; their parts are placed by hand (`:x,y`), as the arranger alone fits only four.

**Brim on the leg plates.** Reason: a tilted leg touches the bed over about 30 mm² with 65 mm of height. The brim is
set (`brim_type=outer_only`, `brim_width=5`, a plate-wide setting, so the body on `robot-red-1` gets it too) but Bambu
Studio lays almost none: the leg's first layer is a hairline and the tree support's own base is what holds it. Watch
the first layer: four legs share a plate now.

**Crank pins.** The cranks' support (27-33 %) touches the pin surface on its underside: no orientation avoids it with
the pin axis horizontal. Sand or scrape the scar before the leg goes on.

**Bed-side faces.** Gear faces and journals on the bed come out wider than modelled (first-layer flare) and were
sanded on robot batch 1; a 0.4 mm chamfer is an Open item.

### Remake

```bash
O=cad/robot/out; R=print/robot; B="--standard --set brim_type=outer_only brim_width=5"
uv run python tools/bambu_plate.py $R/robot-red-1.3mf $O/body.stl@180,0,0:8,8 $O/leg-0.stl@-110,0,0:115,8 \
  $O/leg-4.stl@-110,0,0:8,130 $O/leg-3.stl@110,0,0:90,130 $O/leg-7.stl@110,0,0:172,130 $B
uv run python tools/bambu_plate.py $R/robot-red-2.3mf $O/leg-1.stl@-110,0,0:8,8 $O/leg-2.stl@-110,0,0:135,8 \
  $O/leg-5.stl@-110,0,0:8,115 $O/leg-6.stl@-110,0,0:135,115 $B
uv run python tools/bambu_plate.py $R/robot-yellow.3mf $O/spine.stl $O/crank-{1,2,3,4}.stl@-90,0,0 $O/cell-holder.stl \
  $O/idler-{1,2,3}.stl@0,90,0 $O/transfer.stl@0,90,0 $O/pinion.stl@0,90,0 $O/motor-u.stl@0,-90,0 \
  $O/transfer-cheek.stl@0,90,0 $O/journal-cap.stl@180,0,0 $O/cell-lid.stl@180,0,0 --standard
uv run python tools/bambu_plate.py $R/robot-blue.3mf $O/base.stl@0,-90,0 --standard
```

A new or renamed plate changes the [assembly manual](../kits/assembly-manual/)'s «What to print»: update its
`notes.json` and make it again (`python3 tools/fresh.py check` says so). No support in the base's two keel
counterbores (checked in the G-code on 2026-12-10, same part and settings).

## Coupon plates

<table><tr>
<td width="50%"><img src="coupons/images/batch-1.png" alt="Coupon plate batch 1: the 12 fit coupons"></td>
<td width="50%"><img src="coupons/images/batch-2.png" alt="Coupon plate batch 2: the leg snap tubes and the body snap"></td>
</tr><tr><td><em>Batch 1</em></td><td><em>Batch 2</em></td></tr></table>

| Plate | Parts | Time | PLA | Support | Kit |
|---|---|---|---|---|---|
| [`batch-1.3mf`](coupons/batch-1.3mf) | the 12 fit coupons (c1-c12, c9 re-modelled) of [`cad/coupons`](../cad/coupons/) as modelled (no rotation, arranged by the tool): c1 / c7 tubes lie horizontal, c11 / c12 flat | 1 h 12 min | 26.6 g | 0.07 g (c5 only) | [02](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates) |
| [`batch-2.3mf`](coupons/batch-2.3mf) | c1 leg snap (4 tubes) and c11 snap, each in its print orientation as modelled | 11 min | 3.9 g | 0 g | [03](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/03-s1-coupons-batch-2) |
| [`coupons-c15-g5.3mf`](coupons/coupons-c15-g5.3mf) | c15 joint front (body piece, base piece) and g5 leg guide (2 cups, 2 posts, leg stub, tag), set up per object | 58 min | 18.0 g | 0.08 g | [06](../kits/06-c15-g5/kit.html) |

The first two are printed and their results are in the [build log](../build-log/4-looks-first.md#coupons-batch-2-results). The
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
