"""Seed M1 (undefined element) and M2 (duplicate id) into pilot A's Structurizr DSL and validate each."""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

PILOT = Path(__file__).resolve().parent
SRC = PILOT / "a-structurizr" / "workspace.dsl"
MUTATIONS = {
    "M1": ('guard -> evidence "" "" "imports"', 'guard -> evidance "" "" "imports"'),
    "M2": ('        workmux = softwareSystem "workmux" {', '        speckit = softwareSystem "Spec Kit again"\n        workmux = softwareSystem "workmux" {'),
}
text = SRC.read_text()
for name, (old, new) in MUTATIONS.items():
    assert text.count(old) == 1, name
    d = PILOT / "runs" / f"structurizr-{name}"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    (d / "workspace.dsl").write_text(text.replace(old, new))
    r = subprocess.run(["docker", "run", "--rm", "-v", f"{d}:/usr/local/structurizr",
                        "structurizr/structurizr", "validate", "-workspace", "workspace.dsl"],
                       capture_output=True, text=True, timeout=300)
    said = [line for line in (r.stdout + r.stderr).splitlines()
            if "Exception" in line or "ERROR" in line or "does not exist" in line or "already" in line][:2]
    print(f"structurizr validate {name}: exit {r.returncode}: {said}")
