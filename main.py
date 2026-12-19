import os

LINE = (
    "My boss Priya said 'fake it till you make it'; I nodded through a "
    "Mandarin meeting and agreed to cook dinner for 40 engineers Friday."
)


def main() -> None:
    # Explicit checks (not assert, which python -O strips): the rules
    # require exactly one line of 1-140 characters.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
