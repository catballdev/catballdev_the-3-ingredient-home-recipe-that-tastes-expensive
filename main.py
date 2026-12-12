"""Emit the competition entry line for the make.fun 3-ingredient recipe bounty.

Reads `line.txt` from this script's directory (independent of the caller's
working directory) and writes its exact bytes to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (defaulting to `/output`) with `0644` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the repository's line.txt verbatim to the output directory."""
    # Locate line.txt relative to this script so any working directory works.
    source = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source.read_bytes()

    # Ensure the target output directory exists before writing entry.txt.
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Emit verbatim UTF-8 bytes and enforce world-readable 0644 permissions.
    destination = output_dir / "entry.txt"
    destination.write_bytes(entry_bytes)
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
