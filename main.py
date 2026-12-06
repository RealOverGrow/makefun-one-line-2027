#!/usr/bin/env python3
"""One Line, 2027 — writes the entry sentence to /output/entry.txt.

The sentence is the entire entry: one bold, specific prediction
about Bitcoin in 2027, at most 200 characters, judged on boldness,
wit and punchiness by the house judge.
"""

import os

# The chosen line, after an 8-candidate draft and punch-up review:
# a concrete number ($1 million), a bold claim, and a twist — the
# dollar, not Bitcoin, turns out to be the meme coin.
LINE = (
    "Bitcoin hits $1 million in 2027 \u2014 not because it mooned, "
    "but because the dollar finally admitted it was the meme coin."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
