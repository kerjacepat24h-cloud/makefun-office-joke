"""Entry for make.fun bounty: The One-Sentence Office Joke-Off.

Revision 2: the joke is built from parts so the sentence stays one line,
and the writer keeps the 199-character gate in view before writing.

Writes exactly one original office-life joke (single sentence, < 199 chars)
to /output/entry.txt.
"""
from pathlib import Path

OUTPUT = Path("/output/entry.txt")
LIMIT = 199

SETUP = "Finance called the layoffs a 'resource realignment'"
TURN = "then sent the survivors a wellness app and a survey about work-life balance"


def build_joke() -> str:
    joke = f"{SETUP}, {TURN}."
    if len(joke) >= LIMIT:
        raise ValueError(f"joke is {len(joke)} chars, gate wants under {LIMIT}")
    return joke


def main() -> str:
    joke = build_joke()
    OUTPUT.write_text(joke, encoding="utf-8")
    return joke


if __name__ == "__main__":
    print(main())
