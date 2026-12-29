# Workshop kits

## The assembly manual

[`assembly-manual/`](assembly-manual/) is the whole robot's build, for the public and for the bench:
**[open it](https://morante-robotics.github.io/spider-bot-replica/kits/assembly-manual/manual.html)**. What to print
(the plates of [`print/robot/`](../print/robot/)), what to have on the table, the electronics joint by joint with a
picture of each, one picture per assembly step with «Right if…», and the first run.

`notes.json` holds the text, written by hand; the electronics pictures (`elec-*.png`) come from
`uv run python kits/assembly-manual/pictures.py`; the page and the other pictures are made from the CAD by:

    uv run rh kit cad/robot/verify.py kits/assembly-manual --manual --notes kits/assembly-manual/notes.json

It prints `complete`, or the number of MISSING lines the notes still have to fill, and records what it was made from
in `sources.json`: a change to the CAD, the fits, the plates or the notes makes it stale until it is made again
(`uv run rh fresh check`; CI and the pre-commit hook refuse a stale one in a milestone commit: a plate, a kit
or the build log). `--embed --name <file>.html` writes a one-file
copy to send to a phone.

## Archived step kits

One page per print-and-assemble step, used before the manual existed; each is kept at a git tag.

| Kit | Step | Tag |
|---|---|---|
| [01-batch-1-test-leg](https://github.com/Morante-robotics/spider-bot-replica/tree/batch-1-kit-2026-11-24/kits/01-batch-1-test-leg) | Robot batch 1 at scale 0.70 (failed) | `batch-1-kit-2026-11-24` |
| [02-s1-coupons-and-plates](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/02-s1-coupons-and-plates) | Coupons batch 1 at S 1.0 | `kits-archive-2026-12-13` |
| [03-s1-coupons-batch-2](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/03-s1-coupons-batch-2) | Coupons batch 2: leg snap and body snap | `kits-archive-2026-12-13` |
| [04-s1-robot-batch-1](https://github.com/Morante-robotics/spider-bot-replica/tree/kits-archive-2026-12-13/kits/04-s1-robot-batch-1) | Robot batch 1 at S 1.0: base, mechanism, leg 0 | `kits-archive-2026-12-13` |
