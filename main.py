#!/usr/bin/env python3
"""Write one line describing the cat to /output/entry.txt.

Deterministic, standard library only: no network, no clock, no randomness.
Gate: UTF-8 text of 1 to 200 characters, one line.
"""

import os

# Final after Local Rubric Duel (duel.md): candidate B won 7/9 pair-games,
# 3/3 passes, rubric 14/15 — scar-nosed street tabby, warung shutter before
# dawn, steals only the tempeh, leaves the rice to the chickens.
LINE = (
    "Mbah, a scar-nosed street tabby, queues at the warung shutter before "
    "dawn, steals only the tempeh, and leaves the rice to the chickens she "
    "terrorises."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE:
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-200 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
