"""The Funniest One-Line Late Excuse — writes one single-sentence excuse."""

import os

# Revised: cut the flat "refused to move" tail; "made eye contact, and
# legally became my manager" lands one tight, unexpected beat instead.
LINE = (
    "Sorry I'm late — my cat sat on my only clean shirt, made eye "
    "contact, and legally became my manager."
)


def main() -> None:
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
