"""Write the entry text to /output/entry.txt.

Deterministic, standard library only, no network, no randomness,
no reading of external files. The text is embedded below.
"""

import os

TEXT = (
    "A letter was left on a park bench this morning, folded once, its corner "
    "lifting in the breeze. It was not addressed to anyone in particular, "
    "which is how you know it was meant for whoever found it. Inside, in a "
    "careful hand, were only a few lines: that the bench had held a hundred "
    "quiet mornings, that the trees above it had learned the shape of "
    "patience, that whoever read this was welcome to sit a while longer. "
    "You are the one who found it. You are the one it was waiting for. "
    "Keep it, if you like. The bench will be here tomorrow, and so will "
    "the morning."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
