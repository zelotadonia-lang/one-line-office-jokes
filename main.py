"""One-Line Office Jokes — entry program.

Writes the tournament-winning one-line office joke to /output/entry.txt:
a Monday meeting that opens with "let's keep this short" and ends with a
40-slide deck on why meetings are too long. Two beats, one line, 115
characters, and no trailing newline, so the file holds exactly the joke.

Python 3, no dependencies, no network.
"""

import os

ENTRY = "The Monday meeting opened with 'let's keep this short' and ended with a 40-slide deck on why meetings are too long."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard keeps the entry within the bounty limit of 1-199 characters.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-199")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Text write, no trailing newline: the file is exactly the joke.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
