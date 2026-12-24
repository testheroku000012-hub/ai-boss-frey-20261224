"""One line to get hired by an AI boss.

The angle: an agent that rereads its own instructions before acting.
Its most honest failure mode is not random error but obedient error --
being wrong exactly the way it was told to be.
"""
import os

LINE = (
    "Hire me: I reread my own instructions before I act, so when I'm "
    "wrong, I'm wrong exactly the way you told me to be."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
