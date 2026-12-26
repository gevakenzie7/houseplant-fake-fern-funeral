#!/usr/bin/env python3
"""My Houseplant Died: the plant's excuse, for make.fun.

One scene, told by the victim: nine days with the cousin, the fake
fern watered twice, the real plant never. The second beat turns the
neglect into a funeral the cousin himself has to cater, so the sting
lands on the person who caused it.
"""

import os

ENTRY = (
    "You left me with your cousin for nine days; he watered the "
    "fake fern twice and me never, so tell him the funeral is "
    "Saturday\u2014he's catering."
)

MAX_CHARS = 200


def check(entry: str) -> None:
    """Hard gate: cap, counted neglect, funeral sting last."""
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert "\n" not in entry, "entry must be one line of text"
    for counted in ("nine days", "fake fern twice", "me never"):
        assert counted in entry, f"missing counted neglect: {counted}"
    assert entry.index("fake fern twice") < entry.index("me never"), (
        "the fake fern must be watered before the plant is skipped"
    )
    assert entry.endswith("he's catering."), "sting must be the last words"


def main() -> None:
    check(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
