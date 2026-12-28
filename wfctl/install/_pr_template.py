"""Which wfctl release shipped a repository's unedited PR template (#1109).

`install-config github` writes `.github/pull_request_template.md` once and
refuses to overwrite it, so a repository keeps the template it was seeded with
after every upgrade. `wfctl doctor` names that file when its bytes match a
template an older release shipped, since only then is it certain nobody edited
it. An edited file is the project's own, and doctor says nothing about it.

Each hash is the SHA-256 of the raw file bytes, taken from the release tag:

    git show v<X>:wfctl/agents/configs/github/.github/pull_request_template.md | sha256sum

`CURRENT` is the template this wheel ships. It stays out of `SHIPPED` because
its release isn't cut yet, and a repo holding it has nothing newer to take.
When the shipped template changes, move the old `CURRENT` into `SHIPPED` under
the releases that shipped it, and set `CURRENT` to the new file's hash.
`tests/test_pr_template_hashes.py` fails until both are done: one test reads
the shipped file, and another reads the template at the latest release tag,
which runs wherever the clone has tags.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

TEMPLATE = Path(".github") / "pull_request_template.md"

SHIPPED: dict[str, str] = {
    "8349a3d0bd30754f50661d28a962bb1492a7b4cb78ccaef4e027a51da3e26b06": "0.15.0 - 0.16.0",
    "1d5b6c2fb3c5a3235254c72b8c5de429d510cd12ffdb2ae39bad0340d4464c33": "0.17.0",
    "ea24e98e34a642b9df696ae71763e1293d9fadc5c5aad7d744b994407788ff16": "0.18.0 - 0.20.0",
    "9b0638045e5054c40cc4dc6ab6b20936072bfd0ebd8c45b7812ac23aff5504ad": "0.21.0",
    "7dbc2917a7c8a6f2122739242c0744fe86c4e3ee64f7906a180834af43e8bc8f": "0.22.0",
    "fb699f86c3fe2bf4e18933ed7147249f7716fb4b4684d9440b332f29f6d4c140": "0.23.0 - 0.27.0",
    "4148435d3c5bc169dd7c18cdbb7c717177f722cf50c38df8d9d108fed9d49093": "0.28.0 - 0.31.0",
    "dbdcfe08cbd18eb745afb30548b0fa4d3fc09ed2eab24b1da77ef8c497fd935b": "0.32.0",
    "524f5c9e71fde640fa591bfc82567344eb0c880c943634d856c748992a463889": "0.33.0 - 0.36.0",
}

CURRENT = "e454e42dacece6ad368fe1829c8bc81e91a889f3a20fc443094717f8c4d2d625"


def stock_pr_template_release(repo_root: Path) -> str | None:
    """The releases that shipped the repo's template, when it is one of theirs
    unedited, or None.

    None also covers a missing or unreadable file, since doctor reports this as
    a note and a file it can't read is no reason to stop the other checks.

    It covers anything but a plain file inside the checkout too. Reading a
    named pipe can block forever, and the `install-config --force` the note
    suggests writes through a symlink.
    """
    path = repo_root / TEMPLATE
    try:
        if path.resolve() != repo_root.resolve() / TEMPLATE or not path.is_file():
            return None
        data = path.read_bytes()
    except OSError:
        return None
    return SHIPPED.get(hashlib.sha256(data).hexdigest())
