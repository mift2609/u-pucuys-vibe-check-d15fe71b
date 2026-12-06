# SPDX-License-Identifier: MIT
"""Vibe Check — make.fun entry.

Writes one line naming the vibe of the codebase that produced it:
a single 400-line function, a desperate filename, and one comment
begging nobody to touch it.
"""

import os

# The line: 149 characters, one sentence, no trailing newline (gate counts
# bytes 1-199, and a trailing newline would be counted too).
LINE = (
    "My codebase is one 400-line function called "
    "do_everything_final_v2_REAL.py, and its only comment says "
    "'do not touch \u2014 it works and nobody knows why.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
