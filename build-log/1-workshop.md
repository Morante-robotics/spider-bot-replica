# Spider-Bot · Workshop

Part of the [build log](../build-log.md): its [contents](../build-log.md#contents) and [glossary](../build-log.md#glossary).

## Workshop

The printer is a Bambu Lab P2S Combo (with AMS). Before printing robot parts, it was calibrated and given a first,
useful print. All Spider-Bot parts are printed in PLA.

### Printer calibration

**Phase 0 · Workshop · 2026-10** · Status: ✅ done

> **In short.** The P2S runs its automatic calibration before its first print. Nothing to set by hand.

<img src="images/p2s-calibration.gif" width="320" alt="The P2S with an empty AMS: the head moves over the bare plate while the screen shows the calibration">

*Fig. 1 · The P2S running its automatic calibration. The head moves over the empty plate and the screen shows each step.*

### First print: purge waste bin

**Phase 0 · Workshop · 2026-11-09** · Status: ✅ done

> **In short.** The first real print is a bin that catches the filament the printer purges at the back on every
> filament change. It came out right, so the printer is ready for robot parts.

#### Steps

1. Model: [P1S, P2S, X2D Poop Bin by Pichler](https://makerworld.com/models/1603348) on MakerWorld. Pick the print
   profile **«P2S (10 mm higher) / without Purge Line Corner / with Logo»**: the P1S profile is 10 mm too low for
   the P2S. For a P2S with the exhaust fan, use the X2D / P2S profile instead.
2. Filament: Bambu PLA Basic, black.
3. Print, then slide the bin's foot tab under the printer, below the purge chute.

#### Result

Smooth walls, no visible defects (Fig. 1c).

<table>
<tr>
<td width="50%"><img src="images/purge-waste-box-printing.gif" width="320" alt="The P2S printing the bin upright, still in progress"></td>
<td width="50%"><img src="images/purge-waste-box-almost-done.jpg" width="320" alt="The bin almost finished inside the lit printer, on the workbench"></td>
</tr>
<tr>
<td><em>Fig. 1a · The first print under way: the bin grows standing up.</em></td>
<td><em>Fig. 1b · Half an hour later, the bin almost done.</em></td>
</tr>
<tr>
<td width="50%"><img src="https://github.com/Morante-robotics/spider-bot-replica/blob/pre-redesign-2026-11-17/images/purge-waste-box-1.jpg?raw=true" width="320" alt="Purge waste bin"></td>
<td width="50%"></td>
</tr>
<tr>
<td><em>Fig. 1c · The bin under the printer's purge chute.</em></td>
<td></td>
</tr>
</table>

[↑ Contents](../build-log.md#contents)
