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

Sliced from `cad/robot/out/*.stl`, standard settings, as many parts of one colour on a plate as the bed takes; every part of
the robot is on, ready to print. Orientations chosen by slicing the candidates and keeping the least support (support in %
of the part's own grams).

| Plate | Parts (orientation `@rx,ry,rz`) | Time | PLA | Support |
|---|---|---|---|---|
| [`robot-red-1.3mf`](robot/robot-red-1.3mf) | body, roof on the bed (`@180,0,0`); legs 0, 4, 3, 7 (`@-130,0,0`), tilted on their side; brim 5 mm set | 5 h 57 min | 119.1 g | 15.4 g (15 %): body 14 %, legs 0, 4 11-12 %, legs 3, 7 20 % |
| [`robot-red-2.3mf`](robot/robot-red-2.3mf) | legs 1, 2, 5, 6 (`@-130,0,0`); brim 5 mm set | 3 h 14 min | 61.4 g | 7.9 g (15 %): each leg 14-16 % |
| [`robot-yellow.3mf`](robot/robot-yellow.3mf) | spine (as modelled), cranks 1-4 (lying on their flat: 1, 3 `@180,0,0`, 2, 4 as modelled; brim 4 mm), crank gears 1-4, pinion (`@0,-90,0`), idlers 1-3 (`@0,90,0`), front and rear caps (`@180,0,0`), motor holder (`@0,90,0`), cell holder (as modelled), cell lid (`@90,0,0`): 18 parts | 1 h 52 min | 34.1 g | 2.4 g (8 %): holder 19 %, spine 16 %, the rest 0 |
| [`robot-blue.3mf`](robot/robot-blue.3mf) | base tilted 50° about Y (`@0,50,0`), brim 5 mm set; **8 leg posts** lying on their flat, in a row beside it, no brim (set per object): 9 parts | 1 h 36 min | 32.2 g | 3.5 g (12 %): base 14 %, posts 0 |

Total with every part: 12 h 39 min, 247 g (29 g support). The red parts need more than the P2S's 65 000 mm² of bed, so red is two
plates; their parts are placed by hand (`:x,y`).

**Red plate 1, the switch opening.** `max_bridge_length` 12 (preset 0): without it a tree support comes in through the switch
opening to hold the 9 mm bridge over the switch's pocket (as printed, roof down). With it the bridge prints free: look that it
has not sagged into the pocket before fitting the switch.

**Red plate 1, the light body.** The body's wall prints as two thin skins with infill between them, so its infill, not its thickness, is what
can go. From the bed (its roof) up to 42.5 mm it has gyroid infill 5 %, 4 top and 4 bottom layers and «Ensure vertical shell thickness» partial; above that,
down on the robot, are the pins, hooks and screw feet, with the standard settings of coupon c15. Body 51.6 g (68.8 before, with the hidden blocks behind its eyes).
Four bottom layers, not the preset's 3: the roof's skin spans infill gaps of about 10 mm there, and it is pressed by hand (+1.7 g, about half the stress).
A height range on the object `body` holds it ([`height_range.py`](height_range.py)): in Bambu Studio, under the object in the list. Gyroid and not
lightning: lightning is 5 g less but leaves the roof, pressed to close the body, almost without support. A thinner wall does not help: at 2.0 mm it prints solid.

**Yellow plate settings.** 100 % infill on every part but the cell holder and lid; 4 mm outer brim on the cranks only
(three small first-layer islands each), no brim elsewhere; no support on the rear cap (its 1 mm groove bridges instead
of holding a chip of support). All of it is saved per object in the `.3mf`. Support: between the spine's two walls under
the keel, under the bridge of its tower, and on the cell holder: a 2.6 mm mat under its floor (only the peg under the
floor touches the bed, so watch the first layers) and a tree from the bed up to the tab, outside the part, pulled off by
hand. None in the caps, the pinion or the lid; none inside the tab's screw hole.

**Orientations.** Legs: `@-130,0,0` beats ±110° (11.6-15.5 % against 14-27 %). Legs 3 and 7 at `@130,0,0` cost only 11.6 %
but bend their snap ring across the layers (check 20: limits ×0.54, WARN); at `@-130,0,0` the ring bends along the
layers, for 20 % support. Base: the side print (`@0,-90,0`) now costs
38 % (the new cups) and plugs the two body-screw counterbores (23-35 mm of filament); `@0,50,0` costs 14.7 % and keeps
the keel and the body-screw counterbores empty (55° is 10.5 % but leaves 0.8 mm of support at one counterbore mouth).
The tilted base touches the bed along an edge only: the first layer is a contact of about 15 mm (G-code layer 1: 4 mm of part wall) with no brim laid, and the tree support's own base holds it (centre of mass about 29 mm past the contact line, 41 mm up). **Print the blue plate first in the run and watch layers 1-30**; stop it if the base lifts. The leg-post
sockets of cups 0-3 get 3-10 mm of support filament each (about 0.03 g, 0.01 g per socket, in the cone seat's range):
no orientation of the base avoids all of it (see the cups, 0-28 mm in every candidate); ream the sockets before the
first post goes in. Posts print on their flat (`@±90,y,180/0` as in the remake), no support, no brim (a brim would have to be trimmed off the flat, which is a fit face), pilots clean.

**Brim on the leg and base plates.** A tilted part touches the bed over a hairline. The brim is set
(`brim_type=outer_only`, `brim_width=5`, plate-wide, so the body on `robot-red-1` gets it too; the posts on `robot-blue` are set to No-brim) but Bambu Studio lays
almost none: the support's own base is what holds the part. Watch the first layer.

**Crank pins.** The cranks lie on their flat, axes horizontal, and need no support: pins and journals come off the plate
as sliced. Trim the brim off the middle and the two pin tips before assembling.

**Bed-side faces.** The 0.4 mm bed chamfer (check 19) of the crank gears, idlers and pinion is on the bed:
crank gears and pinion on their -x disc, idlers on their +x disc, teeth up. `tests/test_plate_orientation.py` checks it.

### Remake

```bash
O=cad/robot/out; R=print/robot; B="--standard --set brim_type=outer_only brim_width=5"
uv run rh plate $R/robot-red-1.3mf $O/body.stl@180,0,0:8,8 $O/leg-0.stl@-130,0,0:115,8 \
  $O/leg-4.stl@-130,0,0:8,130 $O/leg-3.stl@-130,0,0:90,130 $O/leg-7.stl@-130,0,0:172,130 $B max_bridge_length=12
uv run python print/height_range.py $R/robot-red-1.3mf body --to 42.5 sparse_infill_density=5% sparse_infill_pattern=gyroid \
  ensure_vertical_shell_thickness=partial top_shell_layers=4 top_shell_thickness=0.8 bottom_shell_layers=4
uv run rh plate $R/robot-red-2.3mf $O/leg-1.stl@-130,0,0:8,8 $O/leg-2.stl@-130,0,0:135,8 \
  $O/leg-5.stl@-130,0,0:8,115 $O/leg-6.stl@-130,0,0:135,115 $B
uv run rh plate $R/robot-yellow.3mf \
  $O/crank-gear-1.stl@0,-90,0:36,100 $O/crank-gear-2.stl@0,-90,0:60,100 $O/crank-gear-3.stl@0,-90,0:84,100 \
  $O/crank-gear-4.stl@0,-90,0:108,100 $O/idler-1.stl@0,90,0:132,100 $O/idler-2.stl@0,90,0:156,100 \
  $O/idler-3.stl@0,90,0:180,100 \
  $O/crank-1.stl@180,0,0:48,132 $O/crank-2.stl:90,132 $O/crank-3.stl@180,0,0:132,132 $O/crank-4.stl:174,132 \
  $O/spine.stl:36,158 $O/motor-holder.stl@0,90,0:184,158 \
  $O/front-cap.stl@180,0,0:64,160 $O/rear-cap.stl@180,0,0:87,160 $O/pinion.stl@0,-90,0:110,160 \
  $O/cell-holder.stl:131,160 $O/cell-lid.stl@90,0,0:66,192 --standard --set brim_type=no_brim
uv run rh plate $R/robot-blue.3mf $O/base.stl@0,50,0:90,85 \
  $O/leg-post-0.stl@90,-82.192,180:59,40 $O/leg-post-1.stl@90,-84.450,180:77,40 \
  $O/leg-post-2.stl@-90,-88.429,0:95,40 $O/leg-post-3.stl@90,-80.326,180:113,40 \
  $O/leg-post-4.stl@90,82.192,180:131,40 $O/leg-post-5.stl@90,84.450,180:149,40 \
  $O/leg-post-6.stl@-90,88.429,0:167,40 $O/leg-post-7.stl@90,80.326,180:185,40 $B
```

`rh plate` cannot set a setting on one object (`height_range.py` does it for a range of heights, on red plate 1). After remaking `robot-yellow`, open it in Bambu Studio and set, per
object: **Sparse infill density 100 %**, pattern Rectilinear, on every part but `cell-holder` and `cell-lid`; **Brim:
Outer only, 4 mm** on the 4 cranks (none elsewhere); **Enable support off** on `rear-cap`; slice and save.

After remaking `robot-blue`, open it in Bambu Studio, set **Brim type:
No-brim** on the 8 posts, slice and save (the saved plate has it). Its objects must keep their file names (`base.stl`,
`leg-post-0.stl`…): the walk simulation reads each part's printed weight by that name.

A new or renamed plate changes the [assembly manual](../kits/assembly-manual/)'s «What to print»: update its
`notes.json` and make it again (`uv run rh fresh check` says so). Base counterbores (2 keel, 2 body-screw M3x6) checked
in the G-code on 2026-12-21: no support inside.

## Coupon plates

<table><tr>
<td width="50%"><img src="coupons/images/batch-1.png" alt="Coupon plate batch 1: the 12 fit coupons"></td>
<td width="50%"><img src="coupons/images/batch-2.png" alt="Coupon plate batch 2: the leg snap tubes and the body snap"></td>
</tr><tr><td><em>Batch 1</em></td><td><em>Batch 2</em></td></tr></table>

| Plate | Parts | Time | PLA | Support | Kit |
|---|---|---|---|---|---|
| [`batch-1.3mf`](coupons/batch-1.3mf) | the 12 fit coupons (c1-c12, c9 re-modelled) of [`cad/coupons`](../cad/coupons/) as modelled (no rotation, arranged by the tool): c1 / c7 tubes lie horizontal, c11 / c12 flat | 1 h 12 min | 26.6 g | 0.07 g (c5 only) | [02](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates) |
| [`batch-2.3mf`](coupons/batch-2.3mf) | c1 leg snap (4 tubes) and c11 snap, each in its print orientation as modelled | 11 min | 3.9 g | 0 g | [03](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/03-s1-coupons-batch-2) |
| [`coupons-c15-g5.3mf`](coupons/coupons-c15-g5.3mf) | c15 joint front (body piece, base piece) and g5 leg guide (2 cups, 2 posts, leg stub, tag), set up per object | 58 min | 18.0 g | 0.08 g | — |

The first two are printed and their results are in the [build log](../build-log/4-looks-first.md#coupons-batch-2-results). The
coupon geometry has moved on since (c1 v2, c12 v3), so a remake slices today's STLs, not these:

```bash
uv run rh plate print/coupons/<plate>.3mf cad/coupons/out/<coupon>.stl ... --standard
```

## Standard settings

Every plate uses the same settings, so the measured fits in [`../cad/fits.py`](../cad/fits.py) stay valid from one
print to the next: P2S, 0.4 mm nozzle, Textured PEI plate, Bambu PLA Basic, **0.20 mm Standard**, supports
**tree(auto)**, **On build plate only**, X-Y hole and contour compensation left at 0.
`rh plate --standard` adds them:

```bash
uv run rh plate print/<group>/<plate>.3mf <part>.stl[@rx,ry,rz][:x,y][xN] ... --standard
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
