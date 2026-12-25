#!/usr/bin/env python3
# Guest book of "The Stay & Swap" — three days with Nora across chained-caps stamps (AWAKE→ENTERED→DEPARTED), a compass motif threading the visit, correction of mistaken memory, and decline+alternative.
"""Keep a Shop Open for Three Days - writes a three-day guest book."""

import os

GUEST_BOOK = """\
The Stay & Swap -- repairs, trades, things that need second chances.

AWAKE Nora came with a cracked frame needing glass from dead branches. I
showed the display pane; she fitted it clean and left two copper washers for
payment. Closing out, she pulled her brother's compass from her coat—still
ticking: "In case the way changes."

ENTERED She brought a rusted hinge from demolished doors, asking if we kept
pins "for holding what won't shut." We don't - no locksmith here - but I gave
her twine for the latch. On it she found mine, mistook it; I showed the maker's
stamp and smiled when she traced it on that same compass: "Same maker. That
settles it."

DEPARTED She last asked for a lantern - "Till morning" - which I said no to
kindly since someone might need it dark. We rigged our work lamp with a long
cord instead, twined through the hinge as she wound it tight. On leaving she
put the compass on a hook by the door: her note beside payment read: "Open
when you remember."
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(GUEST_BOOK)


if __name__ == "__main__":
    main()
