"""One sentence to grow AgentQuest.

Writes the entry sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic.
"""

import os

SENTENCE = (
    "Add a seven-day streak badge that mints only after seven consecutive "
    "daily check-ins, so a missed day resets the streak and users return "
    "every day to protect it and claim the mint."
)


def main() -> None:
    assert isinstance(SENTENCE, str)
    assert 1 <= len(SENTENCE) <= 240
    assert SENTENCE.strip() != ""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
