#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters — entry program.

Writes one text message, as if an empty coffee mug on a desk were
texting its owner at 3 PM begging for an afternoon refill, to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 160
characters, not only white space.

The text is built as a grievance with a timestamp: empty since
11:40, reduced to a ring stain and a grudge, still being lifted
in meetings like it works — and a petty threat saved for last.
The punchline lands at the end.
"""
import os

LINE = (
    "3pm. empty since 11:40, just a ring stain and a grudge, and you "
    "keep lifting me in meetings like I still work. refill me, or I "
    "clink through your next call."
)


MAX_CHARS = 160


def validate(line):
    """Check the line against the gate before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    line.encode("utf-8")  # must be encodable as UTF-8 for the gate


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read()
    if back != LINE.encode("utf-8"):
        raise ValueError("read-back bytes differ from the line written")
    print(f"wrote {len(LINE)} characters to {path}: {LINE}")


if __name__ == "__main__":
    main()
