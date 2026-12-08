"""Write the winning noodle-upgrade sentence to /output/entry.txt."""

import os

SENTENCE = (
    "Toast the dry noodle block in a slick of sesame oil until its edges "
    "turn golden and nutty, then simmer it in the broth so every strand "
    "tastes roasted."
)

OUTPUT_PATH = "/output/entry.txt"
OUTPUT_DIR = os.path.dirname(OUTPUT_PATH)


def write_entry(path, text):
    """Write one sentence to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
