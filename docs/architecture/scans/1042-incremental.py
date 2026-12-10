"""Sort each merged branch's commits by the review run they followed, for a range of `main` (#1042).

Usage (Python 3.11 or later): python3 docs/architecture/scans/1042-incremental.py --from <commit> --to <commit>
           --state-commit <commit> [--state-repo <dir>] [--repo <dir>] [--state-prefix <folder>]

The range is the first-parent history of `main` after --from, up to and
including --to. --to has to be a commit on `main`, since it becomes the next
checkpoint, and the script doesn't check that. --from is the checkpoint: the last merge an earlier run
processed. The state repository is read at --state-commit with `git show`, so
nothing it reads can change under it, and nothing is written. Standard library
only. --state-repo defaults to $XDG_STATE_HOME/wfctl, or ~/.local/state/wfctl
when XDG_STATE_HOME is unset. The state repository keeps
one folder per branch under a folder named for the repository, `wfctl/` by
default and set with --state-prefix. This script reads the `run.json` file
of each review run, which holds the run's group, head commit, and times, and
lists the run's report files by name and blob ID. It never reads a report.

What it does, in order
1. It refuses a range whose --from isn't on the first-parent history of --to.
   Either `main` was rewritten, so the checkpoint no longer names a point in
   its history, or --from is a commit from a merged branch, which no run
   would have recorded as its checkpoint.
2. For each first-parent commit in the range, oldest first, it reads the PR
   number and branch from a "Merge pull request #N from owner/branch" subject.
   Any other commit is listed as `direct` and not analyzed.
3. It lists the branch's own commits, `merge^1..merge^2`, leaving out merges
   from the trunk into the branch.
4. It reads every review run the state repository holds for the branch. A run
   whose head isn't in the merged branch is a discarded head, and the script
   says whether this clone still has the commit object.
5. It sorts each branch commit by the last completed run whose head is a
   strict ancestor of the commit. No such run means `implementation`. A run
   found means a fix made after that run, labeled by every group that reviewed
   the same head, such as `after code+security`. A commit made after the last
   run and before the merge is still sorted this way, since the sign-off covers
   it. A commit no kept head comes before is `reviewed, heads discarded`
   rather than `implementation` in two cases, since it followed review but no
   kept head says which run:
   a. The merged branch contains none of the completed runs' heads, as when it
      was squashed before merging.
   b. The commit's author date is after a completed run whose head is gone,
      as when the branch was rebased partway through review. A rebase keeps
      author dates. A run's time is its `completed_at`, or its `started_at`
      when a reviewer slot stayed empty and wfctl never wrote `completed_at`.
   Case a applies only to a branch merged as one commit. A branch with more
   commits whose heads were all discarded is sorted by case b, so commits
   written before the first review stay `implementation`. A review fix folded
   into an earlier commit during a rebase, or a rebase with
   --reset-author-date, still sorts as `implementation`.
6. A merge whose branch has no state folder at the state commit or before it
   is `pending`. A run with no `completed_at` and no report is counted as
   unfinished on its merge's line, and doesn't make the merge pending.

Each analyzed merge's line carries an evidence fingerprint, the first 12 hex
digits of a sha256 over each run's group,
number, head, time, whether it reported, and each report file's name and
blob ID. A report that arrives late on a run that already had one, or one
rewritten under the same name, changes the fingerprint, even though it
changes no commit's sort. The script takes no earlier
checkpoint as input and stores nothing. To find late review evidence, a later
cycle reruns the merges it already processed against a newer state commit and
compares their fingerprints with the earlier output. A merge is named by its
merge commit, so the cycle keeps one line per merge. The pending line lists
the merges the next cycle has to read again.

State folders are named by branch alone, so two PRs merged from the same
branch name would read one folder and mix their runs. The sample range has no
such pair.

The last line is a sha256 of everything printed above it, except the timing
line. Two runs over the same arguments print the same digest.

Expected output for --from ef0f26be --to c45d4750 --state-commit 0f3f23f3,
quoting the totals and leaving the per-merge lines and the head list out:
  merges 47; commits 960: implementation 297, after code 157, after code+security 307, after security 169, reviewed, heads discarded 30, no state folder 0
  runs 607: missing a report 371, unfinished 8
  discarded heads: object missing 45, object in this clone only 23: ...
  recovered: #899 recovered from d281533a^, the commit before its deletion; #923 ...; #922 ...
  pending: none
  checkpoint: next --from c45d475051cb8c91412cd516d794c25ca498025f, pending carried: 0
  digest: 936be6f1206bb8f34f1f1cea7703b5e6de4098070162d3cbce9135c1c89636e0
The digest holds in the clone this ran in. A clone without the 23 local
objects, or after `git gc` prunes them, prints a different digest.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime

SUBJECT = re.compile(r"^Merge pull request #(\d+) from [^/]+/(\S+)$")


def git(repo, *args, check=True):
    out = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if check and out.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return out


def is_ancestor(repo, a, b):
    return git(repo, "merge-base", "--is-ancestor", a, b, check=False).returncode == 0


def locate(state_repo, state_commit, branch, prefix):
    """The state commit to read the branch's folder at, and how it was found, or (None, None)."""
    if git(state_repo, "ls-tree", "--name-only", state_commit, "--", f"{prefix}/{branch}").stdout.strip():
        return state_commit, "at the state commit"
    gone = git(state_repo, "log", "--diff-filter=D", "--format=%H", "-1", state_commit, "--", f"{prefix}/{branch}").stdout.strip()
    if gone:
        return f"{gone}^", f"recovered from {gone[:8]}^, the commit before its deletion"
    return None, None


def runs_for(state_repo, state_commit, branch, prefix):
    """Every run.json the state repository holds for the branch, or None without a folder."""
    tree = git(state_repo, "ls-tree", "-r", "-z", state_commit, "--", f"{prefix}/{branch}/reviews/")
    # Each entry is "<mode> <type> <blob>\t<path>". The blob ID goes into the
    # fingerprint, so a report rewritten under the same name still changes it.
    blobs = {}
    for entry in tree.stdout.split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            blobs[path] = meta.split()[2]
    runs = []
    for path in blobs:
        if path.endswith("/run.json"):
            data = json.loads(git(state_repo, "show", f"{state_commit}:{path}").stdout)
            folder = path[: -len("run.json")]
            # Only a file named for one of the run's reviewers is a report, as
            # wfctl counts them. wfctl marks a reviewer whose model couldn't
            # run as `unavailable`, doesn't wait for its report, and ignores
            # one that arrives, so neither is counted here. Unlike wfctl, the
            # script doesn't check the report's head or verdict.
            ids = {r["id"] for r in data.get("reviewers", []) if r.get("state") != "unavailable"}
            reports = {
                p[len(folder):-3]: blobs[p] for p in blobs
                if p.startswith(folder) and p.endswith(".md") and p[len(folder):-3] in ids
            }
            data["complete"] = bool(data.get("completed_at")) or bool(reports)
            data["short"] = bool(ids - reports.keys())
            data["reports"] = sorted(reports.items())
            data["order"] = data.get("completed_at") or data.get("started_at") or ""
            runs.append(data)
    return runs


def epoch(stamp):
    """Seconds since the epoch for one of wfctl's ISO 8601 timestamps."""
    return int(datetime.fromisoformat(stamp).timestamp())


def fingerprint(runs):
    """The first 12 hex digits of a sha256 over the fields of every run that a later cycle compares."""
    fields = sorted((r["group"], r["run"], r["head"], r["order"], r["complete"], r["reports"]) for r in runs)
    return hashlib.sha256(json.dumps(fields).encode()).hexdigest()[:12]


def classify(repo, commits, runs, lost):
    """Label each branch commit by the last completed run whose head is a strict ancestor of it."""
    kept = [r for r in runs if r["complete"]]
    # A branch squashed before merging keeps none of its reviewed heads, so
    # no run comes before its commit even though the commit followed every
    # run. Calling it `implementation` would hide those fixes from the
    # classifier, and nothing left says which run each change followed.
    # A squash can keep the first commit's author date, so the author date
    # can't decide this case.
    squashed = len(commits) == 1 and bool(kept) and all(r["head"] in lost for r in kept)
    # A branch rebased partway through review loses only the heads before
    # the rebase. A rebase keeps author dates, so a commit authored after a
    # discarded run followed that run, even though no kept head comes before
    # it. A run's time is its finish, or its start when wfctl never wrote
    # `completed_at` because a reviewer slot stayed empty.
    lost_done = [epoch(r["order"]) for r in kept if r["head"] in lost and r["order"]]
    first_lost = min(lost_done) if lost_done else None
    authored = {}
    if first_lost is not None and commits:
        out = git(repo, "show", "-s", "--format=%H %at", *commits).stdout
        authored = {h: int(t) for h, t in (line.split() for line in out.splitlines() if line)}
    by_head = {}
    for r in kept:
        by_head.setdefault(r["head"], []).append(r)
    labels = Counter()
    for c in commits:
        best = None
        for head, rs in by_head.items():
            if head != c and is_ancestor(repo, head, c):
                done = max(r["order"] for r in rs)
                if best is None or done > best[0]:
                    best = (done, head)
        if best is None:
            after_lost = first_lost is not None and authored.get(c, 0) > first_lost
            labels["reviewed, heads discarded" if squashed or after_lost else "implementation"] += 1
        else:
            groups = "+".join(sorted({r["group"] for r in by_head[best[1]]}))
            labels[f"after {groups}"] += 1
    return labels


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", required=True)
    ap.add_argument("--to", dest="end", required=True)
    ap.add_argument("--state-commit", required=True)
    state_home = os.environ.get("XDG_STATE_HOME") or os.path.expanduser("~/.local/state")
    ap.add_argument("--state-repo", default=os.path.join(state_home, "wfctl"))
    ap.add_argument("--repo", default=".")
    ap.add_argument("--state-prefix", default="wfctl")
    a = ap.parse_args()
    began = time.monotonic()
    repo, state = a.repo, a.state_repo
    # `^{commit}` peels an annotated tag such as a release tag, so the
    # checkpoint printed at the end is a commit the next run accepts.
    start = git(repo, "rev-parse", "--verify", f"{a.start}^{{commit}}").stdout.strip()
    end = git(repo, "rev-parse", "--verify", f"{a.end}^{{commit}}").stdout.strip()
    state_commit = git(state, "rev-parse", "--verify", f"{a.state_commit}^{{commit}}").stdout.strip()
    # An ancestor reached only through a merge's second parent is a branch
    # commit, not a merge this script processed, and the range from it would
    # repeat merges already processed.
    if start not in git(repo, "rev-list", "--first-parent", end).stdout.split():
        sys.exit(f"--from {start[:8]} isn't on the first-parent history of --to {end[:8]}: the history was rewritten, --from is a branch commit, or --from comes after --to. Start from a merge on `main` before --to")

    lines = [f"range {start[:8]}..{end[:8]} (first-parent), state commit {state_commit[:8]}"]
    totals, pending, discarded, recovered, prs = Counter(), [], [], [], 0
    log = git(repo, "log", "--first-parent", "--reverse", "--format=%H%x09%P%x09%s", f"{start}..{end}").stdout
    for row in log.splitlines():
        sha, parents, subject = row.split("\t", 2)
        parents = parents.split()
        m = SUBJECT.match(subject)
        if len(parents) != 2 or not m:
            lines.append(f"{sha[:8]} direct")
            continue
        prs += 1
        pr, branch = m.group(1), m.group(2)
        tip = parents[1]
        commits = git(repo, "rev-list", "--no-merges", f"{parents[0]}..{tip}").stdout.split()
        at, source = locate(state, state_commit, branch, a.state_prefix)
        if at is None:
            pending.append(f"#{pr}")
            lines.append(f"{sha[:8]} #{pr} {branch}: {len(commits)} commits, pending: no state folder")
            totals["commits"] += len(commits)
            totals["no state folder"] += len(commits)
            continue
        if at != state_commit:
            recovered.append(f"#{pr} {source}")
        runs = runs_for(state, at, branch, a.state_prefix)
        unfinished = sum(1 for r in runs if not r["complete"])
        totals["runs"] += len(runs)
        totals["runs missing a report"] += sum(1 for r in runs if r["complete"] and r["short"])
        groups = Counter(r["group"] for r in runs)
        lost = sorted({r["head"] for r in runs if not is_ancestor(repo, r["head"], tip)})
        labels = classify(repo, commits, runs, set(lost))
        local = [h for h in lost if git(repo, "cat-file", "-e", h, check=False).returncode == 0]
        discarded.extend(f"#{pr} {h[:8]}" for h in local)
        totals["discarded heads, object missing"] += len(lost) - len(local)
        totals["discarded heads, object in this clone only"] += len(local)
        fp = fingerprint(runs)
        runtext = ", ".join(f"{g} {n}" for g, n in sorted(groups.items())) or "none"
        labtext = ", ".join(f"{k} {v}" for k, v in sorted(labels.items()))
        totals["unfinished runs"] += unfinished
        lines.append(f"{sha[:8]} #{pr} {branch}: {len(commits)} commits ({labtext}); runs {runtext}, unfinished {unfinished}; discarded heads {len(lost)} ({len(local)} in this clone); evidence {fp}")
        totals["commits"] += len(commits)
        for k, v in labels.items():
            totals[k] += v

    sorts = ("implementation", "after code", "after code+security", "after security", "reviewed, heads discarded", "no state folder")
    # A repository with another review group produces labels the fixed list
    # doesn't name, and the breakdown has to add up to the commit count.
    sorts += tuple(sorted(k for k in totals if k.startswith("after ") and k not in sorts))
    lines.append(f"merges {prs}; commits {totals['commits']}: " + ", ".join(f"{k} {totals[k]}" for k in sorts))
    lines.append(f"runs {totals['runs']}: missing a report {totals['runs missing a report']}, unfinished {totals['unfinished runs']}")
    lines.append(f"discarded heads: object missing {totals['discarded heads, object missing']}, object in this clone only {totals['discarded heads, object in this clone only']}: " + (", ".join(discarded) or "none"))
    lines.append("recovered: " + ("; ".join(recovered) or "none"))
    lines.append("pending: " + (", ".join(pending) or "none"))
    lines.append(f"checkpoint: next --from {end}, pending carried: {len(pending)}")
    out = "\n".join(lines)
    print(out)
    print(f"elapsed: {time.monotonic() - began:.1f}s")
    print("digest:", hashlib.sha256(out.encode()).hexdigest())


if __name__ == "__main__":
    main()
