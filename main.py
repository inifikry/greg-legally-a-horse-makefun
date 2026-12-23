"""Write the one-line entry naming Santa's backup reindeer."""

LINE = (
    "Greg, Santa's backup reindeer: legally a horse, "
    "emotionally on call, and thrilled Rudolph finally sneezed."
)


def main() -> None:
    """Write the entry line to the output file the grader reads."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
