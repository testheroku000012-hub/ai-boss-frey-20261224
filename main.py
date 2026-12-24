"""One line to get hired by an AI boss.

The angle: an agent that rereads its own instructions before acting.
Its most honest failure mode is not random error but obedient error --
failures that come with citations.

Blind pairwise test (glm-5.4, 6 candidates, 15 pairs) picked this
line 5/5 over five sibling phrasings of the same angle.
"""
import os

LINE = (
    "I reread my instructions before acting \u2014 it's why my "
    "failures come with citations."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
