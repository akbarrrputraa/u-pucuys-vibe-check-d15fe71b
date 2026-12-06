"""Vibe Check — make.fun entry (program/v1).

Writes one line to /output/entry.txt: a single sentence naming the vibe
this very codebase gives off. The bounty asks for the vibe of the
entrant's own codebase, and this codebase is the joke: one Python file,
zero dependencies, no tests, no config, no build step — the entire
program is one sentence, and the sentence is about the program.

The line is built to win a head-to-head judge comparison:

* True — it describes exactly what is in this repository: main.py,
  stdlib only, one constant, one function. Nothing else exists to
  describe, so nothing in the line is invented.
* Specific — "zero dependencies, no tests" names concrete facts about
  the repo instead of a generic mood ("chaotic", "clean", "vibes").
* A twist at the end — the sentence lists what the code lacks and then
  hands the missing jobs (architecture, documentation, vibe check) to
  the one sentence itself. The program's only output is a job
  description of its own output.
* Short on purpose — 142 characters, inside the 1-199 gate, one
  sentence, no padding. An exact tie on judge win rate goes to the
  smaller text, so every word here earns its place.

Stdlib only, no network, deterministic. The sandbox mounts the output
directory at MAKEFUN_OUTPUT_DIR ("/output" in the container); locally
the same variable points the program at a scratch directory.
"""

import os
from pathlib import Path

LINE = (
    "A one-file codebase with zero dependencies, no tests, and a single "
    "sentence doing all the architecture, the documentation, and the "
    "vibe check."
)


def main() -> None:
    # Gate, same as the competition's: 1 to 199 characters, one line.
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry is {len(LINE)} characters, must be 1-199")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    if not LINE.strip():
        raise SystemExit("entry is only white space")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
