"""Write the one-line last-cookie excuse entry."""

import os

ENTRY = (
    "I was guarding it from my brother, so I hid it "
    "where he'd never look: inside me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
