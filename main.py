#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The joke: a wrong name called out in a coffee shop, accepted out of
politeness until the speaker has quietly become that person. One line,
deadpan, no explanation. The line goes to /output/entry.txt (the
harness output path), falling back to ./entry.txt when run locally.
"""

import os

EXCUSE = (
    "Sorry I'm late — the barista called 'Greg' three times, nobody moved, "
    "so I accepted the name, the latte, and 40 loyalty points I now have "
    "to spend as Greg."
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    return os.path.join(".", "entry.txt")


def main() -> None:
    assert "\n" not in EXCUSE, "the excuse must be one line"
    assert 1 <= len(EXCUSE) <= 200, "the gate allows 1 to 200 characters"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
