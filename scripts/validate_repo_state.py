#!/usr/bin/env python3
"""Validate repository has meaningful source files.

This script is intended as a lightweight pre-check for automation tasks that
expect a non-empty codebase.
"""

from __future__ import annotations

from pathlib import Path
import sys

IGNORED_NAMES = {
    ".gitkeep",
    ".gitignore",
    "README.md",
    "LICENSE",
}
IGNORED_DIRS = {".git", ".github"}


def has_meaningful_files(repo_root: Path) -> bool:
    """Return True when repository contains at least one non-trivial file."""
    for path in repo_root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.name in IGNORED_NAMES:
            continue
        return True
    return False


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]

    if has_meaningful_files(repo_root):
        print("Repository state looks valid.")
        return 0

    print(
        "Error: repository does not contain meaningful source files. "
        "Automation cannot inspect or fix code in an empty project.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
