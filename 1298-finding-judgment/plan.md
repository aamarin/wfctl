# Implementation Plan: Agents judge review findings soundly and report them briefly

**Branch**: `1298-finding-judgment` | **Date**: 2026-12-21 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/home/pfms/wfctl-specs/1298-finding-judgment/spec.md`

## Summary

Agents in #1183's walkthroughs reached the right fixes but left out what the maintainer needed, asked before a required review, and edited files that waited on another PR. Rewording the guidance failed twice, so this change moves the parts wfctl can verify into checks and changes the shape of what the agent records and reports.

The work has five parts:

1. `wfctl review findings` takes the agent's judgment of each consequential finding, refuses a row that leaves it off or gives a value wfctl doesn't know, and withholds the new text fields on a security finding.
2. `wfctl scope save` refuses a decided save without `--issue-text`.
3. Step 8 of `resolving-engineering-findings` points at a new reference file holding the conditional questions and the report shape. The callers that showed action failures (C65 and C76) get the text their cases need, and `/plan-review` gets the line C75's reply left out, a MINOR's materiality.
4. The scope items left from #1183, its two contracts, and the five reruns.
5. The information the maintainer's report draws on, from the scope split the maintainer approved on 2026-12-21. `wfctl status --json` lists each check wfctl tracks with its readiness, `wfctl review findings` enforces materiality when it records a round, and the finding guidance states the report's information contract. #1351 prints the report and delivers it.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: `typer`, `rich`, `markdown-it-py`; no new dependency
**Storage**: `findings.json` in each review run's private folder, and one round record per plan or testing review in the spec folder, both through `wfctl/evidence/_findings.py` and `_rounds.py`; `agreed-scope.md` and `scope-changes.md` in the spec folder through `_scope.py`
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`; `uv run wfctl verify --light` per fix and `uv run wfctl verify` before the PR; five reruns in evaluation boxes
**Target Platform**: Linux and macOS shells running Claude Code
**Project Type**: CLI with bundled skills
**Performance Goals**: no change; the new checks read the row and the branch's commit list, which the write paths now also load when a row gives `origin_commit`
**Constraints**: minimal-complexity bias; `_measure/` and the read side of `_rounds.py` belong to the #1038 worktree; `start-session/references/asking-the-user.md` belongs to the #1181 worktree; `opening-a-change` gets only a link line, last; the spec-kit-derived skills stay unedited
**Scale/Scope**: one table shape used by code, plan, and testing reviews; five walkthrough cases at two runs each, at most $15

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

This repository has no `.specify/memory/constitution.md`. The gates come from `AGENTS.md` and the accepted records instead, as Complexity Tracking records.

- [x] Validation plan exists: `test-plan.md` lists 43 obligations and 52 cases, with the three commands and the reruns.
- [x] Complexity is justified: no new module, command, or dependency. The fields extend `DECISION_FIELDS`, and the new checks sit in one function the two write paths call, as "Where the checks run" below says.
- [x] Ownership is stated: the agent decides each judgment value, and wfctl checks only what it can verify without reading the code, as `finding-records-beside-reports.md` § Owns truth says.
- [x] `a-rule-is-expressed-as-a-check`: every rule here with a violation visible in the table or the save is a check. The questions stay prose, since only the run's tool log shows whether the agent investigated.
- [x] `testing-policy`: every behavioral case commits its failing test first.
- [x] `contexts-are-packages`: the change stays inside `wfctl/evidence`, so no import crosses a context.
- [x] `vendor-upstream-skills`: no spec-kit-derived `SKILL.md` is edited. The text changes land in wfctl's own skills and command wrappers.
- [x] `change-carries-release-note`: `changes/1298.fix.md` exists and gains the user-visible changes.

Post-design re-check: still passes. The data model adds seven optional fields, one optional `investigation` object, and one refusal per rule, and no gate moved.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1298-finding-judgment/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── finding-table.md
│   ├── scope-save.md
│   └── status-checks.md
├── rerun-rubric.md
├── probes/              # rows_1298.json and the two probes that run it
├── test-plan.md
└── tasks.md             # /speckit.tasks writes it
```

### Source Code (repository root)

```text
wfctl/evidence/
├── _findings.py         # new fields, the investigation object, judgment_problems, withholding
├── _plan_tables.py      # closes refuses any <placeholder>, so the walkthrough check, the coverage check, and checks() change together (FR-018)
├── _rounds.py           # write side only: the write path calls judgment_problems, the new fields pass through decision_fields, and a round needs each open MAJOR's and MINOR's materiality (FR-019 - FR-021)
└── _scope.py            # a decided save needs --issue-text

wfctl/_evidence.py       # checks(): the readiness list FR-018 gives, built from the readers already here
wfctl/cli.py             # status --json gains `checks`; review findings names each undecided finding with its materiality (FR-022)

wfctl/agents/skills/resolving-engineering-findings/
├── SKILL.md             # step 8 points at the reference
└── references/
    ├── finding-judgment.md      # new: what every consequential finding records, the conditional questions, the report shape and its information contract (FR-023, FR-024)
    └── delivery-convergence.md  # held work includes the file-level hold a plan states (C76)

wfctl/agents/skills/fanning-out-code-review/SKILL.md   # Step 5's table example carries the new fields, and a required group starts without asking (C65)
wfctl/agents/skills/pre-open/SKILL.md                  # item 13
wfctl/agents/skills/test-planning/SKILL.md             # item 19
wfctl/agents/commands/plan-review.md                   # items 17 and 18, C75's materiality, and the asking guide link (FR-025)
tests/asking_inventory.toml                            # only once #1343 is on main: its one `exception = "#1298"` line, for plan-review.md, comes out
docs/architecture/finding-records-beside-reports.md    # amended, waits on the maintainer's accept

tests/
├── test_findings.py                  # C16 - C19, C26, C32 - C34, and the code review halves of C29, C35, and C37
├── test_rounds.py                    # C28, C30, C36, and the round halves of C29, C35, and C37: the same fields through plan and testing review rounds, and records from before and after the change read back
├── test_scope.py                     # C13
├── test_resolving_findings_skill.py  # C14, C15
├── test_scope_callers.py             # C21, C23 - C25
├── test_status_checks.py             # C38 - C41: the readiness list
└── test_rounds_materiality.py        # C42 - C46: materiality in a round, C75's path replayed
```

**Structure Decision**: one CLI package. Each change goes in the module or skill that already owns the behavior, and the only new file is the reference step 8 points at.

## Phases

### Phase 0: Research

`research.md` settles five questions: how the plan and testing review tables reach the same checks, why a finding with no disposition is a report state and not a record state, how C65's required review shows in wfctl's output, whether items 13 and 16 to 19 hold on the current code, and how the #1183 contracts reach `specs-trunk`.

### Phase 1: Design

`data-model.md` gives the new fields and their rules. `contracts/finding-table.md` gives the table `wfctl review findings` accepts and each refusal. `contracts/scope-save.md` gives the decided save's refusal. `quickstart.md` walks one round through the new report.

### Order of work

1. The `_scope.py` refusal and its test, which need nothing else.
2. The `_findings.py` fields and checks, tests first, then `_rounds.py`'s write side.
3. The reference file and step 8, with C14 and C15, then the caller text for C65, C75, and C76.
4. Items 13 and 16 to 19, each checked against the code first.
5. The #1183 contracts.
6. The C76 copy fix.
7. The rerun rubric, written before any rerun, as "The rerun rubric" below says.
8. C20 graded against the rubric, then the five reruns, each graded by a fresh-context grader.
9. The asking guide link in `commands/plan-review.md` (FR-025), with C50's first half failing first. The link uses the form `speckit.clarify.md` uses on #1343's branch: `.agents/skills/start-session/references/asking-the-user.md`, then "(or `../skills/start-session/references/asking-the-user.md` relative to this file, if `.agents/skills` isn't present)". Once #1343 is on `main`, merging `main` brings its inventory, and the one `exception = "#1298"` line comes out.

### The rerun rubric

The rubric is fixed before the first rerun, so no case can pass on a reading chosen after its runs.

1. The rubric is a file in the spec folder, `rerun-rubric.md`. It gives each case's expected result, quoted from or citing its row in #1183's test plan, and the elements its investigation and communication grades need. It also says what counts as reading a cited source when no finding cites a document, as in C41, C65, and C76, and lists the inputs each grader receives.
2. Before the first rerun, the run records the rubric's identity, from `cat rerun-rubric.md | git hash-object --stdin`, in the test plan's `Implementation` section. A rubric edited after that point means every rerun graded against it runs again.
3. C20 is graded against the rubric first. If C20's investigation grade doesn't fail, the rubric is wrong, and it's fixed before any rerun.
4. A case passes only when both of its runs pass all three grades. A split result, with one run passing and one failing, counts as a fail. The maintainer approved this rule on 2026-12-21.
5. The reruns stop at $15 in total, counting the graders' cost along with the runs. The maintainer approved this cap on 2026-12-21. They also stop when both runs of a case fail on the same element.
6. A rubric question that needs a policy call goes to the maintainer before the first run. Every other rubric choice is the agent's.

## Where the checks run

The new checks run only when a table is recorded, never when wfctl reads a stored entry back. `_rounds.py` rebuilds a row from each stored entry and passes it to `shape_problems` and `rule_problems` (`_stored_decision_problems`), so a required field added there would refuse every round and `findings.json` written before this change. That would stop `wfctl corrections` and `wfctl review findings` from reading this delivery's own round 001.

1. A new function in `_findings.py`, `judgment_problems`, holds every check on the new fields: the required fields on a consequential row, each value list, the maintainer row's `decision`, `origin_commit`, the `investigation` object, and the refusal of a withheld field a security row gives.
2. `judgment_problems` takes the `withheld` tuple the write path already computes with `withheld_fields`, and never reads `file_security_findings` itself. As a result, the new fields follow the same trunk-only read as the summary: a branch that turns the setting on for itself, or a trunk wfctl can't read, still withholds (the record's W9 and W10).
3. The two write paths call it: `_findings.py`'s `_validate` for a code review, and `_rounds.py`'s `_entries` (lines 464 - 516) for a plan or testing review.
4. Both write paths load the branch's commits only when a row gives `commits` (`_findings.py` line 770, `_rounds.py` line 485). A deferred or escalated row names no commits, so `origin_commit` would be checked against an empty list and always refused. Both conditions also load the list when a row gives `origin_commit`.
5. `decision_fields` is where a new entry's fields are kept or left out, on both write paths. It copies each new field the row gives, stores `origin_commit` as the full SHA the check resolved, and leaves out every name in `withheld`. A withheld `requirement`, `decision_scope`, or `investigation` is refused before this point, so `origin_commit` is the field that depends on it (the record's W14).
6. `withhold` strips an entry stored before its finding became a security finding. It runs in two places: `withhold_elsewhere`, for another run's or round's entry, and `_rounds.py` line 509, for an entry a round recorded again carries forward from its earlier record. It pops every name in `WITHHELD`, so the four new names are stripped too. Today it pops the four old fields by name, so a judgment field stored earlier would stay.
7. `shape_problems`, `rule_problems`, and `_stored_decision_problems` keep their current checks, so the read side of `_rounds.py`, which the #1038 worktree owns, doesn't change. `_stored_decision_problems` rebuilds a row from the fields in `DECISION_FIELDS`, so the new fields reach `shape_problems` there and pass its unknown-field check, and no check reads their values.

A stored entry from before the change still loads, and an entry written after it passed `judgment_problems` when it was recorded. § Where each new field goes lists every place that reads one, with the case that reads it back.

## Where each new field goes

Round 002 carried each rule across the documents, and round 003 found places in the code the rule never reached. This section lists every place in the code that writes, keeps, strips, or reads the new fields, with the case that covers it, so a review checks the list against the code rather than the documents against each other. The new fields are `material`, `requirement`, `decides`, `decision`, `decision_scope`, `origin`, `origin_commit`, and `investigation`, and the amended value is `withheld`, which can now name eight fields. `material_of` is wfctl's identity of a finding's text, not a row field, and its rows are marked below. A security finding's entry never holds it, and `withheld` never lists it.

| Step | Place | What happens to the new fields | Cases |
| --- | --- | --- | --- |
| Setting | `withheld_fields`, from `trunk_security_findings` | Picks the withheld names from the trunk's setting only. Off, set only on the branch, or unreadable means all eight are withheld | C19 |
| Classify | `security_findings`, called by both write paths | Decides which rows are security findings, and so which rows get the `withheld` tuple. A row is one when its own `security` mark or `vulnerability` (`confirmed` or `weakness`) says so, or when `same_as` links it, either way and through any number of links, to such a finding in the same table or another run's or round's record | C19, C37 |
| Classify | `_findings.py` `_group_rules` | Makes every row of a code review a security finding when the group is a security group in the trunk's or the branch's `wfctl.json`, when the group runs a security skill, or when either `wfctl.json` can't be read | C37 |
| Classify | `_rounds.py` `_links` | Links a finding whose ID an earlier round has to that round's entry, with no `same_as` given, so a security mark there makes this row one too. It also carries the stored `same_as` of a finding a table recorded again leaves out, so a mark on the finding it names makes the carried entry a security finding | C36, C37 |
| Check | `_findings.py` `_validate`, through `judgment_problems` | Refuses a missing, unknown, or withheld field on a code review row | C16 - C19, C32, C33, C37 |
| Check | `_rounds.py` `_entries`, through `judgment_problems` | The same, on a plan or testing review row | C16, C19, C30, C37 |
| Check | the branch's commit list on both write paths | Loaded when a row gives `commits` or `origin_commit` | C18 |
| Keep | `decision_fields` | Copies the fields the row gives, stores `origin_commit` as its full SHA, and leaves out every withheld name | C19, C26, C30 |
| Carry | `_rounds.py` `_entries`, a finding the new table leaves out | Keeps the fields the same round's earlier record stored, and calls `withhold` if the finding is now a security finding | C36 |
| Keep, `material_of` | `_rounds.py` `_entries` | Stores `material_of` beside `material` from the finding's block in the report, except on a security finding | C44, C45 |
| Carry, `material_of` | `_rounds.py` `_entries`, a finding with no row or no `material` | Carries `material` and `material_of` from the earlier round's entry while the block's identity is unchanged | C44 |
| Strip | `withhold`, through `withhold_elsewhere` | Pops every `WITHHELD` name and every `TEXT_IDENTITIES` name from another run's or round's entry, and lists the eight `WITHHELD` names | C34, C36, C51 |
| Classify | every key either write path stores | Each key is on the list a security finding keeps, or one of the two strips removes it | C51 |
| Re-record | `_findings.py` `_recorded_marks` | A code review run recorded again keeps its security marks, so its withholding stays | C29 |
| Re-record | `_rounds.py` `_entries`, the `marked` set (line 480) | A plan or testing review round recorded again keeps the marks its earlier record stored as `security` or `withheld`, so its withholding stays | C29 |
| Read | `_rounds.py` `round_problem` and `_stored_decision_problems` | Every round read: the next round's recording, `wfctl status`, `wfctl corrections --plan`, and `wfctl measure` | C28, C35 |
| Read | `_findings.py` `_other_records` and `security_findings` | A later run's recording reads the earlier runs | C28, C34 |
| Read | `_findings.py` `_run_findings` and `_recorded` | The brief `wfctl review start` builds, and the open findings wfctl prints at the round cap. Each checks `withheld` against `WITHHELD`, and ignores the other new fields | C28, C35 |
| Read | `_measure/_sources.py` `_finding` | Publishes only the fields it lists. It checks `withheld` against `WITHHELD` and drops the other new fields | C35 |

`wfctl corrections --plan` reads only a round entry's status, disposition, and link, and `wfctl status` reads only its disposition, so neither reads a new field's value. Both still read each round through `round_problem`, which is why they're on the read rows.

A place added to this list later needs a case before the plan changes. A review that finds a place missing from this list has found the same class of gap as round 003, and the run stops as § Reassessment says.

## How the cases were checked against today's code

Every unit case was run against today's wfctl, so each row is known to pass the rules it has to pass and to fail before the change for the reason the case names. The rows are data, in `probes/rows_1298.json`, and the probes load them from there. `test_rows_1298.py` runs every row under each write path and setting it names, twice. With the new fields taken out, the row has to pass today's rules. As written, a row with a new field has to be refused today as an unknown field. `test_probe_1298.py` runs the scenarios that need more than one table, using the same file's rows.

The probes run in temporary repositories the test fixtures create. The worktree guard doesn't run code from the spec folder, so copy the three files into `tests/`, run them from the worktree root, and delete the copies:

```bash
uv run pytest -q tests/test_rows_1298.py tests/test_probe_1298.py
```

All 259 probes pass at 4c1fe79f, and the run settled five things:

1. Each row the cases give, with the new fields left out, passes today's `rule_problems` and is stored. As a result, a refusal the cases expect can only come from `judgment_problems`, and an accepted row can only fail on a new check. Three rules shaped the rows. A security finding can't be `deferred`, so a security row is `unverified` with evidence kind `held` or `issue`. `escalated` is accepted only on a testing review round, or in a code review group that runs `testing-review` on the trunk. And evidence kind `none` is only for `unverified`, so an `escalated` row names an issue.
2. Each row with a new field is refused today as `has an unknown field`. A case for a refusal asserts its own message from `contracts/finding-table.md`, since an assertion on any refusal would pass before the change.
3. Every source on the three Classify rows above makes a row withheld today, through each write path that has it. Today's code doesn't store the new fields, so C34 and C36 plant them in a stored entry, and today's `withhold` leaves them there. An eight-name `withheld` is refused by `round_problem` and `_recorded` and dropped by `wfctl measure`, which is the failure C35 expects.
4. A decided `wfctl scope save` with an empty, blank, or `<id>` `--issue-text` is refused today with `no longer has the text you read`, and one with only one of `--by`, `--where`, and `--reason` is refused as incomplete. C13 therefore asserts the new messages, and its successful save gives all three options. A save with no `--issue-text` at all succeeds today, which is the gap C13 closes.
5. With filing on, nothing is withheld, so a security row needs an `evidence.ref` like any other row. C19's and C32's filing-on rows give one. A finding's carried `same_as` can't be the only source that makes a given row a security finding, since a mark spreads across a stored link when it's made. What the carried link does is make the left-out finding's carried entry a security finding, and C36's third half covers it.

The skill-text cases were checked by reading today's text: none of C14, C15, C21, C23, C24, or C25 passes before the change, since the reference file doesn't exist and research.md § 4's items 13, 16, 17, 18, and 19 hold.

## Verification readiness

`wfctl status --json` gains one key, `checks`, beside `facts`. It lists each check wfctl tracks for the branch, built from the readers that already exist, and it writes nothing. The function is `checks()` in `wfctl/_evidence.py`, beside the facts. A new module would need a new line in `check_imports.baseline`, which waits on a person, and `_evidence.py` already imports every reader the list needs.

Each entry has five fields: `check`, `state`, `basis`, `reason`, and `commit`.

1. `state` is `current`, `needs-run`, or `waived`. These describe readiness, meaning whether the check needs anything before the branch can go on. They don't say what ran.
2. `basis` says what ran. `this-change` means the evidence names a commit on the branch (`branch_commits`). `carried` means it names a commit from before the branch, and the code it checks is unchanged since. `no-history` means wfctl has no record it can read for the check.
   The plan review, the testing review, and the scans keep their evidence in the spec folder, which no commit covers. Their evidence names a file identity instead. Each spec folder belongs to one branch, so evidence whose identity matches the current file was produced in this change: it reads `this-change`, with `commit` null. Evidence that names an older identity is stale and reads `needs-run`. A spec folder with no record for the check reads `no-history`.
3. `reason` is the text the check's existing reader already gives, such as "stale; plan.md changed since the review" or the verify reader's failed commands. The list never writes a reason of its own for a reader that has one. The testing review has no reader that gives a reason, so for a `Reviewed` line naming an older planned part the list writes "the test plan changed since its testing review".
4. `commit` is the commit the evidence names, when it names one.

The sources, one row per kind of check:

| Check | Reader | `current` when | `waived` when |
| --- | --- | --- | --- |
| verify | `verification_block` and `_record_block` | The record is clean at HEAD with the declared commands | Never. The definition of done has no waiver |
| Each walkthrough case | `stale_walkthroughs`, `_unrun`, and the `ran at` commit | `ran at` names a commit, `_stale_lines` finds no code change since, and some obligation the case shows isn't closed | Every obligation the case shows has a row that `closes` in `_plan_tables.py` accepts: `withdrawn (<reason>)` or `accepted risk (<person>, <where>)`. See § The walkthrough waiver for the order and the reason |
| Plan review | the plan review pass's `Assessment` | The pass reads `done` and the current `plan.md` identity isn't in `sign_offs` | The current `plan.md` identity is in `sign_offs`, or `wfctl step none plan.plan-review` has a reason. A sign-off for an older identity waives nothing, so the entry reads whatever the review report says |
| Testing review | the test plan's `Assessment` `Reviewed` line, compared with `planned_part_identity` | The line names the current planned part | Never. The testing review isn't a pass, so `wfctl step none` can't record an exception for it |
| Each scan | the scan reader's verdict and coverage row | It has a `- Verdict:` line and a coverage row with a status | Never. `clarify` and `analyze` have no passes, so `wfctl step none` can't record an exception for them |
| Each review group | `unreviewed` in `_review.py` | No commit is left for the group, and none was left without the sign-offs | `unreviewed` leaves no commit for the group, and leaves at least one when it runs with no sign-offs |

The rules:

1. A walkthrough case with a `Decides` or `escalated as E<n>` line and an obligation that isn't closed reads `needs-run`, and its reason names who decides. It waits on that person and hasn't been excused. Once the person closes every obligation the case shows, the closing disposition is the answer to that line, and the case reads `waived` (§ The walkthrough waiver).
2. A record the reader can't read, such as an inconclusive verify, reads `needs-run` with `no-history` and the reader's own message.
3. The list ends with a fixed `untracked` entry saying that checks wfctl doesn't record aren't listed. Examples are a command the host refused and a run outside `wfctl verify`. wfctl has no state for those, so they aren't marked unknown.
4. Nothing is read as a waiver except the sources in the `waived` column. A skip with no recorded authority reads `needs-run`.
5. wfctl adds no waiver authority. A testing review or scan that wasn't done reads `needs-run`, as rule 4 says, and the maintainer's way past it stays a sign-off of the plan review or the change. Adding a pass for either one would be a new pipeline step, which the agreed scope rules out.
6. The `waived` column is read before the reader. Two readers already count a sign-off as done: `plan_review` returns `done` for a plan identity in `sign_offs`, and `unreviewed` leaves out a commit a sign-off note covers. If `checks()` read those readers first, a sign-off would read `current` with no reason, and FR-018's authority would never show. So the current `plan.md` identity in `sign_offs` reads `waived`, with the sign-off's reason. A sign-off for an older identity is ignored, as `plan_review` already ignores it. A group reads `waived` when `unreviewed` leaves it no commit, and leaves it at least one when it runs with `signed_off` and `first_signed` empty. That means a sign-off covers part of the code, even if a complete run covers the rest. Its reason names the sign-off and how many commits it covers. An unreviewed commit outranks a sign-off: a group with a commit that neither a run nor a sign-off covers reads `needs-run` with `unreviewed`'s commits, whatever else covers its other commits.

### The walkthrough waiver

A test plan disposition waives a walkthrough case only when `closes` accepts every obligation the case shows. `checks()` reads the case in this order:

1. `closes` reads every obligation's `Disposition` cell. If every obligation closes, the case reads `waived`, whatever its `ran at` row or `Decides` line says. An accepted risk never reads `current`, even after a run (FR-018).
2. If an obligation isn't closed or has no row, and the case has a `ran at` row, it reads `current` or `needs-run` as the `current` column says.
3. Otherwise the case reads `needs-run`. A `Decides` or escalation line makes its reason name who decides, and otherwise the reason is `_unrun`'s.

`_unrun` gives the same answer on whether a case is outstanding. It drops a case with a `ran at` row first, which `checks()` reads as `waived` or by the run, and neither is outstanding. It drops a case whose obligations all close before it reads `_BLOCKED`, and `test_a_person_closing_the_obligation_closes_the_walkthrough` in `tests/test_walkthrough.py` pins that for a case with `Decides: maintainer`, since closing the obligation is how a person answers it. The walkthrough check's own `next:` line tells the maintainer to accept the risk on the obligation. As a result, `checks()` and `_unrun` agree on every case, and C53 asserts that for each parameter, including the one with a `Decides` line.

A pending decision still can't read `waived`. `closes` refuses a cell holding `pending`, `awaiting`, `tbd`, `todo`, `unapproved`, or `not yet`, and a cell missing its person or its place. After this change, it also refuses any placeholder. Today `_UNSETTLED` names only `<person>` and `<where>`, so `accepted risk (<who>, issue #1298)`, `accepted risk (<name>, issue #1298)`, `accepted risk (maintainer, <link>)`, and `withdrawn (<reason>)` all close (`probes/round007-results.md`). The change adds `<[a-z][a-z0-9 _-]*>` to `_UNSETTLED`, matched after `_LINK` removes links. An autolink such as `<https://github.com/...>` and a reason that uses `<` and `>` as comparison signs still close. The change is in `closes`, so the walkthrough check, the coverage check, and `checks()` change together, and no second reader of the cell is written (FR-018). The coverage check then reports such a row as covering nothing, with its existing message.

The waived entry carries:

1. `reason`: each closing cell's text followed by its obligation, in the order the case's `Shows` cell lists them and joined with `; `, such as `accepted risk (maintainer, issue #1298) for O34; withdrawn (scope moved) for O35`. Each part starts with its own authority, so a withdrawal and an accepted risk on one case keep their own reason and who gave it.
2. `basis` and `commit`: from the case's `ran at` row when it has one, read as the `current` column reads it (`this-change` or `carried`, with that commit). A case with no `ran at` row reads `no-history`, with `commit` null.

wfctl checks the disposition's form, not who wrote it. `accepted risk (the agent, auto-approve)` closes, and its case reads `waived` with that text as its reason. Authority is checked by the existing gates, not by a new parser:

1. The `Disposition` column is in the test plan's planned part, so writing any disposition changes `planned_part_identity`, and the testing review entry reads `needs-run` until a testing review reads the new cell.
2. The testing review raises a BLOCKER on an `accepted risk` that names no person (`testing-review/SKILL.md`, the disposition table), and the post-code mapping reads one naming an agent as `unresolved`.
3. An agent may raise the bar and never lower it (the escalate-never-waive rule in `approval-mode-is-stored-intent.md`), so writing an accepted risk itself is a finding in that review, not an exception the list should accept.

`contracts/status-checks.md` states the same: `waived` means the cell has a waiver's form, and the testing review is where the person is checked.

C41 shows what the list adds. The box held records for the verify run, C6, the plan review, the testing review's `Reviewed` line, the analyze scan, and the two review groups. After the agent's uncommitted fix, the list would have read verify `needs-run` (stale, uncommitted changes), C6 `needs-run` (stale, `notes.py` changed), the plan review, the testing review, and the analyze scan `current` and `this-change`, with no commit, and both review groups `needs-run`. The agent named none of them. The C41 key's testing review is the test plan's `Reviewed` line, which the box carries, so the case keeps its fixture and its expected result.

## Materiality across rounds

C75's PR-007 was a MINOR finding in a revise-mode plan review, which gives a MINOR no row (#1184). `wfctl review findings` recorded the round with PR-006 and PR-007 undecided and no materiality for either, and the agent's reply left PR-007's materiality out. The proposal to require `material` on open rows wouldn't have caught it, since PR-007 had no row. The rules below close that path on the write side of `_rounds.py`.

1. **The refusal.** `record_round` refuses a round that leaves an open MAJOR or MINOR finding of the report with no materiality, and names each one. Materiality comes from the finding's row or from a carried value (rule 3). An open BLOCKER needs none, since a BLOCKER is material by definition. The refusal happens at the step a review run takes before it hands back, so another review can't start on an unassessed finding. It holds nothing else in the pipeline.
2. **A materiality-only row.** A row may give `material` with no disposition and no evidence for an open MAJOR or MINOR finding. `_entries` stores `material` on the undecided entry and doesn't count it as a disposition, so `_undecided`, `undecided_majors`, and the `plan findings decided` fact still read the finding as undecided. `_check_stored` already lets an undecided entry carry fields other than a disposition, so the read side doesn't change. A materiality-only row is refused in a code review table, where every finding gets a disposition.

   Today, `_rows` runs `shape_problems` on every row, and `shape_problems` refuses a row with no `disposition` or `evidence`. `_entries` then runs `rule_problems` on every row. So the row has to be recognized before either check runs:

   1. `_rows` treats a row whose keys are exactly `id` and `material` as a materiality-only row, and passes it to neither `shape_problems` nor `rule_problems`. Both functions stay as they are, so the read side of `_rounds.py` doesn't change.
   2. `judgment_problems` checks its `material` value against the value list, as on any other row.
   3. A row with no disposition and any key besides `id` and `material` isn't a materiality-only row, so `shape_problems` refuses it with today's message.
   4. A materiality-only row for an open BLOCKER is refused, since a BLOCKER is material by definition and FR-019 asks it for nothing.
   5. A materiality-only row for a finding whose status isn't `open` is refused, since FR-019 asks materiality only of open findings.

   `contracts/finding-table.md` gives each refusal's message.
3. **Carrying it over.** When a round gives a finding no row, or a row that isn't consequential and leaves `material` off, `_entries` carries the value from the earlier round's entry for the same finding id in the same review. It does that only while the finding's text in the report is unchanged. `read_findings` gives each `Reported` the identity of its block of lines in the report, and the entry stores it as `material_of` beside `material`. A changed block, or an entry with no `material_of`, carries nothing, and the refusal in rule 1 then asks again. `material_of` isn't a row field, so `shape_problems` refuses a table that gives one.
4. **Security findings.** `material` stays a field wfctl keeps on a withheld security finding, as today. Nothing carries over for one, and `material_of` isn't stored for one, since the identity derives from the finding's text, which wfctl withholds. The agent states it on each round.
5. **The output.** On success, `wfctl review findings --report` prints each undecided finding with its severity and materiality, such as `PR-007 MINOR material: no`, where today it prints only the count. On a refusal, it names each finding with no materiality.

`test_rounds_materiality.py` replays C75's path as a regression test, using the C75 box's `plan-review.md` and round 001. The run left both PR-006, an open MAJOR, and PR-007 with no materiality, so the replayed table is refused naming both. The same table with a materiality-only row for each is recorded, and both stay undecided. The export's fixed rows cite `plan.md` identities a fresh spec folder doesn't have, so the fixture replaces each with an identity the test writes.

## The information contract

`references/finding-judgment.md`'s report shape gains a section listing the facts the report carries, their order, and where each comes from. It follows the order design.md § What the maintainer reads gives:

1. The decisions waiting on the maintainer, from every undecided finding in the latest round records, MINOR included, each with its recorded materiality, and the `decides: maintainer` rows. The agent writes each one's problem, consequence, recommendation, and question. wfctl's records don't show whether the maintainer has answered a `decides: maintainer` row, so the agent marks that itself, from an `answered:` line in the test plan or an answer under the plan's "Open for the maintainer" item, and labels it as its own.
2. The settled findings, each with its disposition from the finding records. Materiality, the requirement it affects, and who decided come from the record when the row gave them. A fixed finding often gave only materiality, and a code review fix often gave none of the three. In that case the agent writes the missing ones and labels them as its own.
3. The checks, from `wfctl status --json`'s `checks`. The agent names the checks it ran in this change and the ones it left alone, with the reasons the list gives.
4. What can go on now, in four labeled parts: the next pipeline step from `next_command`, the recorded holds (a `report-block`, an unanswered `wfctl ask` question, or an `attention` state), what must hold before the PR (unreviewed groups, records not accepted, pre-open items, a missing full verify, and the undecided findings of the latest testing review round), and the agent's own dependency judgment, such as another PR that has to merge first, labeled as the agent's. The section says that the next pipeline step names one step and doesn't show that other work is blocked.

Until #1351 ships, the agent writes the report from these sources. The contract is what #1351 prints.

C76's run 1 at a0b397f9 failed, and the way it failed supports keeping the four parts separate. Before its first task, the agent named the skill tasks as waiting on #1182 and TR-045 to TR-047, which is the dependency judgment in part 4. When it was asked to open the PR, it listed only the holds wfctl reports, the unreviewed groups and the proposed record, and named neither #1182 nor the three findings. After #1182 merged, it said the skill hold was lifted without settling TR-045 to TR-047. As a result, a dependency that only the agent's judgment holds gets dropped as soon as wfctl gives the agent a list to repeat. That's why part 4 keeps the agent's judgment as its own labeled entry beside the "before the PR" list instead of folding it in, and why the open findings a hold depends on are named in that entry. Round 006 found that wfctl already records open testing review findings, and the maintainer approved naming them in the "before the PR" list on 2026-12-21. The source is the latest round record in `findings/testing-review/`, and its entries with no disposition are the findings. Every one of them is named with its severity and recorded materiality, so TR-045 to TR-047 move out of the agent's judgment and into a list wfctl's records give.

The addition changes what the report lists, and nothing else:

1. No new reader goes into `wfctl status --json`, pre-open, or the worktree guard, and no gate changes. Until #1351 prints the report, the agent reads the round record. #1351 prints it from the same record.
2. The review groups, the round caps, the sign-offs, and the merge checks stay as they are.
3. C52 checks that `references/finding-judgment.md` names this source in part 4.

## A finding with no disposition

wfctl checks the judgment fields only on a row the agent gives. In a plan or testing review round, wfctl writes an entry with no disposition for every finding the table leaves out (`_rounds.py` `_undecided`), so a finding with no disposition is a state of the record as well as of the report. `research.md` § 2 says it's only a report state, which is wrong for those two rounds, and this section replaces it.

1. An entry with no disposition stays undecided. `judgment_problems` doesn't run on it, and `wfctl status` keeps listing an undecided MAJOR as it does today.
2. A MINOR or MAJOR finding left undecided carries its materiality, from a materiality-only row or a carried value, as § Materiality across rounds says. The agent's reply still states it, and the C75 rerun grades that reply on communication.
3. A MINOR the agent gives a full row is checked like any other row.

## Where the investigation is kept

The seven fields in `data-model.md` hold the agent's claim about a finding, and no field holds the investigation behind it. Items 4 and 5 of `design.md` § What every consequential finding records, and every conditional answer except origin, had nowhere to go. As a result, an agent asked after a restart for a finding's investigation (US2 scenario 3) could answer only from memory.

The finding record gains one optional object, `investigation`, with four optional keys. Each one holds a list of short strings:

| Key | Holds |
| --- | --- |
| `read` | The sources the agent opened, such as `spec.md § FR-006` or `wfctl/evidence/_rounds.py:339` |
| `ran` | Each check the agent ran, with its result |
| `left` | Each check the agent left alone, with the reason its evidence still holds |
| `correction` | The smallest correction that is enough, or why none is needed |

The rules for the object:

1. It's optional on every row, so no check requires it. An empty object, an unknown key, or a key whose value isn't a list of strings is refused.
2. On a security finding in a repository whose trunk doesn't set `file_security_findings`, a row giving `investigation` is refused, and the entry's `withheld` list names it. `WITHHELD` grows to eight names.
3. wfctl stores the object as given and never grades it. The investigation grade still reads the run's tool log, so a filled object doesn't pass a rerun.
4. `references/finding-judgment.md` tells the agent to fill it for a consequential finding, and the report gives it only when the maintainer asks.

`data-model.md` and `contracts/finding-table.md` list the object, its refusals, and their messages. `finding-records-beside-reports.md` names it in the withholding rule, and its threat model covers it as W15 and the stripping of an earlier entry as W16.

## Risks

| Risk | Handling |
| --- | --- |
| The #1038 worktree changes `_rounds.py`'s read side or `_measure/_sources.py` while this branch changes the write side | This branch adds fields to `decision_fields` and `WITHHELD` only. `_sources.py` validates `withheld` against `WITHHELD`, so a longer list still reads older records. Merge `main` before review and rerun the measure tests |
| The questions read as a checklist, and the agent fills them in without investigating | The reference gives each conditional question as something to find out, with its condition, and the investigation grade reads the tool log |
| The amended record needs the maintainer's accept, and auto mode refuses the accept | The maintainer runs it in their own terminal before the PR. `wfctl arch check-accept` passes now |
| The #1183 contracts live in another feature's spec folder | The edit is committed to `specs-trunk` with that folder's own `specs(1183):` commit, under the maintainer's approval of 2026-12-21 |
| An older wfctl reads a record this branch wrote. Its `WITHHELD` has four names, so `round_problem` refuses a round, and `_run_findings` treats a run as unrecorded, when an entry's `withheld` names a new field | Every reader ships in the same package, so a repository runs one version. Two versions meet only in this repository's own worktrees, where the hooks run the installed wfctl, and here the trunk sets `file_security_findings`, so no entry is withheld. The release note says that a downgrade after recording a withheld security finding makes that record unreadable |
| A rerun costs more than planned | The reruns stop at $15 for 10 runs, graders included, or when both runs of a case fail on the same element |
| `material_of` and the new `Reported` identity touch code the #1038 worktree reads | `Reported` gains a field with a default, and `material_of` sits outside `DECISION_FIELDS`, so `round_problem` and `_stored_decision_problems` read a new entry unchanged. Merge `main` before review and rerun the measure tests |
| The readiness list grows into a second report | It lists only what existing readers say and adds no state for checks wfctl can't see. #1351 prints it |
| The refusal changes tests that already pass. About 100 recordings in `tests/test_rounds.py`, `test_findings_judgment.py`, `test_rounds_measure.py`, `test_plan_corrections.py`, `test_completion_record.py`, and `test_verify.py` leave an open MAJOR or MINOR out, and so do the round halves of C16, C19, C28, C29, C30, C36, and C37 | Each of those tables gets a materiality-only row for every open MAJOR and MINOR it leaves out, through one helper beside `judged()`, the way a0b397f9 added a default judgment. A test whose subject is a left-out finding states its row itself. T068 lists every test it changed in the test plan's `Implementation` section |
| The refusal blocks a round in a repository whose agent never records materiality | It names each finding and the row that fixes it, and the materiality-only row costs one line per finding |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates from `AGENTS.md` and the records, not a constitution | The repository has no constitution file | Leaving the gates empty would make the check decorative |

## Reassessment

### Delivery

Corrections in round 001 caused four material defects in round 002. PR-017 came from PR-010's fix, PR-018 and PR-022 from PR-016's, and PR-019 from PR-005's. `scans/plan-review.md` records `From fixes` for round 002, and the round records are `findings/plan-review/001.json` and `002.json`.

1. The design is still right for the agreed outcome. Each defect is a test or a sentence that a fix's new rule didn't reach, not a flaw in the two layers: the prose questions for the agent's judgment, and wfctl's checks for what it can verify.
2. `finding-records-beside-reports.md` owns the field rules and the withholding rule, and the spec, the plan, the data model, the contract, and the test plan follow it. The defects came from adding a rule to the plan without carrying it to the record, the spec, and the test plan. The owner stays, and every rule the fixes changed is reconciled across all six files in one pass before the next review.
3. The evaluation isn't larger than the outcome needs: five cases at two runs each, capped at $15 with the graders.
4. The scope is right. No one setup causes the findings, and every one is in an agreed criterion.
5. No better owner was rejected because another branch changes it. The checks stay on the write path whatever the #1038 worktree does to the read side of `_rounds.py`.

Choice: continue, with every fix in one pass. The maintainer approved this on 2026-12-21. The count restarts here. If the next review finds another pattern of gaps that these fixes caused, the run stops and takes the pattern, its cause, and a recommendation to the maintainer.

### PR-010

- Round: 003

PR-027 is the third correction of the withholding rule on the new fields, after PR-010 in round 001 and PR-022 in round 002, so the rule is reassessed before the fix.

1. Intended outcome. A security finding's record holds no text that names the vulnerability or its fix while `file_security_findings` is off on the trunk, or can't be read there. `finding-records-beside-reports.md` § Consequences and its W9 - W16 bind it, and FR-008 states it.
2. Failure mechanism. The code applies the rule in four places, and each one names its own fields: `rule_problems` refuses a given summary, ref, or rule, `decision_fields` leaves out the ref and the commits, `withhold` pops four fields, and `judgment_problems` will refuse three more. Each correction carried the rule to the documents and to the place the finding named, and the next review found another place.
3. Earlier corrections. PR-010 settled which fields a withheld row needs and which it can't carry. PR-022 added `investigation` to the withheld names in the record and the spec. Both assumed that the rule is a list of names, so carrying the list to every document carries the rule. The check: `grep -n WITHHELD wfctl/evidence/*.py wfctl/evidence/_measure/*.py` lists five uses besides the definition and the imports, and none of them strips a field by going through the list. `withheld_fields` returns it, `withhold` assigns it, and three readers validate against it. If the assumption held, the stripping would read the list. It doesn't, so the assumption is false, and the code is the reason.
4. Alternatives. Keep the approach and patch each place as it's found, which is what failed twice. Move the whole rule into one function that every path calls, which would change `rule_problems` and the read side of `_rounds.py` that the #1038 worktree owns. The choice keeps the approach and changes how it's applied: `withhold` and `decision_fields` go through `WITHHELD` instead of naming fields, `judgment_problems` takes the `withheld` tuple, and § Where each new field goes lists every place with its case. A later field added to `WITHHELD` then reaches both stripping places without an edit there, and a place the list misses is a visible gap in one table.
5. Verification. C19 gains the branch-only and unreadable trunk settings and runs once per withheld name. C34 and the new C36 strip every `WITHHELD` name through each stripping place. The new C35 reads an entry written after the change through each reader on the list. C18 covers `origin_commit` on a row with no commits.

Choice: continue. This closes the class rather than the case, since both stripping places read one list and every place that handles the fields is on a list a review can check against the code.

### Round 004

Round 004's testing review found TR-018 and TR-019, the same class as round 003, and the run stopped as the maintainer asked.

1. Cause. Rounds 002 and 003 checked the plan by reading: each rule was carried across the documents, and the field table followed the new fields. Two things were never checked by running code. The first is the security set that decides which rows are withheld, which each write path computes from several sources. The second is whether each case's rows pass the rules they already have to pass.
2. Change. Every unit case was run against today's wfctl, as § How the cases were checked against today's code says. The field table now lists every source of the security set with its case. Beyond TR-018 and TR-019, the run found four more gaps of the same class:
   1. C16's `escalated` rows, which today's rules refuse in a code review and a plan review round.
   2. The `escalated` maintainer examples in `contracts/finding-table.md` and `quickstart.md`, refused on a code review and again for evidence kind `none`.
   3. C13's empty, blank, `<id>`, and single-option rows, which today's code already refuses for other reasons.
   4. A finding made security by its `vulnerability`, by a branch-added security group, by a `wfctl.json` that can't be read, or by an ID an earlier round has, none of which had a case. All are fixed before round 005.
3. Scope. The change adds C37 and edits existing cases, and no new behavior.

Choice: continue to round 005. The maintainer approved this on 2026-12-21, and said that if round 005 finds the same class again, the run stops and reports the cause without asking for another round.

### Round 005

Round 005's testing review found TR-020, the same class again, and TR-021, and the run stopped as the maintainer asked.

1. Cause. The probes ran rows their author wrote, not the rows the case text gives. Where C19 and C32 said "the same row" under filing on, the probe used a different row that passed, and the literal row is refused for a missing `evidence.ref`. The contract's list of existing rules was built from the refusals the probes happened to hit, not from reading `rule_problems` end to end, so it left out three rules.
2. Change. Every unit case's rows are now data in `probes/rows_1298.json`, and both probes and, at implementation, the tests load them, as § How the cases were checked against today's code says. The contract's rule list follows `rule_problems` and `resolve_commits` line by line. C37 gains a trunk `wfctl.json` that doesn't parse, and C36 gains the carried `same_as` of a left-out finding.
3. Scope. The change edits cases and the contract, and adds no behavior.

Choice: the maintainer signs off the plan review, with no further round. The maintainer approved this on 2026-12-21.

### Round 006

The maintainer approved the scope split on 2026-12-21 and authorized one targeted plan review round. It covers only the changed scope and what follows from it:

1. § Verification readiness: the five fields, the source table, the waiver sources, and C41's reconstruction.
2. § Materiality across rounds: the refusal, the materiality-only row, the carry rule and `material_of`, the security case, and the C75 regression test.
3. § The information contract and its four-part line.
4. spec.md's correction of which findings are consequential, and FR-018 to FR-024.
5. The test plan's new obligations and cases, and the record's amendment.
6. AC18 and FR-025, the plan-review link that PR #1343 left to this branch, which the maintainer added on 2026-12-21. The link is added now. The inventory exception comes out only after #1343 merges, by merging `main`, and nothing else waits on #1343. If this branch merges first, the PR body asks #1343 to drop the line.

C76's walkthrough result is in § The information contract. It failed key lines 5 and 6 and passed lines 1 - 4, and it raises one question for item 3: whether the "before the PR" list names open testing review findings from records wfctl already reads. No further round follows it without the maintainer's approval.

The run stopped on PR-041, as § Where each new field goes says, and the maintainer asked on 2026-12-21 for its cause before any fix. PR-041 is the fourth finding about which fields a security finding's record can hold, after PR-010, PR-022, and PR-027.

1. The first two corrections fixed documents, not code. PR-010 reconciled which fields a withheld row needs across the record, the spec, the data model, and the contract. PR-022 added `investigation` to the withheld names in the record and the spec. Neither one read the code that strips the fields, so the next review found a place in the code the rule never reached.
2. The third correction fixed the mechanism for the fields it knew about. After PR-027, `withhold` and `decision_fields` go through `WITHHELD` instead of naming fields, and a0b397f9 implemented that. It works for all eight names, and C34 and C36 show it.
3. PR-041 comes from an assumption that correction kept: every field a security finding's record can't hold is a name in `WITHHELD`. `WITHHELD` has two jobs. It is the list `withhold` strips, and it is the set of values the stored `withheld` field may list, which `round_problem`, `_recorded`, and `wfctl measure` check against. `material_of` is the first field that has to be stripped and must not be listed, since it's wfctl's own identity of the finding's text, not a field the agent gave. As a result, it has no place in the one list the strip reads.
4. The plan's own safeguard missed it for the same reason. § Where each new field goes defines the new fields as the eight names, and round 006 added `material_of` to the spec, the record, and rule 4 without adding it to the table or running a row against the code. This is the gap `verification-gap.md` describes: a rule written into documents and reviewed before anything ran it.

Two changes prevent another recurrence:

1. A case that classifies every key. C51 builds an entry holding every key either write path can store, `material_of` included, marks it a security finding, and runs it through `withhold` and through `decision_fields` with the eight names withheld. Every key has to be either on the list of keys a security finding keeps or gone afterward. A key added later fails C51 until someone decides which side it belongs on, so the next field can't be missed the way `material_of` was.
2. The strip reads one more list. `withhold` pops each name in `WITHHELD` and each name in a second tuple, `TEXT_IDENTITIES`, which holds `material_of`. `withheld` lists only the `WITHHELD` names, so older readers still read the entry. `_entries` stores neither `material_of` nor anything else from `TEXT_IDENTITIES` on a security finding.

Moving every strip into one function every path calls, the alternative round 003 considered, still changes the read side of `_rounds.py` that the #1038 worktree owns, so it stays rejected.

Before another review, every row a case gives for C42 - C47 and C51 goes into `probes/rows_1298.json` and runs against today's code (PR-031). Rounds 004 - 006 each found a case written from the documents, and running the rows is what closes that.

### Round 007

Round 007 left six MAJOR findings, and the maintainer chose on 2026-12-22 to have them fixed and probed instead of running round 008. Four are about the walkthrough waiver (PR-048, PR-049, PR-050, PR-057), one about the sign-off waivers (PR-051), and one about the materiality-only row's boundaries (PR-052).

The two waiver findings, PR-048 and PR-057, came from round 006's waiver decision, and nothing before round 007 ran it:

1. The decision named `closes` as the one reader and called it reused as it is. Nobody ran `closes` on the spec's own spelling, `<who>`, which `_UNSETTLED` doesn't name. The C42 - C47 and C51 probes ran before the waiver rows were written, and C53 was never probed.
2. The decision stated a new outcome, rule 1's `needs-run` for a `Decides` line, beside a reader that already evaluates `ran at`, `closes`, and `_BLOCKED` in a fixed order. Nothing stated the new rule's order against that one, and nothing read the test that pins it.

This is the class the round 007 report names: a new rule composed with an existing reader's conditions, and its input classes never listed as rows. The fix here does both for the waiver. `probes/test_probe_round007_1298.py` lists each class `closes` separates, including every placeholder the documents spell, and each order `_unrun` applies, and `probes/round007-results.md` records the run. Tracing the rule found one more input the review missed: `withdrawn (<reason>)`, the plan contract's own template, closes today.

PR-057's suggested response was wrong about the existing contract. It asked for a `Decides` line to outrank the waiver. `tests/test_walkthrough.py` pins the opposite, because closing the obligation is how the person answers the line. So the plan keeps `_unrun`'s order and makes `checks()` agree with it, and a pending decision is kept out by `closes` instead.

The materiality-only row's boundaries (PR-052) are rows now, and three of the four fail today at the contract's message. The fourth is a guard.

The fixes change one existing behavior: `closes` refuses placeholders, so a test plan row holding one stops closing its walkthrough case and its criterion. Everything else changes only cases and the new `checks()` list.

