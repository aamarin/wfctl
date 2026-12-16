# Contract: functions

Signatures other modules call. A required argument has no default, so mypy reports
a caller that leaves it out.

## `wfctl.core`

```python
def project_state_dir(repo_root: Path, timeout: float | None = None) -> Path
def state_root(repo_root: Path) -> Path
def resolve_agent_dir(repo_root, branch, create=True, timeout=None) -> Path
def resolve_round_dir(repo_root, branch, create=True, timeout=None) -> Path
def unattributed_state_dir() -> Path | None

def branch_id(repo_root: Path, branch: str, timeout: float | None = None) -> str | None
def ensure_branch_id(repo_root: Path, branch: str) -> str
class BranchIdError(Exception): ...
```

1. `project_state_dir` returns `<folder>/<project>` when the variable is set. The
   three lookups after it build on that and don't read the variable.
2. `unattributed_state_dir` returns the top of the shared folder, or None when the
   variable is unset or empty. It never creates the folder.
3. `branch_id` only reads. It returns None when there's no ID or git fails, and
   raises `subprocess.TimeoutExpired` when a timeout it was given runs out.
4. `ensure_branch_id` returns the existing ID or saves a new one. It raises
   `BranchIdError` with the reason when the branch doesn't exist locally or git
   can't save the ID after 10 tries.
5. `state_dir_pinned` is removed, since no folder serves every branch anymore.

## `wfctl.evidence`

```python
def auto_approve(agent_dir: Path, branch_id: str | None) -> bool
def newest_is_grant(agent_dir: Path, branch_id: str | None) -> bool
def grant_auto_approve(agent_dir, granted, branch_id: str | None, session=None) -> None
def uncounted_grant(agent_dir: Path, branch_id: str | None) -> str | None
```

1. `grant_auto_approve` raises `ValueError` when it turns the mode on with no ID.
2. `uncounted_grant` returns `earlier-branch` or `no-branch-id` when a saved grant
   doesn't count, or None. `uncounted_window` below does the same for a sign-off's
   rounds.
3. `build_report` collects both into `uncounted_approvals`.

## `wfctl._review`

```python
def latest_sign_off(agent_dir, branch_id: str | None) -> tuple[str | None, dict[str, int] | None]
def signed_off_rounds(agent_dir, branch_id: str | None) -> dict[str, int] | None
def rounds_in_window(agent_dir, group, branch_id: str | None, rounds_dir=None) -> int
def sign_off(agent_dir, sha, branch_id: str | None, rounds=None, *, branch=None) -> None
def agent_may_sign(agent_dir, groups, owing, branch_id: str | None, cap: int, rounds_dir=None) -> bool
def agent_sign_off_open(agent_dir, branch_id: str | None) -> bool
def last_run_blocker(agent_dir, group, branch_id: str | None, rounds_dir=None) -> Blocker | None
def old_rounds_reach_cap(agent_dir, group, branch_id: str | None, cap: int) -> bool
def uncounted_window(agent_dir, branch_id: str | None) -> str | None
```

1. When the IDs differ, `latest_sign_off` returns the commit and None for the
   counts. `signed_off` returns only the commit, so it takes no ID.
2. `start` already takes the repository and the branch, and reads the ID itself.
3. `RoundCapReached` gains the path of the old rounds, or None when there are none
   in the window.
4. `agent-sign-off` reads the ID again under the lock, along with the grant.
