"""The Friday Ship Lie-Off — one maximal entry.

Deterministic program: writes the champion line to /output/entry.txt and
prints it to stdout. Stdlib only, no randomness, no input, no network.
The line reclassifies the deploy by its Thursday merge time and leaves
the pipeline's timing between the pipeline and God.
"""

LINE = "Not a Friday deploy: I merged Thursday, the pipeline just took its time. That's between the pipeline and God."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate: 1-140 chars, exactly one line, no leading/trailing whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line must not have leading/trailing whitespace"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
