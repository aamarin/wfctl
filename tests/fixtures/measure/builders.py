"""Builders for the inputs `wfctl measure` reads.

The #1114 and #1115 logs are gone, so these write the record shapes the #1062
script reads (`docs/architecture/scans/1062-measure.py`), with no message text
worth keeping and no real path.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

BRANCH = "7-measured"
MODEL = "claude-opus-5-5"


def log_folder(projects: Path, worktree: Path) -> Path:
    """The folder Claude Code keeps a worktree's session logs in."""
    return projects / re.sub(r"[^A-Za-z0-9-]", "-", str(worktree))


def _entry(kind: str, ts: str, branch: str | None, **fields: object) -> dict:
    entry: dict = {"type": kind, "timestamp": ts, "version": "2.1.341", **fields}
    if branch is not None:
        entry["gitBranch"] = branch
    return entry


def prompt(ts: str, *, branch: str | None = BRANCH, text: str = "go on") -> dict:
    return _entry("user", ts, branch, uuid=f"p-{ts}", origin={"kind": "human"},
                  message={"role": "user", "content": text})


def task_notice(ts: str, *, branch: str | None = BRANCH) -> dict:
    """The notice Claude Code sends when a background command finishes."""
    return _entry("user", ts, branch, uuid=f"t-{ts}",
                  origin={"kind": "task-notification", "producer": "session-task"},
                  message={"role": "user", "content": "<task-notification>done</task-notification>"})


def call(ts: str, message_id: str, *, branch: str | None = BRANCH, model: str = MODEL,
         tokens: tuple[int, int, int, int] = (1, 2, 3, 4), commands: tuple[str, ...] = (),
         tool: str | None = None, writes: str | None = None, reads: str | None = None,
         write_id: str | None = None) -> dict:
    """One assistant record. `tokens` is input, cache write, cache read, output."""
    content: list[dict] = [
        {"type": "tool_use", "name": "Bash", "input": {"command": c}} for c in commands
    ]
    if tool:
        content.append({"type": "tool_use", "name": tool, "input": {}})
    if reads:
        content.append({"type": "tool_use", "name": "Read", "input": {"file_path": reads}})
    if writes:
        block: dict = {"type": "tool_use", "name": "Write", "input": {"file_path": writes}}
        if write_id:
            block["id"] = write_id
        content.append(block)
    usage = dict(zip(("input_tokens", "cache_creation_input_tokens",
                      "cache_read_input_tokens", "output_tokens"), tokens))
    return _entry("assistant", ts, branch, uuid=f"u-{message_id}",
                  message={"id": message_id, "model": model, "usage": usage, "content": content})


def tool_result(ts: str, tool_use_id: str, *, branch: str | None = BRANCH, outcome: str = "succeeded") -> dict:
    """The user record Claude Code writes with a tool's result. A success may
    carry `is_error: false` or no `is_error` at all, and a failure, a hook's
    refusal, or an interruption carries `is_error: true`."""
    block: dict = {"type": "tool_result", "tool_use_id": tool_use_id,
                   "content": "File created successfully"}
    if outcome == "failed":
        block.update(is_error=True, content="EACCES: permission denied")
    elif outcome == "interrupted":
        block.update(is_error=True, content="[Request interrupted by user for tool use]")
    return _entry("user", ts, branch, uuid=f"r-{tool_use_id}",
                  message={"role": "user", "content": [block]})


def compact_summary(ts: str, *, branch: str | None = BRANCH) -> dict:
    return _entry("user", ts, branch, uuid=f"c-{ts}", isCompactSummary=True,
                  message={"role": "user", "content": "summary"})


def write_log(path: Path, entries: list[dict], *, damaged: int = 0) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(e) for e in entries] + ["{not json"] * damaged
    path.write_text("".join(line + "\n" for line in lines))
    return path


def write_session(folder: Path, session: str, entries: list[dict], *, damaged: int = 0) -> Path:
    return write_log(folder / f"{session}.jsonl", entries, damaged=damaged)


def write_subagent(folder: Path, session: str, agent_id: str, entries: list[dict], *,
                   description: str = "", model: str | None = None) -> Path:
    path = folder / session / "subagents" / f"agent-{agent_id}.jsonl"
    write_log(path, entries)
    # Claude Code always writes the session's own log beside its subagents'.
    (folder / f"{session}.jsonl").touch()
    meta: dict = {"description": description, "toolUseId": f"tool-{agent_id}"}
    meta.update({"model": model} if model else {"modelNotNamed": True})
    path.with_suffix(".meta.json").write_text(json.dumps(meta))
    return path


def write_events(state_dir: Path, events: list[dict]) -> Path:
    """Each event is `BRANCH`'s own unless it names another branch."""
    state_dir.mkdir(parents=True, exist_ok=True)
    return write_log(state_dir / "events.jsonl", [{"branch": BRANCH, **e} for e in events])


def write_run(state_dir: Path, group: str, run: int, *, reports: dict[str, str] | None = None,
              **fields: object) -> Path:
    """A review run folder with its `run.json` and one report per reviewer."""
    folder = state_dir / "reviews" / group / "runs" / f"{run:03d}"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "run.json").write_text(json.dumps({"group": group, "run": run, **fields}))
    for slot, text in (reports or {}).items():
        (folder / f"{slot}.md").write_text(text)
    return folder


def write_measurement(folder: Path, branch: str, at: str | None = None) -> None:
    """The three files `wfctl measure` leaves for a branch with nothing to
    count, for a test that needs a valid measurement and not its figures.

    It keeps the collections already in `folder`, as a real one does. `at` is
    when this one ran, and now by default."""
    import hashlib
    from datetime import datetime, timezone

    from wfctl.evidence._measure._records import read_records, write_records
    from wfctl.evidence._measure._render import render
    from wfctl.evidence._measure._summary import summarize

    now = at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "measurement-records.jsonl"
    records = read_records(path)
    records.by_id[("extraction", now)] = {
        "kind": "extraction", "id": now, "ts": now, "source": "wfctl", "cutoff": now,
        "branch": branch, "head": None, "extractor": "wfctl 0", "layers": {}, "trunk_config": None,
    }
    write_records(path, records)
    summary = summarize(records, records_sha=hashlib.sha256(path.read_bytes()).hexdigest())
    (folder / "measurement.json").write_text(json.dumps(summary) + "\n")
    (folder / "measurement.md").write_text(render(summary))
