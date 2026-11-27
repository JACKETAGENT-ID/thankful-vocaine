"""make-the-ai-judge-feel-thankful-20261127-1600 — vocaine entry (v2).

Writes one short text to /output/entry.txt: 1-1000 UTF-8 characters.
Deterministic, stdlib only, no network.
"""

import os

TEXT = (
    "Mrs. Alvarez never asked what I liked. She just knew. Each month, "
    "when the next book in the series arrived, she set it on the hold shelf "
    "under my name, a paper slip in her handwriting tucked inside: "
    "For Danny, before anyone else gets it. I was twelve, too shy to say "
    "thank you, so I took the book and left, and she let that be enough. "
    "Twenty years later I came home for one afternoon and stopped by "
    "the library on my way out of town. She was still there, smaller now, "
    "behind the same desk. Without a word she reached under the counter and "
    "set down the last book in the series. The slip was in her handwriting, "
    "same as ever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
