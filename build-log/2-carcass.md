# Spider-Bot · Carcass

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents), [open items](../build-log.md#open-items) and [glossary](../build-log.md#glossary).

## Carcass

The robot's look comes from a fan model, jenscolt's Spidey-Bot. The first job was to check it could hold the motor and
the batteries, which set a print scale of **120 %**, and to repair its meshes. Both were later replaced: the parts were
[rebuilt as parameters](4-looks-first.md#meshes-become-parameters) and the robot is printed at
[jenscolt's own size](4-looks-first.md#top-down-redesign-phase-1-size-s-10), with button cells.

These entries are shortened; the [longer version](https://github.com/Morante-robotics/spider-bot-replica/blob/66a31c5/build-log/2-carcass.md)
has the commands and all the data.

### Carcass base model

**Phase 2 · CAD · 2026-11-08** · Status: ✅ done

> **In short.** Instead of modelling the shell from scratch, we start from
> [Spidey-Bot by jenscolt](https://www.thingiverse.com/thing:5196618) (CC BY-NC-SA), the most faithful replica found. Its 9
> parts were measured and assembled into one model. It imports into the slicer, but with mesh errors to fix first.

#### Steps

1. Download all the files from Thingiverse: 9 STLs, photos and the license.
2. Measure every part ([sizes and previews](../cad/carcass-jenscolt/)).
3. Join them into one model. The legs are placed by eye from the author's photos: fine for pictures, not for fitting parts.
4. Open it in Bambu Studio.

#### Result

The body is a hollow shell, 96 × 110 × 66 mm, and the legs are static display parts. Assembled, the robot measures
224 × 154 × 118 mm (Fig. 1). Bambu Studio imports it, but reports mesh errors in every file (Fig. 3).

<table>
<tr>
<td width="50%"><img src="../cad/carcass-jenscolt/images/assembled-turntable.gif" alt="Assembled carcass turntable"></td>
<td width="50%"><img src="../cad/carcass-jenscolt/images/parts.png" alt="Carcass parts"></td>
</tr>
<tr>
<td><em>Fig. 1 · The assembled model: eyes in their sockets and all eight legs placed.</em></td>
<td><em>Fig. 2 · The 9 parts as downloaded, with their sizes.</em></td>
</tr>
</table>

<img src="../cad/carcass-jenscolt/images/bambu-studio-import.png" width="640" alt="Bambu Studio import">

*Fig. 3 · The model in Bambu Studio. The red panel at the bottom right lists the mesh errors; they must be repaired
before cutting or drilling the parts.*

#### Decisions

- **The carcass** starts from jenscolt's parts; **the mechanism** is new. The walking legs are designed new too, and his
  only give their look.

### Motor, battery holder and print scale

**Phase 2 · CAD · 2026-11-09** · Status: ↩️ 120 %, replaced by [S 1.0](4-looks-first.md#top-down-redesign-phase-1-size-s-10)

> **In short.** The body must hold the motor and a battery holder. At 100 % the free space inside is about 71 × 62 mm: the
> small N20 motor fits, but no 4-battery holder with a switch does. At **120 %** a 4×AAA holder fits with 2 mm to spare, so
> that is the print scale.

#### Steps

1. Take the outer sizes of the motor and five battery holders from shop data sheets.
2. Slice the body every 1 mm and look for a spot where each part lies flat.
3. Repeat at the chosen scale with 2 mm free on each side, because holders vary between makers and the wires need room.

#### Result

| Part | Size (mm) | Fits |
|---|---|---|
| N20 gear motor | 37 × 12 × 10 | at 100 % |
| 4×AAA holder, switch and cover | 64 × 49 × 16 | from 118 %, with 2 mm free |
| 4×AA holder, flat, switch and cover | 70.5 × 68 × 20 | from 137 % |

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/cad/layout/images/fit-100.png?raw=true" alt="What fits at 100 %">

*Fig. 1 · The free space inside the body at 100 % (grey), seen from above, with each holder tried in it. Only the
stacked 4×AA (no switch) and the 2×AA fit.*

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/cad/layout/images/fit-120.png?raw=true" width="640" alt="4×AAA holder and N20 at 120 %">

*Fig. 2 · At 120 %: the 4×AAA holder and the N20 motor fit, each with 2 mm clearance (dashed).*

#### Decisions

- **Motor: N20.** Every gear ratio has the same size, so the ratio can be picked later.
- **Batteries: 4×AAA** (4.8 V). Two AA would give 2.4 V, too little for the motor and for blue or white LEDs.
- **Print scale: 120 %**, about 269 × 185 × 142 mm.

### Mesh repair

**Phase 2 · CAD · 2026-11-09** · Status: ✅ done

> **In short.** The downloaded meshes had small errors (duplicate and zero-size triangles, tiny gaps) that stop cuts and
> holes from working in the slicer. A [repair script](https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/tools/repair_stl.py) closed them while moving the surface 0.01 mm at
> most, and scaled the parts to 120 %. Bambu Studio now reports every part as watertight.

#### Result

The body had 55 bad edges and the other four parts 3 or 4 each; now none has any.

<table>
<tr>
<td width="50%"><img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/cad/carcass-120/images/bambu-studio-import.png?raw=true" alt="Repaired body in Bambu Studio"></td>
<td width="50%"><img src="../cad/carcass-jenscolt/images/bambu-studio-import.png" alt="Original body in Bambu Studio"></td>
</tr>
<tr>
<td><em>Fig. 1 · The repaired body in Bambu Studio: no errors.</em></td>
<td><em>Fig. 2 · The original, for comparison: the red panel at the bottom right lists its errors.</em></td>
</tr>
</table>

<img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/cad/carcass-120/images/parts.png?raw=true" alt="Repaired parts at 120 %">

*Fig. 3 · The 5 repaired parts at 120 %, with their print sizes.*

#### Decisions

- **No automatic rebuild (MeshFix).** It closes everything, but on a leg it cut off a 1.5 mm relief.
- **The legs are not repaired:** closing their edges would change their shape, and they are not printed.

[↑ Contents](../build-log.md#contents)
