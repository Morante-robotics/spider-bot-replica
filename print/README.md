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

Every part of the robot, sliced from `cad/robot/out/*.stl` with the standard settings, one plate per colour (red needs two:
the bed is too small).

| Plate | Parts | Time | PLA | Support |
|---|---|---|---|---|
| [`robot-red-1.3mf`](robot/robot-red-1.3mf) | body, roof on the bed; legs 0, 3, 4, 7 | 5 h 57 min | 119.1 g | 15.4 g |
| [`robot-red-2.3mf`](robot/robot-red-2.3mf) | legs 1, 2, 5, 6 | 3 h 14 min | 61.4 g | 7.9 g |
| [`robot-yellow.3mf`](robot/robot-yellow.3mf) | the mechanism, the cell holder and its lid: 18 parts | 1 h 52 min | 34.1 g | 2.4 g |
| [`robot-blue.3mf`](robot/robot-blue.3mf) | base, tilted 50°; the 8 leg posts, lying flat | 1 h 36 min | 32.2 g | 3.5 g |

All together: 12 h 39 min, 247 g.

**The body on `robot-red-1.3mf` (51.6 g, wider switch opening) has not been printed.** The body on the finished robot is
the earlier one (68.8 g), with its switch opening scraped wider by hand: [its plate](https://github.com/Morante-robotics/spider-bot-replica/blob/0777ea1/print/robot/robot-red-1.3mf).

### What to watch

- **Blue plate:** print it first and watch layers 1–30; stop it if the base lifts. The tilted base touches the bed along an
  edge only, and the support's own base is what holds it. Clear the support out of the leg-post sockets of cups 0–3 before
  the first post goes in.
- **Red plate 1:** look that the bridge over the switch's pocket has not sagged before fitting the switch.
  `max_bridge_length` 12 keeps support out of that opening.
- **The body's roof:** press it with a thumb and look at the dome near the crown: it prints light (below).
- **Legs:** tilted on their side, so they also start on a thin edge: watch the first layer.
- **Yellow plate:** watch the first layers of the cell holder, where only a peg touches the bed. Pull off the support under its
  floor and at its tab, and between the spine's two walls. Trim the cranks' brim off the middle and the pin tips.

### Why they lie as they do

- **Legs** at `@-130,0,0`: little support, and the ring that snaps on the pin bends along the layers. Legs 3 and 7 would need
  less support at `@130,0,0`, but there the ring bends across the layers, where it is weaker.
- **Base** at `@0,50,0`: less support than on its side, and the screw seats stay empty.
- **Body** roof down, and light: from the bed up to 42.5 mm it has 5 % gyroid infill and 4 top and bottom layers, 51.6 g in
  all; above that, where the pins, hooks and screw feet are, the standard settings. A height range on the object `body` holds
  it, written by [`height_range.py`](height_range.py). Lightning infill saves 5 g more but leaves the roof almost without
  support, and a thinner wall prints solid.
- **Gears** upright, with their chamfered face on the bed (`tests/test_plate_orientation.py` checks it).
- **Posts** on their flat face, with no brim: that face is a fit.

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

`rh plate` cannot set a setting on one object (`height_range.py` does it for a range of heights). After remaking a plate, open it in Bambu Studio, set these, slice and save:

- **`robot-yellow`:** **Sparse infill density 100 %**, pattern Rectilinear, on every part but `cell-holder` and `cell-lid`;
  **Brim: Outer only, 4 mm** on the 4 cranks; **Enable support off** on `rear-cap`.
- **`robot-blue`:** **Brim type: No-brim** on the 8 posts. Keep the objects' file names (`base.stl`, `leg-post-0.stl`…): the walk
  simulation reads each part's printed weight by that name.

A new or renamed plate changes the [assembly manual](../kits/assembly-manual/)'s «What to print»: update its `notes.json`
and make it again (`uv run rh fresh check` says so).

## Coupon plates

<table><tr>
<td width="50%"><img src="coupons/images/batch-1.png" alt="Coupon plate batch 1: the 12 fit coupons"></td>
<td width="50%"><img src="coupons/images/batch-2.png" alt="Coupon plate batch 2: the leg snap tubes and the body snap"></td>
</tr><tr><td><em>Batch 1</em></td><td><em>Batch 2</em></td></tr></table>

| Plate | Parts | Time | PLA | Kit |
|---|---|---|---|---|
| [`batch-1.3mf`](coupons/batch-1.3mf) | the 12 fit coupons, c1–c12 | 1 h 12 min | 26.6 g | [02](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates) |
| [`batch-2.3mf`](coupons/batch-2.3mf) | c1 leg snap (4 tubes) and c11 body snap | 11 min | 3.9 g | [03](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/03-s1-coupons-batch-2) |
| [`coupons-c15-g5.3mf`](coupons/coupons-c15-g5.3mf) | c15 joint front and g5 leg guide | 58 min | 18.0 g | — |

What each one tests: [`cad/coupons`](../cad/coupons/). The coupons have changed since the first two plates, so a remake
slices today's STLs, not these:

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

The plates of the first design, with their commands and assembly notes, are in the
[archive](https://github.com/Morante-robotics/spider-bot-replica/tree/pre-redesign-2026-11-17/print).
