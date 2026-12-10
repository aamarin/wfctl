"""Seed one error per copy of pilot A's LikeC4 model and record which layer catches it.

Layers: `likec4 validate` (the tool), and check_model.py (our rules over the
tool's JSON export). A finding counts for check_model only when it is new
relative to the unmutated model.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

PILOT = Path(__file__).resolve().parent
SRC = PILOT / "a-context-map" / "model.c4"
LIKEC4 = PILOT / "node_modules" / ".bin" / "likec4"
PY = sys.executable
FACTS = PILOT / "code-facts.json"

MUTATIONS = {
    "M1 arrow to an undefined element": ("guard -[imports]-> evidence\n", "guard -[imports]-> evidance\n"),
    "M2 duplicate element id": ("  speckit = outside 'Spec Kit'\n", "  speckit = outside 'Spec Kit'\n  speckit = outside 'Spec Kit again'\n"),
    "M3 import left out of the model": ("  session -[imports]-> tracker '_tracker'\n", ""),
    "M4 import the code doesn't have, stable to volatile": ("  tracker -[imports]-> core\n", "  tracker -[imports]-> core\n  install -[imports]-> evidence\n"),
    "M5 element in the wrong band": ("  tracker = shared 'tracker (shared)' {\n    #stable", "  tracker = shared 'tracker (shared)' {\n    #volatile"),
    "M6 two contexts claim one package": ("    metadata { package 'attention' }", "    metadata { package 'session' }"),
    "M7 context imports another with no map arrow": ("  evidence -[flow]-> guard 'the checks a PR must pass'\n", ""),
    "M8 arrow drawn the wrong way round": ("  guard -[imports]-> evidence\n", "  evidence -[imports]-> guard\n"),
}


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=300)


def check(workdir: Path) -> tuple[int, str, list[str]]:
    v = run([str(LIKEC4), "validate", str(workdir)])
    out = workdir / "out" / "model.json"
    e = run([str(LIKEC4), "export", "json", str(workdir), "-o", str(out)])
    if e.returncode != 0 or not out.exists():
        return v.returncode, (v.stdout + v.stderr), ["(export failed)"]
    c = run([PY, str(PILOT / "check_model.py"), str(out), str(FACTS)])
    # The checker exits with its finding count, so only its summary line shows it finished.
    if "finding(s)" not in c.stdout:
        sys.exit(c.stdout + c.stderr)
    lines = [line for line in c.stdout.splitlines() if not line.endswith("finding(s)")]
    return v.returncode, (v.stdout + v.stderr), lines


def main() -> None:
    base_dir = PILOT / "runs" / "likec4-base"
    shutil.rmtree(base_dir, ignore_errors=True)
    base_dir.mkdir(parents=True)
    shutil.copy(SRC, base_dir / "model.c4")
    _, _, base = check(base_dir)
    results = {"base": base, "mutations": {}}
    text = SRC.read_text()
    for name, (old, new) in MUTATIONS.items():
        assert text.count(old) == 1, name
        d = PILOT / "runs" / ("likec4-" + name.split()[0])
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        (d / "model.c4").write_text(text.replace(old, new))
        code, vout, lines = check(d)
        errs = [line.strip() for line in vout.splitlines() if "rror" in line or "arning" in line][:4]
        results["mutations"][name] = {
            "validate_exit": code,
            "validate_says": errs,
            "check_new": [line for line in lines if line not in base],
        }
    print(json.dumps(results, indent=1))


main()
