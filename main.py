"""One-line excuse for running late today.

Entry for the make.fun bounty "One Line: The Funniest Reason You Are
Running Late Today". The program writes a single short line of text to
the output directory the harness provides, and nothing else.
"""

import os
from pathlib import Path

# The excuse itself: one sentence, no setup, the turn saved for the end.
# The toddler holds the power here: the wave only ends when she ends it,
# which is the reversal the whole line is built to land.
LINE = (
    "Late because my neighbor's toddler waved at me, "
    "so I waved back until she dismissed me."
)


def output_path() -> Path:
    """Where the harness expects the entry text.

    MAKEFUN_OUTPUT_DIR when the harness sets it, /output otherwise.
    Never a relative path: the sandbox working directory is not ours
    to write to.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
