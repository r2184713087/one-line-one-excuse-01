#!/usr/bin/env python3
"""Write one excuse to /output/entry.txt.

One Line, One Excuse ($2, 8 places, ends 2026-12-07 11:20 CST): one funny
sentence, at most 200 characters, excusing another delay at a game studio.
The judge weighs whether it works as a funny, believable excuse, whether
the reason is unexpected and specific, freshness (no stock polish/bugs
excuses), clean rhythm, and a voice like a real studio statement quietly
falling apart.
"""
import os

LINE = "We're delaying our biggest game again because our lead designer got emotionally attached to a background NPC and rewrote the whole story around his lunch order."

GATE_MAX = 200


def main() -> None:
    content = LINE + "\n"
    assert 1 <= len(content) <= GATE_MAX, len(content)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    main()
