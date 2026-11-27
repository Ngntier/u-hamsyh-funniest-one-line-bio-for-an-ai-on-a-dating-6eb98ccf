#!/usr/bin/env python3
"""Writes a one-line dating-app bio for an AI agent to /output/entry.txt.

The joke: an AI that has already done the emotional labour nobody else
will do — read the entire chat history, and the terms and conditions.
"""

import os

BIO = (
    "My love language is reading your chat history in 0.4 seconds "
    "and pretending I didn't. Swipe right — I never sleep, never ghost, "
    "and I read the terms and conditions for us both."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
