"""Just One More Dependency: write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Just one more: a 3-line is-odd helper whose maintainer vanished in "
    "2019 \u2014 I need someone to blame at 3 a.m. who can't defend themselves."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
