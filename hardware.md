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
| Nickel strip, 0.3 mm thick in all (two 0.15 mm layers, each a 37 × 5 mm piece) | 1 piece | a pack of pre-cut 100 mm strips |
| JST-XH 3-pin connector, male and female pair with leads | 1 pair | 2 pairs |
| SS12D00 slide switch (SPDT, panel) | 1 | 2 |
| M3 socket head screw (ISO 4762), 5 mm | 2 | 3 |
| M3 socket head screw, 10 mm | 2 | 3 |
| M3 button head screw (ISO 7380), 10 mm | 3 | 5 |
| M3 button head screw (ISO 7380), 16 mm | 1 | 2 |

### Where to buy

Two shops cover everything (prices checked 2026-12-01). Amazon.es (shipped within Spain) has everything except the
small conical springs, which only AliExpress sells. The motor goes in the same AliExpress order because it is cheaper
there. Amazon.es also sells the motor if it is needed sooner (listed at the end).

| Item | Shop | Listing (pick this option) | Pack | Price |
|---|---|---|---|---|
| N20 gear motor 3 V 100:1 | AliExpress | [GA12-N20 metal micro gear motor](https://es.aliexpress.com/item/1005003431435613.html) (Voltaje **3 voltios**, Velocidad **100 RPM**) | 1 (order 2) | 0.82 € each + 2.40 € shipping, arrives in ≈ 3–4 weeks |
| Conical springs | AliExpress | [304 stainless tower springs](https://es.aliexpress.com/item/1005010419153662.html) (Longitud **0.5x3x7x8**: wire 0.5, Ø3 → Ø7, 8 free) | 10 | 3.79 € |
| AG13 / LR44 cells | Amazon.es | [AG13 LR44 alkaline, 20 pcs](https://www.amazon.es/dp/B098SLL8GW) | 20 | 5.99 € |
| SS12D00G3 slide switch | Amazon.es | [SS12D00G3, 10 pcs](https://www.amazon.es/dp/B08SJ2HVQB) | 10 | 6.99 € |
| JST-XH 3-pin pair with leads | Amazon.es | [JST-XH 3-pin male + female, 150 mm 22 AWG](https://www.amazon.es/dp/B0CBWZBB63) | 30 pairs | 8.99 € |
| Nickel strip | Amazon.es | [Pure nickel 0.15 × 5 × 100 mm](https://www.amazon.es/dp/B0D9KCBV8R) | 40 | 7.49 € |
| M3 × 5 socket head (ISO 4762 / DIN 912) | Amazon.es | [M3 × 5, pack of 10](https://www.amazon.es/dp/B0BNJVDSQ6) | 10 | 2.99 € |
| M3 × 10 socket head (ISO 4762 / DIN 912) | Amazon.es | [M3 × 10, pack of 10](https://www.amazon.es/dp/B0BNJXQ3CM) (same seller) | 10 | 2.99 € |
| M3 × 10 and × 16 button head (ISO 7380) | Amazon.es | [ISO 7380 M3 kit, 6–30 mm](https://www.amazon.es/dp/B0FHVGKK1C) | 640 pcs | 9.49 € |

Notes on substitutes:

- **Motor:** neither listing states the shaft. The standard GA12-N20 has a Ø3 × 10 D-shaft; the «DGA12» versions with
  Ø2.5 are not this motor. Faster option on Amazon.es: [Garosa GA12-N20 3 V 100 RPM](https://www.amazon.es/dp/B085NLFKDK)
  (18.71 €).
- **Nickel strip:** 0.3 mm is not sold in small packs, so the strip is two 0.15 mm layers (0.3, as modelled), cut to
  37 mm. It is 5 mm wide, under the 5.5 mm the holder allows.
- **Springs:** the Ø3 tip is smaller than the modelled Ø4, so the spring takes less room than in the model. To check on
  arrival: that it compresses to 2.0 mm. Other options in the same listing: 0.3x3.5x6.5x10 (softer) and 0.4x4x6x10.
- **Button head screws:** no shop sells M3 × 10 and × 16 ISO 7380 in packs of 10, so a kit is the cheapest way.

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
