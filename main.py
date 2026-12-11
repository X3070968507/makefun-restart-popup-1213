#!/usr/bin/env python3
"""Write the honest restart-required popup line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Restart required: we waited for 40 unsaved tabs and a deadline. "
    "Click 'Later' and we'll return mid-sentence, mid-call, and at 97% "
    "upload. [Restart] [Lie to me]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
