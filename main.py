#!/usr/bin/env python3
"""Write a three-word production outage alert to /output/entry.txt."""

import os

# Three words, then the bad news in parentheses: the restore has
# no script, so the team is performing it live.
ALERT = "Backups were theoretical (restore: live improv)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
