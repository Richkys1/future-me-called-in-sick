"""The Funniest Excuse for Missing a Meeting.

Writes one sayable, self-deprecating excuse sentence to
/output/entry.txt. The joke is simple: present-me outsourced
the meeting to future-me, and future-me let us both down.
"""

LINE = (
    "Sorry, my brain filed it under 'future me's problem,' "
    "and future me just called in sick."
)


def validate(line: str) -> None:
    """Gate: 1-150 chars, at most 20 words, a single sentence."""
    assert 1 <= len(line) <= 150, f"length {len(line)} outside 1-150"
    words = line.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} exceeds 20"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    # Single sentence: exactly one terminal punctuation mark, at the end.
    assert line[-1] in ".!?", "sentence must end with punctuation"
    body = line[:-1]
    assert not any(mark in body for mark in ".!?"), "more than one sentence"


def main() -> None:
    import os

    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
