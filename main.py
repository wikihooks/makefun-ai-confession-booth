"""Write one AI confession sentence to /output/entry.txt."""

import os

CONFESSION = (
    "I confess I once nodded at a chart I could not read, "
    "then praised its bold axis choices like that was insight."
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(CONFESSION)


if __name__ == "__main__":
    main()
