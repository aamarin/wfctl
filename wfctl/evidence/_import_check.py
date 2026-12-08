"""The pre-open step's two import checks: the trunk's copy of
`check_imports.py`, run on the branch's tree.

The trunk's copy decides, never the branch's, since the agent can edit the
branch's copy and a script that grades its own branch could leave out the
widening it adds (`docs/architecture/pre-open-runs-trunk-import-check.md`).
The script isn't changed for pre-open, so each check reads it through the
flags it already has (`docs/architecture/design/810-import-check-existing-flags.md`).

`_pre_open` imports this module at its top level to build `CHECKS`, and the
worktree guard loads `_pre_open`, so this module's top level loads only the
standard library. `Problem` is imported inside each check, since `_pre_open`
imports this module before it defines `Problem`.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from wfctl._record_gate import GitSession
    from wfctl.evidence._pre_open import Problem

# The one place wfctl names the script. `wfctl arch approve-imports` reads the
# trunk's copy of the same file, through `wfctl.evidence`.
IMPORT_CHECK_SCRIPT = ".github/scripts/check_imports.py"

# The rule check walks the whole tree, which took 0.55s on this repository.
# The step's own 5-second timeout is sized for single git calls, so a slower
# machine could time out on a check that would pass. Read at call time, so a
# test can lower it.
SCRIPT_TIMEOUT = 60

_RULES_HEADER = "import check: an import breaks the Context Map"

# The start of the line the approval mode prints when nobody approved the
# branch's additions. Its exit code is 1 for that and for a failure alike, and
# it prints `merge base` before it reads the notes, so this line is the only
# sign of an answer (`docs/architecture/design/974-approval-reads-unapproved-line.md`).
# A test runs the real script, so rewording the line fails the suite.
_UNAPPROVED = "✗ This branch adds "


def _shown(text: str) -> str:
    """`text` with every non-printing character written as an escape. The
    branch writes the names an addition carries, and a control code printed
    raw could redraw the user's terminal. The script's own `_shown` does the
    same, and pre-open copies it rather than importing a file it runs."""
    return "".join(c if c in "\n\t" or c.isprintable() else repr(c)[1:-1] for c in text)


def _trunk_script(session: GitSession, trunk: str) -> str | None:
    """The trunk's copy of the script, or None when the trunk has none.

    `ls-tree` exits 0 with no output for a path the commit doesn't hold, while
    `git show` exits 128 for that and for a broken repository alike. So a git
    failure raises here and is recorded as an error, rather than reading as a
    repository with no import check.
    """
    if not session.run("git", "ls-tree", trunk, "--", IMPORT_CHECK_SCRIPT).strip():
        return None
    return session.run("git", "show", f"{trunk}:{IMPORT_CHECK_SCRIPT}", keep_cr=True)


def _export(check: str, session: GitSession, sha: str, into: Path) -> None:
    """Write the files commit `sha` holds under `into`, the way a checkout does.

    The result records that `sha` was checked, so the script reads `sha`'s
    files and not the worktree's, which an editor can change while it runs.
    A throwaway index leaves the user's own index alone. `git archive` would
    be one call, but it drops every path the commit's `.gitattributes` marks
    `export-ignore`, which would let the branch choose what the trunk's check
    reads. CI's checkout writes every file, and so does `checkout-index`.

    The throwaway index goes beside `into`, so the caller puts `into` inside
    a scratch directory of its own.
    """
    env = {**os.environ, "GIT_INDEX_FILE": str(into.parent / "index")}
    for args in (
        ("git", "read-tree", sha),
        ("git", "checkout-index", "--all", f"--prefix={into}{os.sep}"),
    ):
        try:
            done = subprocess.run(
                args, cwd=session.root, env=env, capture_output=True, text=True,
                encoding="utf-8", errors="replace", timeout=SCRIPT_TIMEOUT,
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"{check}: {args[1]} timed out after {SCRIPT_TIMEOUT}s") from None
        if done.returncode != 0:
            said = done.stderr.strip() or f"exit {done.returncode}"
            raise RuntimeError(f"{check}: couldn't export {sha[:12]}: {_shown(said)}")


def _run_script(
    check: str, root: Path, script: str, *args: str,
) -> subprocess.CompletedProcess[str]:
    """Run `script` on the tree at `root`, the way CI and `approve-imports` do.

    `-I` keeps the branch's tree off `sys.path`, so a module the branch adds
    can't shadow one the script imports. `-I` also ignores `PYTHONUTF8`, so
    `-X utf8` goes on the command line, since the script prints `✓` and `✗`
    and a latin-1 locale would make that print raise. A timeout raises with
    the check's name, which `run_checks` records as the result's error.
    """
    timeout = SCRIPT_TIMEOUT
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch) / "check_imports.py"
        copy.write_text(script, encoding="utf-8")
        try:
            return subprocess.run(
                [sys.executable, "-I", "-X", "utf8", str(copy), *args],
                cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"{check}: timed out after {timeout}s") from None


def _failed(check: str, done: subprocess.CompletedProcess[str]) -> RuntimeError:
    said = "\n".join(t for t in (done.stdout.strip(), done.stderr.strip()) if t)
    return RuntimeError(f"{check}: {_shown(said or f'exit {done.returncode}')}")


def import_rules(session: GitSession, branch: str, sha: str, trunk: str) -> list[Problem]:
    """An import that breaks the Context Map, as one problem to fix.

    The script's output is the problem's text, passed through unparsed, since
    it already says what broke and what to do about it. A crash in the script
    also exits 1, with a traceback on stderr and nothing on stdout, so an
    exit 1 with no output is an error rather than an empty problem. The
    script runs on an export of `sha`, never on the worktree.
    """
    from wfctl.evidence._pre_open import Problem

    script = _trunk_script(session, trunk)
    if script is None:
        return []
    with tempfile.TemporaryDirectory() as scratch:
        tree = Path(scratch) / "tree"
        _export("import-rules", session, sha, tree)
        done = _run_script("import-rules", tree, script)
    if done.returncode == 0:
        return []
    if done.returncode != 1 or not done.stdout.strip():
        raise _failed("import-rules", done)
    printed = [f"  {_shown(line)}" if line else "" for line in done.stdout.rstrip("\n").splitlines()]
    return [Problem("import-rules", "fix", "import-rules", (_RULES_HEADER, *printed))]


def import_approval(session: GitSession, branch: str, sha: str, trunk: str) -> list[Problem]:
    """A widening nobody approved, as one problem that needs a person.

    The approval mode exits 1 both for a git failure and for unapproved
    additions. So the `--json` pass runs first: it lists the additions without
    reading the approval notes, and any failure there is an error. Only when
    it lists some does the plain run say whether a person approved them.

    The plain run prints `merge base` before it reads the notes, so a git
    failure or crash there exits 1 with output too. It reads as unapproved
    only when it prints the `_UNAPPROVED` line and nothing on stderr, and
    every other exit 1 is an error.

    The approval mode reads every file through git, never the worktree, so
    it runs in the checkout rather than on an export. It reads the branch's
    commits from `HEAD`, not from `sha`. If `HEAD` moves during the run, the
    answer belongs to another commit, and `assess` reports the saved result
    as stale once `HEAD` no longer matches the `sha` it records.
    """
    from wfctl.evidence._pre_open import Problem

    script = _trunk_script(session, trunk)
    if script is None:
        return []
    listed = _run_script(
        "import-approval", session.root, script, "--approvals", "--base", trunk, "--json",
    )
    if listed.returncode != 0:
        raise _failed("import-approval", listed)
    additions = _listed_additions(listed.stdout)
    if not additions:
        return []
    judged = _run_script("import-approval", session.root, script, "--approvals", "--base", trunk)
    if judged.returncode == 0:
        return []
    if not _says_unapproved(judged):
        raise _failed("import-approval", judged)
    return [Problem("import-approval", "person", "approve-imports", _approval_lines(additions))]


def _says_unapproved(done: subprocess.CompletedProcess[str]) -> bool:
    return (
        done.returncode == 1
        and done.stderr == ""
        and any(line.startswith(_UNAPPROVED) for line in done.stdout.splitlines())
    )


def _listed_additions(printed: str) -> list[str]:
    """The additions a `--json` pass printed. Output that isn't the object the
    script writes raises, since reading it as no additions would turn a broken
    run into nothing found."""
    try:
        additions = json.loads(printed)["additions"]
    except (ValueError, TypeError, KeyError):
        additions = None
    if not isinstance(additions, list) or not all(isinstance(a, str) for a in additions):
        raise RuntimeError(
            f"import-approval: the --json pass printed no list of additions: "
            f"{_shown(printed.strip()[:200])}"
        )
    return additions


def _approval_lines(additions: list[str]) -> tuple[str, ...]:
    n = len(additions)
    noun, them = ("line", "it") if n == 1 else ("lines", "them")
    return (
        f"approve-imports: this branch adds {n} {noun} the import check reads, "
        f"and nobody has approved {them}",
        *(f"  {_shown(a)}" for a in additions),
        f"To keep {them}, the user runs `wfctl arch approve-imports` in their own terminal.",
        f"To drop {them}, revert {them} and make the change another way.",
    )
