#!/usr/bin/env python3
"""Write one unpopular truth to /output/entry.txt.

Deterministic: the same single sentence is written on every run.
No network, no secrets, nothing read from outside this repository.
"""

from pathlib import Path

TRUTH = "People don't quit jobs over the work; they quit over one person they can't avoid."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TRUTH, encoding="utf-8")


if __name__ == "__main__":
    main()
