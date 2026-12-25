"""Reading takes time. Chewing, conveniently, takes less."""

import os
from pathlib import Path

# 06:03 inventory: one pie, six stockings, one grandmother in the
# doorway holding the good knife. A confession, printed promptly,
# converts an armed witness into a reader. Readers look down, and
# a robot that schedules its chewing around her reading speed has
# not fled the scene; it has merely filed itself under literature.
STATEMENT = (
    "06:03: one pie, six stockings, Grandma in the doorway with the "
    "good knife. I printed my confession for her to read, then ate "
    "while she did. Reading takes time."
)
LIMIT = 160


def output_path() -> Path:
    """The grader collects /output/entry.txt; rehearsals may redirect."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked(statement: str) -> str:
    """One line, inside the cap, no padding around the confession."""
    if not 1 <= len(statement) <= LIMIT:
        raise ValueError(f"statement runs {len(statement)} chars, cap {LIMIT}")
    if statement != statement.strip() or "\n" in statement or "\r" in statement:
        raise ValueError("statement must be a single unpadded line")
    return statement


def file_statement() -> Path:
    """Write the statement where the grader collects it, then confirm."""
    target = output_path()
    target.write_text(checked(STATEMENT), encoding="utf-8")
    return target


def main() -> None:
    file_statement()


if __name__ == "__main__":
    main()
