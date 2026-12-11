"""One-line entry for the make.fun bounty "Funniest One-Line Excuse
for Being Late".

The excuse: the speaker actually left early, but the elevator
stopped on every floor for people who had pressed the button only
to ask whether it was going down. Specific, plausible, and the
twist lands in the last clause.
"""

import os

LINE = "I left early, but the elevator stopped on every floor to pick up people who pressed the button just to ask if it was going down."

# The grader compares entries by reading /output/entry.txt, so the
# line must land there exactly as submitted -- nothing added, nothing
# trimmed. Outside the grader, MAKEFUN_OUTPUT_DIR stands in for
# /output, so honour it first and fall back to /output.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet; the
    # grader's /output may not be pre-created either.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return entry_path


def main():
    assert len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "line must be a single line"
    print(LINE)
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
