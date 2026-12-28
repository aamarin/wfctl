"""Replay of #1121 / PR #1274: a temporary folder inside the state repository."""
from pathlib import Path
import tempfile
import pytest
from tests.test_kept_heads import *  # noqa: F401,F403
from tests.test_kept_heads import _git, _identity


@pytest.mark.parametrize("inside", [True, False], ids=["tmp-inside-state-repo", "tmp-elsewhere"])
def test_no_part_of_a_bundle_can_be_staged_in_the_state_repository(co, wrap_git, tmp_path, monkeypatch, inside):
    sha = co.dropped("secret.txt")
    repo = co.state.parent.parent
    _git(repo, "init", "-q", "-b", "main")
    _identity(repo)
    folder = (repo if inside else tmp_path / "other") / "tmp"
    folder.mkdir(parents=True)
    monkeypatch.setattr(tempfile, "tempdir", str(folder))
    wrap_git(f"""*" bundle create "*) "$real" "$@" || exit
      env -u GIT_DIR -u GIT_WORK_TREE -u GIT_INDEX_FILE "$real" -C {repo} add --all >/dev/null 2>&1
      exit 0;;""")
    co.remove()
    staged = _git(repo, "ls-files").splitlines()
    print("STATE", co.states(), "STAGED", staged)
    assert co.states() == {sha: "kept"}
    assert not [f for f in staged if f.endswith(".bundle") or "wfctl-kept-" in f]
