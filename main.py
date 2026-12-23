import os

LINE = (
    "Three days of your wet towels 'airing out' in me, and you're "
    "shocked I kept the grey toe-holed gym sock as damages? "
    "It was the least damp thing I owned."
)


def main():
    # Gate: one line, at most 160 characters, no wrapping quotes.
    assert "\n" not in LINE and len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
