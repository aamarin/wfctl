"""Reproduce the first retrospective's extraction and accounting (#1088) from frozen inputs.

Usage: python3 docs/architecture/scans/1088-extraction.py [--checkpoint docs/architecture/scans/1088-checkpoint.json] [--state-repo <dir>]

The checkpoint is the JSON file the retrospective keeps beside this script. It
names the commit of the private
state repository that holds the review records and ledgers, and every path
below is read from that commit with `git show`. Nothing is checked out, and
nothing is written. Standard library only. --state-repo defaults to the
checkpoint's `state_repo` value with `~` expanded. On a machine that sets
XDG_STATE_HOME, pass --state-repo "$XDG_STATE_HOME/wfctl".

The script prints counts, finding identities, and the sample, never a
finding's claim or rationale, since the reports carry security review detail.
It prints each ledger's severity cells as written, which in R1-B's security
ledger include a short note such as "part of r1:s2 F1", and one word from a
ledger's origin column as the earlier class. An attribution error names the
field and not its value.

What it does, in order
1. Retained evidence. For each case and review group, it reads the run
   folders under `reviews/<group>/runs/` at the frozen commit, compares them
   with the runs the checkpoint says were processed, and lists the rest as
   unprocessed. It checks the processed range both ways. A ledger finding
   whose first run is outside the range is an error, since the checkpoint
   would then claim less than the ledger holds. A processed run that isn't
   kept, or that no ledger lists in its `runs`, is an error too, since the
   checkpoint would then claim more. Only the `ledger-json` format lists the
   runs it read. When a group has an older ledger as well, the runs no
   ledger-json lists are printed as declared and not checked, and when it has
   no ledger at all, a processed range is an error.
2. Distinct findings. Each ledger is parsed by its declared format:
   - `catalog-json`: a JSON list with `id`, `first`, `sev`, `members` and
     `cls` (R1-A's case-study catalog).
   - `ledger-md`: the rows of the first table under `## 1.` whose first cell is
     an ID such as `C-01` or `S-01`. Columns are ID, first run, reporters,
     severity, area, claim, disposition, origin (R1-B's ledgers).
   - `ledger-json`: an object with a `findings` list carrying `id`, `first_run`,
     `severity`, `group` and `reporters`, and a `runs` object listing, per
     group, each run the ledger read (R1-C's ledger, built by this
     retrospective). One file can hold both groups, so the checkpoint lists it
     once per group, and each entry reads only its own group's findings and
     runs. A group the file holds that no entry reads is an error.
   A finding counts once. The script fails when an ID repeats in a ledger, and
   for a catalog it also fails when one report item (`members`) sits in two
   findings. Ledgers in different groups aren't matched against each other, so
   a defect both groups reported is counted in each, and the output says so.
3. The earlier heuristic. Where a ledger carries an earlier extraction's
   text-provenance class (R1-A's `cls`, R1-B's origin column), the script
   tallies it as recorded. Those classes are unchallenged inputs, not results.
4. The sample. Within each stratum the checkpoint names, findings are ordered
   by sha256 of "<case>:<id>" and the first n are taken. The order depends on
   the IDs alone, so a second run over the same ledgers draws the same sample.
5. Attributions. The attribution file holds the five answers per sampled
   finding, proposed and challenged. The script checks each answer against the
   rubric's vocabulary, including a resolved item's final answer, checks that
   the sampled IDs and the attributed IDs are the same set, and counts
   agreement and each origin stage. A vocabulary error stops the script
   before the counts, since they read the same answers.

The last line is a sha256 of everything printed above it. Two runs over the
same checkpoint print the same digest.

Expected output at the committed checkpoint (state commit 0c11e395), quoting
the coverage, ledger, and attribution lines and leaving the rest out:
  R1-A PR #1030 (#878), branch 878-pre-code-testing-review
    code: 27 runs kept, processed 1-22 (declared, not checked: the ledger's format records no runs), unprocessed 23-27
    security: 29 runs kept, processed none (nothing processed), unprocessed 1-29
    code ledger: 149 distinct (BLOCKER 7, WARNING 72, NIT 70); IDs unique; report items checked: 296
  R1-B PR #1048 (#880), branch 880-isolated-mutation-design
    code: 11 runs kept, processed 1-11 (declared, not checked: the ledger's format records no runs), unprocessed none
    security: 13 runs kept, processed 1-13 (declared, not checked: the ledger's format records no runs), unprocessed none
    code ledger: 104 distinct (BLOCKER 1, WARNING 42, NIT 60, gap (ungraded) 1); IDs unique; report items checked: none recorded
    security ledger: 37 distinct (Medium 4, Low 17, Medium (part of r1:s2 F1) 1, none 13, none (conf 2-3) 2); IDs unique; report items checked: none recorded
  R1-C PR #991 (#988), branch 988-late-test-plan-case-escalation
    code: 3 runs kept, processed 1-3 (checked against the ledger), unprocessed none
    security: 3 runs kept, processed 1-3 (checked against the ledger), unprocessed none
    code ledger: 24 distinct (WARNING 7, NIT 17); IDs unique; report items checked: none recorded
    security ledger: 0 distinct (none); IDs unique; report items checked: none recorded
  attributions: 17 of 17 sampled; missing 0; not in sample 0; vocabulary errors 0
  status: agreed 9, resolved 7, unresolved 1
  digest: f0eae60a8190850a582283f407f90588656e76e37f9a2680539d28c59257b7d1
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
from collections import Counter

ORIGINS = {"issue-definition", "discovery", "specification", "architecture-design",
           "planning-test-planning", "implementation", "review-fix", "unknown"}
NOT_DEFECT = {"new-requirement", "invalid", "duplicate"}
STAGES = {"issue-writing", "brainstorm-design", "specify-clarify", "plan-review",
          "test-planning", "testing-review", "analyze", "implement-tests", "code-review",
          "security-review", "external-review", "maintainer", "after-merge", "unknown"}
SUPPORT = {"supported", "partial", "insufficient"}
SEVERITY_ORDER = ["BLOCKER", "WARNING", "NIT", "High", "Medium", "Low", "ungraded"]

out_lines = []


def emit(line=""):
    out_lines.append(line)
    print(line)


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout


def show(repo, commit, path):
    try:
        return git(repo, "show", f"{commit}:{path}")
    except subprocess.CalledProcessError:
        raise SystemExit(f"the checkpoint names '{path}', which isn't at state commit {commit[:8]}") from None


def run_numbers(repo, commit, folder):
    """The numbers of the run folders kept, as a set, so a gap stays a gap."""
    try:
        names = git(repo, "ls-tree", "--name-only", f"{commit}:{folder}").split()
    except subprocess.CalledProcessError:
        return None
    return {int(n) for n in names if n.isdigit()}


def spans(numbers):
    """1, 2, 3, 5 as "1-3, 5"."""
    out, run = [], []
    for n in sorted(numbers):
        if run and n != run[-1] + 1:
            out.append(f"{run[0]}-{run[-1]}" if len(run) > 1 else str(run[0]))
            run = []
        run.append(n)
    if run:
        out.append(f"{run[0]}-{run[-1]}" if len(run) > 1 else str(run[0]))
    return ", ".join(out) or "none"


def as_run(value, where):
    """A run number from a ledger cell, failing without printing the cell."""
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    if isinstance(value, str) and value.isdigit():
        return int(value)
    raise SystemExit(f"{where}: a run number in the ledger is not an integer")


def parse_ledger(fmt, text, where, group):
    """Rows of (id, first_run, severity, earlier_class, members), the runs the
    ledger says it read per group, and the groups the file holds. The last two
    are None for the older formats, which record neither. A ledger-json file
    can hold both groups, so only the findings whose `group` is the checkpoint
    entry's group are returned."""
    rows = []
    covered = None
    file_groups = None
    if fmt == "catalog-json":
        for f in json.loads(text):
            m = re.match(r"\((iii-blame|iii-named|iii/ii|iii|ii|iv|i)\)", f["cls"])
            rows.append((f["id"], as_run(f["first"], where), f["sev"], m.group(1) if m else "?", f.get("members", [])))
    elif fmt == "ledger-md":
        section = re.split(r"^## ", text, flags=re.M)
        table = next((s for s in section if s.startswith("1.")), None)
        if table is None:
            raise SystemExit(f"{where}: no '## 1.' section")
        for line in table.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 8 and re.fullmatch(r"[CS]-\d+", cells[0]):
                earlier = cells[7].split()[0].strip("(),:") if cells[7] else "?"
                rows.append((cells[0], as_run(cells[1], where), cells[3], earlier, []))
    elif fmt == "ledger-json":
        data = json.loads(text)
        file_groups = set(data.get("runs", {})) | {f.get("group", group) for f in data["findings"]}
        for f in data["findings"]:
            if f.get("group", group) != group:
                continue
            rows.append((f["id"], as_run(f["first_run"], where), f["severity"], None, []))
        covered = {g: {as_run(r["run"], where) for r in runs} for g, runs in data.get("runs", {}).items()}
    else:
        raise SystemExit(f"unknown ledger format '{fmt}'")
    return rows, covered, file_groups


def order_key(case, fid):
    return hashlib.sha256(f"{case}:{fid}".encode()).hexdigest()


def norm_detected(value):
    """code-review:run-001 and code-review:run-1 name the same run."""
    return re.sub(r"run-0+(\d)", r"run-\1", value or "")


def check_answers(item, who):
    a = item[who]
    errors = []
    origin = a.get("origin", [])
    if not origin or not all(o in ORIGINS or o.split(":")[0] == "not-a-defect" and o.split(":")[-1] in NOT_DEFECT for o in origin):
        errors.append("origin is not in the rubric's vocabulary")
    for key in ("should_detect", "detected"):
        if (a.get(key) or "").split(":")[0] not in STAGES:
            errors.append(f"{key} is not a rubric stage")
    if not re.fullmatch(r"yes:[0-9a-f]{7,40}|no|unknown", a.get("fix_introduced") or ""):
        errors.append("fix_introduced is not yes:<sha>, no, or unknown")
    if a.get("support") not in SUPPORT:
        errors.append("support is not in the rubric's vocabulary")
    if not a.get("rationale"):
        errors.append("rationale missing")
    return [f"{item['case']} {item['id']} {who}: {e}" for e in errors]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", default="docs/architecture/scans/1088-checkpoint.json")
    ap.add_argument("--state-repo")
    a = ap.parse_args()
    with open(a.checkpoint, "rb") as fh:
        cp = json.load(fh)
    repo = os.path.expanduser(a.state_repo or cp["state_repo"])
    commit = cp["state_commit"]
    if subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{commit}^{{commit}}"], capture_output=True).returncode:
        ap.error(f"no commit '{commit}' in {repo}")
    emit(f"retrospective {cp['cycle']}: rubric v{cp['rubric_version']}, state commit {commit[:8]}, status {cp['status']}")
    emit(f"last completed cycle: {cp.get('last_completed_cycle') or 'none'}; next due: {cp.get('next_due') or 'not set'}")
    for item in cp.get("outstanding", []):
        emit(f"  outstanding: {item}")
    sampled = set()
    sampled_class = {}
    for case in cp["cases"]:
        cid = case["id"]
        emit(f"\n{cid} PR #{case['pr']} (#{case['issue']}), branch {case['branch']}")
        parsed = []
        covered = {}
        older = set()
        for led in case["ledgers"]:
            rows, cov, file_groups = parse_ledger(led["format"], show(repo, commit, led["path"]),
                                                  f"{cid} {led['path']}", led["group"])
            parsed.append((led, rows))
            if cov is None:
                older.add(led["group"])
            else:
                covered.setdefault(led["group"], set()).update(cov.get(led["group"], set()))
                unnamed = file_groups - {e["group"] for e in case["ledgers"] if e["path"] == led["path"]}
                if unnamed:
                    raise SystemExit(f"{cid} {led['path']}: holds the {', '.join(sorted(unnamed))} group, "
                                     "and no checkpoint entry reads it")
        for group, done in case["processed"].items():
            if done is not None and not (isinstance(done, list) and len(done) == 2
                                         and all(isinstance(n, int) and not isinstance(n, bool) for n in done)
                                         and 1 <= done[0] <= done[1]):
                raise SystemExit(f"{cid} {group}: processed is neither null nor [first, last] run numbers")
            found = run_numbers(repo, commit, f"wfctl/{case['branch']}/reviews/{group}/runs")
            kept = found or set()
            claimed = set(range(done[0], done[1] + 1)) if done else set()
            checked = covered.get(group, set())
            if claimed - kept:
                raise SystemExit(f"{cid} {group}: processed runs {spans(claimed - kept)} aren't kept")
            if checked - kept:
                raise SystemExit(f"{cid} {group}: a ledger lists runs {spans(checked - kept)} that aren't kept")
            unchecked = claimed - checked
            if unchecked and group not in older:
                label = "are in no ledger" if group in covered else "have no ledger"
                raise SystemExit(f"{cid} {group}: processed runs {spans(unchecked)} {label}")
            if not claimed:
                check = "nothing processed"
            elif not unchecked:
                check = "checked against the ledger"
            elif unchecked == claimed:
                check = "declared, not checked: the ledger's format records no runs"
            else:
                check = (f"{spans(claimed - unchecked)} checked against the ledger, {spans(unchecked)} declared, "
                         "not checked: the older ledger's format records no runs")
            where = "no runs folder at this commit" if found is None else f"{len(kept)} runs kept"
            emit(f"  {group}: {where}, processed {spans(claimed)} ({check}), unprocessed {spans(kept - claimed)}")
        for led, rows in parsed:
            ids = [r[0] for r in rows]
            dupes = [i for i, n in Counter(ids).items() if n > 1]
            if dupes:
                raise SystemExit(f"{cid} {led['group']}: IDs repeat: {dupes}")
            members = Counter(m for r in rows for m in r[4])
            shared = [m for m, n in members.items() if n > 1]
            if shared:
                raise SystemExit(f"{cid} {led['group']}: report items in two findings: {shared}")
            done = case["processed"].get(led["group"])
            outside = [r[0] for r in rows if not done or not done[0] <= r[1] <= done[1]]
            if outside:
                raise SystemExit(f"{cid} {led['group']}: findings outside the processed runs: {outside}")
            sev = Counter(r[2] for r in rows)
            order = [k for k in SEVERITY_ORDER if sev[k]] + sorted(k for k in sev if k not in SEVERITY_ORDER)
            sev_text = ", ".join(f"{k} {sev[k]}" for k in order) or "none"
            emit(f"  {led['group']} ledger: {len(rows)} distinct ({sev_text}); IDs unique; "
                 f"report items checked: {sum(members.values()) if members else 'none recorded'}")
            earlier = Counter(r[3] for r in rows if r[3] is not None)
            if earlier:
                emit(f"  {led['group']} earlier class as recorded: " + ", ".join(f"{k} {v}" for k, v in sorted(earlier.items())))
            for stratum in led.get("sample", []):
                n = stratum["n"]
                if n != "all" and not (isinstance(n, int) and not isinstance(n, bool) and n >= 0):
                    raise SystemExit(f"{cid} sample {stratum['name']}: n is neither a count nor \"all\"")
                pool = [r for r in rows if r[2] in stratum["severity"]
                        and (stratum.get("earlier") is None or r[3] in stratum["earlier"])]
                pool.sort(key=lambda r: order_key(cid, r[0]))
                take = pool if stratum["n"] == "all" else pool[:stratum["n"]]
                for r in take:
                    sampled.add((cid, r[0]))
                    if r[3] is not None:
                        sampled_class[(cid, r[0])] = r[3]
                emit(f"  sample {stratum['name']}: {len(take)} of {len(pool)}: " + " ".join(r[0] for r in take))
        emit("  cross-group duplicates: not matched, so a defect both groups reported counts in each")

    emit("")
    path = cp.get("attributions")
    items = json.loads(show(repo, commit, path))["items"] if path else []
    errors = []
    for it in items:
        if it.get("status") == "resolved" and "final" not in it:
            errors.append(f"{it['case']} {it['id']}: resolved with no final answer")
        for who in ("proposed", "challenge", "final"):
            if who in it:
                errors += check_answers(it, who)
    have = {(it["case"], it["id"]) for it in items}
    missing = sorted(set(sampled) - have)
    extra = sorted(have - set(sampled))
    emit(f"attributions: {len(items)} of {len(sampled)} sampled; missing {len(missing)}; not in sample {len(extra)}; "
         f"vocabulary errors {len(errors)}")
    for e in errors + [f"missing {c} {i}" for c, i in missing] + [f"not sampled {c} {i}" for c, i in extra]:
        emit(f"  ! {e}")
    if errors:
        raise SystemExit("the counts below read these answers, so fix the attributions first")
    challenged = [it for it in items if "challenge" in it]
    agree = Counter()
    mislabeled = []
    for it in challenged:
        p, c = it["proposed"], it["challenge"]
        agree["origin"] += sorted(p["origin"]) == sorted(c["origin"])
        agree["origin overlaps"] += bool(set(p["origin"]) & set(c["origin"]))
        agree["should_detect"] += p["should_detect"] == c["should_detect"]
        agree["detected"] += norm_detected(p["detected"]) == norm_detected(c["detected"])
        agree["fix_introduced"] += p["fix_introduced"] == c["fix_introduced"]
        agree["fix_introduced kind"] += p["fix_introduced"].split(":")[0] == c["fix_introduced"].split(":")[0]
        agree["support"] += p["support"] == c["support"]
        five = (sorted(p["origin"]) == sorted(c["origin"]) and p["should_detect"] == c["should_detect"]
                and norm_detected(p["detected"]) == norm_detected(c["detected"])
                and p["fix_introduced"] == c["fix_introduced"] and p["support"] == c["support"])
        agree["all five"] += five
        if (it.get("status") == "agreed") != five:
            mislabeled.append(f"{it['case']} {it['id']}")
    emit(f"challenged: {len(challenged)}; agreement: " + ", ".join(f"{k} {v}/{len(challenged)}" for k, v in agree.items()))
    for m in mislabeled:
        emit(f"  ! {m}: status says agreed exactly when the five answers match, and here they don't")
    status = Counter(it.get("status", "proposed") for it in items)
    emit("status: " + ", ".join(f"{k} {v}" for k, v in sorted(status.items())))
    final = [it.get("final", it["proposed"]) for it in items if it.get("status") != "unresolved"]
    stages = Counter(o.split(":")[0] if o.startswith("not-a-defect") else o for f in final for o in f["origin"])
    emit("origin stages, unresolved left out: " + ", ".join(f"{k} {v}" for k, v in sorted(stages.items())))
    fixes = Counter(f["fix_introduced"].split(":")[0] for f in final)
    emit("introduced by an earlier fix: " + ", ".join(f"{k} {v}" for k, v in sorted(fixes.items())))
    need = {"issue-definition": any("issue-definition" in f["origin"] for f in final),
            "downstream design or implementation": any({"architecture-design", "implementation", "planning-test-planning", "specification"} & set(f["origin"]) for f in final),
            "review fix": any("review-fix" in f["origin"] for f in final),
            "inconclusive": any(it.get("status") == "unresolved" or it.get("final", it["proposed"])["support"] == "insufficient" for it in items)}
    fix_classes = {"iii-blame", "iii-named", "iii/ii", "fix-introduced"}
    versus = Counter()
    for it in items:
        earlier = sampled_class.get((it["case"], it["id"]))
        if earlier is None:
            continue
        said = "fix" if earlier in fix_classes else "not fix"
        if it.get("status") == "unresolved":
            p, c = it["proposed"]["fix_introduced"], it["challenge"]["fix_introduced"]
            found = p.split(":")[0] if p.split(":")[0] == c.split(":")[0] else "unknown"
        else:
            found = it.get("final", it["proposed"])["fix_introduced"].split(":")[0]
        versus[(said, found)] += 1
    emit("earlier heuristic against attribution (earlier class, introduced by a fix): " +
         ", ".join(f"{s} -> {f} {n}" for (s, f), n in sorted(versus.items())))
    emit("required kinds shown: " + ", ".join(f"{k} {'yes' if v else 'no'}" for k, v in need.items()))
    digest = hashlib.sha256("\n".join(out_lines).encode()).hexdigest()
    print(f"\ndigest: {digest}")


if __name__ == "__main__":
    main()
