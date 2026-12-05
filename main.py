"""One Line to Your Past Self Before That Trade.

A single line addressed to my past self, seconds before the decision I would
undo: the warning that would have stopped me holding a coin through its
40% crash. Running this script writes exactly that line to /output/entry.txt.
"""

# THE ENTRY LINE — swap this one constant to change the submitted line.
ENTRY = "Sell now — in six hours this coin drops 40%, and you'll spend the next year telling everyone you 'almost sold at the top.'"


def main() -> None:
    """Write the entry line to /output/entry.txt, no trailing newline."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
