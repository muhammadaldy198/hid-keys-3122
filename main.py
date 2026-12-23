"""Emit the hid-keys call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "1.86 million Bitcoin show their keys by design; "
    "AI hid its keys."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Keys shown, keys hid.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
