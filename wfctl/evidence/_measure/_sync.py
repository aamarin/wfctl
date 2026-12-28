"""Send this project's measurements to the private repository the user names
(`measurements-stay-private`).

The setting is `measurement_repo` in the main checkout's manifest: the path of
a local checkout. wfctl commits and pushes there with the spec store's own
steps, so a merge, a lock, and an unreachable remote behave as they do for
specs. With no path set, measurements stay on this machine.
"""
from __future__ import annotations

import os
import re
import shlex
import subprocess
import tempfile
from collections.abc import Iterator, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Literal
from urllib.parse import unquote

from wfctl import _spec_store
from wfctl._spec_store import MEASUREMENT_FILES, RECORDS_FILE
from wfctl.core import (
    MANIFEST_PATH,
    checkout_id,
    inherited_git_location,
    load_manifest,
    main_checkout,
    private_root,
    project_name,
    recorded_checkouts,
    save_manifest,
    spec_root,
    without_git_location,
)

from . import _files, _records

SETTING = "measurement_repo"
_FOLDER = "measurements"
_NOT_TOP = "it isn't the top of a Git checkout"
# What the user has to do in the private repository before any sync can go
# through. The store's own lines say to run `wfctl store specs` again.
_BY_HAND = {
    "conflict": "run `{git} merge @{{u}}`, fix the files, and commit",
    "merge_in_progress": "finish that merge, or run `{git} merge --abort`",
    "merge_blocked_staged": "commit or unstage them there",
    "merge_refused": "commit or move those files there",
}


class MeasurementRepoRefused(Exception):
    """wfctl won't use the private repository's path. The message is the reason."""


@dataclass(frozen=True)
class SyncResult:
    """What one sync did.

    `reason` is set for `refused` and `failed`. `sent` counts the measurements
    the push carried, and `skipped` names the folders left alone because
    another checkout wrote to them. `unready` holds each folder whose three files
    couldn't be read as one measurement, or couldn't go there as one, with the
    reason. The next sync tries those again.
    """

    state: Literal["unset", "refused", "sent", "current", "failed"]
    reason: str = ""
    sent: int = 0
    skipped: tuple[Path, ...] = ()
    unready: tuple[tuple[Path, str], ...] = ()

    @property
    def exit_code(self) -> int:
        return 1 if self.unready or self.state in ("refused", "failed") else 0

    def unsent(self, folder: Path) -> str | None:
        """Why `folder`'s measurement isn't in the private repository, or None."""
        if folder in self.skipped:
            return "another checkout of this project wrote to it"
        return dict(self.unready).get(folder) or self.reason or None


def measurement_repo(repo_root: Path) -> Path | None:
    """The path the user set, or None. Raises `MeasurementRepoRefused` when the
    setting can't be trusted or isn't a path.

    A manifest Git tracks came with the repository, so anyone who can commit to
    it could choose where this user's measurements go.
    """
    home = main_checkout(repo_root) or repo_root
    found = load_manifest(home).get(SETTING)
    if found is None:
        return None
    if _tracks_manifest(home):
        raise MeasurementRepoRefused(
            f"Git tracks {home / MANIFEST_PATH}, or couldn't say, so its {SETTING} is ignored")
    if not isinstance(found, str) or not os.path.isabs(found):
        raise MeasurementRepoRefused(f"{SETTING} in {home / MANIFEST_PATH} isn't an absolute path")
    return Path(found)


def set_measurement_repo(repo_root: Path, path: str | None, state_repos: Sequence[str]) -> Path:
    """Save `path` as the private repository, or clear it with None, and return
    the manifest. Raises `MeasurementRepoRefused` before anything is written.

    Clearing works in a manifest Git tracks too, since it takes the path out.
    """
    home = main_checkout(repo_root) or repo_root
    manifest = load_manifest(home)
    if path is None:
        manifest.pop(SETTING, None)
    else:
        chosen = Path(path).expanduser().absolute()
        problem = _problem(chosen, repo_root, state_repos)
        if problem:
            raise MeasurementRepoRefused(f"{chosen}: {problem}")
        if _tracks_manifest(home):
            raise MeasurementRepoRefused(
                f"Git tracks {home / MANIFEST_PATH}, or couldn't say, and a commit would publish the path")
        manifest[SETTING] = str(chosen)
    save_manifest(home, manifest)
    return home / MANIFEST_PATH


def sync_measurements(repo_root: Path, state_repos: Sequence[str]) -> SyncResult:
    """Copy this project's measurements to the private repository, commit them
    there, and push. `state_repos` are the state repositories the path may not
    lead to.

    It never raises. A removal runs it after the measurement is saved here, so
    nothing it meets may stop the removal.
    """
    try:
        return _sync(repo_root, state_repos)
    except MeasurementRepoRefused as exc:
        return SyncResult("refused", _without_login(str(exc)))
    except (Exception, SystemExit) as exc:
        return SyncResult("failed", _without_login(str(exc) or type(exc).__name__))


def _sync(repo_root: Path, state_repos: Sequence[str]) -> SyncResult:
    repo = measurement_repo(repo_root)
    if repo is None:
        return SyncResult("unset")
    # The store's git calls keep this variable, and would write to the
    # repository it names as well.
    location = inherited_git_location()
    if location:
        raise MeasurementRepoRefused(f"{location} is set, so git could write to another repository")
    # Checked again on every use, since the checkout's remote and branch can
    # change after the path was saved.
    problem = _problem(repo, repo_root, state_repos)
    if problem:
        raise MeasurementRepoRefused(f"{repo}: {problem}")
    project = project_name(repo_root)
    here = checkout_id(repo_root)
    skipped: list[Path] = []
    unready: list[tuple[Path, str]] = []

    def copy() -> set[str]:
        # Runs under the store's lock. Another sync could otherwise commit half
        # of this copy, or this one could put back files older than it sent.
        copied: dict[Path, list[str]] = {}
        for branch, folder in _measurement_folders(project):
            dest = repo / _FOLDER / project / branch
            try:
                with _files.held(folder):
                    if here is None or [mark for mark, _ in recorded_checkouts(folder)] != [here]:
                        skipped.append(folder)
                        continue
                    files = _files.read_whole(folder)
                    if _has_more(dest, folder, files[RECORDS_FILE]):
                        raise _files.NotWhole(
                            "the private repository's copy has data this machine doesn't, such as from another"
                            f" machine; to replace it, delete {_FOLDER}/{project}/{branch} there and commit that")
            except (_files.NotWhole, _records.UnknownFormat, OSError) as exc:
                unready.append((folder, str(exc)))
                continue
            _put(files, dest)
            copied[folder] = [f"{project}/{branch}/{name}" for name in files]
        # Asked before the commit, since a commit without one of the three would
        # go out with the next push.
        refused = _left_out_by_git(repo, [file for files in copied.values() for file in files])
        for folder, names in list(copied.items()):
            why = next((refused[file] for file in names if file in refused), None)
            if why:
                unready.append((folder, why))
                del copied[folder]
        return {file for names in copied.values() for file in names}

    if any(_measurement_folders(project)):
        # The store takes a folder that exists.
        (repo / _FOLDER).mkdir(exist_ok=True)
    stored = _spec_store.store(repo / _FOLDER, _FOLDER, repo_root, measurements=copy)
    result = SyncResult("current", skipped=tuple(skipped), unready=tuple(unready))
    if stored.outcome not in ("stored", "already_stored", "no_spec_dir"):
        said = _spec_store.report_lines(stored)[0].split(" ", 1)[1]
        if stored.outcome == "git_failed" and stored.message:
            # Every line, since the reason can be first, last, or in between.
            lines = (line.strip() for line in stored.message.splitlines())
            said = f"store failed: {'; '.join(line for line in lines if line)}"
        remedy = _BY_HAND.get(stored.outcome)
        if remedy:
            said += f"; first, {remedy.format(git=f'git -C {shlex.quote(str(repo))}')}"
        return replace(result, state="failed", reason=_without_login(said))
    sent = len({os.path.dirname(file) for file in stored.files})
    return replace(result, state="sent", sent=sent) if sent else result


def _measurement_folders(project: str) -> Iterator[tuple[str, Path]]:
    """Each branch of `project` with any measurement file here, and its folder.

    Any of the three, since a branch whose first collection was killed has no
    summary, and the sync still has to say that it wasn't sent.
    """
    root = private_root() / project
    for folder in sorted(root.rglob("measurement")):
        if any((folder / name).is_file() for name in MEASUREMENT_FILES):
            yield folder.parent.relative_to(root).as_posix(), folder


def _has_more(copy: Path, folder: Path, ours: bytes) -> bool:
    """Whether the private repository's `copy` comes from a collection that
    `folder`'s records, whose content is `ours`, don't have.

    Each collection adds a record of itself that no later one drops, so a copy
    whose collections are all here holds nothing this machine lacks.
    """
    records = copy / RECORDS_FILE
    # Most branches haven't changed since the last sync, and reading every
    # record of each would keep the store's lock from the next sync.
    if not records.is_file() or records.read_bytes() == ours:
        return False
    theirs, here = (
        {key for kind, key in _records.read_records(path).by_id if kind == "extraction"}
        for path in (records, folder / RECORDS_FILE))
    return not theirs <= here


def _left_out_by_git(repo: Path, copied: Sequence[str]) -> dict[str, str]:
    """Each file of `copied` that a commit in `repo` would leave out, or take an
    older version of, and why.

    A commit takes what `git status` lists. A file it doesn't list is fine only
    if Git already holds the same content. The hash comes from Git, since a
    setting such as `core.autocrlf` changes what's stored.
    """
    def git(*args: str, names: str | None = None) -> str:
        return subprocess.run(
            ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True,
            input=names, env=_env()).stdout

    listed = git("status", "--porcelain", "-z", "--no-renames", "--untracked-files=all", "--", _FOLDER)
    changed = {entry[3:] for entry in listed.split("\0") if entry}
    held = {}
    for entry in git("ls-files", "--stage", "-z", "--", _FOLDER).split("\0"):
        about, _, path = entry.partition("\t")
        if path:
            held[path] = about.split()[1]
    found, unlisted = {}, []
    for file in copied:
        path = f"{_FOLDER}/{file}"
        if path in changed:
            continue
        if path in held:
            unlisted.append(file)
        else:
            found[file] = f"the private repository ignores {file}"
    if unlisted:
        hashes = git("hash-object", "--stdin-paths", names="".join(f"{_FOLDER}/{f}\n" for f in unlisted)).split()
        for file, now in zip(unlisted, hashes, strict=True):
            if now != held[f"{_FOLDER}/{file}"]:
                found[file] = (f"Git skips changes to {file} in the private repository;"
                               " clear its assume-unchanged or skip-worktree flag")
    return found


def _put(files: dict[str, bytes], dest: Path) -> None:
    """Write the files that differ. Each is swapped into place whole, since the
    clone is the user's own and they can be reading or committing it."""
    dest.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        target = dest / name
        if target.is_file() and target.read_bytes() == content:
            continue
        fd, partial = tempfile.mkstemp(dir=dest, prefix=".sending-")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(content)
            os.replace(partial, target)
        except BaseException:
            os.unlink(partial)
            raise


# --- Which repositories the path may lead to ----------------------------------


def _problem(path: Path, repo_root: Path, state_repos: Sequence[str]) -> str | None:
    """Why `path` can't hold private measurements, or None.

    The spec store and the code can be public, and the state repository already
    leaves measurements out, so none of the three is private enough. A second
    checkout of one counts as well, which only its remotes show.
    """
    code = main_checkout(repo_root) or repo_root
    others = [("spec store", spec_root(repo_root)), ("code", code),
              *(("state repository", Path(repo)) for repo in state_repos)]
    top = _spec_store.top_level(str(path)) if path.is_dir() else None
    if top is None or top != os.path.realpath(path):
        return _NOT_TOP
    called = {"code": "code repository"}
    for owner, other in others:
        if other.is_dir() and _spec_store.top_level(str(other)) == top:
            return f"it's the {called.get(owner, owner)}"
    # A worktree of the code repository, whose specs can be on a branch of it.
    if _git(path, "rev-parse", "--path-format=absolute", "--git-common-dir") == _git(
            code, "rev-parse", "--path-format=absolute", "--git-common-dir"):
        return "it's the code repository"
    ours = _remote_names(path)
    for owner, other in others:
        if other.is_dir() and ours & _remote_names(other):
            return f"its remote is the same repository as the {owner}'s"
    # An address can't always show it. A clone made from a local folder pushes
    # into that folder, and some hosts give one repository unrelated paths.
    for owner, other in others:
        if other.is_dir() and _share_commits(path, other):
            return f"it shares commits with the {owner}"
    if not _git(path, "rev-parse", "--verify", "-q", "HEAD"):
        return "it has no commits yet, so make one and push it"
    if _spec_store.layout(path, repo_root).kind != "store":
        return "its branch has no upstream to push to"
    return None


def _share_commits(one: Path, other: Path) -> bool:
    """Whether either repository holds a commit the other's history starts from.

    Both ways round, since a shallow clone's history starts partway through the
    full one's. A private fork of a public repository reads as a copy too, and
    refusing it is the safe answer, since a merge back would publish what it holds.
    """
    # Asked of the branches and tags, since git also keeps commits that nothing
    # points at any more, and no push sends those.
    return any(
        _git(there, "for-each-ref", "--count=1", "--contains", start)
        for here, there in ((one, other), (other, one))
        for start in _git(here, "rev-list", "--max-parents=0", "--all").split()
    )


def _remote_names(repo: Path) -> set[str]:
    """Every repository `repo`'s remotes fetch from or push to, as `owner/name`."""
    found = set()
    for remote in _git(repo, "remote").splitlines():
        for push in ((), ("--push",)):
            for url in _git(repo, "remote", "get-url", *push, "--all", remote).splitlines():
                found.add(_owner_and_name(url, repo))
    return found - {""}


def _owner_and_name(url: str, repo: Path) -> str:
    """The last two parts of a remote's address, in lower case.

    The host is left out. An SSH alias hides it, so the same repository can
    have two hosts, and comparing them would let a second address for the public
    repository through. A private copy with the same owner and name on another
    host is refused too, and renaming it is the way past that.
    """
    with_scheme = re.match(r"[A-Za-z][A-Za-z0-9+.-]*://[^/]*(.*)", url)
    over_ssh = re.match(r"[^/]+?:(.*)", url)
    if with_scheme:
        path = unquote(with_scheme.group(1))
    elif over_ssh:
        path = over_ssh.group(1)
    else:
        path = os.path.normpath(repo / url)
    # Azure DevOps puts `_git` before the name over HTTPS and not over SSH.
    parts = [part for part in path.lower().split("/") if part not in ("", ".", ".git", "_git")]
    return "/".join(parts[-2:]).removesuffix(".git")


def _tracks_manifest(home: Path) -> bool:
    """Whether Git tracks the manifest at `home`, and true when it can't say."""
    asked = subprocess.run(
        ["git", "-C", str(home), "ls-files", "--error-unmatch", "--", MANIFEST_PATH],
        capture_output=True, env=_env(),
    )
    return asked.returncode != 1


def _git(repo: Path, *args: str) -> str:
    """git's output in `repo`, or "" when it isn't a repository."""
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=_env())
    return done.stdout.strip() if done.returncode == 0 else ""


def _env() -> dict[str, str]:
    # A partial clone would otherwise download a commit it's asked about.
    return {**without_git_location(_spec_store.quiet_env()), "GIT_NO_LAZY_FETCH": "1"}


def _without_login(text: str) -> str:
    """`text` with the user name and token taken out of each address in it."""
    return re.sub(r"(?<=://)[^/\s]*@", "", text)
