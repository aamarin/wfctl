"""Case 01 with no clock change at all: every command is the shipped one, typed within one minute."""
import sys, time
sys.argv = ["x", sys.argv[1]]
src = open("/tmp/claude-1001/s/364851853663/scratchpad/same-minute" + "/repro.py").read().rsplit("\nrun()\n", 1)[0]
exec(src)
from datetime import datetime, timezone
now = datetime.now(timezone.utc)
if now.second > 25: time.sleep(61 - now.second)
p = Plan("real")
def stamp(): return datetime.now(timezone.utc).strftime("%H:%M")
import re as _re
orig = Plan.section
def section(self, at, ident, whole=True):
    orig(self, at, ident, whole)
    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    self.scan.write_text(self.scan.read_text().replace("2026-12-01T", day + "T"))
Plan.section = section
p.review(stamp(), {"PR-001": O(A)}, saved="real"); p.reassess("PR-001")
p.review(stamp(), {"PR-001": O(A)}, saved=None)
time.sleep(61 - datetime.now(timezone.utc).second)
p.review(stamp(), {"PR-001": O()}, saved="real")
print(p.scan.read_text()); print(*(f.name + " " + f.read_text()[:160].replace("\n", " ") for f in sorted((p.spec / "findings/plan-review").iterdir())), sep="\n")
print(p.count())
