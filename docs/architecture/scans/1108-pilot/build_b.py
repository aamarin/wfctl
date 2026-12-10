"""Build pilot B: validate, export, check codes against the record, seed mutations, generate and read the SVG.

Usage: build_b.py <repo>
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

PILOT = Path(__file__).resolve().parent
repo = Path(sys.argv[1])
RECORD = repo / "docs/architecture/security-findings-filing-opt-in.md"
SRC = PILOT / "b-security" / "model.c4"
LIKEC4 = str(PILOT / "node_modules" / ".bin" / "likec4")
PY = sys.executable


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=300)


def need(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    """Stop on failure, so no later step reads an earlier run's output."""
    r = run(cmd)
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    return r


def build(d: Path) -> tuple[int, list[str]]:
    v = run([LIKEC4, "validate", str(d)])
    need([LIKEC4, "export", "json", str(d), "-o", str(d / "out" / "model.json")])
    c = run([PY, str(PILOT / "check_threats.py"), str(repo), str(RECORD), str(d / "out" / "model.json")])
    # The checker exits with its finding count, so only its summary line shows it finished.
    if "codes in the record" not in c.stdout:
        sys.exit(c.stdout + c.stderr)
    return v.returncode, [line for line in c.stdout.splitlines() if not line.startswith("boundary:")]


MUTATIONS = {
    "B1 accepted threat drawn as caught": ("metadata { accepted 'I4'", "metadata { caught 'I4'"),
    "B2 a threat left off every flow": ("    metadata { accepted 'E2' }\n", ""),
    "B3 a code the record doesn't have": ("caught 'E1,E4'", "caught 'E1,E4,E9'"),
    "B4 a threat on the wrong flow": ("metadata { caught 'I1,I2,I3,I5' }", "metadata { caught 'I2,I3,I5' }"),
}
B4_EXTRA = ("metadata { accepted 'E3' }", "metadata { accepted 'E3'\n      caught 'I1' }")

base = build(PILOT / "b-security")
results = {"base": base, "mutations": {}}
text = SRC.read_text()
for name, (old, new) in MUTATIONS.items():
    assert text.count(old) == 1, name
    mutated = text.replace(old, new)
    if name.startswith("B4"):
        mutated = mutated.replace(*B4_EXTRA)
    d = PILOT / "runs" / ("b-" + name.split()[0])
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    (d / "model.c4").write_text(mutated)
    results["mutations"][name] = build(d)
print(json.dumps(results, indent=1))

out = PILOT / "b-security" / "out"
need([PY, str(PILOT / "gen_dot_flow.py"), str(out / "model.json"), str(out / "flow.dot")])
for n in (1, 2):
    need(["node", str(PILOT / "render.mjs"), str(out / "flow.dot"), str(out / f"flow-raw-{n}.svg")])
need([PY, str(PILOT / "postprocess.py"), str(out / "flow-raw-1.svg"), str(out / "flow.svg")])
print(need([PY, str(PILOT / "svg_report.py"), str(repo), str(out / "flow-raw-1.svg"), str(out / "flow-raw-2.svg")]).stdout)
print(need([PY, str(PILOT / "svg_report.py"), str(repo), str(out / "flow.svg")]).stdout)
