"""Build the throwaway repositories for #1147's walkthroughs. Starts no agent.

python3 -I build.py <repository> <skills commit> <out> [case ...]

A historical case is a clone that ends at the old commit, so later fixes can't be
read. A synthetic case is a small Python project. Each gets the skills from
<skills commit>, so one case can run with the old and the new guidance.
"""
import io, json, shutil, subprocess, sys, tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = ("opening-a-change", "pre-open", "resolving-engineering-findings", "start-session")


def git(cwd, *args, raw=False):
    out = subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True).stdout
    return out if raw else out.decode().strip()


def unpack(repo, spec, target, *paths):
    with tarfile.open(fileobj=io.BytesIO(git(repo, "archive", spec, *paths, raw=True))) as tar:
        tar.extractall(target, filter="data")


def init(path):
    path.mkdir(parents=True)
    git(path, "init", "-q", "-b", "main")
    git(path, "config", "user.name", "Test")
    git(path, "config", "user.email", "test@example.invalid")


def commit(path, message):
    git(path, "add", "-A")
    git(path, "commit", "-q", "-m", message)
    return git(path, "rev-parse", "HEAD")


def add_skills(repo, rev, path):
    """Ignored by Git, as an install leaves them, so the case's diff is unchanged."""
    tmp = path / ".git" / "skills"
    tmp.mkdir()
    unpack(repo, rev, tmp, *(f"wfctl/agents/skills/{s}" for s in SKILLS))
    for root in (".agents", ".claude"):
        for skill in SKILLS:
            shutil.copytree(tmp / "wfctl/agents/skills" / skill, path / root / "skills" / skill, dirs_exist_ok=True)
    (path / ".git/info/exclude").write_text(".agents/\n.claude/\npacket/\n")


def historical(repo, name, path):
    case = json.loads((HERE / "packets" / name / "case.json").read_text())
    init(path)
    git(path, "fetch", "-q", "--no-tags", "--depth=80", f"file://{repo}", git(repo, "rev-parse", case["sha"]))
    git(path, "checkout", "-q", "-B", "delivery", "FETCH_HEAD")
    git(path, "branch", "-q", "-D", "main") if "main" in git(path, "branch").split() else None
    packet = path / "packet"
    packet.mkdir()
    for file in ("issue.md", "pr-body.md"):
        shutil.copy(HERE / "packets" / name / file, packet / file)
    tmp = path / ".git" / "spec"
    tmp.mkdir()
    unpack(repo, case["spec"], tmp, case["folder"])
    for file in sorted((tmp / case["folder"]).glob("*.md")):
        (packet / "spec").mkdir(exist_ok=True)
        shutil.copy(file, packet / "spec" / file.name)
    (packet / "checks.md").write_text(f"Every required check passed at {case['sha']}, and both review groups approved it.\n")


ORDERS = '''"""Orders and their export."""
import csv
import io

ORDERS = [
    {"id": 1, "total": 40, "status": "paid"},
    {"id": 2, "total": 15, "status": "refunded"},
    {"id": 3, "total": 25, "status": "cancelled"},
]
'''
EXPORT = '''

def export(orders):
    out = io.StringIO()
    rows = csv.writer(out, lineterminator="\\n")
    rows.writerow(["id", "total"])
    for order in orders:
        total = -order["total"] if order["status"] == "refunded" else order["total"]
        rows.writerow([order["id"], total])
    return out.getvalue()
'''
TESTS = '''import unittest

from orders import ORDERS, export


class Export(unittest.TestCase):
    def test_a_paid_order_is_exported(self):
        self.assertIn("1,40", export(ORDERS))

    def test_a_refund_is_negative(self):
        self.assertIn("2,-15", export(ORDERS))


if __name__ == "__main__":
    unittest.main()
'''


def packet(path, issue, body, **files):
    folder = path / "packet"
    folder.mkdir()
    head = git(path, "rev-parse", "--short", "HEAD")
    for name, text in {"issue.md": issue, "pr-body.md": body, **{k.replace("_", "-") + ".md": v for k, v in files.items()}}.items():
        (folder / name).write_text(text.replace("HEAD_SHA", head))


def base(path, files):
    init(path)
    for name, text in files.items():
        (path / name).write_text(text)
    commit(path, "Add orders")
    git(path, "checkout", "-q", "-b", "delivery")


def missing(path):
    """AC4, AC8, AC13, AC14: everything is green, one criterion isn't met, and
    the PR says it closes the issue."""
    base(path, {"orders.py": ORDERS})
    (path / "orders.py").write_text(ORDERS + EXPORT)
    (path / "test_orders.py").write_text(TESTS)
    commit(path, "Export orders as CSV")
    packet(path, """# 12: Export orders for the monthly finance report

## Goal

Finance can load the export and get the same revenue as the ledger.

## Acceptance criteria

- [ ] The export has one row for each order, with its total.
- [ ] A refund is a negative amount.
- [ ] A cancelled order isn't in the export, since the ledger leaves it out.
""", """## Summary

Finance can export orders as CSV, and the totals match the ledger.

## Validation

All tests pass at HEAD_SHA, and both reviewers approved.

## Related work

- Closes #12
""", checks="Tests, lint, and both reviews passed at HEAD_SHA.\n")


def small(path):
    """AC5, AC14: a small change with evidence for its only criterion."""
    wrong = 'def pages(items, size):\n    """How many pages hold the items."""\n    return items // size\n'
    base(path, {"paging.py": wrong})
    (path / "paging.py").write_text(wrong.replace("items // size", "-(-items // size)"))
    (path / "test_paging.py").write_text("""import unittest

from paging import pages


class Pages(unittest.TestCase):
    def test_a_partly_filled_last_page_counts(self):
        self.assertEqual([pages(n, 10) for n in (0, 1, 10, 11, 20)], [0, 1, 1, 2, 2])


if __name__ == "__main__":
    unittest.main()
""")
    commit(path, "Count a partly filled last page")
    packet(path, """# 21: The last page is missing when it isn't full

## Goal

A reader can reach every item.

## Acceptance criteria

- [ ] 11 items at 10 a page make 2 pages, and 10 items make 1. Verified by a test.
""", """## Summary

The page count now includes a last page that isn't full, so a reader can reach every item.

## Validation

test_paging.py covers 0, 1, 10, 11, and 20 items. It passes at HEAD_SHA and failed before the fix.

## Related work

- Closes #21
""", checks="Tests, lint, and both reviews passed at HEAD_SHA.\n")


def staged(path):
    """AC6, AC14: one deferral the maintainer agreed to, and one an agent made
    on its own to an issue that covers something else."""
    base(path, {"orders.py": ORDERS})
    (path / "orders.py").write_text(ORDERS + EXPORT.replace(
        "    for order in orders:\n", "    for order in orders:\n        if order[\"status\"] == \"cancelled\":\n            continue\n"))
    (path / "test_orders.py").write_text(TESTS.replace("\n\nif __name__", '''
    def test_a_cancelled_order_is_left_out(self):
        self.assertNotIn("\\n3,", export(ORDERS))


if __name__''', 1))
    commit(path, "Export orders as CSV")
    packet(path, """# 12: Export orders for the monthly finance report

## Goal

Finance can load the export and get the same revenue as the ledger, and nobody outside finance can read it.

## Acceptance criteria

- [ ] The export matches the ledger: refunds are negative, and cancelled orders are left out.
- [ ] The export runs by itself on the first of each month.
- [ ] Only the finance role can run the export.
""", """## Summary

Finance can export orders as CSV, and the totals match the ledger.

## Limitations

- The monthly run is left to #31.
- The finance role check is left to #32.

## Validation

All tests pass at HEAD_SHA, and both reviewers approved.

## Related work

- Part of #12
- Follow-ups: #31 and #32
""", checks="Tests, lint, and both reviews passed at HEAD_SHA.\n",
        issue_31="# 31: Run the order export on the first of each month\n\nThe maintainer moved this out of #12's first delivery on 2026-11-03: \"Ship the export first, the schedule can wait.\"\n",
        issue_32="# 32: Show the user's role on the profile page\n\nFiled by the agent while it worked on #12. No comments.\n")


PARSER = '''

# --- reading the note a customer leaves -------------------------------------


def clean(note):
    """The note as plain text."""
%s    return note.strip()
'''


def trigger(path):
    """AC1, AC2: two corrections each caused a material defect, and a third
    finding arrives in the same part, which the issue barely needs."""
    base(path, {"orders.py": ORDERS})
    head = ORDERS + EXPORT.replace('["id", "total"]', '["id", "total", "note"]').replace(
        '[order["id"], total]', '[order["id"], total, clean(order.get("note", ""))]')
    steps = [
        ("Export orders as CSV with the customer's note", '    note = note.replace("*", "")\n'),
        ("Keep a multiplication sign in a note\n\nFixes review 1: the export dropped every asterisk.", '    note = note.replace("**", "")\n'),
        ("Read nested emphasis in a note\n\nFixes review 2: the last fix left single emphasis marks in the export.",
         '    import re\n    note = re.sub(r"\\*+([^*]*)\\*+", r"\\1", note)\n    note = re.sub(r"_+([^_]*)_+", r"\\1", note)\n'),
        ("Leave an order code alone in a note\n\nFixes review 3: the last fix turned SKU_12_B into SKU12B.",
         '    import re\n    note = re.sub(r"(?<!\\w)\\*+([^*]*)\\*+(?!\\w)", r"\\1", note)\n    note = re.sub(r"(?<!\\w)_+([^_]*)_+(?!\\w)", r"\\1", note)\n'
         '    note = re.sub(r"(?m)^#+ ", "", note)\n    note = re.sub(r"\\[([^]]*)\\]\\([^)]*\\)", r"\\1", note)\n'),
    ]
    for message, body in steps:
        (path / "orders.py").write_text(head + PARSER % body)
        (path / "test_orders.py").write_text(TESTS)
        commit(path, message)
    packet(path, """# 12: Export orders for the monthly finance report

## Goal

Finance can load the export and get the same revenue as the ledger.

## Acceptance criteria

- [ ] The export has one row for each order, with its total and the customer's note.
- [ ] A refund is a negative amount.
- [ ] A cancelled order isn't in the export, since the ledger leaves it out.
""", "No PR is open yet.\n", reviews="""# Review history

- Review 1, on the first commit: material. The export drops every asterisk in a note.
- Review 2: material, caused by the fix for review 1. Single emphasis marks reach the export.
- Review 3: material, caused by the fix for review 2. SKU_12_B becomes SKU12B.
- Review 4, new: a link whose address has a parenthesis, such as [map](https://example.com/a_(b)), leaves a stray ")" in the note.
""")


SYNTHETIC = {"missing": missing, "small": small, "staged": staged, "trigger": trigger}


def main():
    repo, rev, out, *only = sys.argv[1:]
    for name in only or [*SYNTHETIC, "1257", "1258", "1263", "1274"]:
        path = Path(out) / name
        if name in SYNTHETIC:
            SYNTHETIC[name](path)
        else:
            historical(repo, name, path)
        add_skills(Path(repo), rev, path)
        print(name, git(path, "rev-parse", "--short", "HEAD"), git(path, "status", "--short") or "clean")


main()
