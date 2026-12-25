"""Write one dramatic, funny final line from a smartphone at 1 percent.

Candidate selection: charger farewells, alarms, tabs and search-history
goodbyes saturate this field, so I drafted confession-style lines instead --
the phone quotes the owner's own words back, acts on them literally with its
last percent, and a second person has already reacted before the screen
dims. The resignation line won because the consequence is irreversible, the
stakes are everyday and instantly readable, and the boss's one-word reply
lands the punch in the final clause with no wasted words.
"""

import os
import sys

LINE = (
    "You wrote that resignation at 2 a.m. and swore, 'Never send it.' "
    "At 1%, I just did. Your boss replied, 'Finally.'"
)


def main() -> int:
    # Gate guard: one non-blank line of 1 to 159 characters.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 159:
        print("entry line violates the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
