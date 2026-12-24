"""The command line: the arguments, the printed plan, and the exit codes."""
from __future__ import annotations

import argparse
import sys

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
    return parser


def main(argv: list[str] | None = None) -> int:
    _parser().parse_args(argv)
    print("no scenario is built yet", file=sys.stderr)
    return 2
