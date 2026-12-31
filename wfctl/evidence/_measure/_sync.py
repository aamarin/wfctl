"""Send this project's measurements to the private repository the user names
(`measurements-stay-private`). Live scenario results go the same way, using
`send_private_files`.

The setting is `measurement_repo` in the main checkout's manifest: the path of
a clone. `_publish` commits and pushes without using the clone's files. With no
path set, measurements stay on this machine.
"""
from __future__ import annotations

import os
import re
import subprocess
from collections.abc import Callable, Iterator, Mapping, Sequence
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

from . import _files, _publish, _records

SETTING = "measurement_repo"
_FOLDER = "measurements"
_NOT_TOP = "it isn't the top of a Git checkout"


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
    return _without_raising(lambda: _sync(repo_root, state_repos))


def send_private_files(
    repo_root: Path, state_repos: Sequence[str], offer: Callable[[], Mapping[str, _publish.Files]],
    may_replace: Callable[[str, Path, Path | None], bool], subject: Callable[[Sequence[str]], str],
) -> SyncResult:
    """Send other private files where the measurements go, after the same checks.
    `_publish.publish` says what `offer`, `may_replace`, and `subject` do. It
    never raises."""
    def send() -> SyncResult:
        repo = private_repo(repo_root, state_repos)
        return SyncResult("unset") if repo is None else _push(repo, offer, may_replace, subject)

    return _without_raising(send)


def _without_raising(send: Callable[[], SyncResult]) -> SyncResult:
    try:
        return send()
    except MeasurementRepoRefused as exc:
        return SyncResult("refused", _without_login(str(exc)))
    except (Exception, SystemExit) as exc:
        return SyncResult("failed", _without_login(str(exc) or type(exc).__name__))


def _push(repo: Path, offer: Callable[[], Mapping[str, _publish.Files]],
          may_replace: Callable[[str, Path, Path | None], bool], subject: Callable[[Sequence[str]], str]) -> SyncResult:
    try:
        sent = _publish.publish(repo, offer, may_replace, subject)
    except _publish.Failed as exc:
        return SyncResult("failed", _without_login(str(exc)))
    return SyncResult("sent" if sent else "current", sent=sent)


def private_repo(repo_root: Path, state_repos: Sequence[str]) -> Path | None:
    """The private repository, once it passed every check, or None when the user
    named none. Raises `MeasurementRepoRefused` with the reason. It sends
    nothing, so a command can say beforehand where files would go."""
    repo = measurement_repo(repo_root)
    if repo is None:
        return None
    # Git's hooks set these. A sync started from one would work in the
    # repository that the hook runs for.
    location = inherited_git_location()
    if location:
        raise MeasurementRepoRefused(f"{location} is set, so git could write to another repository")
    # Checked again on every use, since the checkout's remote and branch can
    # change after the path was saved.
    problem = _problem(repo, repo_root, state_repos)
    if problem:
        raise MeasurementRepoRefused(_without_login(f"{repo}: {problem}"))
    return repo


def _sync(repo_root: Path, state_repos: Sequence[str]) -> SyncResult:
    repo = private_repo(repo_root, state_repos)
    if repo is None:
        return SyncResult("unset")
    project = project_name(repo_root)
    here = checkout_id(repo_root)
    folders = {f"{_FOLDER}/{project}/{branch}": folder for branch, folder in _measurement_folders(project)}
    if not folders:
        return SyncResult("current")
    skipped: list[Path] = []
    unready: dict[Path, str] = {}

    def offer() -> dict[str, dict[str, bytes]]:
        # Each attempt starts over, since a branch can be ready by the next one.
        skipped.clear()
        unready.clear()
        offered = {}
        for there, folder in folders.items():
            try:
                with _files.held(folder):
                    if here is None or [mark for mark, _ in recorded_checkouts(folder)] != [here]:
                        skipped.append(folder)
                        continue
                    offered[there] = _files.read_whole(folder)
            except (_files.NotWhole, OSError) as exc:
                unready[folder] = str(exc)
        return offered

    def may_replace(there: str, ours: Path, theirs: Path | None) -> bool:
        why = _kept(ours, theirs)
        if why:
            # The files by name, since `feat`'s folder can hold `feat/add` too.
            *first, last = MEASUREMENT_FILES
            unready[folders[there]] = (
                f"the private repository's copy {why}; to replace it, "
                f"delete only {', '.join(first)}, and {last} from {there} there, commit, and push")
        return why is None

    result = _push(repo, offer, may_replace, _subject)
    return replace(result, skipped=tuple(skipped), unready=tuple(unready.items()))


def _subject(folders: Sequence[str]) -> str:
    """`measurements: store <project>/<branch> and N others`."""
    more = len(folders) - 1
    rest = f" and {more} {'other' if more == 1 else 'others'}" if more else ""
    return f"measurements: store {folders[0].removeprefix(f'{_FOLDER}/')}{rest}"


def _measurement_folders(project: str) -> Iterator[tuple[str, Path]]:
    """Each branch of `project` with any measurement file here, and its folder.

    Any of the three, since a branch whose first collection was killed has no
    summary, and the sync still has to say that it wasn't sent.
    """
    root = private_root() / project
    for folder in sorted(root.rglob("measurement")):
        if any((folder / name).is_file() for name in MEASUREMENT_FILES):
            yield folder.parent.relative_to(root).as_posix(), folder


def _kept(ours: Path, theirs: Path | None) -> str | None:
    """Why the private repository's copy in `theirs` has to stay, or None when
    `ours` may replace it.

    Each collection adds a record of itself that no later one drops, so a copy
    whose collections are all in `ours` holds nothing this machine lacks.
    """
    if theirs is None:
        return "can't be read"
    try:
        there = _collections(theirs)
    except (_records.UnknownFormat, OSError, ValueError) as exc:
        return f"can't be read ({exc})"
    if not there:
        return "doesn't say when it was measured"
    return None if there <= _collections(ours) else "has data this machine doesn't, such as from another machine"


def _collections(folder: Path) -> set[str]:
    return {key for kind, key in _records.read_records(folder / RECORDS_FILE).by_id if kind == "extraction"}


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
