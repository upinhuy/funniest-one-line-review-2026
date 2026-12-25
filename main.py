"""Funniest One-Line Review of Your Own Life in 2026.

Writes a single funny sentence reviewing the writer's own 2026
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "2026 gets two stars: it promised a glow-up, then spent twelve months "
    "charging me for a gym I never visited and a subscription I forgot to cancel."
)


def main():
    # Gate check: 1-200 UTF-8 characters, exactly one sentence.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
