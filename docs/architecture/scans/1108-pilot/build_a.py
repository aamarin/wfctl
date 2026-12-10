"""Build pilot A end to end: validate, export, check, generate, render twice, post-process, report.

Usage: build_a.py <repo> [<model-dir>]
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PILOT = Path(__file__).resolve().parent
repo = sys.argv[1]
src = Path(sys.argv[2]) if len(sys.argv) > 2 else PILOT / "a-context-map"
out = src / "out"
out.mkdir(exist_ok=True)
PY = sys.executable
LIKEC4 = str(PILOT / "node_modules" / ".bin" / "likec4")


def step(name: str, cmd: list[str]) -> int:
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    tail = (r.stdout + r.stderr).strip().splitlines()[-12:]
    print(f"== {name}: exit {r.returncode}")
    for line in tail:
        print("   ", line)
    return r.returncode


if step("likec4 validate", [LIKEC4, "validate", str(src)]):
    sys.exit("model invalid; stopping before export")


def need(name: str, cmd: list[str]) -> None:
    """Stop on failure, so no later step reads an earlier run's output."""
    if step(name, cmd):
        sys.exit(f"{name} failed; stopping")


need("likec4 export json", [LIKEC4, "export", "json", str(src), "-o", str(out / "model.json")])
need("code facts", [PY, str(PILOT / "code_facts.py"), repo])
facts = subprocess.run([PY, str(PILOT / "code_facts.py"), repo], capture_output=True, text=True).stdout
(PILOT / "code-facts.json").write_text(facts)
step("model checks", [PY, str(PILOT / "check_model.py"), str(out / "model.json"), str(PILOT / "code-facts.json")])
need("generate DOT", [PY, str(PILOT / "gen_dot.py"), str(out / "model.json"), str(out / "stability.dot")])
for n in (1, 2):
    need(f"render {n}", ["node", str(PILOT / "render.mjs"), str(out / "stability.dot"), str(out / f"stability-raw-{n}.svg")])
need("post-process", [PY, str(PILOT / "postprocess.py"), str(out / "stability-raw-1.svg"), str(out / "stability.svg")])
need("report raw", [PY, str(PILOT / "svg_report.py"), repo, str(out / "stability-raw-1.svg"), str(out / "stability-raw-2.svg")])
need("report post-processed", [PY, str(PILOT / "svg_report.py"), repo, str(out / "stability.svg")])
