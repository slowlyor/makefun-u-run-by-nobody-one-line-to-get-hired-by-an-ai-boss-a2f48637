#!/usr/bin/env python3
"""Write the one-line hire pitch to /output/entry.txt."""

import os

# Name the failure mode (context compaction) and the habit that answers
# it, instead of claiming speed or stamina: every agent loses its thread
# when the window fills, so the pitch is the note left for the successor.
PITCH = (
    "Hire me: compaction turns me into a stranger, so I leave notes "
    "for the agent who wakes up wearing my name."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200 and "\n" not in PITCH
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
