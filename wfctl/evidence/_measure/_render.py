"""`measurement.md` and the compact lines, generated from the summary.

Both hold figures, names of branches and models, and verdicts. Neither holds
message text, a command, a path from a log, or a credential.
"""
from __future__ import annotations

UNCERTAIN = "Uncertain: it holds events or review runs that may belong to another branch."


def render(summary: dict) -> str:
    """The report for a person: why each verification ran, what it
    accomplished, and what it cost."""
    reviews, values, outcome = summary["reviews"], summary["values"], summary["outcome"]
    out = [f"# Measurement: {summary['branch']}", ""]
    # First, since the report is pushed and its reader never sees the command's output.
    out += [UNCERTAIN, ""] if summary["uncertain"] else []
    out += [_left_out(summary["inherited"]), ""] if any((summary.get("inherited") or {}).values()) else []
    ownership = summary.get("ownership") or {}
    out += [_unknown_ownership(ownership), ""] if _doubtful(ownership) else []
    out += ["## Why each verification ran", ""]
    out += _table(("Run", "Reason", "What made it due"),
                  [(_name(r), _shown(r["reason"]), _shown(r["due"])) for r in reviews], "No review ran.")
    out += ["", "## What it accomplished", ""]
    out += _table(("Run", "Findings", "Caused by earlier fixes", "Ended"),
                  [(_name(r), _findings(r["findings"]), _shown(r["from_fixes"]), _shown(r["ended"]))
                   for r in reviews], "No review ran.")
    out += (_shared_rounds(summary.get("rounds") or []) if ownership.get("shared")
            else _rounds(reviews))
    out += ["", f"- Verify runs: {len(outcome['verify'])}, of which "
                f"{sum(1 for v in outcome['verify'] if v['exit'] == 0)} passed",
            f"- Sign-offs: {len(outcome['sign_offs'])}",
            f"- PR: {_shown(outcome['pr']['value'])}",
            ""]
    if outcome["authorizations"]:
        out += ["### More review", ""]
        out += _table(("Approved", "Delivery", "Rounds added", "Reason", "How"),
                      [(a["ts"], _shown(a["delivery"]), _shown(a["added"] or "opened"),
                        _cell(a["reason"]), _shown(a["approved"]))
                       for a in outcome["authorizations"]], "")
        out += [""]
    out += ["## What it cost", ""]
    if reviews:
        out += _table(("Run", "Output tokens", "Elapsed"),
                      [(_name(r), _tokens(r["tokens"]), _duration(r["seconds"]["value"]))
                       for r in reviews], "")
        out += [""]
    out += _table(("Figure", "Value", "How far to trust it"),
                  [(name, _shown(v["value"]), v["availability"]) for name, v in values.items()
                   if v["value"] is not None], "Nothing was measured.")
    stages = summary["breakdowns"]["stage"]
    out += ["", *_table(("Stage", "Calls", "Output tokens", "Recorded", "Inferred", "Seconds"),
                        [(name, row["calls"], row["output"], *_basis(row), row["seconds"])
                         for name, row in stages.items()],
                        "No calls were counted.")]
    reasons = (stages.get("unattributed") or {}).get("reasons") or {}
    usage = values["calls"]
    out += ["", f"- Attributed: {_attributed(summary['attribution'], detail=True)}",
            "- Unattributed: " + (", ".join(f"{name} {part['output']:,}"
                                            for name, part in reasons.items()) or "none"),
            f"- Usage collection: {usage['availability']}"
            + (f" ({usage['reason']})" if usage.get("reason") else "")]
    positions = summary["breakdowns"]["position"]
    out += ["", *_table(("Position", "Calls", "Output tokens", "Seconds"),
                        [(name, row["calls"], row["output"], row["seconds"])
                         for name, row in positions.items()], "No calls were counted.")]
    out += ["", "A recorded stage comes from a record that names the call, such as a review "
                "report. An inferred one comes from a rule reading flags and timing. Position is "
                "the pipeline step, and stage is what the call was doing. Waiting time includes "
                "reading, so it's an upper bound on the person's effort.", "", "## Unavailable", ""]
    out += [f"- {gap['name']}: {gap['reason']}" for gap in summary["unavailable"]] or ["- none"]
    return "\n".join([*out, ""])


def _rounds(reviews: list[dict]) -> list[str]:
    """What was decided about each plan and testing review's findings. A round
    nobody recorded shows as unavailable, and a branch with no recorded round
    shows no table."""
    passes = [(r["name"], r["dispositions"]) for r in reviews if r["type"] in ("plan", "testing")]
    if not any("round" in found for _, found in passes):
        return []
    rows = []
    for name, found in passes:
        counts = [_shown(found.get(key)) for key in ("raised", "repeated", "fixed", "undecided")]
        rows.append((name, *counts, _findings(found["by_disposition"]) if "round" in found
                     else found["reason"]))
    return ["", "## Review rounds", "",
            *_table(("Round", "Raised", "Repeated", "Fixed", "Undecided", "Decisions"), rows, "")]


def _shared_rounds(rounds: list[dict]) -> list[str]:
    """Every round in a shared spec folder, from its own entry, since only time
    would place it beside a pass. A round nothing ties to the branch says so."""
    if not rounds:
        return []
    rows = []
    for found in rounds:
        name = f"{found['review']} {found['round']}"
        if found["ownership"].get("mark") != "confirmed":
            name += " (unknown ownership)"
        counts = [_shown(found.get(key)) for key in ("raised", "repeated", "fixed", "undecided")]
        if found.get("unknown_fixed"):
            # A fix the branch's rounds can't show it made, which a bare count would claim.
            counts[2] += f" (+{found['unknown_fixed']} unknown)"
        decisions = (_findings(found["by_disposition"]) if found["availability"] == "measured"
                     else found["reason"])
        if found.get("unknown_decisions"):
            # A decision no save of the branch's wrote, which a bare list would claim.
            decisions += f" (+{found['unknown_decisions']} unknown)"
        rows.append((name, *counts, decisions))
    return ["", "## Review rounds", "",
            *_table(("Round", "Raised", "Repeated", "Fixed", "Undecided", "Decisions"), rows, "")]


def _name(review: dict) -> str:
    """A review's name, marked when nothing ties it or its results to the branch."""
    ownership = review.get("ownership") or {}
    if (ownership.get("review") or {}).get("mark", "confirmed") != "confirmed":
        return f"{review['name']} (unknown ownership)"
    if (ownership.get("results") or {}).get("mark", "confirmed") != "confirmed":
        return f"{review['name']} (results unknown)"
    return review["name"]


def _doubtful(ownership: dict) -> bool:
    return any((ownership.get("unknown") or {}).values())


def _unknown_ownership(ownership: dict) -> str:
    """What the confirmed figures leave out, and the totals counting it. With
    no review confirmed, a 0 would read as a branch that ran none, so the line
    gives the ranges instead of the confirmed figures."""
    confirmed, unknown, reach = ownership["confirmed"], ownership["unknown"], ownership["range"]
    if not unknown["reviews"]:
        # Every review is the branch's, so its review total is known, and only
        # the findings of the unknown rounds are in doubt.
        one = unknown["rounds"] == 1
        line = (f"Unknown ownership: {unknown['rounds']} {'round' if one else 'rounds'} in the shared "
                f"spec folder {'has' if one else 'have'} no evidence tying {'it' if one else 'them'} to "
                f"this branch, and the confirmed figures leave {'it' if one else 'them'} out.")
        if reach["findings"][1] != confirmed["findings"]:
            line += (f" Counting {'it' if one else 'them'}, findings would be {reach['findings'][1]} "
                     f"instead of {confirmed['findings']}.")
        return line
    held = f"{unknown['reviews']} review {'pass' if unknown['reviews'] == 1 else 'passes'}"
    if unknown["rounds"]:
        held += f" and {unknown['rounds']} {'round' if unknown['rounds'] == 1 else 'rounds'}"
    # One pass alone takes the singular. A round beside it makes two things.
    one = unknown["reviews"] == 1 and not unknown["rounds"]
    has, them, their = ("has", "it", "Its") if one else ("have", "them", "Their")
    # After "It is between", "Its" would read as the review total's.
    theirs = "That pass's" if one else "Their"
    if not confirmed["reviews"]:
        between = f"It is between {reach['reviews'][0]} and {reach['reviews'][1]} reviews"
        # A findings range the unknown reviews don't widen would read as a difference.
        if reach["findings"][1] != confirmed["findings"]:
            between += f", and findings are between {reach['findings'][0]} and {reach['findings'][1]}"
        return (f"Unknown ownership: none of the {held} in the shared spec folder can be tied to this "
                f"branch, so the records can't establish its review total. {between}. {theirs} token use "
                "is unknown.")
    counting = f"reviews would be {reach['reviews'][1]} instead of {confirmed['reviews']}"
    # A figure the unknown reviews don't change would read as a difference.
    if reach["findings"][1] != confirmed["findings"]:
        counting += f", and findings {reach['findings'][1]} instead of {confirmed['findings']}"
    return (f"Unknown ownership: {held} in the shared spec folder {has} no evidence tying {them} to "
            f"this branch, and the confirmed figures leave {them} out. Counting {them}, {counting}. "
            f"{their} token use is unknown.")


def _review_count(ownership: dict, total: int) -> str:
    """The review count `wfctl measure` prints. With every review the branch's
    and only rounds in doubt, "0 unknown" would read as nothing in doubt, so
    the line names the rounds instead."""
    if not _doubtful(ownership):
        return f"reviews {total}"
    unknown = ownership["unknown"]
    if not unknown["reviews"]:
        one = unknown["rounds"] == 1
        return (f"reviews {ownership['confirmed']['reviews']}, {unknown['rounds']} "
                f"{'round' if one else 'rounds'} of unknown ownership")
    return f"reviews {ownership['confirmed']['reviews']} confirmed, {unknown['reviews']} unknown"


def compact(summary: dict, folder: str) -> str:
    """The lines `wfctl measure` prints."""
    values = summary["values"]
    intervals = summary["intervals"]
    open_note = ", open" if any(i["end"] is None for i in intervals) else ""
    plural = "interval" if len(intervals) == 1 else "intervals"
    groups: dict[str, int] = {}
    for review in summary["reviews"]:
        groups[review["group"]] = groups.get(review["group"], 0) + 1
    counted = ", ".join(f"{name} {n}" for name, n in sorted(groups.items()))
    fixes = [r["from_fixes"] for r in summary["reviews"] if isinstance(r["from_fixes"], int)]
    gaps = ", ".join(g["name"] for g in summary["unavailable"])
    ownership = summary.get("ownership") or {}
    reviews = _review_count(ownership, len(summary["reviews"]))
    return "\n".join([
        f"✓ measured {summary['branch']} ({len(intervals)} {plural}{open_note})",
        f"  tokens out {_shown(values['tokens.output']['value'])} · "
        f"agent time {_duration(values['agent_time']['value'])} · "
        f"effort {_duration(values['agent_effort']['value'])} · "
        f"waiting {_duration(values['waiting_time']['value'])}",
        f"  {reviews}" + (f" ({counted})" if counted else "")
        + f" · from earlier fixes: {sum(fixes) if fixes else 'unavailable'}",
        "  " + ("attribution: no calls" if not sum(summary["attribution"]["calls"].values())
                else f"attributed {_attributed(summary['attribution'], detail=False)}"),
        f"  unavailable {len(summary['unavailable'])}: {gaps}",
        f"  {folder}/measurement.md",
        *([UNCERTAIN] if summary["uncertain"] else []),
    ])


def _left_out(inherited: dict) -> str:
    passes, rounds = inherited["passes"], inherited["rounds"]
    return (f"Left out: {passes} review {'pass' if passes == 1 else 'passes'} and {rounds} "
            f"{'round' if rounds == 1 else 'rounds'} recorded in the shared spec folder "
            "before this branch's first record.")


def _tokens(tokens: dict) -> str:
    """A pass whose reviewer agent also wrote an earlier one names that pass,
    which holds the agent's tokens."""
    return f"counted in {tokens['counted_in']}" if tokens.get("counted_in") else _shown(tokens["value"])


def _basis(row: dict) -> tuple[object, object]:
    """A stage row's recorded and inferred output tokens. The unattributed row
    has neither, and shows a dash rather than a 0 that reads as measured."""
    if "basis" not in row:
        return ("—", "—")
    return tuple(row["basis"].get(name, {}).get("output", 0) for name in ("recorded", "inferred"))


def _attributed(attribution: dict, *, detail: bool) -> str:
    output = attribution["output"]
    total = sum(output.values())
    if not sum(attribution["calls"].values()):
        return "no calls"

    def share(amount: int) -> int:
        return round(100 * amount / total) if total else 0

    known = share(output["recorded"] + output["inferred"])
    if detail:
        return (f"{known}% of output tokens ({share(output['recorded'])}% recorded, "
                f"{share(output['inferred'])}% inferred)")
    return f"{known}% of output tokens ({share(output['recorded'])}% recorded)"


def _table(headings: tuple[str, ...], rows: list[tuple], empty: str) -> list[str]:
    if not rows:
        return [empty]
    lines = ["| " + " | ".join(headings) + " |", "|" + " --- |" * len(headings)]
    return lines + ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]


def _cell(text: object) -> str:
    """Typed text on one line, with each `|` escaped so it can't end the cell."""
    return " ".join(str(text or "").split()).replace("|", "\\|")


def _shown(amount: object) -> str:
    if amount is None:
        return "unavailable"
    # A field the branch's records can't tie to it holds why, not a value.
    if isinstance(amount, dict) and amount.get("availability") == "unavailable":
        return "unknown"
    return f"{amount:,}" if isinstance(amount, int) else str(amount)


def _findings(counts: dict | str) -> str:
    if isinstance(counts, str):
        return counts
    if counts.get("availability") == "unavailable":
        return "unknown"
    return ", ".join(f"{n} {severity}" for severity, n in counts.items() if n) or "none"


def _duration(seconds: int | None) -> str:
    if seconds is None:
        return "unavailable"
    hours, rest = divmod(int(seconds), 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}h {minutes:02d}m" if hours else f"{minutes}m {secs:02d}s"
