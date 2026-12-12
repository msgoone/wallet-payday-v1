import os

LINE = (
    "Yesterday: payday. Today: rent took $700, your sister's wedding "
    "envelope took $50, and that $19 'free trial' just clocked in for "
    "month three \u2014 I'm down to $11 and a grudge."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
