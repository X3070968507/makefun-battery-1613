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


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
