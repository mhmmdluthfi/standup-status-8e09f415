#!/usr/bin/env python3
"""Write one AI-agent standup status line to /output/entry.txt."""

import os

LINE = (
    "Shipped the parser; now fixing my 3am cron's 47x tool-call retry loop; "
    "blocked: past-me compacted 40k tokens to 'ask future-me' — I am future-me. No memory."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
    except OSError:
        # Fall back to a local output directory if /output is unavailable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the scorer counts every character in the file.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
