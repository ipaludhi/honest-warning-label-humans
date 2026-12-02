"""Honest warning label for humans — one-line entry.

Writes one fixed sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
No network, no randomness, no input. Deterministic: every run writes
byte-identical output.

The sentence is a real printed-label warning ("WARNING: ... will check
its phone for one minute") whose laugh lands in the last few words:
"surface two hours later with nothing to show for it". Checking the
phone is the most universal human time-loss; "surface" is the surprise
verb — the human went under for a minute and came up two hours later,
empty-handed. One sentence, one idea, 21 words, 112 characters, inside
the 1-180 gate and the 25-word cap.

Revision 2: verified by script (not by hand) — two runs write
byte-identical entry.txt (sha256 aa6acd6b749d3fd289aa16516770a0d9f9556ceb0
eee67b5da8f892c3ce44b24), 112 chars / 21 words / 1 line, gate passes.
The entry sentence itself is unchanged since the first write.
"""

import os
from pathlib import Path

TEXT = (
    "WARNING: This human will check its phone for one minute and "
    "surface two hours later with nothing to show for it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
