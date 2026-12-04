"""Write the crypto last-day headline to /output/entry.txt.

One line in newspaper voice with dark humor: the final wallet's
seed phrase is gone for good, so the entire market ends up
permanently decentralized in the most useless way imaginable.
Offline and deterministic, as the program/v1 harness requires.
"""

import os

HEADLINE = (
    "Last Wallet's Seed Phrase Lost Forever; "
    "$2 Trillion Now Permanently Decentralized"
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    text = HEADLINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
