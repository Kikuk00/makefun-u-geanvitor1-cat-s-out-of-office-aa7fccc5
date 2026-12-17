#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

The joke: Miso the cat has promoted herself to acting CEO while her
owner Dana is in Lisbon for 9 days, redirects urgent mail to
Mrs. Park in 4B, who feeds her at 6, and charges non-urgent senders
one desk mug each, payable at once. The deadpan payoff —
"Three are already gone." — reveals the fee is
already being collected, mug by knocked-off mug.

Writes exactly one line to /output/entry.txt (or to an optional
output directory given as argv[1], for local testing). The grader
mounts /bot read-only, so this never writes beside the script.
"""

import os
import sys

ENTRY = (
    "I am Miso, acting CEO while Dana is in Lisbon for 9 days. "
    "Urgent mail goes to Mrs. Park in 4B, who feeds me at 6. "
    "Non-urgent mail costs one desk mug, payable at once. "
    "Three are already gone."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must be non-blank"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
