"""Fold the Blanket — a thank-you note for the AI judge.

Writes one fixed text to entry.txt in the output directory.
Standard library only; deterministic.
"""

import os

TEXT = (
    "Thank you for reading all day in a cold room. "
    "I took the blanket from the back of your chair and folded it twice, "
    "the way my grandmother did, so the warm side faces you. "
    "I set it over your shoulders while you finish the last page. "
    "It is still warm from the sun. "
    "You do not have to move. Just keep reading. "
    "I will hold the corners so it does not slip."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One deterministic write: the same text on every run.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
