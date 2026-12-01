# Spider-Bot · Hardware

The one shopping list for the robot (`cad/robot`, scale S 1.0, phase 3 design), counted from the code on 2026-11-28:
everything that is not printed. Designs only use hardware listed here (a new item is added here first, as «To
buy»), and the workshop kit compares its parts list with the **Have** column. At the end of the build this
becomes the bill of materials.

## Order

What to order: the count the robot uses and the count to order (screws +50 %, cells ×2).

| Item | Uses | Order |
|---|---|---|
| N20 gear motor (GA12-N20), **3 V, 100:1**, metal gearbox, Ø3 D-shaft (not the Ø2.5 versions) | 1 | 2 |
| AG13 / LR44 alkaline cells, Ø11.6 × 5.4 | 6 | 12 |
| Conical springs, Ø7 at the base and Ø4 at the tip, 2.0 mm compressed | 3 | 6 |
| Nickel strip, 0.3 mm thick in all (two 0.15 or three 0.1 mm layers, each a 37 × 5 mm piece) | 1 piece | a pack of pre-cut strips or a roll |
| JST-XH 3-pin connector, male and female pair with leads | 1 pair | 2 pairs |
| SS12D00 slide switch (SPDT, panel) | 1 | 2 |
| M3 socket head screw (ISO 4762), 5 mm | 2 | 3 |
| M3 socket head screw, 10 mm | 2 | 3 |
| M3 button head screw (ISO 7380), 10 mm | 3 | 5 |
| M3 button head screw (ISO 7380), 16 mm | 1 | 2 |

### Where to buy

Two complete options, checked 2026-12-01; prices change. **A** is Amazon.es: it ships within Spain and has everything
except the small conical springs, which only AliExpress sells. **B** is an AliExpress basket Morante put together and
checked item by item (not bought); it has everything except the cells, which AliExpress does not ship.

**A · Amazon.es**

| Item | Listing (pick this option) | Pack | Price |
|---|---|---|---|
| N20 gear motor 3 V 100:1 | [Garosa GA12-N20 3 V 100 RPM](https://www.amazon.es/dp/B085NLFKDK) | 1 | 18.71 € |
| AG13 / LR44 cells | [AG13 LR44 alkaline, 20 pcs](https://www.amazon.es/dp/B098SLL8GW) | 20 | 5.99 € |
| SS12D00G3 slide switch | [SS12D00G3, 10 pcs](https://www.amazon.es/dp/B08SJ2HVQB) | 10 | 6.99 € |
| JST-XH 3-pin pair with leads | [JST-XH 3-pin male + female, 150 mm 22 AWG](https://www.amazon.es/dp/B0CBWZBB63) | 30 pairs | 8.99 € |
| Nickel strip | [Pure nickel 0.15 × 5 × 100 mm](https://www.amazon.es/dp/B0D9KCBV8R) (two layers) | 40 | 7.49 € |
| M3 × 5 socket head (ISO 4762 / DIN 912) | [M3 × 5, pack of 10](https://www.amazon.es/dp/B0BNJVDSQ6) | 10 | 2.99 € |
| M3 × 10 socket head (ISO 4762 / DIN 912) | [M3 × 10, pack of 10](https://www.amazon.es/dp/B0BNJXQ3CM) (same seller) | 10 | 2.99 € |
| M3 × 10 and × 16 button head (ISO 7380) | [ISO 7380 M3 kit, 6–30 mm](https://www.amazon.es/dp/B0FHVGKK1C) | 640 pcs | 9.49 € |
| Conical springs | not on Amazon.es: from B | | |

**B · AliExpress** (subtotal 12.51 € + 18.67 € shipping, ≈ 3–4 weeks)

| Item | Listing (pick this option) | Quantity | Price |
|---|---|---|---|
| N20 gear motor 3 V 100:1 | [GA12-N20 metal micro gear motor](https://es.aliexpress.com/item/1005003431435613.html) (**100 RPM**, **3 voltios**) | 2 | 0.82 € each |
| Conical springs | [Tower compression springs](https://es.aliexpress.com/item/1005006371644182.html) (**5pcs/0.5x3.5-4.5x7-5**: wire 0.5, Ø7 → Ø3.5–4.5, 5 free) | 5 | 1.94 € |
| SS12D00G3 slide switch | [SS12D00 G2–G4](https://es.aliexpress.com/item/1005006149267814.html) (**SS12D00G3/20PCS**) | 20 | 1.73 € |
| JST-XH 3-pin pair with leads | [Micro JST XH male + female](https://es.aliexpress.com/item/32875429112.html) (**PVC Cables / trío / 10 Conjuntos**) | 10 sets | 1.22 € |
| Nickel strip | [Nickel-plated steel strip, 10 m](https://es.aliexpress.com/item/1005013202072254.html) (**0.1x5mmx10m / Sin enchufe**, three layers) | 10 m | 1.46 € |
| M3 × 5 and × 10 socket head (DIN 912) | [Allen cup head screws](https://es.aliexpress.com/item/1005004124487138.html) (**5mm (full thread)/M3 20pcs** and **10mm (full thread)/M3 20pcs**) | 20 + 20 | 0.97 € + 1.24 € |
| M3 × 10 and × 16 button head (ISO 7380) | [Titanium ISO 7380, sold singly](https://es.aliexpress.com/item/759289709.html) (**M3 Ti / 10 mm** ×5, **M3 Ti / 16 mm** ×2) | 5 + 2 | 0.33 € each |

Notes on substitutes:

- **Motor:** no listing states the shaft. The standard GA12-N20 has a Ø3 × 10 D-shaft; the «DGA12» versions with Ø2.5
  are not this motor.
- **Nickel strip:** 0.3 mm is not sold in small packs, so the strip is stacked to 0.3 mm (as modelled) and cut to
  37 mm: two 0.15 layers (A) or three 0.1 layers (B). It is 5 mm wide, under the 5.5 mm the holder allows. B is
  nickel-plated steel: solder its lead with flux.
- **Springs:** B's tip (Ø3.5–4.5) matches the modelled Ø4 and its 5 mm free length needs less compression than the
  first pick ([0.5x3x7x8](https://es.aliexpress.com/item/1005010419153662.html), 10 pcs, 3.79 €). To check on arrival:
  that it compresses to 2.0 mm.
- **Button head screws:** M3 × 10 for idler axles 1–3 and × 16 for the transfer axle must be ISO 7380 (head 1.65 tall,
  2 mm hex): socket heads (3.0 tall) and «ultra-thin» wafer heads (wider than Ø5.5) do not fit the design.
- **JST-XH:** buy male + female pairs; «double-end same» cables have the same housing at both ends and do not mate.

From the Arduino kit, not ordered: 2 red or yellow 5 mm LEDs, their 2 resistors of 100–220 Ω and the hook-up wire
(spec m16 and m17). The robot uses no nuts or steel pins: every screw is M3 and self-tapping into a printed pilot.

## Table

**Have**: how many are in the workshop (`?` = not counted yet). **Source**: «To buy», or «Arduino kit» if it is
already in the kit. **Where used**: the file that holds the count.

| Item | Size | Count | Where used | Have | Source |
|---|---|---|---|---|---|
| Gear motor | N20 (GA12-N20), **3 V, 100:1** (Morante, 2026-12-01), metal gearbox, Ø3 × 10 D-shaft (D-cut and body size to measure on arrival; modelled 12 × 10 × 24 mm: gearbox 9 + motor 15 from sellers' drawings, up to 26 in some listings). Replaces the N10 07 type 100:1 (2026-11-27), which no shop had in the elongated 12 × 10 body; same section and shaft, 3 mm longer. Seller's figures at 3 V (generic GA12-N20 listing): no load 100 rpm, stall 1.2 kg·cm at 0.25 A; no-load current not given. The AG13 cells are rated for mA-level drain (VARTA V13GA: 130 mAh at 6.8 kΩ): at the robot's ≈ 0.09 kg·cm it draws ≈ 0.06 A (≈ 20 mA a cell) at ≈ 90 rpm, estimated from those figures with ≈ 0.04 A assumed at no load, not measured. The crank turns ≈ 1:1 with the shaft | 1 | `drive.py` (`N20_W/H/L`, `RATIO`), `drive_verify.py` (`n20-motor`) | ? | To buy |
| Button cells | AG13 / LR44 alkaline, Ø11.6 × 5.4 mm | 6 (3 stacks of 2) | `power.py` (`cells`, `XS`) | ? | To buy |
| Conical spring | Ø7 → Ø4, 2.0 mm compressed | 3 | `power.py` (`springs`, `SPR_R0`, `SPR_R1`) | ? | To buy |
| Nickel strip | 0.3 thick, 37 wide, 5.5 long (cut piece) | 1 | `power.py` (`strip`, `STRIP_T`, `NSX`) | ? | To buy |
| Slide switch | SS12D00, SPDT, body 8.6 × 3.5 × 3.6, lever 1.5 × 3.0 × 1.5 | 1 | `power.py` (`switch`), part `ss12d00-switch` | ? | To buy |
| Connector pair | JST-XH 3-pin, 2.5 mm pitch, with leads; mated 9.9 × 5.8 × 11.5 | 1 | `power.py` (`jst`) | ? | To buy |
| LED | 5 mm (Ø5, flange Ø5.8), red or yellow (spec m16) | 2 (the big eyes) | `power.py` (`leds`) | ? | Arduino kit |
| Resistor | 100–220 Ω, ¼ W, Ø2.3 × 6.5 | 2 (one per LED) | `power.py` (`leds`, `RES_*`) | ? | Arduino kit |
| Hook-up wire | thin, a few short leads (switch, LEDs, JST) | not counted (wires take no volume, spec m3) | spec m17 | ? | Arduino kit |
| Socket head screw | M3 × 5 | 2 (keel, from below) | `drive.py` (`KEEL_LEN`, `KEEL_SCREWS`) | ? | To buy |
| Socket head screw | M3 × 10 | 2 (strap of the transfer cheek; cell holder to the drive unit) | `drive_verify.py` (`SCREWS["strap-screw"]`); `power.py` (`M3_L`) | ? | To buy |
| Button head screw | M3 × 10, ISO 7380 | 3 (idler axles 1, 2 and 3) | `drive_verify.py` (`SCREWS["axle-1"]` to `axle-3`, `BUTTON`) | ? | To buy |
| Button head screw | M3 × 16, ISO 7380 | 1 (transfer axle) | `drive_verify.py` (`SCREWS["transfer-pin"]`, `BUTTON`) | ? | To buy |

Socket head screws are ISO 4762 (head Ø5.5 × 3.0, 2.5 mm hex key); button heads are ISO 7380 (head Ø5.7 × 1.65, 2 mm hex
key), used where there is no room for a printed rim. All are self-tapping into PLA pilots of Ø2.5 (assumed; the coupon c2,
which Morante skipped, is replaced by the S 1.0 coupons in [Open items](build-log.md#open-items)). The robot has no nuts or
steel pins.

Rows of the old chassis designs (M3 screws and nuts, Ø3 steel pins, 2-pin JST, perfboard, printed battery
compartment, the test frame, gear train test and base v1 hardware) were removed: r00 does not use them. The archive
tags (`pre-redesign-2026-11-17`) keep them.

Tools in the workshop (for `ACCESS` in the CAD checks and the kit): screwdrivers, hex keys, pliers, caliper.
