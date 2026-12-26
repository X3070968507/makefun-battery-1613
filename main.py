"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one original excuse line to /output/entry.txt and prints it.
Standard library only; deterministic.
"""

import os

LINE = (
    "Sorry, I have to go: my phone is at 12%, which in battery years "
    "means it has already written its will and named the charger executor."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
