"""One-Sentence Moon Restaurant Review — v2 entry.

Writes one sentence reviewing the Moon's only restaurant, as if the
reviewer had just eaten there, to /output/entry.txt (1-240 chars).
Python standard library only. Deterministic: same bytes on every run.
"""

import os

SEGMENTS = (
    "Two stars: the soup arrived as a perfect sphere hovering over the ",
    "bowl, the waiter chased it with a net for twenty minutes, and I have ",
    "never been so entertained by a meal I never actually ate.",
)


def build_entry():
    return "".join(SEGMENTS)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
