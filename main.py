"""The printer explains why it jammed again."""

import os

ENTRY = (
    "I jammed on page 2 of your 40-page report because page 1 called me "
    "'reliable' and I refuse to live under that kind of pressure."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
