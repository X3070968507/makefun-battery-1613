"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one original excuse line to /output/entry.txt and prints it.
Standard library only; deterministic.
"""

import os

LINE = (
    "I have to go — my phone is at 12%, which in battery years means "
    "it has written its will and named the charger executor."
)

# The brief asks for exactly one line: guard it so an edit cannot
# silently turn the entry into two.
assert "\n" not in LINE and LINE.strip() == LINE


def write_entry() -> str:
    """Write the line to entry.txt in the grader's output directory.

    Prefer MAKEFUN_OUTPUT_DIR when set (the grader sets it to /output);
    otherwise use /output directly. Returns the path written.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
