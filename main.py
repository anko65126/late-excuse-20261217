"""One line, said out loud to a manager."""

import os

EXCUSE = (
    "Sorry I'm late: my alarm clock and I disagreed about whether "
    "7 a.m. exists, and it won the argument by staying silent."
)


def confess():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    confess()
