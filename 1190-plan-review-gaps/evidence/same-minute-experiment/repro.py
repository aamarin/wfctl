"""Drive the real wfctl CLI over plan review histories with a chosen clock.

Only the save's clock is set (a wrapper replaces utc_now before the CLI starts).
The count command is the unmodified `wfctl corrections --plan`.
"""
import json, os, re, subprocess, sys
from pathlib import Path
WT = Path("/home/pfms/wfctl/wt/1190-plan-review-gaps")
CODE = Path(os.environ.get("CODE", WT))
BASE = Path(sys.argv[1]); BASE.mkdir(parents=True, exist_ok=True)
PY = str(WT / ".venv/bin/python")
ENV = {k: v for k, v in os.environ.items() if not k.startswith("WFCTL_")} | {"NO_COLOR": "1", "PYTHONPATH": str(CODE)}
WRAP = ("import sys, wfctl._review as r\n"
        "t = sys.argv.pop(1)\n"
        "if t != 'real': r.utc_now = lambda: t\n"
        "from wfctl.cli import app\napp()\n")

def git(d, *a): subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True)

class Plan:
    def __init__(self, name):
        root = BASE / name
        self.repo = root / "work"; self.repo.mkdir(parents=True)
        origin = root / "origin.git"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.email", "t@example.com"); git(self.repo, "config", "user.name", "T")
        (self.repo / "a").write_text("a"); git(self.repo, "add", "a"); git(self.repo, "commit", "-qm", "init")
        git(self.repo, "remote", "add", "origin", str(origin)); git(self.repo, "push", "-qu", "origin", "main")
        git(self.repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
        git(self.repo, "checkout", "-qb", "637-x")
        self.env = ENV | {"XDG_STATE_HOME": str(root / "xdg")}
        self.spec = self.repo / "specs/637-x"; (self.spec / "scans").mkdir(parents=True)
        (self.spec / "plan.md").write_text("# Plan\n")
        self.scan = self.spec / "scans/plan-review.md"; self.scan.write_text("# Plan review scan\n")
        self.n = 0; self.reassessed = False
    def cli(self, clock, *args):
        r = subprocess.run([PY, "-c", WRAP, clock, *args], cwd=self.repo, env=self.env, capture_output=True, text=True)
        return r.returncode, (r.stdout + r.stderr).rstrip()
    def section(self, at, ident, whole=True):
        rows = "\n### Coverage\n\n| Check | Status |\n| --- | --- |\n| Deterministic checks | Clear |\n" if whole else ""
        self.scan.write_text(self.scan.read_text() + f"\n## Review 2026-12-01T{at}Z\n\n- Verdict: satisfied\n"
                             f"- Reviewed: plan.md {ident:040x}\n- Review type: re-review\n{rows}")
    def review(self, at, found, saved="same", ident=None, whole=True, section=True):
        """found: id -> (status, disposition|None, repeats|None). saved: 'HH:MM:SS', None, or 'same'."""
        self.n += 1; ident = ident or self.n
        opened = sum(1 for s, *_ in found.values() if s == "open")
        body = "\n".join(f"### {f}: A gap\n\n- Priority: MAJOR\n- Category: Gap\n- Status: {s}\n" + (f"- Repeats: {r}\n" if r else "")
                         for f, (s, d, r) in found.items())
        (self.spec / "plan-review.md").write_text(
            "# Plan Review Report\n\nReview state: completed\n\n## Reviewed inputs\n\n| Artifact | Content identity | Role |\n"
            f"| --- | --- | --- |\n| plan.md | {self.n:040x} | input |\n\n## Summary\n\nBLOCKER: 0\nMAJOR: {opened}\nMINOR: 0\n"
            f"\n## Findings\n\n{body}\n## Strengths worth preserving\n\n- None.\n")
        if section: self.section(at, ident, whole)
        if saved:
            # A plan fix is shown by the plan's identity, so the plan changes with it.
            plan = self.spec / "plan.md"
            if any(d == "applied" for _, d, _ in found.values()):
                text = plan.read_text(); mark = "\n## Reassessment\n"
                head, sep, tail = text.partition(mark)
                plan.write_text(head + f"\nfix {self.n}\n" + sep + tail)
            ident_now = subprocess.run(["git", "hash-object", str(plan)], cwd=self.repo, capture_output=True, text=True).stdout.strip()
            rows = [{"id": f, "disposition": d, "evidence": {"kind": "doc", "ref": f"plan.md {ident_now}"}}
                    for f, (s, d, r) in found.items() if d]
            table = BASE / "table.json"; table.write_text(json.dumps(rows))
            t = at + ":30" if saved == "same" else saved
            code, out = self.cli(t if t == "real" else f"2026-12-01T{t}Z", "review", "findings", "--report", "plan-review", "--file", str(table))
            assert code == 0, out
    def reassess(self, finding):
        code, out = self.cli("real", "corrections", "--plan", finding)
        n = len(list((self.spec / "findings/plan-review").glob("*.json")))
        line = f"- Round: {n:03d}, after PR-001"   # the form wfctl prints once a reassessment is due
        printed = re.search(r"carries: (- Round: .*)", out)
        assert printed is None or printed.group(1).rstrip() == line, out
        plan = self.spec / "plan.md"; text = plan.read_text()
        plan.write_text(text + ("" if "## Reassessment" in text else "\n## Reassessment\n") + f"\n### {finding}\n\n{line}\n")
        return line
    def count(self, f="PR-001"):
        return self.cli("real", "corrections", "--plan", f)

O = lambda d=None, r=None: ("open", d, r)
A = "applied"
def baseline(p, t1="10:00", t2="10:10", s2="same"):
    p.review(t1, {"PR-001": O(A)}); p.review(t2, {"PR-001": O(A)}, saved=s2); p.reassess("PR-001")

def run():
    cases = []
    def case(name, want, build):
        p = Plan(name); build(p); code, out = p.count()
        got = "unknown" if code else "known"
        cases.append((name, want, got))
        print(f"{'ok  ' if want == got else 'DIFF'} {name}: want {want}, got {got} (exit {code})")
        print("       " + "\n       ".join(out.splitlines()))
    def missed(minute, then, s2="same"):
        def b(p):
            baseline(p, s2=s2)
            p.review(minute, {"PR-001": O(A)}, saved=None)      # its fix was never saved
            for m, d in then: p.review(m, {"PR-001": O(d)})
        return b
    case("01-missed-same-minute-no-later-fix", "unknown", missed("10:10", [("10:20", None), ("10:30", None)]))
    case("02-missed-same-minute-one-later-fix", "unknown", missed("10:10", [("10:20", A), ("10:30", None)]))
    case("03-missed-next-minute", "unknown", missed("10:11", [("10:20", None), ("10:30", None)]))
    case("04-missed-in-minute-of-late-save", "unknown", missed("10:14", [("10:20", None)], s2="10:14:05"))
    case("05-missed-heading-clock-behind", "unknown", missed("10:08", [("10:20", None)]))
    def no_base(p):
        p.review("10:00", {"PR-005": O()}); p.review("10:00", {"PR-005": O(), "PR-001": O(A)}, saved=None)
        p.review("10:20", {"PR-005": O(), "PR-001": O(A)})
    case("06-missed-same-minute-no-reassessment", "unknown", no_base)
    def refused(p):
        baseline(p); p.review("10:10", {"PR-001": O(A)}, saved=None)
    case("07-missed-is-the-latest-review", "unknown", refused)
    # controls that have to stay known
    def whole(p):
        baseline(p); p.review("10:20", {"PR-001": O(A)}); p.review("10:30", {"PR-001": O()})
    case("20-complete", "known", whole)
    def late(p):
        baseline(p, s2="10:14:05"); p.review("10:20", {"PR-001": O()}, saved="10:26:00")
    case("21-complete-saved-minutes-later", "known", late)
    def rescan(p):
        p.review("10:00", {"PR-001": O(A)}, whole=False); p.section("10:00", 1); p.reassess("PR-001")
        p.review("10:10", {"PR-001": O()}); p.review("10:20", {"PR-001": O()})
    case("22-rescan-same-minute-as-baseline", "known", rescan)
    def rescan2(p):
        p.review("10:00", {"PR-001": O(A)}, whole=False); p.section("10:03", 1); p.reassess("PR-001")
        p.review("10:10", {"PR-001": O()})
    case("23-rescan-later", "known", rescan2)
    def same_inputs(p):
        baseline(p); p.review("10:20", {"PR-001": O()}, ident=2); p.review("10:30", {"PR-001": O()})
    case("24-saved-re-review-of-same-inputs", "known", same_inputs)
    def twice(p):
        p.review("10:10", {"PR-001": O(A)}); p.review("10:10", {"PR-001": O(A)}); p.reassess("PR-001")
        p.review("10:20", {"PR-001": O()})
    case("25-two-saved-reviews-in-baseline-minute", "known", twice)
    def early(p, t="10:10", s="same"):
        p.review("10:00", {"PR-001": O(A)}, saved=None); p.review(t, {"PR-001": O(A)}, saved=s); p.reassess("PR-001")
        p.review("10:20", {"PR-001": O()})
    case("26-missed-before-baseline-save-in-next-minute", "known", lambda p: early(p, s="10:11:05"))
    case("27-missed-before-baseline-save-in-same-minute", "undecidable", early)
    def after_minute(p):
        baseline(p); p.review("10:20", {"PR-001": O()}); p.review("10:20", {"PR-001": O()})
    case("28-two-saved-reviews-after-baseline-in-one-minute", "known", after_minute)
    return cases
run()
