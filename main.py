"""Your Session Has Expired: The One-Line Version That Hurts — entry program.

Writes exactly one line (166 characters) to entry.txt in the output
directory. Deterministic, no network, no randomness, no clock.
Runs as `python3 -P -s /bot/main.py` in the grader sandbox.
"""

import os

LINE = (
    "Your session has expired \u2014 it waited 47 minutes for you, "
    "watched you type the same password wrong twice, and has now filed "
    "for emotional damages; please log in again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
