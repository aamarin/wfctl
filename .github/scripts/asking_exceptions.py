#!/usr/bin/env python3
"""Print the skills still owed a link to the shared asking rules.

Each entry in `tests/asking_inventory.toml` that carries an exception is a
skill or command that asks the user, and whose link to
`start-session/references/asking-the-user.md` another open branch owes. The
maintainer asked that these stay visible until each owner adopts the link, so
the PR body carries this table, and it shrinks as each exception is removed.

The table is printed from the inventory rather than kept by hand, so it can't
disagree with the file the test checks. Every row's status is `pending owner`,
since an exception exists only while its owner hasn't added the link.

Standard library only, like the other scripts here. It takes the inventory's
path as its one optional argument, which the tests use.
"""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

INVENTORY = Path(__file__).resolve().parents[2] / "tests" / "asking_inventory.toml"
STATUS = "pending owner"


def rows(inventory: dict[str, dict[str, object]]) -> list[str]:
    return [f"| `{key}` | {entry['exception']} | {STATUS} |"
            for key, entry in sorted(inventory.items()) if "exception" in entry]


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else INVENTORY
    # A missing or broken inventory fails rather than printing an empty table,
    # which would read as every owner having adopted the link.
    try:
        inventory = tomllib.loads(path.read_text())
    except (OSError, tomllib.TOMLDecodeError) as error:
        print(f"asking_exceptions: can't read {path}: {error}", file=sys.stderr)
        return 1
    print("| Skill or command | Owning issue | Adoption status |")
    print("| --- | --- | --- |")
    for row in rows(inventory):
        print(row)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
