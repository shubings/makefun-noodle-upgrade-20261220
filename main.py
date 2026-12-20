"""One sentence (max 180 chars): the best instant-noodle upgrade.

Construction: a single, practical upgrade -- one egg yolk whisked into
the hot seasoning broth, carbonara-style -- described with sensory
payoff (silky, golden, clings to every strand) so a chef judge gets
deliciousness, practicality, and vivid detail in one breath.
"""

import os

ENTRY = (
    "Whisk an egg yolk into the steaming seasoning broth and toss the "
    "noodles through it, turning thin soup into a silky, golden sauce "
    "that clings to every strand like carbonara."
)
LIMIT = 180  # one-sentence cap, asserted before writing


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
