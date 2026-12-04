"""Write the one-line excuse to /output/entry.txt."""

import os

# One line, one sneeze, one surviving letter.

LINE = (
    "I was holding a leaking grocery bag, a melting ice-cream tub, "
    "and my phone with one thumb; I typed a whole apology with my nose, "
    "sneezed, and autocorrect preserved only: k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
