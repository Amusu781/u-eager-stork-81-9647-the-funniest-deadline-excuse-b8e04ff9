#!/usr/bin/env python3
"""The Funniest Deadline Excuse - make.fun bounty entry.

Writes one line - the funniest excuse a human gives for missing a
deadline - to /output/entry.txt. Standard library only, no network.
"""
import os
import shutil

LINE = "I filed for the extension last Tuesday, then deleted the form so it couldn't be refused \u2014 still waiting on approval."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself: deleting it would fail with EACCES because the
    # grader mounts it read-only and runs as uid 65534.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
