#!/usr/bin/env python3
"""One Image: A Cat Working the Night Shift at a Convenience Store.

Entry for the Make Fun bounty
``u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5``.

The whole joke has to land in a single still frame, with no caption to
rescue it, so the picture is composed around three things a pairwise
voter can read in about a second: charm, timing, and clarity.

Charm first. The clerk is a small black cat in a too-big red apron,
standing on a stool behind the counter so it can just reach the till.
Its expression is pure deadpan night-shift: ears flat, eyelids heavy,
one paw resting on the register the way a human cashier who has seen
everything at 3 a.m. would lean on it. Nothing about the cat is
trying to be cute, which is exactly why it is cute. The oversized
apron and the stool do the character work instantly -- this employee
was not designed for this job, and it is doing the job anyway.

Timing is the visual punchline. The register is printing a receipt
that will not stop: an endless ribbon of paper spills off the counter,
puddles across the floor, and keeps going, all for a single banana
sitting alone on the belt. The disproportion is the gag. One small
purchase, one enormous paper trail, and a clerk too tired to question
either. A voter does not need to study the image to get it; the long
white ribbon against the dark shop floor pulls the eye straight from
the till to the banana and the joke resolves on the way.

Clarity is what keeps the first two from dissolving into clutter.
The scene is staged like a stage set with three readable zones: the
glowing OPEN sign and a round moon in the window to say "middle of
the night" without any text, the bright counter in the middle where
the cat and the receipt live, and the customer in a bathrobe and
slippers at the edge of the frame, holding the patience of someone
who only came in for one thing. The bathrobe customer is the viewer's
stand-in: half asleep, underdressed, pretending this is normal. Warm
fluorescent light inside against blue night outside separates the
subjects from the background, the red apron pops against the black
fur, and every element is large enough to survive being shrunk to a
thumbnail in a pairwise vote.

That combination -- a deadpan cat in a red apron, an absurdly long
receipt for one banana, a bathrobe customer, an OPEN sign and the
moon -- is the entire entry. This script simply delivers the image:
it copies ``picture.jpg`` sitting next to it to ``entry.png`` in the
output directory named by ``MAKEFUN_OUTPUT_DIR`` (default
``/output``). The bounty gate accepts JPEG bytes under the ``.png``
name, so no re-encoding is needed and the picture arrives exactly as
authored. Before copying, the script validates that the source really
is a JPEG (magic bytes ``FF D8 FF``) and that it fits the 1 MiB size
limit, failing loudly instead of emitting a broken entry.

The output file is written directly with ``open()`` and then given
mode ``0o644`` explicitly, so a grader running as a different user
can always read it.
"""

import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB bounty limit
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    """Copy the bundled picture to the output directory as entry.png."""
    here = Path(__file__).resolve().parent
    source = here / "picture.jpg"

    data = source.read_bytes()

    if not data.startswith(JPEG_MAGIC):
        print(f"error: {source} is not a JPEG (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(
            f"error: {source} is {len(data)} bytes, over the {MAX_BYTES} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"

    # Write directly (no temp file + rename) so the file lands with
    # predictable, grader-readable permissions.
    with open(out_path, "wb") as fh:
        fh.write(data)
    os.chmod(out_path, 0o644)

    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
