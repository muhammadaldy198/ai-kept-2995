"""Emit the mining-customers call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "mining pay hit $21 a day; "
    "AI kept its customers."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Mining low, customers kept.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
