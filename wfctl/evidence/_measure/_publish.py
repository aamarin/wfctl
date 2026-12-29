"""Add files to a remote branch in one commit, without using the clone's files.

The clone belongs to the user, so its files, index, and branch can be in any
state, and an ignore rule or a half-finished merge there once changed what was
sent. This takes only the clone's settings and objects. It builds the commit on
the remote's latest one, in a temporary folder, and pushes that commit alone
(`docs/architecture/design/1384-private-sync-commits-on-remote.md`).
"""
from __future__ import annotations

import os
import subprocess
import tempfile
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

from wfctl import _spec_store

# How many times to build the commit when others keep pushing first.
_ATTEMPTS = 5

# Settings of the clone that would change what the temporary index holds. A
# hook would run for the temporary index too. `safecrlf` refuses a file that
# wouldn't come back with the same line endings, and nothing is checked out.
_PLAIN = [arg for setting in (
    f"core.hooksPath={os.devnull}", "core.sparseCheckout=false", "index.sparse=false", "core.splitIndex=false",
    "core.fsmonitor=false", "core.safecrlf=false",
) for arg in ("-c", setting)]

Files = Mapping[str, bytes]


class Failed(Exception):
    """Nothing more can be sent now. The message is the reason."""


def publish(repo: Path, offer: Callable[[], Mapping[str, Files]],
            may_replace: Callable[[str, Path, Path | None], bool],
            subject: Callable[[Sequence[str]], str]) -> int:
    """Send folders of files to the branch that `repo`'s branch tracks, and
    return how many the remote didn't have. Raises `Failed`.

    `offer` gives each folder's files, by their paths in the repository. It's
    called again on each attempt, after the remote was read, so an attempt never
    sends files older than what another process has sent from this machine.

    `may_replace` is asked about each folder the remote has a different copy of.
    It's given the folder, ours on disk, and the remote's, or None when the
    remote's can't be read.
    """
    remote = _Remote(repo)
    tip = remote.latest()
    for _ in range(_ATTEMPTS):
        # In the clone's Git folder, so files a killed sync leaves behind are
        # where the clone already keeps their content, and never in `git status`.
        with tempfile.TemporaryDirectory(prefix="wfctl-send-", dir=remote.git_dir) as scratch:
            commit, sent = _Scratch(remote, Path(scratch), tip).commit(offer(), may_replace, subject)
        if commit is None:
            return 0
        refused = remote.push(commit)
        if refused is None:
            return sent
        # Git's words differ between hosts and versions, so what happened is
        # read from the remote. If it can't be, the push's own reason is better.
        try:
            now = remote.latest()
        except Failed:
            now = tip
        if now == tip:
            raise Failed(refused)
        if remote.holds(now, commit):
            # The push arrived and the answer to it was lost, unless another
            # push address is the one that refused.
            if remote.has_other_addresses():
                raise Failed(refused)
            return sent
        tip = now
    raise Failed(f"other syncs kept pushing to {remote.name} first, so run this again")


class _Remote:
    """The branch that the clone's branch tracks, asked of the remote each time."""

    def __init__(self, repo: Path) -> None:
        self.git = _spec_store.Git(str(repo), strip_location=True)
        # `git replace` can show another commit in place of the remote's latest.
        self.git.env["GIT_NO_REPLACE_OBJECTS"] = "1"
        branch = _spec_store.local_branch(str(repo))
        self.remote = self._setting(f"branch.{branch}.remote")
        self.ref = self._setting(f"branch.{branch}.merge")
        self.name = f"{self.remote}/{self.ref.removeprefix('refs/heads/')}"
        self.git_dir = run(self.git.env, repo, "rev-parse", "--absolute-git-dir").strip()
        self.signs = self._setting("--type=bool", "commit.gpgSign") == "true"
        self.repo = repo

    def _setting(self, *asked: str) -> str:
        return self.git("config", "--get", *asked).stdout.strip()

    def latest(self) -> str:
        """The branch's latest commit, once the clone has it."""
        _spec_store.check_remote(self._addresses()[0])
        found = ""
        # The branch can move between the two calls, so it's asked for again.
        for _ in range(_ATTEMPTS):
            listed = self._network("ls-remote", self.remote, self.ref)
            found = next((line.split("\t")[0] for line in listed.splitlines() if line.endswith(f"\t{self.ref}")), "")
            if not found:
                raise Failed(f"{self.remote} has no branch {self.ref.removeprefix('refs/heads/')}")
            # Even when the clone has the commit. A download that was cut off, or
            # is still running, can leave it there without its files, and a
            # fetch gets what's missing. Without `--refmap=`, it also updates the
            # clone's `origin/main`, and syncs that run at once fail on its lock.
            self._network("fetch", "--refmap=", "--no-tags", "--no-write-fetch-head", "--no-recurse-submodules",
                          self.remote, self.ref)
            if self._has(found):
                return found
        raise Failed(f"couldn't fetch {found[:12]} from {self.name}")

    def _has(self, commit: str) -> bool:
        return self.git("cat-file", "-e", f"{commit}^{{commit}}").returncode == 0

    def holds(self, tip: str, commit: str) -> bool:
        return self.git("merge-base", "--is-ancestor", commit, tip).returncode == 0

    def has_other_addresses(self) -> bool:
        return len(self._addresses("--push", "--all")) > 1

    def _addresses(self, *which: str) -> list[str]:
        asked = self.git("remote", "get-url", *which, self.remote)
        if asked.returncode or not asked.stdout.strip():
            raise Failed(_lines(asked.stderr) or f"{self.remote} has no address")
        return asked.stdout.splitlines()

    def push(self, commit: str) -> str | None:
        """Push `commit` alone, and return why it failed, or None.

        It isn't forced, so the remote refuses it unless it adds to the
        branch's latest commit. The clone's `pre-push` hook runs.
        """
        _spec_store.check_remote(self._addresses("--push", "--all")[0])
        try:
            self._network("push", "--no-follow-tags", "--recurse-submodules=no", self.remote, f"{commit}:{self.ref}")
        except Failed as exc:
            return str(exc)
        return None

    def _network(self, *args: str) -> str:
        try:
            done = self.git(*args, timeout=_spec_store.NETWORK_TIMEOUT)
        except subprocess.TimeoutExpired:
            # A hook can be what's slow, so this doesn't blame the network.
            raise Failed(_too_long(args[0])) from None
        if done.returncode:
            raise Failed(f"{self.name} is unreachable" if _spec_store.is_unreachable(done.stderr)
                         else _lines(done.stderr or done.stdout))
        return done.stdout


class _Scratch:
    """A temporary index and working folder that share the clone's objects."""

    def __init__(self, remote: _Remote, folder: Path, tip: str) -> None:
        self.remote, self.folder, self.tip = remote, folder, tip
        self.ours, self.theirs = folder / "ours", folder / "theirs"
        self.ours.mkdir()

    def commit(self, offered: Mapping[str, Files], may_replace: Callable[[str, Path, Path | None], bool],
               subject: Callable[[Sequence[str]], str]) -> tuple[str | None, int]:
        """The commit that adds what's new in `offered`, or None, and how many
        folders it changes."""
        for folder, files in offered.items():
            # `feat/add` makes the folder that a deleted `feat` needs too.
            (self.ours / folder).mkdir(parents=True, exist_ok=True)
            for name, content in files.items():
                (self.ours / folder / name).write_bytes(content)
        self._git("read-tree", self.tip)
        self.held = {path for path in self._git("ls-files", "-z").split("\0") if path}
        self._add(offered)
        changed = set(self._git("diff-index", "--cached", "--no-renames", "--name-only", "-z", self.tip).split("\0"))
        differ = [f for f, files in offered.items() if any(f"{f}/{name}" in changed for name in files)]
        # Back to the remote's version, to read its copies and to leave out the
        # folders that stay as they are.
        self._git("read-tree", self.tip)
        new = {f: offered[f] for f in differ if self._goes(f, offered[f], may_replace)}
        if not new:
            return None, 0
        self._add(new)
        sign = ["-S"] if self.remote.signs else []
        tree = self._git("write-tree").strip()
        return self._git("commit-tree", *sign, tree, "-p", self.tip, "-m", subject(sorted(new))).strip(), len(new)

    def _add(self, offered: Mapping[str, Files]) -> None:
        # Each file is named, so an ignore rule doesn't apply. The repository's
        # own filters do, and they read their rules from the remote's version.
        names = [f"{folder}/{name}" for folder, files in offered.items() for name in files]
        self._git("update-index", "--add", "-z", "--stdin", names=names)

    def _goes(self, folder: str, files: Files, may_replace: Callable[[str, Path, Path | None], bool]) -> bool:
        there = [name for name in files if f"{folder}/{name}" in self.held]
        if not there:
            return True
        copy: Path | None = self.theirs / folder
        try:
            # `cat-file --filters` doesn't apply the filters here.
            self._git("checkout-index", f"--prefix={self.theirs}/", "-z", "--stdin",
                      names=[f"{folder}/{name}" for name in there])
            # A filter that adds random bytes stores one file differently each time.
            if {name: (self.theirs / folder / name).read_bytes() for name in there} == dict(files):
                return False
        except (Failed, OSError):
            copy = None
        return may_replace(folder, self.ours / folder, copy)

    def _git(self, *args: str, names: Sequence[str] = ()) -> str:
        env = {**self.remote.git.env, "GIT_DIR": self.remote.git_dir, "GIT_WORK_TREE": str(self.ours),
               "GIT_INDEX_FILE": str(self.folder / "index")}
        return run(env, self.ours, *_PLAIN, *args, names=names)


def run(env: Mapping[str, str], where: Path, *args: str, names: Sequence[str] = ()) -> str:
    """git's output. Raises `Failed`. A signing key or a filter can wait for
    something that never comes, so each call has a limit."""
    try:
        done = subprocess.run(
            ["git", *args], cwd=where, env=dict(env), capture_output=True, timeout=_spec_store.NETWORK_TIMEOUT,
            input=b"".join(os.fsencode(name) + b"\0" for name in names))
    except subprocess.TimeoutExpired:
        raise Failed(_too_long(next(a for a in args if a not in _PLAIN))) from None
    if done.returncode:
        raise Failed(_lines(done.stderr.decode(errors="replace")))
    return os.fsdecode(done.stdout)


def _too_long(command: str) -> str:
    return f"`git {command}` took longer than {_spec_store.NETWORK_TIMEOUT} seconds"


def _lines(said: str) -> str:
    # Every line, since the reason can be first, last, or in between.
    return "; ".join(line.strip() for line in said.splitlines() if line.strip())
