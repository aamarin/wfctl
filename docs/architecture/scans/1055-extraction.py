"""Reproduce the #1055 plan-review retrospective counts from frozen git objects.

Usage: python3 docs/architecture/scans/1055-extraction.py [--commit 97d91f67b4d90c0caa7773bb8a61858cbdba4db5] [--until 2026-12-07]

Reads `git ls-tree` and `git show` on a commit of the orphan branch
origin/specs-trunk (run `git fetch origin specs-trunk` if the commit is
missing). Nothing is checked out. Standard library only.

Inclusion rules
- A scan file is `<feature>/scans/plan-review.md`, exactly one folder below the
  root (path.count("/") == 2), so `759-move-old-scans/plan-review.md` and any
  deeper path are not scans.
- A run is a `## Review <timestamp>` section; it counts when its timestamp's
  date (first 10 chars) is <= --until. A `## Sign-off <timestamp>` section counts
  the same way. A heading with no date isn't counted.
- A report is `<feature>/plan-review.md`. It records reviewers when it has a
  `- Reviewers:` item; the item runs to the next blank line. It states a
  separate context when that item says fresh, separate, "no part in",
  "wrote none" or "did not write". The match is on the words alone, so a
  negation such as "not a separate context" would also count. Reports carry no
  date, so they are counted at --commit and --until doesn't filter them.

Finding rules
- Strict: one `- **PR-nnn, SEVERITY, open|fixed...**` line per ID. A suffix
  after the status (`open, new`, `open (new)`) is allowed; grouped lines
  (several IDs, ranges) and status-less lines are skipped. A finding counts
  once, in the run where its ID first appears as `open`, per feature.
- Expanded: every bullet in a run that names a severity and one or more IDs
  (`PR-001, MAJOR.`, `PR-006 to PR-011`, `PR-018 and PR-020`, lists, ranges,
  prose such as "PR-013 to PR-016 were new MINOR findings") is split into one
  finding per ID, counted in the run it first appears in, at that severity.
  Lines that name no severity ("Carried to implement: PR-006 ...") add nothing.
- Open at the end: each ID's latest stated status (open or fixed), ranges
  expanded, in the feature's last included run. Severity is the first one given.

Run-sequence rules
- A run's verdict is its first `- Verdict:` line, and its plan identity is the
  40-hex hash after `plan.md` on its `- Reviewed:` line.
- A run after `satisfied` is one whose previous run in the same feature has the
  verdict `satisfied`. It is "changed" when both runs have a plan hash and they
  differ, "same" when they're equal, and "unknown" when either run has none.
  "Same" compares the plan hash only. Which other input changed between the
  two runs was checked by hand, so it isn't shown here.
- A run after `unsatisfied` counts only once the feature has had a `satisfied`
  run.

Expected output at the default commit and date, which finding 1 of
1055-evaluation.md reports, with the by-run lines left out
  features with a scan: 53 | runs: 185 | median runs: 3 | features >=4 runs: 21 | longest: 622 with 12
  date range: 2026-09-27 to 2026-12-06
  sign-off sections: 5 in 4 features
  [strict] distinct findings: 934: BLOCKER 25, MAJOR 219, MINOR 690
  [strict] BLOCKER+MAJOR in run 1: 162 of 244
  [strict] open at end: BLOCKER 0, MAJOR 29, MINOR 244; features with an open MINOR: 49; median open MINOR: 5
  [expanded] distinct findings: 975: BLOCKER 25, MAJOR 236, MINOR 714
  [expanded] BLOCKER+MAJOR in run 1: 167 of 261
  [expanded] open at end: BLOCKER 0, MAJOR 33, MINOR 247; features with an open MINOR: 49; median open MINOR: 5
  reports: 50; recording reviewers: 50; stating a separate context: 18
  runs directly after a satisfied run: 109 (plan changed 99, same 7, no hash 3); after first satisfied but directly after unsatisfied: 10
"""
import argparse
import datetime
import re
import statistics
import subprocess
from collections import defaultdict

STRICT = re.compile(r"^- \*\*(PR-\d+), (BLOCKER|MAJOR|MINOR), (open|fixed)\b[^*]*\*\*")
ID = re.compile(r"PR-(\d+)(?:\s+to\s+PR-(\d+))?")
SEV = re.compile(r"\b(BLOCKER|MAJOR|MINOR)\b")
STATUS = re.compile(r"\b(open|fixed)\b")
SEPARATE = re.compile(r"\b(fresh|separate)\b|no part in|wrote none|did not write")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def ids_in(head):
    """IDs named in a line head, ranges expanded."""
    out = []
    for m in ID.finditer(head):
        lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
        out += [f"PR-{n:03d}" for n in range(lo, hi + 1)]
    return out


def expanded_line(line):
    """(ids, severity, status) for a bullet that names a severity, else None."""
    if not line.startswith("- "):
        return None
    m = re.match(r"- \*\*([^*]+)\*\*", line)
    head = m.group(1) if m else line[2:].split(". ")[0]
    sev = SEV.search(head)
    ids = ids_in(head)
    if not (sev and ids):
        return None
    st = STATUS.search(head)
    return ids, sev.group(1), st.group(1) if st else None


def load(commit, until):
    files = git("ls-tree", "-r", "--name-only", commit).splitlines()
    scans = [f for f in files if f.endswith("scans/plan-review.md") and f.count("/") == 2]
    reports = [f for f in files if f.endswith("/plan-review.md") and f.count("/") == 1]
    feats, signoffs = {}, defaultdict(int)
    for f in scans:
        text = git("show", f"{commit}:{f}")
        runs = []
        for s in re.split(r"^## ", text, flags=re.M)[1:]:
            if re.match(r"Sign-off [0-9]{4}-[0-9]{2}-[0-9]{2}", s) and s[9:19] <= until:
                signoffs[f.split("/")[0]] += 1
            if re.match(r"Review [0-9]{4}-[0-9]{2}-[0-9]{2}", s) and s[7:17] <= until:
                runs.append(s)
        feats[f.split("/")[0]] = runs
    return feats, signoffs, reports


def findings(feats, expanded):
    """Per feature, per run index (1-based): list of new (id, severity)."""
    new = {}
    for feat, runs in feats.items():
        seen, per_run = set(), []
        for run in runs:
            fresh = []
            for line in run.splitlines():
                if expanded:
                    r = expanded_line(line)
                    got = [(i, r[1]) for i in r[0]] if r else []
                else:
                    m = STRICT.match(line)
                    got = [(m.group(1), m.group(2))] if m and m.group(3) == "open" else []
                for i, sev in got:
                    if i not in seen:
                        seen.add(i)
                        fresh.append((i, sev))
            per_run.append(fresh)
        new[feat] = per_run
    return new


def open_at_end(feats, new):
    """Open MAJOR/MINOR per feature from each ID's latest stated status."""
    tally = {"BLOCKER": 0, "MAJOR": 0, "MINOR": 0}
    minors = []
    for feat, runs in feats.items():
        sev = {i: s for run in new[feat] for i, s in run}
        state = {}
        for run in runs:
            for line in run.splitlines():
                m = re.match(r"- \*\*([^*]+)\*\*", line)
                st = STATUS.search(m.group(1)) if m else None
                if st:
                    for i in ids_in(m.group(1)):
                        state[i] = st.group(1)
        mine = {"BLOCKER": 0, "MAJOR": 0, "MINOR": 0}
        for i, s in state.items():
            if s == "open" and i in sev:
                mine[sev[i]] += 1
        for k in tally:
            tally[k] += mine[k]
        minors.append(mine["MINOR"])
    return tally, minors


def after_satisfied(feats):
    after = changed = same = unknown = after_unsat = 0
    for runs in feats.values():
        prev, seen_sat = None, False
        for run in runs:
            v = re.search(r"^- Verdict: (\w+)", run, re.M)
            p = re.search(r"^- Reviewed:.*?plan\.md ([0-9a-f]{40})", run, re.M)
            cur = (v.group(1) if v else None, p.group(1) if p else None)
            if prev and prev[0] == "satisfied":
                after += 1
                if prev[1] is None or cur[1] is None:
                    unknown += 1
                elif prev[1] != cur[1]:
                    changed += 1
                else:
                    same += 1
            elif prev and prev[0] == "unsatisfied" and seen_sat:
                after_unsat += 1
            seen_sat = seen_sat or cur[0] == "satisfied"
            prev = cur
    return after, changed, same, unknown, after_unsat


def material(run):
    return sum(s != "MINOR" for _, s in run)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", default="97d91f67b4d90c0caa7773bb8a61858cbdba4db5")
    ap.add_argument("--until", default="2026-12-07")
    a = ap.parse_args()
    if a.commit.startswith("-"):
        ap.error("--commit names a commit, not an option")
    try:
        datetime.date.fromisoformat(a.until)
    except ValueError:
        ap.error("--until takes a date as YYYY-MM-DD")
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", a.until):
        ap.error("--until takes a date as YYYY-MM-DD")
    if subprocess.run(["git", "cat-file", "-e", f"{a.commit}^{{commit}}"], capture_output=True).returncode:
        ap.error(f"no commit '{a.commit}' in this clone: check the name, or run `git fetch origin specs-trunk`")
    feats, signoffs, reports = load(a.commit, a.until)
    if not any(feats.values()):
        ap.error(f"no plan-review runs at '{a.commit}' on or before {a.until}")
    counts = [len(r) for r in feats.values()]
    longest = max(feats, key=lambda f: len(feats[f]))
    print(f"features with a scan: {len(feats)} | runs: {sum(counts)} | median runs: {statistics.median(counts)}"
          f" | features >=4 runs: {sum(c >= 4 for c in counts)} | longest: {longest.split('-')[0]} with {len(feats[longest])}")
    stamps = sorted(r[7:17] for runs in feats.values() for r in runs)
    print(f"date range: {stamps[0]} to {stamps[-1]}")
    print(f"sign-off sections: {sum(signoffs.values())} in {len(signoffs)} features")

    for expanded in (False, True):
        new = findings(feats, expanded)
        label = "expanded" if expanded else "strict"
        flat = [s for runs in new.values() for run in runs for _, s in run]
        print(f"\n[{label}] distinct findings: {len(flat)}: " + ", ".join(
            f"{k} {flat.count(k)}" for k in ("BLOCKER", "MAJOR", "MINOR")))
        total = sum(material(r) for runs in new.values() for r in runs)
        first = sum(material(runs[0]) for runs in new.values() if runs)
        print(f"[{label}] BLOCKER+MAJOR in run 1: {first} of {total}")
        buckets = [[0, 0] for _ in range(4)]   # new BLOCKER, new MAJOR
        quiet = [0] * 4
        later = {}
        for feat, runs in new.items():
            for n, run in enumerate(runs, 1):
                b = min(n, 4) - 1
                buckets[b][0] += sum(s == "BLOCKER" for _, s in run)
                buckets[b][1] += sum(s == "MAJOR" for _, s in run)
                quiet[b] += material(run) == 0
            later[feat] = sum(material(r) for r in runs[1:])
        print(f"[{label}] new (BLOCKER, MAJOR) by run 1,2,3,>=4: {[tuple(b) for b in buckets]}")
        print(f"[{label}] runs with no new BLOCKER/MAJOR by run 1,2,3,>=4: {quiet}")
        top = {k: v for k, v in later.items() if k.split("-")[0] in ("622", "544", "432")}
        print(f"[{label}] later (run>=2) material in 622/544/432: "
              f"{[top[k] for k in sorted(top, key=lambda k: int(k.split('-')[0]), reverse=True)]}")
        tally, minors = open_at_end(feats, new)
        print(f"[{label}] open at end: BLOCKER {tally['BLOCKER']}, MAJOR {tally['MAJOR']}, MINOR {tally['MINOR']};"
              f" features with an open MINOR: {sum(m > 0 for m in minors)}; median open MINOR: {statistics.median(minors)}")

    have = sepcount = 0
    for f in reports:
        m = re.search(r"^- Reviewers:.*?(?:\n\s*\n|\Z)", git("show", f"{a.commit}:{f}"), re.M | re.S)
        if m:
            have += 1
            sepcount += bool(SEPARATE.search(m.group(0)))
    print(f"\nreports: {len(reports)}; recording reviewers: {have}; stating a separate context: {sepcount}")
    after, changed, same, unknown, after_unsat = after_satisfied(feats)
    print(f"runs directly after a satisfied run: {after} (plan changed {changed}, same {same}, no hash {unknown});"
          f" after first satisfied but directly after unsatisfied: {after_unsat}")


if __name__ == "__main__":
    main()
