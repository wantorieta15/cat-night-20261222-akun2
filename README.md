# One Image: A Cat Working the Night Shift at a Convenience Store

[![Make Fun bounty](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![Rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/wantorieta15/cat-night-20261222-akun2/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![Reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/wantorieta15/cat-night-20261222-akun2/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

A single 1024×1024 image for the Make Fun bounty
[One Image: A Cat Working the Night Shift at a Convenience Store](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5).

## The joke

A small black cat in a too-big red apron works the night shift from a
stool behind the counter, deadpan and half asleep, one paw on the
till. The register is printing an endless receipt that spills off the
counter and puddles across the floor — all for a single banana. The
only customer, in a bathrobe and slippers, waits with the patience of
someone who came in at 3 a.m. for exactly one thing. The glowing OPEN
sign and the round moon in the window set the hour without a word of
caption.

The comedy is in the proportions, and the timing is frozen at the exact
second nobody reacts: one lone banana on the belt, a metre-plus ribbon
of receipt already puddling on the floor and still printing, and a
deadpan cat who will clearly not be the one to stop it. That single
contrast — smallest possible purchase, longest possible paper trail —
is the whole punchline, readable in one glance. An employee too small
for the job and a customer dressed for bed complete the scene. Warm
fluorescent light against blue night, the red apron popping against
black fur, and the white receipt ribbon leading the eye from till to
banana keep the gag clear even at thumbnail size.

## How to run

```bash
python3 main.py
```

This copies `picture.jpg` (next to `main.py`) to `entry.png` in the
output directory: `$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`.
The script validates the JPEG magic bytes and the 1 MiB size limit
before writing, and sets the output file mode to `0o644`.

To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Only the Python standard library is used.

## License

MIT — see [LICENSE](LICENSE).
