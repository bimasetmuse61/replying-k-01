"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse for replying "k" to a three-paragraph
message to /output/entry.txt: specific, vivid, landing like a punchline.

Standard library only, fully deterministic, no network, no input,
no randomness: the excuse is a fixed string.
"""

import os

# The excuse. Concrete details all the way down — three paragraphs read
# twice, a thoughtful reply drafted in the head — then the twist: the
# thumb files for early retirement and submits "k". The setup earns the
# punchline inside the same single line, and the line paints the scene
# instead of leaning on a generic "I was busy".
LINE = (
    "I read all three paragraphs twice, drafted a thoughtful reply in my "
    "head, then my thumb filed for early retirement and submitted 'k'."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(line: str) -> None:
    """Check the excuse against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}")
    if line.strip() != line or "\n" in line:
        raise ValueError("excuse must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the excuse and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
