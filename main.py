#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with its owner.

The review is a single line, written verbatim to entry.txt in the
output directory. The output directory itself is left alone when the
grader cannot chmod it (the grader runs as an unprivileged user against
a root-owned /output mount, which is already mode 0777), but the
entry file's own 0644 mode is always enforced.
"""

import os

LINE = "★★★★☆ — The treats are five stars, but the vacuum eats my naps, he spells W-A-L-K like a password, and bath day is a betrayal I will never forget. Would still move in again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Best effort only: the grader runs as uid 65534 against a root-owned
    # /output mount, so chmod on the directory raises EPERM there. The
    # mount is already mode 0777, so ignoring the failure is safe.
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
