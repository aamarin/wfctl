"""The command line: the arguments, the printed plan, and the exit codes."""
from __future__ import annotations

import argparse
import shlex
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Mapping, Sequence
from pathlib import Path

from live_scenarios import _record, _results, _runner, _storage
from live_scenarios._attempt import AttemptError, SavedRun
from live_scenarios._model import Check, validate
from live_scenarios._runner import Prepared, RunStopped, Target
from live_scenarios._starts import RECORDER
from live_scenarios._storage import results_root
from live_scenarios.scenarios import SCENARIOS

DEFAULT_MODEL = "claude-sonnet-5-6"
DEFAULT_EFFORT = "high"
WFCTL = Path(sys.executable).parent / "wfctl"
# Each program a run needs, with what it's for and how to install it.
_PROGRAMS = {
    RECORDER[0]: "A run uses it to record each wfctl command a session starts, and it's for Linux only. "
                 "On Debian or Ubuntu, install it with: sudo apt install strace",
    "pkill": "It ends the session if the runner is killed. On Debian or Ubuntu, install it with: sudo apt install procps",
}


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
    recheck = commands.add_parser(
        "recheck", help="Run the current checks on a saved run. It starts no session.")
    recheck.add_argument("run", help="The run's folder name.")
    compare = commands.add_parser(
        "compare", help="Compare two saved runs that differ in the wfctl commit. It starts no session.")
    compare.add_argument("runs", nargs=2, metavar="run", help="A run's folder name.")
    recommend = commands.add_parser(
        "recommend", help="Save an answer you suggest to the maintainer for a check only they can settle. It changes no result.")
    recommend.add_argument("attempt", help="The attempt's folder, such as <run>/10-thanks/1.")
    recommend.add_argument("check", help="The check's name, as the report gives it.")
    recommend.add_argument("step", help="The step the report printed, such as 2-9f2c1a7b.")
    recommend.add_argument("answer", choices=_results.ANSWERS)
    recommend.add_argument("--note", required=True, metavar="why", help="Why, in a sentence.")
    return parser


def summary_path() -> Path | None:
    """The summary in this branch's spec folder, or None when wfctl names no
    folder. Each run's record keeps the path, so a later command finds it."""
    try:
        asked = subprocess.run([WFCTL, "feature-paths"], capture_output=True, text=True, cwd=_runner.CHECKOUT)
    except OSError:
        return None
    named = [word.partition("=")[2] for word in shlex.split(asked.stdout) if word.startswith("FEATURE_DIR=")]
    return Path(named[0]) / "live-scenarios.md" if asked.returncode == 0 and named and named[0] else None


def _summarize(run: SavedRun, *, new: bool = False) -> None:
    said = _results.write_summary(run, new=new)
    if said:
        _say(said)


def _local_run(name: str) -> SavedRun | None:
    folder = results_root() / name
    if Path(name).name != name or not folder.is_dir():
        return None
    # The maintainer can delete the evidence and keep the record.
    keeps = [kind for file, kind in (("run.json", SavedRun), ("record.json", _record.RecordedRun)) if (folder / file).exists()]
    return keeps[0](folder) if keeps else None


def _saved_run(name: str, *, here: bool = False) -> SavedRun:
    """A run on this machine, or one whose record is in the private repository's
    clone. Only a run that's `here` can be checked again."""
    run = _local_run(name)
    if run is not None:
        return run
    synced = _storage.synced(name) if Path(name).name == name else None
    if synced and here:
        raise RunStopped(f"the evidence of {name} isn't on this machine, so it can't be checked again here")
    if synced:
        return _record.RecordedRun(synced)
    saved = sorted({path.parent.name for file in ("run.json", "record.json") for path in results_root().glob(f"*/{file}")})
    raise RunStopped(f"no run is called {name}. The saved runs are: {', '.join(saved) or 'none'}")


def _is_going(run: SavedRun) -> bool:
    going = _storage.is_going(run.folder)
    if going:
        _say(f"{run.folder.name} is still going, so some of its results are missing.")
    return going


def _current() -> dict[str, tuple[Check, ...]]:
    return {f"{scenario.number}-{variant.name}": variant.checks
            for scenario in SCENARIOS for variant in scenario.variants}


def _judged(run: SavedRun) -> list[_results.AttemptResult]:
    """What a report of this run shows. A comparison reads the same results."""
    return _results.judge_run(run, _current(), going=_is_going(run))


def _report(name: str) -> int:
    run = _saved_run(name)
    with _storage.scratch():
        results = _judged(run)
        print(_results.report(run, results))
    return _results.exit_code(results, unknown=run.record.get("unknown", 0))


def _recheck(name: str) -> int:
    run = _saved_run(name, here=True)
    with _storage.scratch():
        with _storage.held(run.folder):
            changed, unread = _results.check_again(run, _current(), _runner.resolve("HEAD"))
        print("\n".join([*unread, *(changed or ([] if unread else ["No result changed."])), ""]))
        results = _results.judge_run(run, _current())
        print(_results.report(run, results))
    _summarize(run)
    _send()
    # An earlier pass isn't one that the current checks gave.
    return _results.exit_code(results, unknown=run.record.get("unknown", 0)) or (2 if unread else 0)


def _compare(names: Sequence[str]) -> int:
    runs = [_saved_run(name) for name in names]
    differ = _results.differences(runs)
    if differ:
        return _cannot_compare("these differ:", differ)
    with _storage.scratch():
        reported = [_judged(run) for run in runs]
        stops = _results.not_comparable(runs, reported, _current())
        if stops:
            return _cannot_compare(
                "every attempt needs a result that today's checks gave from its complete evidence:", stops,
                "To see each run by itself, use `report`. If evidence is on another machine, run the comparison there. "
                "If nobody can recover it, only a new run of the scenario can replace it.")
        print(_results.compare(runs, reported))
    return _results.exit_code([result for results in reported for result in results])


def _cannot_compare(since: str, why: Sequence[str], *after: str) -> int:
    print("\n".join([f"These runs can't be compared, since {since}", *(f"  {one}" for one in why), *after]), file=sys.stderr)
    return 2


def _recommend(args: argparse.Namespace) -> int:
    root = results_root()
    every = {f"{path.parent.name}/{planned.name}/{planned.attempt}": (run, planned)
             for path in sorted(root.glob("*/run.json"))
             if (run := _readable(path.parent)) for planned in run.planned
             if (run.folder_of(planned) / "attempt.json").exists()}
    run, planned = every.get(args.attempt.strip("/"), (None, None))
    if run is None or planned is None or (attempt := run.attempt(planned)) is None:
        print(f"no attempt is called {args.attempt}. The saved attempts are: {', '.join(every) or 'none'}",
              file=sys.stderr)
        return 2
    with _storage.scratch():
        try:
            result = next(one for one in _results.judge_run(run) if one.planned == planned)
            _results.recommend(result, attempt, args.check, args.step, args.answer, args.note)
        except _results.RecommendationRefused as refused:
            print(refused, file=sys.stderr)
            return 2
        print("\n".join(_results.report_scenario(run, planned.scenario, _results.judge_run(run))))
    _summarize(run)
    return 0


def _readable(folder: Path) -> SavedRun | None:
    """A damaged run can't keep the others from being judged."""
    try:
        return SavedRun(folder)
    except AttemptError:
        return None


def _targets(names: Sequence[str]) -> tuple[list[Target], list[Target]]:
    """The variants to run, and the others of the same scenarios."""
    every = [Target(scenario, variant) for scenario in SCENARIOS for variant in scenario.variants]
    chosen: set[str] = set()
    for name in names:
        number, _, variant = name.partition(":")
        found = [
            target.name for target in every
            if name == "all" and target.variant.default
            or number == str(target.scenario.number) and (
                variant in ("all", target.variant.name) if ":" in name else target.variant.default)
        ]
        if not found:
            valid = ", ".join(["all", *(target.name for target in every)])
            raise RunStopped(f"no scenario is called {name}. The names are: {valid}")
        chosen.update(found)
    numbers = {target.scenario.number for target in every if target.name in chosen}
    related = [target for target in every if target.scenario.number in numbers]
    return ([target for target in related if target.name in chosen],
            [target for target in related if target.name not in chosen])


def _run(args: argparse.Namespace) -> int:
    if args.repeat < 1:
        raise RunStopped("--repeat needs 1 or more")
    selected, others = _targets(args.targets)
    validate(SCENARIOS)
    _runner.check_caps(selected)
    # A run's record couldn't hold another one, so its results would be lost.
    if not _record.can_hold("model", args.model):
        raise RunStopped("--model needs a full name: claude- and then small letters, digits, and hyphens, "
                         "up to 64 characters in all")
    if not _record.can_hold("effort", args.effort):
        raise RunStopped(f"--effort needs one of: {', '.join(_record.EFFORTS)}")
    for program, why in _PROGRAMS.items():
        if shutil.which(program) is None:
            raise RunStopped(f"{program} isn't installed. {why}")
    problem = _runner.cannot_start()
    if args.start:
        if problem:
            raise RunStopped(problem)
        _storage.open_root()
    commit = _runner.resolve(args.rev)
    work, before = Path(tempfile.mkdtemp(prefix="live-scenarios-")), tempfile.tempdir
    cleanup = _runner.Cleanup(work)
    try:
        # A check unpacks archives into temporary folders, and nothing would
        # delete one that's anywhere else after a kill.
        (work / "tmp").mkdir()
        tempfile.tempdir = str(work / "tmp")
        tested = _runner.install(commit, work / "wfctl")
        # A plan needs one of each, and only a started run needs the others.
        ready, cannot = _runner.prepare(selected, tested, work / "attempts", args.repeat if args.start else 1)
        _say(_plan(selected, others, ready, cannot, commit, args, [f"This run can't start: {problem}"] if problem else []))
        if not args.start:
            return 0
        _runner.grant(ready, tested)
        run = _start(selected, others, ready, cannot, commit, args)
        with _storage.held(run.folder):
            recorded = _runner.run(ready, run, _runner.Settings(args.model, args.effort), _say)
    finally:
        tempfile.tempdir = before
        cleanup.finish()
    results = _results.judge_run(run)
    _summarize(run, new=True)
    _say("\n".join(_results.report_end(run, results)))
    _say(f"Results: {run.folder}")
    _send()
    return _results.exit_code(results) if recorded else 2


def _send() -> None:
    """Whether a record could be sent never changes the exit code."""
    for line in _storage.send():
        _say(line)


def _say(text: str) -> None:
    """Shown at once, since a run takes minutes and goes on in the background."""
    print(text, flush=True)


def _start(
    selected: Sequence[Target], others: Sequence[Target], ready: Sequence[Prepared], cannot: Mapping[str, str],
    commit: str, args: argparse.Namespace,
) -> SavedRun:
    summary = summary_path()
    plan = {
        "commit": commit, "model": args.model, "effort": args.effort,
        "summary": str(summary) if summary else None,
        "planned": [
            {"scenario": target.scenario.number, "variant": target.variant.name, "attempt": attempt}
            for target in selected for attempt in range(1, args.repeat + 1)
        ],
        "not_selected": [target.name for target in others], "cannot_run": dict(cannot),
    }
    version = _runner.agent_version(ready[0].repository) if ready else None
    try:
        record = _record.new(plan, _runner.resolve("HEAD"), version)
    except _record.RecordRefused as refused:
        raise RunStopped(f"this run can't be recorded: {refused}") from refused
    return _storage.create(_runner.run_name(commit), plan, record)


def _plan(
    selected: Sequence[Target], others: Sequence[Target], ready: Sequence[Prepared],
    cannot: Mapping[str, str], commit: str, args: argparse.Namespace, notes: Sequence[str],
) -> str:
    """What the maintainer says yes to, so it names everything a run costs."""
    lines = [
        "The plan for this run. Nothing starts without --start.", "",
        f"wfctl commit: {commit}", f"Model: {args.model}, {args.effort} effort",
    ]
    sessions, cap, last = 0, 0.0, None
    first = {one.target.name: one for one in ready if one.attempt == 1}
    for target in selected:
        scenario, variant = target.scenario, target.variant
        if scenario.number != last:
            lines += ["", f"Scenario {scenario.number}: {scenario.title}"]
            last = scenario.number
        one = first.get(target.name)
        if one is None or one.invalid:
            why = f"{_results.INVALID['setup']}: {one.invalid}" if one else cannot[target.folder]
            lines.append(f"  {variant.name}: won't run: {why}")
            continue
        caps = [session.cap or 0 for session in variant.sessions]
        each = " each" if args.repeat > 1 else ""
        lines.append(
            f"  {variant.name}: {_count(args.repeat, 'attempt')}, {_count(len(caps), 'session')}{each}, "
            f"capped at {', '.join(f'${cap:.2f}' for cap in caps)}"
        )
        matching = _results.matching_attempts(results_root(), {
            "wfctl_commit": commit, "model": args.model, "effort": args.effort, **_runner.identity(one),
        })
        if matching:
            lines.append(f"    {_count(matching, 'saved attempt')} already match{'es' if matching == 1 else ''}")
        sessions += len(caps) * args.repeat
        cap += sum(caps) * args.repeat
    lines += [
        "", f"Sessions: {sessions}",
        f"Total cap: ${cap:.2f}, approximate, since a session can finish the request that crosses its cap",
        f"Variants not selected: {', '.join(target.name for target in others) or 'none'}",
        *_storage.destinations(), *notes,
    ]
    edited = _runner.uncommitted_edits()
    if edited:
        lines.append(
            f"Warning: wfctl/ has uncommitted edits, and this run won't test them: {', '.join(edited)}"
        )
    return "\n".join(lines)


def _count(number: int, what: str) -> str:
    return f"{number} {what}{'' if number == 1 else 's'}"


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        match args.command:
            case "report":
                return _report(args.run)
            case "recheck":
                return _recheck(args.run)
            case "compare":
                return _compare(args.runs)
            case "recommend":
                return _recommend(args)
            case _:
                return _run(args)
    except (RunStopped, AttemptError, _storage.NotKept) as stopped:
        print(stopped, file=sys.stderr)
        return 2
