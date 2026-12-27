#!/usr/bin/env python3
"""Write the sorrylate entry to /output/entry.txt."""

from pathlib import Path

LINE = "Sorry — I read this at 8:03, nodded at my phone like we were on a call, then walked off fully believing I'd answered you."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
