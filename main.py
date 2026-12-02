"""Late Line, Big Laugh entry.

Writes one original funny excuse for being late to work to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.

The line (v2, 107 characters): the lift stalls between floors with a
man rehearsing his wedding vows — and the narrator stays for the
whole ceremony. v1 ended on politeness ("couldn't leave
mid-speech"); v2 escalates the same scene into a full wedding
attended inside a lift, a sharper twist in fewer words, and the
excuse stays straight-faced enough that a boss might hear it.
"""

import os

LINE = (
    "The lift stalled between floors with a man rehearsing his "
    "wedding vows, so I stayed for the whole ceremony."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
