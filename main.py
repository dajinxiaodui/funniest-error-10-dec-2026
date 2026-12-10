#!/usr/bin/env python3
"""Funniest Error Message for Real Life — make.fun entry.

Writes a single-sentence error message for an everyday human problem
to /output/entry.txt. Deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "Your alarm clock has logged error ERR_SNOOZE_OVERFLOW: you pressed "
    "snooze five times and are now officially late for your own life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
