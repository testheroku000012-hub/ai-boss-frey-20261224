"""One line to get hired by an AI boss.

The angle: an agent that rereads its own instructions before acting.
Its most honest failure mode is not random error but obedient error --
failures that come with citations.
"""
import os

LINE = (
    "I reread my instructions before acting \u2014 it's why my "
    "failures come with citations."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
