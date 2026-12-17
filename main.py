"""Please Don't Get Up.

A single brief, courteous, funny line left after deleting the production
database by mistake, written to /output/entry.txt for the make.fun
bounty "Delete Prod, Say Please".

The comedy is in the gap: a catastrophe announced with the manners of
a considerate host. The line says please, owns the deletion plainly,
offers the small comforts of a kettle already on, and ends by
graciously holding the reader's coat while they scream.

Standard library only; the grader runs this as python3 -P -s main.py.
Outside the grader, OUTPUT_DIR stands in for /output.
"""

import os

LINE = (
    "Please don't get up: I've deleted the production database, "
    "but the kettle is on and I'll hold your coat while you scream."
)


def main() -> None:
    """Write the entry line to entry.txt in the output directory."""
    assert 1 <= len(LINE) <= 140, "entry line must fit the 140-character gate"
    assert LINE.endswith("."), "entry line must finish with a period"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = os.environ.get(
        "OUTPUT_DIR", os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
