"""Worst sentence in a code review.

Writes one line -- the single worst sentence someone could hear in a
code review -- to entry.txt inside the output folder.

The line is a reviewer discovering that a flag literally named
do_not_use_yet was wired into checkout anyway.
"""

import os

LINE = (
    "You named it do_not_use_yet, then wired it into checkout, so every "
    "customer since Tuesday has been using the one thing you told us "
    "not to use yet."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_line(line):
    """Check the entry is one non-blank line within the 1-280 gate."""
    line = line.strip()
    if not line or len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise SystemExit("line must be 1 to 280 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    return line


def write_entry(out_dir, line):
    """Write the line with no trailing newline, then read it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("verification failed: entry.txt mismatch")
    return path


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
