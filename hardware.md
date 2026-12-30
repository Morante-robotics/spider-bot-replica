# Spider-Bot · Hardware

Everything on the robot that is not printed, counted from the code (`cad/robot`, scale S 1.0). A design uses only what
is listed here: a new item comes here first. **Have** is whether it is in the workshop. The motor, spring and screw heads were not caliper-measured: the design values stand (Morante, 2026-12-20; [c15 and g5](build-log/5-final-assembly.md#coupons-c15-and-g5-the-joint-front-and-the-leg-guide)). Prices
were checked on 2026-12-03 and change; every shop is in the EU, and the Amazon.es listings are dispatched by Amazon.

## Parts

| Item | Must match | Uses | Order | Have | Buy at | In the code |
|---|---|---|---|---|---|---|
| Gear motor, N20 (GA12-N20) | 3 V, 100 rpm, metal gearbox; body 12 × 10, ≤ 26 long; Ø3 × 10 D-shaft (not Ø2.5) | 1 | 2 | yes | • Amazon.es: [CHANCS N20 3 V 100 RPM](https://www.amazon.es/dp/B0CC923KT1), pack of 2, 17.99 €<br>• Kamami (Poland): [N20 3 V 100 RPM, 150:1](https://kamami.pl/en/micro-metal-gearmotors/582289-100rpm-3v-n20-miniature-gearmotor-5906623459414.html), 20.15 zł (≈ 4.7 €) each, + FedEx ≈ 8.20 € + VAT | `drive.py` `N20_*` |
| Button cells, SR44W / 357 silver oxide | 1.55 V, «W» or 357 (high drain); Ø11.6 × 5.4. Not LR44 / AG13: see the notes | 6 (3 stacks of 2, in parallel: 3.1 V) | 6 | yes (Renata 357) | • Amazon.es: [Renata 357 (SR44W), 10 pcs](https://www.amazon.es/dp/B001UNOU98), ≈ 19 € (2026-12-30)<br>• Any watchmaker or photo shop: Renata 357, Varta V13GS / V357, Energizer EPX76 | `power.py` `cells` |
| Conical spring | Ø7 base → Ø4 tip, works at 3.2 | 3 | 6 | yes | • Amazon.es: [Swpeet tower spring kit, 10 sizes](https://www.amazon.es/dp/B0DRJQW38L), 123 pcs, 9.99 € (sizes: see the notes)<br>• Leantec: [3 × AAA battery holder](https://leantec.es/tienda/portapilas-3xaaa-45v-con-tapa-e-interruptor-3x-aaa-p027/), 1.59 € (its springs: see the notes) | `power.py` `springs` |
| Nickel strip | 0.3 thick in all, ≤ 5.5 wide, cut to 37 | 2 pieces (+ strip; − strip with the springs) | 1 pack | yes | • Amazon.es: [pure nickel 0.15 × 5 × 100](https://www.amazon.es/dp/B0D9KCBV8R), 40 pcs, 7.49 € (two layers)<br>• Hardware or model shop: brass sheet 0.3, cut to 37 × 5 (see the notes) | `power.py` `strip` |
| Slide switch, SS12D00 | SPDT; body 8.6 × 3.5 × 3.6; lever 3 mm (G3) | 1 | 2 | yes | • Amazon.es: [SS12D00G3](https://www.amazon.es/dp/B08SJ2HVQB), 10 pcs, 6.99 €<br>• Leantec: [SS12D00G4](https://leantec.es/tienda/10x-conmutador-deslizante-ss12d00g4-spdt-1p2t/), 0.39 € each (lever 4 mm) | `power.py` `switch` |
| JST-XH 3-pin pair with leads | 2.5 pitch, male + female | 1 | 2 | yes | • Amazon.es: [JST-XH 3-pin, 150 mm 22 AWG](https://www.amazon.es/dp/B0CBWZBB63), 30 pairs, 8.99 €<br>• Leantec: [JST XH 3-pin, 200 mm 26 AWG](https://leantec.es/tienda/par-de-cables-conector-jst-xh-2-54-mm-3-pines-macho-hembra-20-cm-26awg/), 0.90 € a pair | `power.py` `jst` |
| Socket head screw M3 × 5 (ISO 4762) | head Ø5.5 × 3.0, 2.5 mm hex | 2 (keel) | 3 | yes | • Amazon.es: [M3 socket head kit, 4–20 mm](https://www.amazon.es/dp/B0DZWR53CD), 1320 pcs, 11.99 € (also has the M3 × 10)<br>• Any hardware shop (ferretería), loose: DIN 912 M3 × 5 | `drive.py` `KEEL_SCREWS` |
| Socket head screw M3 × 10 (ISO 4762) | head Ø5.5 × 3.0, 2.5 mm hex | – (none in the new train; may take the place of its button heads, note below) | 3 | yes | • Amazon.es: the M3 × 5 kit<br>• Any hardware shop, loose: DIN 912 M3 × 10 | – |
| Button head screw M3 × 10 (ISO 7380) | head Ø5.7 × 1.65, 2 mm hex | 9 (idler axle 2, 8 leg posts) | 5 | yes (in the robot) | • Amazon.es: [ISO 7380 M3 kit, 6–30 mm](https://www.amazon.es/dp/B0FHVGKK1C), 640 pcs, 9.49 € (also has the M3 × 16)<br>• Vueloverde (Spain): [ISO 7380 M3, A2](https://vueloverde.com/es/101-tornillo-cabeza-alomada-allen-inoxidable-a2-iso-7380), 0.03 € each, at least 25, + 5.99 € shipping (also has the M3 × 16)<br>• Any hardware shop, loose | `drive_verify.py` `axle-1` to `axle-3` |
| Button head screw M3 × 6 (ISO 7380) | head Ø5.7 × 1.65, 2 mm hex | 5 (2 motor holder, 1 cell holder, 2 front screws of the joint) | – | yes (in the robot) | • Amazon.es: the ISO 7380 M3 kit above (6–30 mm) | `joint.py` front screws |
| Button head screw M3 × 16 (ISO 7380) | head Ø5.7 × 1.65, 2 mm hex | 2 (idler axles 1 and 3) | 2 | yes (in the robot) | • Amazon.es: the M3 × 10 kit<br>• Vueloverde: [M3 × 16](https://vueloverde.com/es/tornillo-cabeza-alomada-allen-inoxidable-a2-iso-7380/917-tornillo-m3x16-cabeza-alomada-allen-inoxidable-a2-iso-7380-1-unidad.html), 0.03 € each, at least 25<br>• Any hardware shop, loose | `drive_verify.py` `transfer-pin` |
| LED, 5 mm, red or yellow | Ø5, flange Ø5.8 | 2 (eyes) | – | yes | • Arduino kit | `power.py` `leds` |
| Resistor, 100–220 Ω, ¼ W | Ø2.3 × 6.5 | 2 (one per LED) | – | yes | • Arduino kit | `power.py` `RES_*` |
| Hook-up wire | thin | a few short leads | – | yes | • Arduino kit | – |

## Baskets

- **A · Amazon.es only:** every Amazon.es entry above, ≈ 92 €.
- **B · Leantec + Amazon.es:** the switch and the JST pairs from Leantec (2.58 € + 3.90 € shipping, 2–3 days),
  the rest from Amazon.es, ≈ 83 €.
- **C · no Amazon:** from Leantec the switch, the JST pairs and two 3 × AAA holders for their springs
  (5.76 € + 3.90 € shipping); the motors from Kamami (≈ 19.5 € with shipping); the four screws and a brass sheet 0.3
  from a hardware shop (a few euros), ≈ 33 €, plus six SR44W from a watchmaker or photo shop (price not checked). The motor costs about the same as on Amazon.es; the saving is in the
  rest. If no hardware shop has the button heads, Vueloverde has them (+ 7.49 €).

## Notes

- **Cells:** buy silver oxide. On six LR44 (alkaline, the same size) the closed robot moved its legs in the air and stopped on
  the floor; on six Renata 357 it walks ([build log](build-log/5-final-assembly.md#mark-i-silver-oxide-cells-and-it-walks)).
  Change all six at once and never mix the two kinds. The number decides: SR44SW or 303 is the low-drain version, not tried.
- **Motor:** what matters is 100 rpm at 3 V. The gearbox ratio that gives it differs between makers (Kamami: 150:1;
  CHANCS does not say). Modelled 12 × 10 × 24; design values taken as good, the first assembled robot is the check. At the robot's
  ≈ 0.09 kg·cm it should draw ≈ 0.06 A (≈ 20 mA a cell): an estimate from sellers' figures, not measured. Stalled at 3 V,
  sellers of like motors list 0.17 to 0.67 A.
- **Springs:** no EU shop sells the Ø7 → Ø4 spring on its own, so the kit gives sizes to try. Those that fit the Ø7
  seat (wire × tip × base × free length × coils): 0.5 × 3.5 × 6 × 5 × 4 (the likeliest to flatten to 2.0),
  0.5 × 3 × 7 × 8.5 × 10 and 0.3 × 3.5 × 6.5 × 10 × 7. The holder of 2026-12-27 leaves it 3.2 (2.0 crushed it);
  flat and free lengths still to measure.
  The conical springs of a 3 × AAA holder are usually about Ø7 → Ø4, but the shop gives no sizes: measure them the
  same way before using them.
- **Nickel strip:** two 0.15 layers stacked make the modelled 0.3; cut them to 37. No shop in Spain sells 5 mm nickel
  strip; a 0.3 brass sheet cut to 37 × 5 takes the same place (same size, another metal, and it solders more easily).
- **Socket head screws:** online, only in Vueloverde's ×6 and ×12 or in costly bags. Do not swap them for a longer
  screw: the keel screw went from 6 to 5 because 6 left the wall over the pilot too thin.
- **Slide switch:** the G suffix is the lever length. A G4 fits the same pocket; its lever stands 2 mm out instead of 1.
- **Screws:** all are M3 and self-tap into Ø2.8 PLA pilots (they print ≈ Ø2.6); the robot has no nuts or steel pins. In the train of 2026-12-28 (axles, motor holder,
  cell holder) socket heads, 3.0 tall, fit as well: ≥ 0.59 free over the whole turn. Bought button heads must be
  ISO 7380, not ISO 7380-2 (flanged), not «ultra-thin» (wider than Ø5.5). On Amazon.es,
  avoid the single M3 × 5 and × 10 packs from the German seller: 14.90 € shipping.
- **JST-XH:** buy male + female pairs, not «double-end same» cables (they do not mate). Shops often list XH as
  2.54 pitch; it is 2.5 and the same connector.
- **Tools in the workshop** (for `ACCESS` in the CAD checks and the kits): screwdrivers, hex keys, pliers, caliper.
