"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os

EXCUSE = (
    "I hit snooze because my blanket and I are in a committed "
    "relationship and mornings keep trying to break us up."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
