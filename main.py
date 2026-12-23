import os

# AI Stocks or Bitcoin: One Line, One Year Out.
# One English line, 180 characters or fewer, naming both sides
# and committing to a winner for the next 12 months. The angle:
# a benchmark race has one crown, but the chip sellers collect
# from every lab that enters, the crowned winner and the
# four losers alike. Conviction first, mechanism in one pass.
LINE = (
    "AI stocks beat Bitcoin over the next 12 months: five labs "
    "race for one benchmark crown, and the chip sellers invoice "
    "the four losers too."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    assert "AI stocks" in LINE and "Bitcoin" in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
