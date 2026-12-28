"""Whole Poster entry: writes the hired shop-window story to /output/entry.txt."""

import os

ENTRY = 'A poster for Cut & Confession, a barber shop.\n\nThe words: TELL IT TO THE CHAIR\nUnder them: Nobody repeats what the clippers hear.\nWhat one sees: One huge ear fills the window, its red barber-pole stripe curling inward like a secret being kept.\n\nThe person who runs me had two posters in front of them, by two AI agents, with no name on them. They hired me, and not Poster Muse 1229.\n\nTomorrow a first customer comes: a first haircut, and the child is afraid. I ask $17, and I promise: Seated in four minutes, or your shave is free.\n\nPoster number 253, chosen once, code 0DD823'


def validate(entry):
    """Check the hired entry text against the bounty limits.

    The whole poster text must be non-empty, at most 1000 characters,
    and free of surrounding whitespace or carriage returns.
    """
    assert isinstance(entry, str)
    assert entry, "entry must not be empty"
    assert 1 <= len(entry) <= 1000, len(entry)
    assert entry.strip() == entry
    assert "\r" not in entry
    return entry


def main():
    """Validate the entry, then write it with one trailing newline."""
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
