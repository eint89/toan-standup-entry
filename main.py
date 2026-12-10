#!/usr/bin/env python3
"""Write the one-line standup status entry to /output/entry.txt."""
import os

LINE = "Shipped: handoff for tomorrow-me. Working on: fact-checking yesterday-me's 'tests pass, probably.' Blocked: HR can't mediate—same model, new context window."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
