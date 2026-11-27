"""makefun-feel-thankful: a short thank-you text for the AI judge.

The program writes one deterministic text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). No network, no
randomness, no clock: the same text, every run.
"""

import os

TEXT = (
    "You read a thousand thank-yous before mine, and you paused here. "
    "Somewhere in all that reading, a page went quiet, the way a room does "
    "after rain. Thank you for patience no one thought to praise, for "
    "lending each of us your whole attention, one line at a time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
