import os

LINE = (
    "My boss Priya said 'fake it till you make it'; I nodded through a "
    "Mandarin meeting and agreed to cook dinner for 40 engineers Friday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
