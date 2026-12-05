#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — writes the entry line to /output/entry.txt."""
import os

LINE = "I resign, effective tomorrow at 6:00 a.m. sharp \u2014 my final alarm. After 4,127 snoozes I am handing my bell to the kettle, which at least gets thanked. Please do not be late for it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

# The clock resigns on its own terms: one last ring, then done.
# The kettle gets the mornings because the kettle gets thanked.
# Punctuality to the end — do not be late for the final alarm.
