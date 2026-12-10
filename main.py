#!/usr/bin/env python3
"""A short letter to a friend after their first crypto mistake.

Writes one warm letter to /output/entry.txt (1-700 characters per RULES.txt).
The letter carries a single honest lesson: never move money while your
heart is racing. Everything else in it is encouragement, not advice.
"""

from pathlib import Path

PARAGRAPHS = [
    # The letter turns on the third paragraph: from the sting of the
    # mistake, to the one lesson worth keeping, to the friend still standing.
    "Hey,",
    "I know that feeling - staring at the red number, refreshing like it "
    "might change, hearing the voice that says you should have known "
    "better. I have sat exactly there. It does not make you stupid. It "
    "makes you someone who cared and moved too fast.",
    "So here is the one thing I would keep: never move money while your "
    "heart is racing. Next time, sleep on it first. Decide your reason "
    "before you buy, and let the plan decide - not the panic.",
    "The money is gone, but the lesson is yours to keep. You are still "
    "here, and you are wiser than yesterday. That is what counts.",
    "- your friend",
]


def build_letter() -> str:
    return "\n\n".join(PARAGRAPHS) + "\n"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    letter = build_letter()
    assert 1 <= len(letter) <= 700, f"letter is {len(letter)} chars, cap is 700"
    (output_dir / "entry.txt").write_text(letter, encoding="utf-8")


if __name__ == "__main__":
    main()
