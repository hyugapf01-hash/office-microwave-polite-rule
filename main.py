#!/usr/bin/env python3
"""Write the one polite office-microwave rule for the make.fun bounty."""

import os

LINE = (
    "Beloved coworkers, please reheat fish at home — our microwave keeps "
    "a shared diary, and yesterday's salmon is still telling everyone "
    "its story."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    line.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(LINE)
    if os.path.isdir("/output"):
        entry_path = "/output/entry.txt"
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(entry_path, 0o644)  # grader reads outputs as another user
    print(LINE)


if __name__ == "__main__":
    main()
