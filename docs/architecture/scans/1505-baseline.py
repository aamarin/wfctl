"""Compute a delivery baseline from measurements that already exist (#1505).

Usage, from a wfctl checkout:
  uv run python docs/architecture/scans/1505-baseline.py freeze CONFIG OUT
  uv run python docs/architecture/scans/1505-baseline.py report OUT

`freeze` lists each project's merged pull requests, copies every measurement
found for them into OUT/inputs, and writes OUT/manifest.json with a checksum
for each copy. `report` reads only the manifest, those copies, and Git objects
named by commit ID, so two runs over one OUT with the same wfctl give the same
bytes. It writes one rows file and one tables file for each project, and never
adds two projects together.

Keep CONFIG and OUT in private storage. Measurements hold the time of every
prompt, and a project named in CONFIG can be private.

CONFIG is a JSON object. `projects` maps a name to:

1. `repo`: the path of a clone.
2. `trunk`: the commit the baseline ends at. Its first-parent merges after
   `since` are the deliveries.
3. `measurements`: the folders to search for `measurement.json`.
4. `skip_branches`: a pattern for merges that aren't deliveries, such as
   releases.
5. `classes`: a list of [pattern, class] pairs. A changed file takes the class
   of the first pattern found in its path. The classes are `generated`, `test`,
   `guidance`, `doc`, and `source`.

`since` and `skip_folders`, a pattern for measurement folders to leave out,
apply to every project. An empty pattern leaves nothing out.

Summaries. The saved summaries were written by several wfctl versions with
different counting rules. So `report` rebuilds each one from its saved records
with the wfctl it runs under, and records the rule version in the output.

Copies. A branch can have several measurements. The one taken at the merged
commit wins. If none was, the one with the latest cutoff is used, and the
delivery counts as `final` only when it missed no commit but merges of the
trunk.

Findings. Two reviewers can raise one defect under different labels, and a later
run can raise it again. So a defect counts once, in the first run where any
reviewer called it material. A run whose findings were never recorded can't show
that it found nothing, so it's counted apart from the runs that did.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from wfctl.evidence._measure._activity import RULES
from wfctl.evidence._measure._records import in_intervals, read_records
from wfctl.evidence._measure._summary import summarize

# A label at or above these counts as material. It's the reviewer's label, not
# a judgment that the finding mattered.
MATERIAL = {"blocker", "critical", "high", "medium", "major", "warning"}
# Both words mean the finding was fixed. `accepted` was fixed for another reason
# than the one the reviewer gave.
FIXED = {"applied", "accepted"}
# A restart types its own prompt this many seconds after it sends its keys.
RESTART_SECONDS = 3
LONG_WAIT = 2 * 3600
PANEL = ("code", "security")


def git(repo: str, *args: str) -> str:
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True,
                          text=True).stdout


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def skipped(pattern: str, name: str) -> bool:
    return bool(pattern and re.search(pattern, name))


def when(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


# --- freeze -----------------------------------------------------------------

def freeze(config_path: Path, out: Path) -> None:
    config = json.loads(config_path.read_text())
    if (out / "manifest.json").exists():
        sys.exit(f"{out}/manifest.json exists, and a frozen list isn't rewritten. Use a new folder.")
    manifest: dict = {"since": config["since"], "projects": {}}
    for name, project in config["projects"].items():
        merges = _merges(project, config["since"])
        branches = {m["branch"] for m in merges}
        copies, unused = [], []
        for root in project["measurements"]:
            for summary in sorted(Path(root).rglob("measurement.json")):
                folder = summary.parent
                if ".git" in folder.parts or skipped(config["skip_folders"], str(folder)):
                    continue
                saved = json.loads(summary.read_text())
                records = folder / "measurement-records.jsonl"
                if saved.get("branch") not in branches or not records.exists():
                    unused.append({"folder": str(folder), "branch": saved.get("branch")})
                    continue
                target = out / "inputs" / name / f"{len(copies):03}"
                target.mkdir(parents=True)
                for file in (summary, records):
                    shutil.copyfile(file, target / file.name)
                copies.append({
                    "folder": str(folder), "copy": str(target.relative_to(out)),
                    "branch": saved["branch"], "head": saved.get("head"),
                    "shared": bool((saved.get("ownership") or {}).get("shared")
                                   or "/measurements/" in str(folder.relative_to(root)) + "/"
                                   and folder.parent.name == "measurements"),
                    "sha256": {file.name: sha256(target / file.name) for file in (summary, records)},
                })
        manifest["projects"][name] = {
            "repo": project["repo"], "trunk": project["trunk"], "classes": project["classes"],
            "merges": merges, "copies": copies, "unused": unused}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n")


def _merges(project: dict, since: str) -> list[dict]:
    lines = git(project["repo"], "log", "--first-parent", "--merges", f"--since={since}",
                "--format=%H%x09%P%x09%cI%x09%s", project["trunk"]).splitlines()
    found = []
    for line in lines:
        sha, parents, merged, subject = line.split("\t", 3)
        named = re.match(r"Merge pull request #(\d+) from [^/]+/(.+)$", subject)
        if not named or skipped(project["skip_branches"], named.group(2)):
            continue
        base, head = parents.split()
        found.append({"merge": sha, "base": base, "head": head, "merged": merged,
                      "pr": int(named.group(1)), "branch": named.group(2)})
    return found


# --- report -----------------------------------------------------------------

def report(out: Path) -> None:
    manifest = json.loads((out / "manifest.json").read_text())
    for name, project in sorted(manifest["projects"].items()):
        for copy in project["copies"]:
            for file, digest in copy["sha256"].items():
                if sha256(out / copy["copy"] / file) != digest:
                    sys.exit(f"{copy['copy']}/{file} changed since it was frozen")
        rows = [_row(project, merge, out) for merge in project["merges"]]
        rows.sort(key=lambda r: r["merged"])
        (out / f"rows-{name}.json").write_text(json.dumps(rows, indent=1, sort_keys=True) + "\n")
        (out / f"tables-{name}.md").write_text(_tables(name, project, rows, manifest["since"]))


def _row(project: dict, merge: dict, out: Path) -> dict:
    row = {**{k: merge[k] for k in ("pr", "branch", "merged", "head")}, **_from_git(project, merge)}
    copies = [c for c in project["copies"] if c["branch"] == merge["branch"]]
    row["copies"] = len(copies)
    if not copies:
        return {**row, "status": "none"}
    loaded = [(c, read_records(out / c["copy"] / "measurement-records.jsonl")) for c in copies]

    def rank(item: tuple) -> tuple:
        copy, records = item
        cutoffs = [r["ts"] for (kind, _), r in records.by_id.items() if kind == "extraction"]
        return (copy["head"] == merge["head"], max(cutoffs, default=""), len(records.by_id))

    chosen, records = max(loaded, key=rank)
    # A record another copy holds and the chosen one lacks is a conflict that a
    # person has to settle, so it's counted, never merged in. The kinds a
    # collection rebuilds each time are left out.
    rebuilt = ("extraction", "review-pass", "enrollment")
    row["records_only_in_other_copies"] = len(
        {key for _, other in loaded for key in other.by_id if key[0] not in rebuilt} - set(records.by_id))
    row["measured_at"] = chosen["head"]
    row["status"] = _status(project["repo"], merge, chosen["head"], rank((chosen, records))[1])
    return {**row, **_from_records(records, chosen["shared"], merge)}


def _status(repo: str, merge: dict, measured: str | None, cutoff: str) -> str:
    if measured == merge["head"]:
        return "final"
    if measured is None:
        return "final" if cutoff and when(cutoff) >= when(merge["merged"]) else "out of date"
    try:
        missed = git(repo, "rev-list", "--no-merges", f"{measured}..{merge['head']}",
                     f"^{merge['base']}").split()
    except subprocess.CalledProcessError:
        return "out of date"
    return "out of date" if missed else "final"


def _from_git(project: dict, merge: dict) -> dict:
    repo, span = project["repo"], f"{merge['base']}..{merge['head']}"
    lines: Counter = Counter()
    for entry in git(repo, "diff", "--numstat", "--no-renames", f"{merge['base']}...{merge['head']}").splitlines():
        added, removed, path = entry.split("\t", 2)
        if added != "-":
            kind = next((c for pattern, c in project["classes"] if re.search(pattern, path)), "source")
            lines[kind] += int(added) + int(removed)
    commits = [c.split("\t", 2) for c in git(
        repo, "log", "--no-merges", "--format=%H%x09%aI%x09%s", span).splitlines()]
    prefix = Counter(m.group(1) for c in commits if (m := re.match(r"(\w+)[(:!]", c[2])))
    corrected = Counter(git(repo, "log", "--format=%(trailers:key=Corrects,valueonly)", span).split())
    dates = sorted(when(c[1]) for c in commits)
    return {
        "commits": len(commits), "fix_commits": prefix["fix"], "test_commits": prefix["test"],
        "rules_corrected": len(corrected),
        "rules_corrected_again": sum(1 for n in corrected.values() if n > 1),
        "lines": {c: lines[c] for c in ("source", "guidance", "test", "doc", "generated")},
        "kind": ("product" if lines["source"] + lines["guidance"] >= 20 else "docs or tests"),
        "first_commit": dates[0].isoformat() if dates else None,
        "hours_last_commit_to_merge": _hours(dates[-1], when(merge["merged"])) if dates else None,
        "commit_dates": [d.isoformat() for d in dates],
    }


def _hours(start: datetime, end: datetime) -> float:
    return round((end - start).total_seconds() / 3600, 2)


def _from_records(records, shared: bool, merge: dict) -> dict:  # type: ignore[no-untyped-def]
    summary = summarize(records, shared=shared)
    by_kind = defaultdict(list)
    for (kind, _), record in records.by_id.items():
        by_kind[kind].append(record)
    # The records file keeps work from outside the enrollment. `summarize` leaves
    # it out of tokens, times, prompts, and events, so every time worked out here
    # does too. Like `summarize`, this counts review runs, findings, and commits
    # over the whole branch.
    enrolled = [(r.get("start"), r.get("end")) for r in by_kind["enrollment"]] or [(None, None)]
    auto_approve = _auto_approve([e for e in by_kind["event"] if e["event"] == "mode"], enrolled)
    for kind in ("call", "prompt", "event", "review-run"):
        by_kind[kind] = [r for r in by_kind[kind] if r.get("ts") and in_intervals(r["ts"], enrolled)]
    merged = when(merge["merged"])
    calls = [c for c in by_kind["call"] if not c.get("measurement")]
    events = by_kind["event"]
    values = {name: v["value"] for name, v in summary["values"].items()}

    sent = [when(e["ts"]) for e in events if e["event"] == "session-restart-send" and e.get("exit") == 0]
    person = [p for p in by_kind["prompt"] if p["sender"] == "person" and when(p["ts"]) <= merged]
    typed = [p for p in person if any(abs((when(p["ts"]) - s).total_seconds()) <= RESTART_SECONDS for s in sent)]
    typed_ids = {p["id"] for p in typed}
    waits = [p["wait_s"] for p in person if p["id"] not in typed_ids and p.get("wait_s") is not None]

    runs = [r for r in summary["reviews"] if r["kind"] == "run" and r["group"] in PANEL]
    done = [r for r in runs if r["ended"] == "completed"]
    known = {r["name"] for r in done if r["dispositions"]["availability"] != "unavailable"}
    defects = _defects([f for f in by_kind["finding"] if f["group"] in PANEL])
    material = [m for m in map(_first_material, defects) if m]
    raised = {m["name"] for m in material}
    fixed = {m["name"] for m in material if m["fixed"]}
    first = {g: min((r["run"] for r in done if r["group"] == g), default=None) for g in PANEL}
    later = [m for m in material if first[m["group"]] is not None and m["run"] > first[m["group"]]]
    # A repeat is any completed run of a group after its first on the branch.
    repeats = {g: {r["name"] for r in done if r["group"] == g and r["run"] > first[g]} for g in PANEL}

    started = [when(r["started"]) for r in by_kind["review-run"] if r["group"] in PANEL and r.get("started")]
    ended = [when(r["completed"]) for r in by_kind["review-run"] if r["group"] in PANEL and r.get("completed")]
    begin = min((when(c["ts"]) for c in calls), default=None)
    review_from, review_to = min(started, default=None), max(ended, default=None)

    verify = [e for e in events if e["event"] == "verify"]
    stage = summary["breakdowns"]["stage"]
    output = Counter()
    for c in calls:
        output[c["role"], _family(c.get("model"))] += c["output"]
    sessions = {c["session"] for c in calls if c["role"] == "coordinator"}
    return {
        "rules": RULES,
        "started": begin.isoformat() if begin else None,
        "hours_to_merge": _hours(begin, merged) if begin else None,
        "hours_before_review": _hours(begin, review_from) if begin and review_from else None,
        "hours_in_review": _hours(review_from, review_to) if review_from and review_to else None,
        "hours_after_review": _hours(review_to, merged) if review_to else None,
        "agent_hours": _in_hours(values["agent_time"]),
        "agent_effort_hours": _in_hours(values["agent_effort"]),
        # A branch whose logs are gone has no prompts to read, which isn't 0.
        "waiting_hours": _in_hours(sum(waits)) if calls else None,
        "waiting_hours_long": _in_hours(sum(w for w in waits if w >= LONG_WAIT)) if calls else None,
        "panel_hours": _in_hours(values["review_time"]),
        "usage": summary["values"]["tokens.output"]["availability"],
        "tokens_output": values["tokens.output"], "tokens_cache_read": values["tokens.cache_read"],
        "tokens_cache_write": values["tokens.cache_write"], "calls": values["calls"],
        "stage_output": {s: stage.get(s, {}).get("output", 0) for s in
                         ("planning", "implementation", "verification", "review", "correction", "unattributed")},
        "model_output": {f"{role} {model}": n for (role, model), n in sorted(output.items())},
        "sessions": len(sessions),
        "compactions": values["compactions"], "restarts": len(sent),
        "prompts_person": len(person) - len(typed) if calls else None,
        "prompts_restart": len(typed) if calls else None,
        "prompts_other": len(by_kind["prompt"]) - len(person) if calls else None,
        "authorizations": len(summary["outcome"]["authorizations"]),
        "sign_offs": sum(e["by"] == "person" for e in summary["outcome"]["sign_offs"]),
        "auto_approve": auto_approve,
        "runs_completed": {g: sum(r["group"] == g for r in done) for g in PANEL},
        "runs_unfinished": len(runs) - len(done),
        "runs_recorded": len(known), "runs_no_material": len(known - raised),
        "repeat_runs": {g: len(repeats[g] & known) for g in PANEL},
        "repeat_runs_unrecorded": {g: len(repeats[g] - known) for g in PANEL},
        "repeat_runs_material": {g: len(repeats[g] & known & raised) for g in PANEL},
        "repeat_runs_fixed": {g: len(repeats[g] & known & fixed) for g in PANEL},
        "reviewers_per_run": statistics.median([len(r["reviewers"]) for r in done]) if done else None,
        "plan_rounds": sum(r["review"] == "plan-review" for r in summary["rounds"]),
        "testing_rounds": sum(r["review"] == "testing-review" for r in summary["rounds"]),
        "rounds_unknown_owner": summary["ownership"]["unknown"]["rounds"],
        "findings_new": len(defects), "findings_material": len(material),
        "material_first_run": len(material) - len(later), "material_later_runs": len(later),
        "material_applied": sum(m["fixed"] for m in material),
        # wfctl records no merge as a commit. It lists each one under `merges` on
        # the commit it was made on top of, which is an ordinary commit.
        "commits_after_review_began": (sum(when(c["ts"]) > review_from for c in by_kind["commit"])
                                       if review_from else None),
        "verify_full": sum(e.get("verify_kind") != "light" for e in verify),
        "verify_light": sum(e.get("verify_kind") == "light" for e in verify),
        "verify_failed": sum(e.get("exit") not in (0, None) for e in verify),
        "verify_hours": _in_hours(sum(e.get("seconds") or 0 for e in verify)),
        "verify_full_minutes": _median([(e.get("seconds") or 0) / 60 for e in verify
                                        if e.get("verify_kind") != "light" and e.get("exit") == 0]),
        "wfctl": sorted({i["version"] for i in summary["identity"]["installs"] if i.get("version")}),
        "skills": (summary["identity"]["skills"].get("value") or "")[:12],
    }


def _auto_approve(modes: list[dict], enrolled: list[tuple[str | None, str | None]]) -> bool:
    """Whether auto-approve was on at any time in the enrollment.

    It stays on until an event turns it off, so the last event before an
    interval says how the interval began."""
    modes = sorted((m for m in modes if m.get("ts")), key=lambda m: (when(m["ts"]), m.get("seq") or 0))
    for start, _ in enrolled:
        before = [m for m in modes if start is not None and when(m["ts"]) < when(start)]
        if before and before[-1].get("auto_approve"):
            return True
    return any(m.get("auto_approve") for m in modes if in_intervals(m["ts"], enrolled))


def _defects(findings: list[dict]) -> list[list[dict]]:
    """The findings grouped by the defect they raise, following `same_as`."""
    by_id = {f["id"]: f for f in findings}
    grouped = defaultdict(list)
    for finding in findings:
        root, seen = finding, {finding["id"]}
        while root.get("same_as") in by_id and root["same_as"] not in seen:
            seen.add(root["same_as"])
            root = by_id[root["same_as"]]
        grouped[root["id"]].append(finding)
    return list(grouped.values())


def _first_material(defect: list[dict]) -> dict | None:
    """The first run that called the defect material, and whether that run's
    finding was fixed. No link crosses from one group to the other."""
    runs = [(f["group"], f["run"]) for f in defect if f.get("severity") in MATERIAL]
    if not runs:
        return None
    group, run = min(runs)
    return {"group": group, "run": run, "name": f"{group} {run}",
            "fixed": any(f.get("disposition") in FIXED for f in defect if (f["group"], f["run"]) == (group, run))}


def _family(model: str | None) -> str:
    return next((f for f in ("opus", "sonnet", "haiku", "fable") if f in (model or "")), "other")


def _in_hours(seconds: float | None) -> float | None:
    return None if seconds is None else round(seconds / 3600, 2)


def _median(found: list) -> float | None:
    found = [x for x in found if x is not None]
    return round(statistics.median(found), 2) if found else None


# --- tables -----------------------------------------------------------------

def _size(row: dict) -> str:
    changed = row["lines"]["source"] + row["lines"]["guidance"]
    return "small" if changed < 100 else "medium" if changed < 500 else "large"


FIGURES = [
    ("Hours, first agent call to merge", lambda r: r.get("hours_to_merge")),
    ("... before the first panel run", lambda r: r.get("hours_before_review")),
    ("... first panel run to the last", lambda r: r.get("hours_in_review")),
    ("... last panel run to merge", lambda r: r.get("hours_after_review")),
    ("Hours, last commit to merge", lambda r: r["hours_last_commit_to_merge"]),
    ("Agent hours", lambda r: r.get("agent_hours")),
    ("Agent effort hours, with subagents", lambda r: r.get("agent_effort_hours")),
    ("Hours waiting on a person", lambda r: r.get("waiting_hours")),
    ("... in waits of 2 hours or more", lambda r: r.get("waiting_hours_long")),
    ("Panel hours", lambda r: r.get("panel_hours")),
    ("Commits, without merges", lambda r: r["commits"]),
    ("... starting `fix`", lambda r: r["fix_commits"]),
    ("... starting `test`", lambda r: r["test_commits"]),
    ("... after the first panel run began", lambda r: r.get("commits_after_review_began")),
    ("Lines changed, source and guidance", lambda r: r["lines"]["source"] + r["lines"]["guidance"]),
    ("Lines changed, tests", lambda r: r["lines"]["test"]),
    ("Code runs completed", lambda r: (r.get("runs_completed") or {}).get("code")),
    ("Security runs completed", lambda r: (r.get("runs_completed") or {}).get("security")),
    ("Panel runs with no new material finding", lambda r: r.get("runs_no_material")),
    ("Reviewers in each panel run", lambda r: r.get("reviewers_per_run")),
    ("Plan review rounds", lambda r: r.get("plan_rounds")),
    ("Testing review rounds", lambda r: r.get("testing_rounds")),
    ("Material findings, first run of each group", lambda r: r.get("material_first_run")),
    ("Material findings, later runs", lambda r: r.get("material_later_runs")),
    ("Rules corrected", lambda r: r["rules_corrected"]),
    ("Rules corrected more than once", lambda r: r["rules_corrected_again"]),
    ("Output tokens, thousands", lambda r: _thousands(r.get("tokens_output"))),
    ("Cache reads, millions", lambda r: _thousands(_thousands(r.get("tokens_cache_read")))),
    ("Compactions", lambda r: r.get("compactions")),
    ("Automatic restarts", lambda r: r.get("restarts")),
    ("Person prompts, at most", lambda r: r.get("prompts_person")),
    ("Prompts a restart typed", lambda r: r.get("prompts_restart")),
    ("Round authorizations", lambda r: r.get("authorizations")),
    ("Sign-offs", lambda r: r.get("sign_offs")),
    ("Full verify runs", lambda r: r.get("verify_full")),
    ("Light verify runs", lambda r: r.get("verify_light")),
    ("Verify hours", lambda r: r.get("verify_hours")),
    ("Minutes for a passing full verify", lambda r: r.get("verify_full_minutes")),
]


def _thousands(amount: float | None) -> float | None:
    return None if amount is None else amount / 1000


def _across(rows: list[dict], field: str, group: str) -> int:
    return sum(r[field][group] for r in rows)


def _spread(found: list) -> str:
    found = sorted(x for x in found if x is not None)
    if not found:
        return "Unknown (0)"
    if len(found) < 4:
        return f"{statistics.median(found):.1f} [{found[0]:.1f} - {found[-1]:.1f}] ({len(found)})"
    low, middle, high = statistics.quantiles(found, n=4, method="inclusive")
    return f"{middle:.1f} [{low:.1f} - {high:.1f}] ({len(found)})"


def _tables(name: str, project: dict, rows: list[dict], since: str) -> str:
    final = [r for r in rows if r["status"] == "final" and r.get("tokens_output")]
    groups = {"all": final}
    for size in ("small", "medium", "large"):
        groups[f"product, {size}"] = [r for r in final if r["kind"] == "product" and _size(r) == size]
    groups["docs or tests"] = [r for r in final if r["kind"] != "product"]
    lines = [f"# {name}: deliveries merged from {since} to {project['trunk'][:8]}", "",
             f"Counting rules: {RULES}.", "", "## Measurements", ""]
    for status, count in sorted(Counter(r["status"] for r in rows).items()):
        lines.append(f"- {status}: {count}")
    conflicts = [r for r in rows if r.get("records_only_in_other_copies")]
    lines += ["- final, but with no agent logs, so left out of the figures: "
              f"{sum(r['status'] == 'final' and not r.get('tokens_output') for r in rows)}",
              "- final, but some usage couldn't be read: "
              f"{sum(r['usage'] == 'partial' for r in final)}",
              f"- with more than one copy: {sum(r['copies'] > 1 for r in rows)}",
              f"- where another copy holds records the chosen one lacks: {len(conflicts)}",
              *(f"  - {r['branch']}: {r['records_only_in_other_copies']}" for r in conflicts),
              "", "## Figures", "",
              "Final measurements only. Each cell is the median [first quartile - third quartile] "
              "(deliveries), or the range when there are fewer than 4.", "",
              "| Figure | " + " | ".join(groups) + " |", "| --- |" + " --- |" * len(groups)]
    for label, read in FIGURES:
        lines.append(f"| {label} | " + " | ".join(_spread([read(r) for r in g]) for g in groups.values()) + " |")
    lines += ["", "## Totals over final measurements", ""]
    stages: Counter = Counter()
    models: Counter = Counter()
    for r in final:
        stages.update(r["stage_output"])
        models.update(r["model_output"])
    for title, counted in (("Output tokens by stage", stages), ("Output tokens by role and model", models)):
        whole = sum(counted.values()) or 1
        lines += [f"{title}:", "", *(f"- {k}: {n / whole:.1%}" for k, n in counted.most_common()), ""]
    runs = sum(sum(r["runs_completed"].values()) for r in final)
    recorded = sum(r["runs_recorded"] for r in final)
    lines += [f"- Panel runs completed: {runs}. {recorded} have recorded findings, and "
              f"{sum(r['runs_no_material'] for r in final)} of those raised no new material finding",
              *(f"- Repeat {g} runs with recorded findings: {_across(final, 'repeat_runs', g)}, of which "
                f"{_across(final, 'repeat_runs_material', g)} raised a new material finding and "
                f"{_across(final, 'repeat_runs_fixed', g)} led to a fix for one. "
                f"Not recorded: {_across(final, 'repeat_runs_unrecorded', g)}" for g in PANEL),
              f"- Panel runs never completed: {sum(r['runs_unfinished'] for r in final)}",
              f"- Verify runs that failed: {sum(r['verify_failed'] for r in final)} of "
              f"{sum(r['verify_full'] + r['verify_light'] for r in final)}",
              f"- Deliveries where auto-approve was on at some point: {sum(r['auto_approve'] for r in final)}", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "freeze":
        freeze(Path(sys.argv[2]), Path(sys.argv[3]))
    elif len(sys.argv) == 3 and sys.argv[1] == "report":
        report(Path(sys.argv[2]))
    else:
        sys.exit(__doc__)
