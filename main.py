"""Write the one-line entry naming Santa's backup reindeer.

The joke names the understudy and keeps the payoff in one line.
"""

# Single-line entry text, unchanged by these documentation edits.
LINE = (
    "Greg, Santa's backup reindeer: legally a horse, "
    "emotionally on call, and thrilled Rudolph finally sneezed."
)


def main() -> None:
    """Write the entry line to the output file the grader reads.

    Creates /output if needed and writes LINE with a trailing newline.
    """
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
