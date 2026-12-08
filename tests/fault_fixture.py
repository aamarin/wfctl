"""A repository for `wfctl fault` tests, with a test command that runs in
well under a second.

The command is `run_tests.py`, a Python script that reads its cases from
`tests/*.json` and writes a JUnit report, so the integration cases exercise
wfctl's copy, patching, and classification without running pytest inside the
copy. Each case asserts that a source file contains a string. Markers in a
source file or a test file make the command misbehave the way a real one can,
which is how a fault or probe patch produces a broken build, a timeout, or a
missing report:

- `SYNTAX(` exits 4 and writes no report, as pytest does on an import error.
- `EXIT0_NOREPORT` exits 0 and writes no report.
- `TRUNCATE` writes half a report.
- `ERROR_SETUP` reports every selected case as an error.
- `ERROR_OTHER` reports `test_other_is_defined` as an error.
- `NOCASES` writes a report with no `testcase` element.
- `SLEEP` starts a child that sleeps and sleeps itself, past any short limit,
  and writes both PIDs to the path in `FAULT_FIXTURE_PIDS`.
- `DUMP_STATE` writes the copy's `git status --porcelain --ignored` to the
  path in `FAULT_FIXTURE_DUMP`, so a test can see the copy mid-batch.
- `DUMP_TMP` writes the command's `TMPDIR` to the path in `FAULT_FIXTURE_DUMP`.

`FAULT_FIXTURE_LOCK_TMP` set in the environment makes every run leave a
read-only folder under its `TMPDIR`, as a test that drops its own write
permission can. A run that finds the folder already there fails.
`FAULT_FIXTURE_DUMP_ALL` appends each run's `TMPDIR` to the file it names.
`FAULT_FIXTURE_LOCK_TMPDIR` makes every run leave its `TMPDIR` itself
read-only, and `FAULT_FIXTURE_LOCK_COPY` leaves a read-only folder under the
copy's ignored `out/`.
`FAULT_FIXTURE_POINT_TMPDIR` rewrites each temp path file in
`FAULT_FIXTURE_WORK` to name that folder. `FAULT_FIXTURE_WIDEN_TMPDIR` makes every run leave its `TMPDIR` readable by
others. The `LOCK_OUT` marker leaves a read-only folder under `out/` from
that fault's run alone, which the reset before the next fault removes.
`FAULT_FIXTURE_RM_TMP` makes every run delete its `TMPDIR`, and
`FAULT_FIXTURE_LINK_TMP` makes every run replace it with a link to the
folder the variable names.
- `EXIT_AFTER_REPORT` writes a full report and then exits 3, as a runner does
  when a coverage threshold or a session teardown fails after the tests pass.
- `WRITE_EXTRA` leaves `out/extra.txt` behind and rewrites `env/built`, both
  ignored. A later run without the marker that finds either one fails every
  case, the way a build tool fails when it reuses an earlier fault's output.

Two modes stand in for a build the copy keeps between faults. `import` loads
`src/mod.py` as a module, so CPython writes `__pycache__`. `make` copies
`src/mod.py` to `out/mod.txt` only when the source is newer in whole seconds,
as `make` does on a filesystem with one-second mtimes, and the cases read the
output. Both write into ignored directories, and so does
`env/`, which the command builds once like a virtualenv and counts.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

RUN_TESTS = r'''
import importlib.util, json, os, subprocess, sys, time
from pathlib import Path
from xml.sax.saxutils import quoteattr

MODE = __MODE__
args = sys.argv[1:]
report = next(a.split("=", 1)[1] for a in args if a.startswith("--junitxml="))
selected = [a for a in args if not a.startswith("--junitxml=")]
env = Path("env")
if not env.exists():
    env.mkdir()
    # git lists no empty directory, even with `--ignored`.
    (env / "built").write_text("1")
    builds = Path(os.environ.get("FAULT_FIXTURE_BUILDS", "/dev/null"))
    if str(builds) != "/dev/null":
        with builds.open("a") as f:
            f.write("built\n")
src = Path("src/mod.py").read_text() + Path("src/other.py").read_text() + "".join(
    p.read_text() for p in sorted(Path("tests").glob("*.json")))
if "DUMP_TMP" in src:
    Path(os.environ["FAULT_FIXTURE_DUMP"]).write_text(os.environ.get("TMPDIR", ""))
if os.environ.get("FAULT_FIXTURE_DUMP_ALL"):
    with open(os.environ["FAULT_FIXTURE_DUMP_ALL"], "a") as f:
        f.write(os.environ.get("TMPDIR", "") + "\n")
if os.environ.get("FAULT_FIXTURE_POINT_TMPDIR"):
    for tmpdir in Path(os.environ["FAULT_FIXTURE_WORK"]).glob("*.tmpdir"):
        tmpdir.write_text(os.environ["FAULT_FIXTURE_POINT_TMPDIR"])
if os.environ.get("FAULT_FIXTURE_WIDEN_TMPDIR"):
    Path(os.environ["TMPDIR"], "left").write_text("x")
    os.chmod(os.environ["TMPDIR"], 0o755)
if "LOCK_OUT" in src:
    ro = Path("out/fault-ro")
    (ro / "inner").mkdir(parents=True)
    (ro / "inner" / "f").write_text("x")
    (ro / "inner").chmod(0o500)
    ro.chmod(0o500)
if os.environ.get("FAULT_FIXTURE_LOCK_TMPDIR"):
    Path(os.environ["TMPDIR"], "left").write_text("x")
    os.chmod(os.environ["TMPDIR"], 0o500)
if os.environ.get("FAULT_FIXTURE_LOCK_COPY"):
    ro = Path("out/ro")
    if not ro.exists():
        (ro / "inner").mkdir(parents=True)
        (ro / "inner" / "f").write_text("x")
        (ro / "inner").chmod(0o500)
        ro.chmod(0o500)
if os.environ.get("FAULT_FIXTURE_RM_TMP"):
    import shutil
    shutil.rmtree(os.environ["TMPDIR"])
if os.environ.get("FAULT_FIXTURE_LINK_TMP"):
    import shutil
    if os.path.islink(os.environ["TMPDIR"]):
        os.unlink(os.environ["TMPDIR"])
    else:
        shutil.rmtree(os.environ["TMPDIR"])
    os.symlink(os.environ["FAULT_FIXTURE_LINK_TMP"], os.environ["TMPDIR"])
if os.environ.get("FAULT_FIXTURE_LOCK_TMP"):
    locked = Path(os.environ["TMPDIR"]) / "locked"
    locked.mkdir()
    (locked / "inner").mkdir()
    (locked / "inner" / "f").write_text("x")
    (locked / "inner").chmod(0o500)
    locked.chmod(0o500)
stale = "WRITE_EXTRA" not in src and (
    Path("out/extra.txt").exists()
    or (Path("env/built").exists() and Path("env/built").read_text() != "1"))
if "WRITE_EXTRA" in src:
    Path("out").mkdir(exist_ok=True)
    Path("out/extra.txt").write_text("from an earlier fault")
    Path("env/built").write_text("2")
if "DUMP_STATE" in src:
    Path(os.environ["FAULT_FIXTURE_DUMP"]).write_text(subprocess.run(
        ["git", "status", "--porcelain", "--ignored"], capture_output=True, text=True).stdout)
if "SLEEP" in src:
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    if os.environ.get("FAULT_FIXTURE_PIDS"):
        Path(os.environ["FAULT_FIXTURE_PIDS"]).write_text("%d %d" % (os.getpid(), child.pid))
    time.sleep(60)
if "SYNTAX(" in src:
    sys.exit(4)
if "EXIT0_NOREPORT" in src:
    sys.exit(0)

def text_of(path):
    if MODE == "import" and path == "src/mod.py":
        spec = importlib.util.spec_from_file_location("mod", "src/mod.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Both values come from the module as imported, so a stale
        # `__pycache__` shows in the result.
        return "VALUE = %r\n%s" % (module.VALUE, "x * 2" if module.double(3) == 6 else "")
    if MODE == "make" and path == "src/mod.py":
        out = Path("out/mod.txt")
        source = Path(path)
        if not out.exists() or int(source.stat().st_mtime) > int(out.stat().st_mtime):
            out.parent.mkdir(exist_ok=True)
            out.write_text(source.read_text())
        return out.read_text()
    return Path(path).read_text()

cases = []
for file in sorted(Path("tests").glob("*.json")):
    for case in json.loads(file.read_text()):
        if not selected or case["name"] in selected:
            cases.append(("tests." + file.stem, case))
rows, failures, errors = [], 0, 0
for classname, case in cases:
    head = "<testcase classname=%s name=%s>" % (quoteattr(classname), quoteattr(case["name"]))
    if "ERROR_SETUP" in src or ("ERROR_OTHER" in src and case["name"] == "test_other_is_defined"):
        errors += 1
        rows.append(head + '<error message="setup broke"/></testcase>')
    elif not stale and case["contains"] in text_of(case["file"]):
        rows.append(head + "</testcase>")
    else:
        failures += 1
        rows.append(head + '<failure message="assertion failed"/></testcase>')
if "NOCASES" in src:
    rows = []
xml = '<?xml version="1.0"?><testsuites><testsuite name="fixture" tests="%d" failures="%d" errors="%d">%s</testsuite></testsuites>' % (
    len(rows), failures, errors, "".join(rows))
if "TRUNCATE" in src:
    xml = xml[: len(xml) // 2]
Path(report).write_text(xml)
if "EXIT_AFTER_REPORT" in src:
    sys.exit(3)
sys.exit(1 if failures or errors else 0)
'''

MOD = "VALUE = 1\n\n\ndef double(x):\n    return x * 2\n"
OTHER = "def other():\n    return 'other'\n"
CASES = [
    {"name": "test_value_is_one", "file": "src/mod.py", "contains": "VALUE = 1"},
    {"name": "test_double_multiplies", "file": "src/mod.py", "contains": "x * 2"},
]
OTHER_CASES = [
    {"name": "test_other_is_defined", "file": "src/other.py", "contains": "def other"},
]


def faults_key(timeout: int = 10) -> dict:
    return {
        "command": ["python3", "run_tests.py", "--junitxml={report}"],
        "tests": ["tests/*", "run_tests.py"],
        "timeout": timeout,
    }


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True,
    ).stdout.strip()


def build(
    tmp_path: Path,
    *,
    mode: str = "text",
    faults: dict | None = None,
    wfctl_json: dict | None = None,
    wfctl_text: str | None = None,
    branch: str = "880-x",
) -> Path:
    """A clone on `branch` with a bare `origin` whose `main` holds the fixture
    and a `wfctl.json` carrying `faults`, which defaults to `faults_key()`.

    `wfctl_json` replaces the whole file, for a trunk with no `faults` key or a
    malformed one, and `wfctl_text` replaces it with text that may not be JSON. `origin/HEAD` is set by hand for the reason `review_repo` in
    `tests/test_review.py` gives.
    """
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    repo = tmp_path / "work"
    subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    for key, val in (("user.email", "test@test.com"), ("user.name", "Test")):
        git(repo, "config", key, val)
    (repo / "src").mkdir()
    (repo / "tests").mkdir()
    (repo / "src" / "mod.py").write_text(MOD)
    (repo / "src" / "other.py").write_text(OTHER)
    (repo / "tests" / "cases.json").write_text(json.dumps(CASES, indent=2) + "\n")
    (repo / "tests" / "other.json").write_text(json.dumps(OTHER_CASES, indent=2) + "\n")
    (repo / "run_tests.py").write_text(RUN_TESTS.replace("__MODE__", repr(mode)))
    (repo / ".gitignore").write_text("env/\nout/\n__pycache__/\n*.local\n")
    config = wfctl_json if wfctl_json is not None else {"faults": faults or faults_key()}
    text = wfctl_text if wfctl_text is not None else json.dumps(config, indent=2) + "\n"
    (repo / "wfctl.json").write_text(text)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "fixture")
    git(repo, "remote", "add", "origin", str(origin))
    git(repo, "push", "-q", "-u", "origin", "main")
    git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/main")
    git(repo, "checkout", "-q", "-b", branch)
    return repo


def fault(repo: Path, path: str, old: str, new: str, out: Path) -> Path:
    """A patch that replaces `old` with `new` in `path`, written to `out`
    without touching the worktree, the way `quickstart.md` says to."""
    text = (repo / path).read_text()
    assert old in text, f"{old!r} not in {path}"
    changed = out.parent / (out.name + ".src")
    changed.write_text(text.replace(old, new, 1))
    diff = subprocess.run(
        ["diff", "-u", "--label", f"a/{path}", "--label", f"b/{path}",
         str(repo / path), str(changed)],
        capture_output=True, text=True,
    ).stdout
    out.write_text(diff)
    changed.unlink()
    return out


def new_file(path: str, text: str, out: Path) -> Path:
    """A patch that creates `path` holding `text`."""
    lines = text.splitlines()
    body = "".join(f"+{line}\n" for line in lines)
    out.write_text(
        f"diff --git a/{path} b/{path}\nnew file mode 100644\n--- /dev/null\n"
        f"+++ b/{path}\n@@ -0,0 +1,{len(lines)} @@\n{body}"
    )
    return out
