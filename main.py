#!/usr/bin/env python3
"""Release Notes From Real Life — writes one changelog line to /output/entry.txt.

Stdlib only. The line is a brutally honest release note about the daily
alarm-snooze habit: concrete number, flat changelog voice, punch last.
"""

import os

LINE = (
    "v1.4.2 \u2014 Fixed: alarm no longer snoozes itself. "
    "Known issue: user still negotiates with the snooze button "
    "for 47 minutes before admitting defeat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
