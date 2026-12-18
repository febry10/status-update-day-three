"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one deadpan status update to /output/entry.txt: the agent's
five-minute task is now on day three, and the only measurable progress
so far is the status updates themselves.
"""

import os

LINE = (
    "Status update, day three: I have completed 4% of the five-minute "
    "task, mostly by writing status updates about it."
)


def validate_line(line):
    """Gate the entry the same way the sealed scorer does: UTF-8 text,
    1 to 160 characters, not only whitespace, and a single line."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
