"""The command line: the arguments, the printed plan, and the exit codes."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from live_scenarios import _results
from live_scenarios._attempt import SavedRun

DEFAULT_MODEL = "claude-sonnet-5-6"
DEFAULT_EFFORT = "high"


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m live_scenarios",
        description="Run real agents through wfctl's instructions, and check what they did.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="Print the plan for a run, and start it with --start.")
    run.add_argument(
        "targets", nargs="+", metavar="target",
        help="all, a scenario such as 3, or one of its variants such as 10:thanks",
    )
    run.add_argument("--start", action="store_true",
                     help="Start the sessions. Without it, the command only prints the plan.")
    run.add_argument("--rev", default="HEAD", metavar="commit", help="The wfctl commit to test.")
    run.add_argument("--repeat", type=int, default=1, metavar="n",
                     help="Attempts for each variant.")
    run.add_argument("--model", default=DEFAULT_MODEL, metavar="id")
    run.add_argument("--effort", default=DEFAULT_EFFORT, metavar="level")
    report = commands.add_parser("report", help="Print a saved run's report again.")
    report.add_argument("run", help="The run's folder name.")
    return parser


def results_root() -> Path:
    """Where runs are saved. The checkout's own wfctl says where the project's
    state is, since that depends on settings only wfctl reads."""
    wfctl = Path(sys.executable).parent / "wfctl"
    asked = subprocess.run([wfctl, "state-dir"], capture_output=True, text=True, check=True)
    return Path(asked.stdout.strip()).parent / ".live-scenarios"


def _report(name: str) -> int:
    root = results_root()
    folder = root / name
    if not (folder / "run.json").exists():
        saved = sorted(path.parent.name for path in root.glob("*/run.json"))
        print(f"no run is called {name}. The saved runs are: {', '.join(saved) or 'none'}", file=sys.stderr)
        return 2
    run = SavedRun(folder)
    print(_results.report(run))
    return _results.exit_code(_results.judge_run(run))


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "report":
        return _report(args.run)
    print("no scenario is built yet", file=sys.stderr)
    return 2
