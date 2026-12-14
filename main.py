"""The Funniest Excuse You Overslept With.

Angle: he did show up, just in the wrong reality. The dream meeting
ran long because dream-him would not stop asking questions.
Gate: /output/entry.txt, UTF-8, 1-120 characters, not only whitespace.
Revised: cut the wake-up detail; dream-me asking questions is the punchline.
"""

import os

TEXT = "I did attend the 7 a.m. meeting — in my dream, where it ran long because dream-me kept asking questions."


def main() -> None:
    assert 1 <= len(TEXT) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
