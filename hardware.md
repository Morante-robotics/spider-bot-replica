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

Checked 2026-12-03; prices change. AliExpress was dropped (customs fees), so every item now ships from inside the EU.
Two baskets: **A** is Amazon.es alone, **B** moves the small parts to Leantec (a Spanish shop) and keeps the rest on
Amazon.es. Every Amazon.es listing below is dispatched by Amazon (free shipping above the order minimum, delivery in
about a week). A local supermarket or hardware shop also sells the LR44 cells.

**A · Amazon.es only** (≈ 79 €)

| Item | Listing (pick this option) | Pack | Price |
|---|---|---|---|
| N20 gear motor 3 V 100 rpm | [CHANCS N20 3 V 100 RPM, Ø3 × 10 D-shaft](https://www.amazon.es/dp/B0CC923KT1) | 2 | 17.99 € |
| Conical springs | [Swpeet tower spring kit, 10 sizes](https://www.amazon.es/dp/B0DRJQW38L) (sizes to try: see the notes) | 123 pcs | 9.99 € |
| AG13 / LR44 cells | [AG13 LR44 alkaline, 20 pcs](https://www.amazon.es/dp/B098SLL8GW) | 20 | 5.99 € |
| SS12D00G3 slide switch | [SS12D00G3, 10 pcs](https://www.amazon.es/dp/B08SJ2HVQB) | 10 | 6.99 € |
| JST-XH 3-pin pair with leads | [JST-XH 3-pin male + female, 150 mm 22 AWG](https://www.amazon.es/dp/B0CBWZBB63) | 30 pairs | 8.99 € |
| Nickel strip | [Pure nickel 0.15 × 5 × 100 mm](https://www.amazon.es/dp/B0D9KCBV8R) (two layers) | 40 | 7.49 € |
| M3 × 5 and × 10 socket head (ISO 4762 / DIN 912) | [M3 socket head kit, 4–20 mm](https://www.amazon.es/dp/B0DZWR53CD) (50 × 5 mm, 30 × 10 mm) | 1320 pcs | 11.99 € |
| M3 × 10 and × 16 button head (ISO 7380) | [ISO 7380 M3 kit, 6–30 mm](https://www.amazon.es/dp/B0FHVGKK1C) | 640 pcs | 9.49 € |

**B · Leantec + Amazon.es** (≈ 66 €)

| Item | Shop: listing (pick this option) | Quantity | Price |
|---|---|---|---|
| SS12D00 slide switch | Leantec: [SS12D00G4](https://leantec.es/tienda/10x-conmutador-deslizante-ss12d00g4-spdt-1p2t/) (G4: lever 1 mm longer, see the notes) | 2 | 0.39 € each |
| JST-XH 3-pin pair with leads | Leantec: [JST XH 3-pin male + female, 200 mm 26 AWG](https://leantec.es/tienda/par-de-cables-conector-jst-xh-2-54-mm-3-pines-macho-hembra-20-cm-26awg/) | 2 pairs | 0.90 € each |
| AG13 / LR44 cells | Leantec: [AG13 / LR44 1.5 V](https://leantec.es/tienda/pila-de-boton-ag13-lr44-gp76a-l1154-357-a76-v13ga-1-5v/) | 12 | 0.18 € each |
| Shipping | Leantec, Correos Paq72 (2–3 days; free from 45 €) | | 3.90 € |
| Motor, springs, nickel strip, screws | Amazon.es: the same listings as in A | | 56.95 € |

**Another motor (EU shop):** Kamami (Poland), [N20 3 V 100 RPM, 150:1](https://kamami.pl/en/micro-metal-gearmotors/582289-100rpm-3v-n20-miniature-gearmotor-5906623459414.html),
20.15 zł (≈ 4.7 €) each, 2 in stock. It states its figures (Ø3 × 10 D-shaft, stall 0.9 kg·cm, 0.035–0.29 A at 3 V), which
the Amazon listings do not; FedEx to Spain ≈ 8.20 € + VAT, 3–7 days, so 2 motors cost about the same as the CHANCS pair.

Notes on substitutes:

- **Motor:** what matters is 100 rpm at 3 V, the body (12 × 10, ≤ 26 mm long) and the Ø3 D-shaft; the gearbox ratio
  that gives 100 rpm differs between makers (Kamami: 150:1). CHANCS gives a no-load current of 0.02 A and «torque
  0.1 kg» (unit not stated). The «DGA12» versions with a Ø2.5 shaft are not this motor.
- **Springs:** no shop in the EU sells the Ø7 → Ø4 spring alone, so the kit gives several sizes to try. Its sizes (wire ×
  tip × base × free length × coils) that fit the Ø7 seat: **0.5 × 3 × 7 × 8.5 × 10** (base as modelled), **0.5 × 3.5 × 6 ×
  5 × 4** and **0.3 × 3.5 × 6.5 × 10 × 7**. To check on arrival: that it compresses to 2.0 mm. With few coils and a big
  step in diameter the coils nest inside each other and go flatter, so 0.5 × 3.5 × 6 × 5 × 4 is the likeliest.
- **Nickel strip:** 0.3 mm is not sold in small packs, so the strip is stacked to 0.3 mm (as modelled) from two 0.15
  layers and cut to 37 mm. It is 5 mm wide, under the 5.5 mm the holder allows.
- **Slide switch:** the G suffix is the lever length (G3 = 3 mm, as modelled). Leantec's G4 fits the same pocket and its
  lever stands 2 mm out of the body instead of 1 mm.
- **Socket head screws:** the two single packs on Amazon.es from a German seller (M3 × 5 and × 10, 2.99 € each) add
  14.90 € shipping, so A takes the kit dispatched by Amazon. Its heads are to check on arrival: Ø5.5 × 3.0 (ISO 4762).
- **Button head screws:** M3 × 10 for idler axles 1–3 and × 16 for the transfer axle must be ISO 7380 (head 1.65 tall,
  2 mm hex): socket heads (3.0 tall), «ISO 7380-2» flanged heads and «ultra-thin» wafer heads (wider than Ø5.5) do not
  fit the design.
- **JST-XH:** buy male + female pairs; «double-end same» cables have the same housing at both ends and do not mate.
  Shops often list XH as 2.54 mm pitch; it is 2.5 mm and the same connector.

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
