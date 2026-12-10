"""The hash list doctor reads to tell a stock PR template from an edited one.

`install-config` seeds `.github/pull_request_template.md` once and never
touches it again, so a repository seeded by 0.31.0 keeps that template after
every upgrade (#1109). Doctor names such a file only when its bytes match a
template wfctl shipped, and these tests keep that list in step with the file.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

from wfctl.install import _pr_template

_SHIPPED_FILE = (
    Path(__file__).resolve().parent.parent
    / "wfctl" / "agents" / "configs" / "github" / ".github" / "pull_request_template.md"
)


def test_current_is_the_hash_of_the_template_this_wheel_ships() -> None:
    """C14. A template edit that forgets to move `CURRENT` into `SHIPPED` fails
    here, rather than leaving every repo seeded by the last release unreported."""
    assert hashlib.sha256(_SHIPPED_FILE.read_bytes()).hexdigest() == _pr_template.CURRENT


def test_shipped_lists_every_released_template_with_its_releases() -> None:
    """C14. The hashes come from the release tags; a literal copy here means a
    typo in the module fails a test rather than silencing one release."""
    assert _pr_template.SHIPPED == {
        "8349a3d0bd30754f50661d28a962bb1492a7b4cb78ccaef4e027a51da3e26b06": "0.15.0 - 0.16.0",
        "1d5b6c2fb3c5a3235254c72b8c5de429d510cd12ffdb2ae39bad0340d4464c33": "0.17.0",
        "ea24e98e34a642b9df696ae71763e1293d9fadc5c5aad7d744b994407788ff16": "0.18.0 - 0.20.0",
        "9b0638045e5054c40cc4dc6ab6b20936072bfd0ebd8c45b7812ac23aff5504ad": "0.21.0",
        "7dbc2917a7c8a6f2122739242c0744fe86c4e3ee64f7906a180834af43e8bc8f": "0.22.0",
        "fb699f86c3fe2bf4e18933ed7147249f7716fb4b4684d9440b332f29f6d4c140": "0.23.0 - 0.27.0",
        "4148435d3c5bc169dd7c18cdbb7c717177f722cf50c38df8d9d108fed9d49093": "0.28.0 - 0.31.0",
        "dbdcfe08cbd18eb745afb30548b0fa4d3fc09ed2eab24b1da77ef8c497fd935b": "0.32.0",
    }


def test_the_current_template_is_never_reported_as_an_older_one() -> None:
    """C14. A repo seeded by this wheel has nothing newer to take."""
    assert _pr_template.CURRENT
    assert _pr_template.CURRENT not in _pr_template.SHIPPED


def test_the_latest_release_template_is_listed() -> None:
    """Code review run 001 (c1): resetting `CURRENT` for a new template without
    moving the old hash into `SHIPPED` passed every other test, and repos
    seeded by that release would never get the note. CI clones without tags,
    so this runs where `wfctl verify` does."""
    import subprocess

    root = _SHIPPED_FILE.parents[5]
    tags = subprocess.run(
        ["git", "-C", str(root), "tag", "--list", "v*", "--sort=-v:refname"],
        capture_output=True, text=True,
    ).stdout.split()
    if not tags:
        import pytest

        pytest.skip("this clone has no release tags")
    shipped = subprocess.run(
        ["git", "-C", str(root), "show", f"{tags[0]}:wfctl/agents/configs/github/.github/pull_request_template.md"],
        capture_output=True,
    ).stdout
    digest = hashlib.sha256(shipped).hexdigest()
    assert digest in _pr_template.SHIPPED or digest == _pr_template.CURRENT


def test_a_shipped_template_checked_out_with_crlf_is_still_reported(tmp_path: Path) -> None:
    """Code review run 010 (c3): git on Windows can check a seeded template
    out with CRLF line endings. The bytes then matched no hash, and doctor
    said nothing about a template nobody had edited."""
    import subprocess

    root = _SHIPPED_FILE.parents[5]
    old = subprocess.run(
        ["git", "-C", str(root), "show", "v0.32.0:wfctl/agents/configs/github/.github/pull_request_template.md"],
        capture_output=True,
    ).stdout
    if not old:
        import pytest

        pytest.skip("no v0.32.0 tag in this clone")
    target = tmp_path / _pr_template.TEMPLATE
    target.parent.mkdir(parents=True)
    target.write_bytes(old.replace(b"\n", b"\r\n"))
    assert _pr_template.stock_pr_template_release(tmp_path) == "0.32.0"
