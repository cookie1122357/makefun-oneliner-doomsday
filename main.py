"""The End Is Nigh — one funny doomsday prediction, date included."""

import os
import sys

PREDICTION = "The world ends Tuesday, March 9, 2027 — the sun finally reads its performance review and quits."
LIMIT = 200


def main():
    line = PREDICTION.strip()
    if not (1 <= len(line) <= LIMIT) or "\n" in line:
        sys.exit("prediction must be one line of 1-%d chars, got %d" % (LIMIT, len(line)))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
