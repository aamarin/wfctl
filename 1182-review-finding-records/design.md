# Review rounds record their findings

Contexts: evidence-and-derivation, design-method

## Problem Statement

After each plan review and testing review round, the spec folder shows what was raised, what was decided, and what nobody decided. Someone measuring review yield counts findings across rounds without reading transcripts.

## Who it's for

The maintainer, who decides whether reviews are worth what they cost (#1038), and the agent revising a plan, who needs to see which findings still have no decision. The basis is the issue's Goal and Context.

## Behavior

After a round, the agent runs `wfctl review findings --report plan-review --file table.json` (or `--report testing-review`). The table lists the findings it decided. An empty list is valid.

```
✓ recorded 8 findings for plan-review round 002, 3 undecided
  <spec folder>/findings/plan-review/002.json
```

The states a reader can meet:

| State | What it shows |
| --- | --- |
| Round recorded, every finding decided | Dispositions counted, 0 undecided |
| Round recorded, some left out of the table | Those findings read as undecided |
| Same report recorded again | The same file is updated, and decisions the new table doesn't mention are kept |
| Re-review carries a finding with no new decision | The new round links to the earlier one and reads it as undecided |
| Round never recorded | `wfctl measure` reads it as unavailable, never 0 |
| Report missing, or its review didn't run | The command refuses and writes nothing |
| Report heading wfctl can't read as one finding | The command refuses and names the line |
| Open MAJOR with no decision, including when the plan review is `done` | `wfctl status` shows `plan findings decided ○` and holds nothing |

A finding the reviewer marked `fixed` keeps that status. If nobody recorded a disposition for it, the record leaves the disposition out, and the status line doesn't count it, since the line reads open findings only.

## Recommended Direction

Extend `wfctl review findings`, `wfctl/evidence/_findings.py`, and the measure reader, rather than adding a second recorder. wfctl builds each round's entries from the report, and the agent supplies only its decisions.

Variations set aside:

1. A separate `wfctl plan findings` command. It would do the same job as `review findings` under another name.
2. Recording automatically when `wfctl status` sees a new report. Status reads would then write files, which no status read does today.
3. Recording as part of the scan file. The scan is prose an agent writes, and the issue asks for the existing record shape.

## Boundaries and Ownership

`finding-records-beside-reports` already sets these, and this change moves none of them:

- The agent decides each disposition. wfctl can't, since that takes reading the plan.
- wfctl lists which findings exist, from the report. The agent shouldn't, since the finding it skipped is the one to catch.
- wfctl checks that a plan fix names the plan's current hash and not the reviewed one. It doesn't judge whether the fix is right.

## Level 3: checked and assumed

Checked:

- Report headings follow one format in 69 plan reviews and 19 testing reviews, with one exception that covers a range of IDs.
- `facts` is display only. No gate reads it.
- `/plan-review` matches the pass's annotation, so the warning can't go there.
- A custom review group may be named `testing-review`, so a round's measurement key is the report's file name, which no group can have.

Assumed:

- The agent records a round before the next one overwrites the report.

## Key Assumptions to Validate

- [ ] An agent following the installed `plan-review` command records the round. Test with the walkthrough in criterion 6.
- [ ] #1195's rewrite of the revise section leaves one place to add the recording step. Test by rebasing after it merges.

## MVP Scope

1. `wfctl review findings --report`, the two report readers, and the round files.
2. The plan hash as evidence for a plan fix.
3. `wfctl measure` reading round files with the existing reader.
4. The `plan findings decided` line in `wfctl status`.
5. The recording step in the plan review and testing review instructions.

## Not Doing (and Why)

- Holding the pipeline on an undecided finding. #100 owns it.
- Rules for which decisions carry over, or which findings must be decided. #1039 owns them.
- PR comments. The issue leaves them out.
- Attributing testing review corrections. #1189 owns it.
- A new place for security findings. #1175 owns it, and the existing withholding rule applies until then.

## Open Questions

- The maintainer decides the record's name and location. The proposal is `findings/<review>/<round>.json` in the spec folder, and the PR body asks.

## Software design decisions

- docs/architecture/design/1182-round-records-follow-report.md — wfctl builds each round's record from its report, and an undecided finding needs no entry from the agent
- docs/architecture/design/1182-undecided-findings-readiness-line.md — status shows undecided MAJOR findings as a readiness line that holds nothing

The design-method context makes no structural choice, and its claim says so.
