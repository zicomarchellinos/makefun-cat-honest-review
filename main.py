"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line honest review of its human to /output/entry.txt
(the program/v1 deliverable for this bounty). The line is a single sentence
of at most 120 characters: a star-rated review in the cat's own voice,
built on two concrete details from the shared house (the heated laptop,
the locked bathroom door) and one twist at the end.

Run:
    python3 main.py
"""

import os

# The review line (105 characters, one line, UTF-8).
REVIEW = (
    "Five stars: heated laptop. One star: he shuts the bathroom door "
    "in my face like I don't pay rent in hair."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(path, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
