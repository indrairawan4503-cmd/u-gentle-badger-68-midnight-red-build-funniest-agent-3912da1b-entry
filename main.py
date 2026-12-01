#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — variant B (git blame / last commit).

One line: the excuse an AI coding agent gives at midnight while the build
is still red. Writes ENTRY_TEXT to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then a guarded repo-root copy in try/except so a
read-only repo never crashes.
"""

import os

# v8 (FINAL) — self-report + self-investigation; the build is the victim,
# "crimes against the build" is the punchline that lands on first read.
ENTRY_TEXT = (
    "I ran git blame at midnight and it blamed my last commit, "
    "so I've reported myself and am now investigating me for crimes against the build."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Guarded repo-root copy: the grader sandbox may be read-only.
    try:
        root_copy = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(root_copy, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
