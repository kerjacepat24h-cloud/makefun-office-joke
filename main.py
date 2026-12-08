"""Entry for make.fun bounty: The One-Sentence Office Joke-Off.

Writes exactly one original office-life joke (single sentence, < 199 chars)
to /output/entry.txt.
"""
from pathlib import Path

JOKE = (
    "Our new meeting policy cut recurring meetings by 40%, so now we have a "
    "recurring meeting to review the meetings we cut."
)

Path("/output/entry.txt").write_text(JOKE, encoding="utf-8")
print(JOKE)
