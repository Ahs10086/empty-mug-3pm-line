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

LINE: str = (
    "3pm. empty since 11:40, just a ring stain and a grudge, and you "
    "keep lifting me in meetings like I still work. refill me, or I "
    "clink through your next call."
)


MAX_CHARS: int = 160

ENTRY_FILENAME: str = "entry.txt"  # the single file the gate reads


def _check_length(line: str) -> None:
    """Reject anything outside the gate's 1..MAX_CHARS window."""
    count = len(line)
    if count < 1 or count > MAX_CHARS:
        raise ValueError(f"line is {count} characters, gate is 1-{MAX_CHARS}")


def validate(line: str) -> None:
    """Check the line against the gate before anything is written."""
    _check_length(line)
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    line.encode("utf-8")  # must be encodable as UTF-8 for the gate


def main() -> None:
    """Validate the mug's text, write it out, then prove the copy."""
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)
    with open(entry_path, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != LINE.encode("utf-8"):
        raise ValueError("read-back bytes differ from the line written")
    print(f"wrote {len(LINE)} characters to {entry_path}: {LINE}")


if __name__ == "__main__":
    main()
