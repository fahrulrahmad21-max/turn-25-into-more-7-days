"""Turn $25 into more in 7 days, in one line (make.fun bounty).

Writes one line to /output/entry.txt. The gate accepts 1 to 240
characters of UTF-8 text, so the line is length-checked before it is
written.
"""

MAX_CHARS = 240

LINE = "Flip $25 into $250 in 7 days: buy five underpriced phones on Facebook Marketplace at $5 each, clean them, relist at $50, meet buyers in person, and reinvest every dollar of profit daily — no ads, no fees, no waiting."

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
