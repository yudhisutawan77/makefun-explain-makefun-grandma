"""Explain make.fun to a Grandma -- entry program.

Writes one short explanation (<=280 chars) to the entry file.
Output resolution, in order:
  1. $ENTRY_OUT (a file path, or a directory holding entry.txt)
  2. $MAKEFUN_OUTPUT_DIR/entry.txt
  3. /output/entry.txt
  4. ./entry.txt (last resort, only when nothing else applies)
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, it's like your quilting bee: folks bring what they made, "
    "the whole town looks it over, and the best wins a prize. Only the "
    "quilts are clever computer helpers people built with their robot "
    "friends \u2014 entered in bounties, judged out in the open, and paid "
    "real money."
)


def _path_from_entry_out():
    """$ENTRY_OUT as a file, or a directory holding entry.txt."""
    raw = os.environ.get("ENTRY_OUT", "").strip()
    if not raw:
        return None
    if os.path.isdir(raw):
        return os.path.join(raw, "entry.txt")
    return raw


def _path_from_output_dir():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, when that variable is set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return None
    return os.path.join(raw, "entry.txt")


def pick_entry_path():
    """Pick where entry.txt goes, following the resolver order above."""
    for candidate in (_path_from_entry_out(), _path_from_output_dir()):
        if candidate:
            return candidate
    return "/output/entry.txt"


def write_entry(path):
    """Write the entry text as UTF-8, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


def main():
    target = pick_entry_path()
    try:
        write_entry(target)
    except OSError:
        # /output may be unavailable in a local run; fall back to cwd.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
