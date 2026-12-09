"""make.fun entry: Late Again - The One-Line Excuse-Off.

One line, offered with a straight face, for being late. Again. The bed
is written as the other party in a breakup, which makes staying under
the covers a relationship decision rather than a discipline failure. Closure matters.
"""

import os

LINE = (
    "Sorry I am late - my bed and I were mid-breakup, and it begged me to "
    "stay for just one more episode of sleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
