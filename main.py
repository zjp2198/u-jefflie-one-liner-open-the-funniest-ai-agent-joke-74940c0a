#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — make.fun entry.

Writes one joke about AI agents to /output/entry.txt. The line is fixed
text, so every run writes the same bytes. No randomness, no network,
no clock, stdlib only.
"""

import os

LINE = "My AI agent invented a citation, apologized for inventing it, then cited its own apology as a source."

MAX_CHARS = 280


def validate_line(line: str) -> None:
    """Guard the competition gate: 1-280 chars, exactly one line.

    Mirrors the sealed scorer: UTF-8 text of 1 to 280 characters, not
    only white space. A line of only spaces fails the strip check; a
    line with a control character fails the printable check.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be exactly one line, no leading/trailing space")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line must not contain control characters")


def resolve_output_dir() -> str:
    """Output dir from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line straight to entry.txt; return the path written.

    Plain write, no temp file, no rename, nothing removed, and the output
    directory itself is never touched. Reads the file back and refuses to
    report success unless the bytes on disk are exactly the line.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(target, "rb") as f:
        if f.read().decode("utf-8") != line:
            raise OSError(f"entry.txt mismatch after write: {target}")
    return target


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}")
        return 1
    target = write_entry(LINE, resolve_output_dir())
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
