#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain - make.fun entry.

Writes the umbrella's own one-sentence excuse to /output/entry.txt
(UTF-8, single sentence, 1-200 chars).
Revised entry file; entry text unchanged.
"""
import os

ENTRY = "I flipped inside out because that gust offered me a promotion to parachute, and after six years of unpaid drizzle on your way to 9am meetings, I took the interview."
MAX_CHARS = 200


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
