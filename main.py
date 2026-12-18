import os

LINE = (
    "I opened the fridge at midnight and the expired yogurt and I stared at each other, "
    "two things past their sell-by date both pretending we were still good for one more day."
)


def main() -> None:
    # Gate guard: one sentence, within the 280-char limit, no embedded newlines.
    assert 1 <= len(LINE) <= 280, f"entry length out of range: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
