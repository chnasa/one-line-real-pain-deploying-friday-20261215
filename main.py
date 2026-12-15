"""One Line, Real Pain: Deploying on a Friday entry.

Writes one funny line (134 characters, within the 140 gate) about
deploying on a Friday to /output/entry.txt. Deterministic:
no clock, no randomness, no input.
"""

import os

ENTRY = (
    "We shipped the 'tiny' Friday fix at 5:03; by Sunday it had a war "
    "room, two rollbacks, and its own anniversary in the incident channel."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
