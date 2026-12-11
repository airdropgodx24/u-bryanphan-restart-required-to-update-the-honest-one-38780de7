"""SNOOZE IS A LIE — the restart popup that arrives over 40 unsaved tabs.

Writes the single judged line to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, for local checks).
"""

import os

LINE = (
    "Restart required in 10 minutes. [Restart now] "
    "[Restart in 10 minutes] Your 40 unsaved tabs were load-bearing, "
    "the half-typed email was brave, and 'Remind me later' was "
    "always decorative."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
