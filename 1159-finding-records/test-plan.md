# Test plan: Finding records and install history (#1159, #1125)

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5033723074d82d580bc569ec591c3ab6fea14f18 |
| spec.md | b93f0fe848416beda8be676c939afc0a6406189f |
| issue #1159 | 4be2ec103206d9bdf22c8b45890fb005cc7c295f |
| issue #1125 | e4dfbe25d95d4d91739b98cb3e57a31900f87daf |
| issue #1182 | 6e83ae24399f34f21b48e073c6d76852c0251120 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/measurement-evidence-kept-with-specs.md | 037e9d9c3dd05051c2aeb2ad6db915b5062178e9 |
| plan.md | 8807b6c03343780c7826eeee42213afbc4ea061a |
| research.md | 689fc86acfb07c1ed5c4e82891f3f5f71cd3e67d |
| data-model.md | 79e0b3bf57326b6bcfe34ec651fc44ec8ce56d4b |
| quickstart.md | aeb2137839e3112f06bce477e5eabe07babc958b |
| contracts/review-findings.md | 1ef7999f0b11b70581492c2d1d1d56276c8d1115 |
| contracts/measure-findings.md | 61832d1254f63a4011cda52c6a0246b491b4aafb |

The three records this branch adds (`finding-records-beside-reports`, `install-history-in-event-log`, `1159-finding-identity-from-report-position`) get no row, since the branch edits them.

## Policy

- docs/architecture/testing-policy.md: a behavior change commits a failing test before its code, and a change under `wfctl/agents/` is installed and exercised. No exemption is claimed.

## Obligations

#1159's obligations are O1 to O9, O17 to O22, O24 to O33, O34 to O38, O40 to O43, O45 to O55, O59, O60, and O63 to O65, O68, and O69, and #1125's are O10 to O14, O23, O39, O44, O56, O57, O61, and O62, and O58 checks the split itself, so each issue's acceptance criteria are verified on their own. O15 and O16 are shared.

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1159 AC1 | After `wfctl review findings` succeeds for a completed run, every finding numbered in its counted reports has a record with an ID, a disposition, and a reason | integration | planned | C1 |
| O2 | issue #1159 AC1 | A table that leaves out a numbered finding is refused, names the finding, and writes no `findings.json` | integration | planned | C2 |
| O3 | issue #1159 AC2 | A finding in run 2 with `same_as` naming a run-1 finding links to it, and `wfctl measure` counts one distinct defect raised twice | integration | planned | C3 |
| O4 | issue #1159 AC3 | An `applied` or `accepted` finding names its correcting commit, and `findings.json` stores it; a commit not on the branch is refused | integration | planned | C4, C5 |
| O5 | issue #1159 AC4 | A run with no `findings.json` reads its dispositions as unavailable in `measurement.json`, and a field nobody gave reads as unknown, never 0 or none | unit | planned | C6 |
| O6 | finding-records-beside-reports, Decision | An entry naming a finding wfctl didn't number, or an unknown disposition, is refused | unit | planned | C7 |
| O7 | 1159-finding-identity-from-report-position, Decision | `same_as` naming a finding with no record, a later run, or forming a loop is refused | unit | planned | C8 |
| O8 | finding-records-beside-reports, Consequences | A security group's record, or one marked `security`, refuses a `summary` and an evidence `ref`, and measurement copies no summary or ref from any record | unit | withdrawn (merged into O29) | — |
| O9 | design.md Level 4 item 5 | A fixed finding counts as verified when a later completed run of its group covers the commit and doesn't raise it again, or a `verify` event after the commit exited 0; with neither, it reads unverified | unit | planned | C10 |
| O10 | issue #1125 AC1 | After two `install-skills` runs with different bundles, both installs' version, content hash, layer, and time can be read back from the event log | integration | planned | C11 |
| O11 | issue #1125 AC2 | An install that fails before the manifest is saved writes no `install` event | integration | planned | C12 |
| O12 | issue #1125 AC3 | `wfctl measure` lists each install in the interval with its hash, and reports the hash as unknown only for an install seen only in a transcript | integration | planned | C13 |
| O13 | install-history-in-event-log, Consequences | The `install` event holds the kind of source and no path | unit | planned | C14 |
| O14 | install-history-in-event-log, Consequences | An install with no branch writes no event and prints a warning | unit | planned | C15 |
| O15 | 1159-finding-identity-from-report-position, Decision | The coverage check and the measurement count the same findings in the same report | unit | planned | C16 |
| O16 | testing-policy.md, Rules | `fanning-out-code-review` Step 5 tells the agent to record the table, and the command it names runs on an installed tree | walkthrough | planned | C17 |
| O17 | spec.md FR-004, US1 scenario 4 | A table for a run that isn't complete is refused, and writes no `findings.json` | integration | planned | C18 |
| O18 | spec.md FR-005 | An `escalated` entry is refused in a group that doesn't run `testing-review`, and accepted in one that does | unit | planned | C19 |
| O19 | spec.md FR-007 | A `same_as` naming a finding in another group's run is refused | unit | planned | C8 |
| O20 | spec.md FR-009 | `findings.json` holds the format, the run, and each counted report's SHA-256, and an optional field nobody gave is absent, not null or 0 | unit | planned | C1 |
| O21 | spec.md FR-010 | Recording a run a second time replaces its `findings.json` with the new table | integration | planned | C20 |
| O22 | spec.md FR-014, FR-015 | Measure reports raised, distinct, repeated, and per-disposition counts per run, group, and slot, joins each slot to its requested and observed model, and reads a `findings.json` that doesn't parse as unavailable with a reason | unit | planned | C3, C21 |
| O23 | spec.md FR-021 | Measure dates each review run's bundle from the latest install before the run started | unit | planned | C22 |
| O24 | Q3 answered; spec.md FR-012a | A table is refused, naming the report and line, when a counted report holds a malformed finding line of any of the three shapes, including beside recognized findings | integration | planned | C23, C55 |
| O25 | Q3 answered; spec.md FR-012b | A report ending `Verdict: Request changes` with no recognized finding is refused; one ending `Verdict: Approve` with none records as clean | integration | planned | C24 |
| O26 | Q3 answered; spec.md FR-012a, Known limitation | Headings, ordinary prose, quoted `Blocker: none`, fenced and indented code, and the prose forms "Minor note, not a finding" are never malformed | unit | planned | C25, C55 |
| O27 | Q3 answered; spec.md FR-012c | Historical reports count the same severities in measure as before this change | unit | planned | C16 |
| O28 | Q3 answered; spec.md FR-012d, FR-012e, FR-012f | The installed `code-review` and `reviewing-security` skills produce reports whose actionable findings use the recognized format, and the installed Step 4 has the coordinator find a concern written outside it and ask for a format correction, not a new review | walkthrough | planned | C17 |
| O29 | E2 answered; spec.md FR-008, FR-008a, FR-008b | A security finding refuses `summary`, evidence `ref`, and `rule`, stores `commit_count` after checking each commit is on the branch, and lists its withheld fields | unit | planned | C9 |
| O30 | E2 answered; spec.md FR-008c, FR-013a | Measure counts security findings per slot and run, confirmed vulnerabilities once per defect, and each disposition with its evidence kind; an absent `vulnerability` reads unknown | unit | planned | C26 |
| O31 | E2 answered; spec.md FR-008b, FR-016 | A withheld field and a security finding's verification read `withheld` in measure, never `unavailable` or 0 | unit | planned | C26 |
| O32 | spec.md FR-008d | An `evidence.kind` outside the fixed list is refused | unit | planned | C7 |
| O33 | spec.md FR-013b | Measure reports each finding's correcting commit count, and per-finding token effort as unavailable with reason `not-attributable` | unit | planned | C26 |
| O34 | research.md R5; resolving-engineering-findings step 3 | A security finding with disposition `deferred` is refused, and the refusal names `unverified` with `issue` or `held` | unit | planned | C27 |
| O35 | research.md R7; data-model.md rules 8, 9 | `deferred` without evidence kind `issue`, `none` on a disposition other than `unverified`, `held` on a non-security finding, and a non-security entry with no `ref` are each refused | unit | planned | C28 |
| O36 | research.md R3 | A table for a complete run whose report no longer counts is refused, naming the report and the reason | integration | planned | C29 |
| O37 | spec.md FR-001; research.md R3 | Without `--run`, the command records the latest completed run, passing over a later incomplete one; with `--run N`, it records run N | integration | planned | C32 |
| O38 | data-model.md rule 12; spec.md FR-008c | An entry with a field outside the table's list, or a `vulnerability` value outside the three, is refused | unit | planned | C28 |
| O39 | research.md R12 | When appending the install event fails, the install still exits 0 with the manifest saved, and prints a warning | integration | planned | C30 |
| O40 | research.md R10; spec.md FR-010 | After a run is recorded again, measure's records for that run match only the new table, and a field the new entry left out isn't kept from the old one | unit | planned | C31 |
| O41 | research.md R10; 1159-finding-identity-from-report-position, Assumed | A run whose report changed after its table was recorded reads `partial` with reason `report-changed` and keeps its counts | unit | planned | C31 |
| O42 | research.md R5; P5 | `escalated` is judged by the group's skill on the trunk's `wfctl.json`, so a branch that gives its `code` group the `testing-review` skill still has `escalated` refused there | integration | planned | C33 |
| O43 | research.md R5; finding-records-beside-reports, Threat model W6 | A `code` entry with `vulnerability` of `confirmed` or `weakness` and no `security` flag is a security finding: its `summary` is refused, and its commits are stored as `commit_count` with `withheld` listed | unit | planned | C34 |
| O44 | research.md R12 | Measure lists a transcript install and an `install` event of the same version within 120 seconds as one install with the event's hash, and lists a transcript install with no such event separately with hash `unknown` | unit | planned | C35, C54 |
| O45 | research.md R10 | `finding` and `finding-table` records carry `ts`, so the records file reads with no damaged line under the previous wfctl's `_UNTIMED` list; a table with neither `recorded_at` nor a run `completed_at` emits no record and reads `not-recorded` | unit | planned | C36 |
| O46 | research.md R14; spec.md FR-012f, US1 scenario 7 | After a format correction writes over `<slot>.md` and keeps `<slot>.before-format.md`, the run's roster counts only `<slot>.md`, the table records, and `findings.json` stores the corrected report's SHA-256 | integration | planned | C37 |
| O47 | spec.md Edge Cases (a slot with no report); data-model.md rules 3, 4 | An entry for a slot with no counted report, two entries for one finding, and `n` below 1 are each refused | unit | planned | C38 |
| O48 | spec.md FR-002; P10 | A table with a missing required field, a wrong type, or a `--file` that isn't a JSON list is refused with a message and no traceback | unit | planned | C39 |
| O49 | contracts/review-findings.md; research.md R9 | A refused table leaves the earlier `findings.json` byte-identical | integration | planned | C40 |
| O50 | finding-records-beside-reports, Threat model W4 to W7; research.md R5 | Each threat-model form the rule must keep catching is refused or withheld, and each refusal names the field | unit | planned | C41 |
| O51 | research.md R5 item 4; finding-records-beside-reports, Threat model | A `same_as` duplicate of a security finding is itself a security finding | unit | planned | C42 |
| O52 | spec.md FR-016; research.md R11 | A fixed finding reads unverified when a later run raises it again, a full `verify` after the commit failed, the only passing `verify` ran before the commit, or the only one after it was light | unit | planned | C43 |
| O53 | issue #1159 AC2; research.md R11 | A `same_as` within one run records, counts once among distinct findings, and counts as a duplicate | unit | planned | C44 |
| O54 | spec.md US3 scenario 4 | A security finding recorded `unverified` with evidence kind `issue` records, and measure counts it unresolved with that kind | unit | planned | C45 |
| O55 | spec.md FR-014, SC-002; research.md R11 | Measure reports `by_disposition`, `by_evidence`, and group totals for a non-security run, and pass entries read unavailable with `no-run-folder` | unit | planned | C46 |
| O56 | spec.md FR-017; research.md R12 | An install writes one event per layer, each carrying the install's one content hash | integration | planned | C47 |
| O57 | research.md R12 | A run's own `method.bundle` takes precedence over an install event | unit | planned | C48 |
| O58 | spec.md SC-005 | Each issue's tests pass with the other issue's code removed | walkthrough | planned | C49 |
| O59 | finding-records-beside-reports, Consequences; agent-signs-off-at-round-cap | A run completes, and the agent sign-off reads it the same way, with no `findings.json` and with a kept format copy | integration | planned | C50 |
| O60 | spec.md FR-006 | An `accepted` entry's commit is checked like an `applied` one, an abbreviation is stored as the full SHA, and an unknown SHA is refused | integration | planned | C51 |
| O61 | spec.md FR-018; research.md R12 | `source_commit` is present for a `vcs` origin and a git checkout, and absent otherwise | unit | planned | C52 |
| O62 | spec.md FR-021 | Measure lists installs inside the measured interval and leaves out ones before it | unit | planned | C53 |
| O63 | research.md R14; spec.md FR-012f | wfctl refuses a format correction that changes anything other than the flagged lines' format, and accepts one that only fixes the format | integration | planned | C56 |
| O64 | research.md R10 | A table that stops parsing keeps the run's stored finding records and marks the table unavailable | unit | planned | C57 |
| O65 | research.md R2 | A `rule` that isn't a rule name is refused | unit | planned | C58 |
| O66 | spec.md FR-008e; research.md R8; finding-records-beside-reports, Threat model A5 | In a repository whose trunk sets `file_security_findings: true`, a security entry keeps its summary, evidence ref, rule, and commits, lists nothing as withheld, and its verification is worked out like any other finding's | integration | planned | C59 |
| O67 | spec.md FR-008e; finding-records-beside-reports, Threat model W9 and W10 | A branch that turns the setting on in its own `wfctl.json`, and a trunk wfctl can't read the setting from, both still withhold | integration | planned | C60 |
| O68 | research.md R14; plan review PR-043 | A format refusal writes `<slot>.before-format.md` from the refused report when no copy exists, and a later refusal leaves an existing copy unchanged, so a corrected report can't skip the format-only comparison | integration | planned | C61 |
| O69 | research.md R14; finding-records-beside-reports, Threat model A4 | The kept copy stays only in the run folder, and wfctl copies none of its text into `findings.json`, the spec folder, or `wfctl measure`'s output | integration | planned | C61 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: record a complete table for a run with two reports and three findings; `findings.json` has three entries, each with ID, disposition, and evidence, both reports' SHA-256, and no key for an optional field the table left out | O1, O20 | yes |
| C2 | new: record a table missing `c2/2`; the command exits non-zero, names `code/001/c2/2`, and the run folder has no `findings.json` | O2 | yes |
| C3 | new: two runs, run 2's finding names run 1's with `same_as`; measure reports `distinct: 1`, `raised: 2`, `repeated: 1` | O3, O22 | yes |
| C4 | new: an `applied` finding with a commit on the branch is stored with that commit; one with no commit is refused | O4 | yes |
| C5 | new: an `applied` finding naming a commit on the trunk but not the branch is refused | O4 | yes |
| C6 | new: summary of a branch with one recorded run and one unrecorded run gives `unavailable` with reason `not-recorded` for the second, and no 0 | O5 | yes |
| C7 | new: entries naming `c1/9` when `c1` has two findings, a disposition `fixed`, and an evidence kind `guess` are each refused | O6, O32 | yes |
| C8 | new: `same_as` to an unrecorded finding, to run 3 from run 2, to a `security` run's finding from a `code` run, and an A→B→A loop are each refused | O7, O19 | yes |
| C9 | new: a `security` group entry with a `summary`, one with an evidence `ref`, and one with a `rule` are each refused; an applied `security` entry with a branch commit stores `commit_count: 1` and `withheld` listing all four fields, and a trunk-only commit is refused; a `code` entry with `summary` and `ref` reaches `findings.json` but not `measurement-records.jsonl` | O29 | yes |
| C10 | new: four fixtures for a fixed finding: a later recorded run covering the commit without the finding, a later `verify` exit 0, a later run covering the commit with no `findings.json`, and neither; read as verified, verified, unverified, unverified | O9 | yes |
| C11 | new: run `install-skills` twice from two bundles with different hashes; `events.jsonl` holds two `install` events for `base` with both hashes and times | O10 | yes |
| C12 | new: make `_save_manifest` raise during an install; `events.jsonl` has no `install` event | O11 | yes |
| C13 | new: records with one transcript-only install and one event install in the interval; measure lists both, the first with hash unknown | O12 | yes |
| C14 | new: install with `--from <path>`; the event's `source_kind` is `directory` and no field contains the path | O13 | yes |
| C15 | new: install on a detached HEAD; no event, and output names the missing branch | O14 | yes |
| C16 | new: for each report fixture in the measure tests, the review command's numbering and measure's severity counts agree, and match the counts measure gave before the parser moved | O15, O27 | |
| C17 | walkthrough: `uv run wfctl install-skills`, then on a scratch run folder whose diff seeds one correctness defect and one security defect: (1) dispatch one reviewer on the installed `code-review` skill and one on `reviewing-security`, and check that each finds its seeded defect and that `wfctl review findings` numbers each report's findings with no format refusal; (2) follow the installed Step 4 on a report ending `Verdict: Approve` that raises one concern only in prose, and check that the coordinator finds it and asks for a format correction, not a new review; (3) follow Step 5: record a table, then record one against a report with a malformed line, ask for a format correction following Step 5, check that the original is kept as `<slot>.before-format.md`, and record again | O16, O28 | |
| C18 | new: record a table for a run whose reports are still missing a slot; the command exits non-zero and the run folder has no `findings.json` | O17 | yes |
| C19 | new: an `escalated` entry in a `code` group is refused; the same entry in a group whose skill is `testing-review` is stored | O18 | yes |
| C20 | new: record a run, then record it again with one disposition changed; `findings.json` holds only the second table | O21 | yes |
| C21 | new: a `findings.json` with invalid JSON, and one with an unknown `format`; measure reads each run as unavailable with a reason and exits 0. The summary gives per-slot counts with the requested and observed model | O22 | yes |
| C22 | new: two `install` events, one before and one after a run's start, and a `run.json` with no `method.bundle`; measure dates the run's bundle from the earlier event's hash | O23 | yes |
| C23 | new: three reports, each with one recognized finding beside one malformed line (`**Medium — ...**`, `Severity: important`, and a `# Finding 2:` heading with no severity line); each table is refused, naming the report and line, and no `findings.json` is written | O24 | yes |
| C24 | new: a report ending `Verdict: Request changes` with no severity line is refused; a report ending `Verdict: Approve` with none records with no entry for its slot | O25 | yes |
| C25 | new: fixture lines taken from the reports scanned on 2026-12-14 (`Minor note, not a finding: ...`, `` `Blocker: none` ``, a fenced block, an indented `warning: str | None`, a `## Findings` heading); none is malformed | O26 | |
| C26 | new: a security run with a confirmed applied finding, its duplicate in a later run, a rejected false positive, and an unverified `weakness` with evidence kind `held`, plus one entry with no `vulnerability`; measure reports 4 raised, 1 confirmed vulnerability, 1 rejected, 1 unresolved, 1 unknown classification, commit count 1, verification and SHAs `withheld`, and token effort `not-attributable` | O30, O31, O33 | yes |
| C27 | new: a `security` group entry with disposition `deferred` and evidence kind `issue` is refused, and the message names `unverified` with `issue` or `held` | O34 | yes |
| C28 | new: one table each with `deferred` and kind `test`, `applied` and kind `none`, `held` in a `code` group, a `code` entry with no `ref`, an entry with an `extra` field, and `vulnerability: "maybe"`; each is refused, naming the entry and the field | O35, O38 | yes |
| C29 | new: complete a run, then edit one report so its `Reviewed` line no longer names the head; the table is refused, naming that report and the reason `judge` gives | O36 | yes |
| C30 | new: make the event append raise `OSError` during `install-skills`; the command exits 0, the manifest is saved, and the output carries a warning about the install event | O39 | yes |
| C31 | new: collect a run's table, record it again with one entry's `vulnerability` dropped, and collect again; the stored records hold no `vulnerability` for that entry. Then edit a report after recording; the run reads `partial` with `report-changed` | O40, O41 | yes |
| C32 | new: runs 1 and 2 complete, run 3 started and incomplete; without `--run` the table is written to run 2, and `--run 1` writes to run 1 | O37 | yes |
| C33 | new: a trunk `wfctl.json` whose `code` group runs `code-review`, and a branch copy giving it `testing-review`; an `escalated` entry in a `code` run is refused | O42 | yes |
| C34 | new: a `code` entry with `vulnerability: "confirmed"` and a `summary` is refused; the same entry with `vulnerability: "weakness"`, no summary, and a branch commit is stored with `commit_count: 1` and `withheld`; one with `not-security` keeps its summary | O43 | yes |
| C35 | new: records with an `install` event at 15:00:00Z and a transcript install of the same version at 15:01:30Z, plus a transcript install at 09:00:00Z with no event; `identity.installs` lists two installs, the first with hash `unknown` and the second with the event's hash | O44 | yes |
| C36 | new: collect a run with a table, then read the records file with `_UNTIMED` set to the previous list; `damaged` is empty. A `findings.json` with no `recorded_at` in a run with no `completed_at` reads `not-recorded` | O45 | yes |
| C37 | new: complete a run, record a format-corrected `c1.md` with the original kept as `c1.before-format.md`; `wfctl review check` still lists `c1` once, `wfctl review findings` records, and `reports.c1` equals the corrected file's SHA-256 | O46 | yes |
| C38 | new: an entry for slot `c9` with no report, two entries for `c1/1`, and an entry with `n: 0` are each refused, naming the entry | O47 | yes |
| C39 | new: a table entry missing `disposition`, one with `n: "1"`, a `--file` that isn't JSON, and a `--file` holding an object instead of a list are each refused with exit 1, a `✗` line, and no traceback | O48 | yes |
| C40 | new: record a run, then record it again with a table that's refused; `findings.json` is byte-identical to the first record | O49 | yes |
| C41 | new: the threat model's forms: a `code` entry with `security: true` and a `summary` is refused (W5); a branch `wfctl.json` adding an `audit` group with the `reviewing-security` skill, whose entry gives a `summary`, is refused (W7); a `code` entry with `vulnerability: "confirmed"` and a `rule` is refused (W6); an applied `security` entry with a branch commit has no `commits` key in `findings.json` or in `measurement-records.jsonl` (W4); each refusal names the field | O50 | yes |
| C42 | new: in one `code` run, `c1/1` is marked `security: true` and `c2/1` names it with `same_as` and no marker; `c2/1` is refused when it gives a `summary`, and stored with `withheld` when it gives a commit | O51 | yes |
| C43 | new: fixtures for a fixed finding: a later run whose table has an entry with `same_as` to it, a full `verify` with exit 1 after the commit, a full `verify` with exit 0 before the commit, and a light `verify` with exit 0 after it; each reads unverified | O52 | yes |
| C44 | new: a run whose `c2/1` names `c1/1` with `same_as` records, and measure reports `raised: 2`, `distinct: 1`, `duplicates: 1`, `repeated: 0` | O53 | yes |
| C45 | new: a `security` entry with disposition `unverified`, evidence kind `issue`, and no `ref` records, and measure counts it unresolved with evidence kind `issue` | O54 | yes |
| C46 | new: a `code` run with two applied (kind `test`), one rejected (kind `code`), and one deferred (kind `issue`) reads `by_disposition` `{applied: 2, rejected: 1, deferred: 1}`, `by_evidence` `{test: 2, code: 1, issue: 1}`, and the same group totals; a plan pass entry reads `dispositions` unavailable with `no-run-folder` | O55 | yes |
| C47 | new: `install-skills --agent claude` writes two `install` events, `base` and `claude`, each with the install's one `content_hash` | O56 | yes |
| C48 | new: a run whose `run.json` has `method.bundle` B1 and an install event before it with hash B2; measure dates the run's bundle B1 | O57 | yes |
| C49 | walkthrough: before the PR, in a scratch worktree, revert the #1125 commits and run `tests/test_findings*.py`, then revert the #1159 commits and run `tests/test_install_history.py`; each passes | O58 | |
| C50 | new: a run completes with no `findings.json` and with a `c1.before-format.md` copy present, and `last_run_blocker` returns the same result as with neither file; the existing tests in `tests/test_review_agent_sign_off.py` pass unchanged | O59 | |
| C51 | new: an `accepted` entry with a branch commit records; an abbreviation of 7 hex digits is stored as the full SHA; an unknown SHA is refused | O60 | yes |
| C52 | new: `source_commit` is the origin's commit for a `vcs` origin, the checkout's HEAD for `--from` a git checkout, and absent for `--from` a folder outside git | O61 | yes |
| C53 | new: an install event at an interval's start is listed, and one a second before it isn't | O62 | yes |
| C54 | new: a transcript install 121 seconds after an event, one 60 seconds after an event of another version, and one 30 seconds before an event of its version; the first two list as separate installs, the third as one with the event's hash | O44 | yes |
| C55 | new: reports holding `3. minor: the name is wrong` and `Nit: rename x` are refused; a `# Finding 2` heading followed by a `Severity: Low` line records | O24, O26 | yes |
| C56 | new: with `c1.before-format.md` kept, a correction that turns a recognized `BLOCKER` line into `NIT`, one that adds a finding line, one that changes the `Relayed` line, and one that changes the text after a severity word are each refused, naming the first differing line; corrections of shape 1 (`**Medium — x**` to `Severity: Medium — x`), shape 2 (`Severity: important` to `Severity: Low`), and shape 3 (one severity line inserted after the heading) record | O63 | yes |
| C57 | new: collect a recorded run, then make its `findings.json` invalid JSON and collect again; the run's `finding` records stay in `measurement-records.jsonl`, and its `finding-table` record reads `unavailable` | O64 | yes |
| C58 | new: `rule: "fixed the thing"` is refused; `rule: "guard/notes-write"` records | O65 | yes |
| C59 | new: a trunk `wfctl.json` with `file_security_findings: true`; an applied `security` entry with a `summary`, an evidence `ref`, a `rule`, and a branch commit records with all four as given and no `withheld` key; measure's `finding` record holds its `rule` and `commits` but no `summary` or `evidence.ref`, and a later full `verify` with exit 0 reads it verified | O66 | yes |
| C60 | new: the trunk leaves the setting off and the branch's `wfctl.json` sets it to `true`, and separately a clone with no default branch on `origin`; the C59 entry is refused in both, naming `summary` (W9, W10) | O67 | yes |
| C61 | new: a `s1.md` with a malformed severity line naming a seeded defect; `wfctl review findings` refuses it and writes `s1.before-format.md` byte-identical to `s1.md`; after `s1.md` is partly edited, a second refusal leaves `s1.before-format.md` unchanged; once a corrected `s1.md` records, the seeded defect's text appears in neither `findings.json`, the spec folder, nor `wfctl measure`'s output, and `s1.before-format.md` is still in the run folder | O68, O69 | yes |

C9, C26, C34, C41, and C42 run against a trunk that leaves `file_security_findings` off, so the withholding they check applies. Each fixture sets that explicitly rather than relying on the default.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C16: the severity forms (bare, `Severity:`, table cell) number the same in both readers. C23, C55: a finding in an unrecognized form is refused, not skipped. C25: the rule doesn't flag prose. C56: a correction can't slip a changed finding past the comparison |
| P2 silence reads as success | C6, C15, C24 (a "Request changes" report with no finding), C26 (a withheld field isn't read as missing or 0) |
| P3 presence stands in for the condition | C2: a `findings.json` with fewer entries than findings is refused, not accepted for existing |
| P4 two components compute the same fact | C16 |
| P5 gate trusts an input the actor changes | C5: the commit check reads git, not the agent's claim. C33: the group's skill comes from the trunk, not the branch. C29: a report changed after completion is judged again. C41: a security group the branch adds still withholds, so the branch can only make the record hold less. C60: the opt-in setting comes from the trunk, so a branch that sets it still withholds. C56: wfctl, not the coordinator, compares a format correction. The table itself is the agent's, by design |
| P6 fallback inherits other state | C48: a run's own bundle beats the install-event fallback. C32: the `--run` default passes over an incomplete run. A missing record reads as unavailable, with no fallback |
| P7 shipped step can't be invoked | C17 |
| P8 second host behaves like the first | no: the command and event are host-independent; measure's host readers are unchanged |
| P9 install leaves state across runs | C11, C30 |
| P10 hand-edited value crashes | C7, C8, C21, C28, C31, C39, C57 |
| P11 skill contradicts the code | C17 |

## Escalations

- E1  Neither issue says whether "minimal stage and reviewer attribution" covers the token-stage classifier in `_summary._stage`. Decides: maintainer. Held: the plan covers only the finding's group and slot, and adds no obligation for the classifier.
- E3  #1159 gained an acceptance criterion on 2026-12-14: plan review and testing review findings get the same record as code review findings, at every priority, including a finding a re-review carries unchanged, verified over two plan review rounds where a MAJOR finding repeats with no disposition. #1039 added two more criteria the same day. The first gives those findings the same records "keyed by feature and finding ID (such as `PR-053`)", verified by reconciling a plan review report. The second has `wfctl status` report "a plan review pass marked done while a MAJOR in its report has no disposition", without holding the pipeline, which stays with #100. spec.md (Out of scope) and the accepted `finding-records-beside-reports` both leave plan-review findings out, since they have no run folder. Decides: maintainer. Held: the plan adds no obligation for plan or testing review findings until the maintainer says whether this branch takes them on, which reopens the spec and amends the accepted record, or a follow-up issue does.
- E2  Neither issue says what the record holds for a security finding beyond "store them by this policy once they exist" (#1175). Decides: maintainer. Held: O29 and O50 keep summaries, refs, rules, and SHAs out of security records; if the maintainer wants more held back, they change.

## Assumptions

- Reports start each finding with one severity line (design.md, Key Assumptions). The scan of 7,323 reports on 2026-12-14 found 128 findings that didn't, which the format check now refuses.
- The maintainer chose both level-2 recommendations (Q1, Q2 answered), and the records are accepted as written. An edit to either record at acceptance rewrites O1 to O5 or O10 to O14.
- `resolve_agent_dir` creates the state directory during `post_create`.

## Completion criteria

- Every `planned` case passes, each `yes` case seen failing first.
- E1, E2, and E3 answered.
- `wfctl verify` green, C17 run on an installed tree, and C49 run in a scratch worktree.
- `uv run wfctl doctor` and `uv run wfctl check config` clean.

## Assessment

Verdict: gaps

- TR-022 (MAJOR) C59 doesn't show an opted-in security entry is still a security finding: `security: true` written, counted under `findings.security`, `deferred` still refused, `held` still allowed.
- TR-023 (MINOR) The Obligations preamble's issue split leaves out O66 and O67.
- TR-024 (MINOR) C45 depends on the setting being off but isn't in the list of cases that pin it off.
- TR-027 (MINOR) Failure family P5 doesn't name C61, the copy wfctl writes so a correction can't skip the comparison.

Reviewed: test-plan.md (planned part) ac292b770ef9faa2a74e4df0cd27752f8fa0453e on 2026-12-14T16:50Z

## Open clarifications

- E1 answered: maintainer deferred to #1180 (conversation, 2026-12-14)
- C30 answered: maintainer: accepted as an exception for this branch, not as compliance with the test-first policy, on condition that removing the warning makes the test's warning assertion fail. It does: with the warning replaced by `pass` at b35477c4, `assert "install event" in ...` failed, and it passed again once restored. The scenario is documented on #928 (conversation, 2026-12-14)
- Q1 answered: maintainer: finding records go in `findings.json` in each run's folder, as `finding-records-beside-reports` recommends (conversation, 2026-12-14)
- Q2 answered: maintainer: install history goes in the branch's event log as `install` events, as `install-history-in-event-log` recommends (conversation, 2026-12-14)
- Q3 answered: maintainer: keep the existing report format and severity words; refuse a table when a report holds a malformed finding line, even beside valid ones, or ends `Verdict: Request changes` with no recognized finding; reviewers write every actionable finding in the format whatever the verdict; the coordinator checks for findings outside the format while reconciling, with no extra model call, and asks for a format correction instead of a new review; historical reports read as before; document that wfctl can't check a reviewer wrote every concern as a finding (conversation, 2026-12-14)
- E2 answered: maintainer: security findings reuse the finding model; a security finding isn't always a vulnerability, so the record distinguishes confirmed vulnerabilities; measurement tracks findings per reviewer and round, confirmed vulnerabilities, each disposition, evidence kind, and effort; until #1175, records keep non-sensitive metadata and withhold summaries, evidence refs, rule names, and fixing commits, as an interim rule that #1175 lifts without a redesign (conversation, 2026-12-14)
- E3 answered: maintainer: plan review and testing review findings stay in #1159 and share the code review record's design; if supporting them in this branch is substantial work, they ship in a later PR on the same shape. The agent sized it as substantial (two report parsers, a record file per round, two skill changes), so this branch's plan adds no obligation for them, and `finding-records-beside-reports` is amended to cover all three review types (conversation, 2026-12-14). All three plan review criteria in #1159 ship in #1182, and its Scope lists the two-round, keyed-by-ID, and `wfctl status` behaviors. The `wfctl status` report reads the plan review records that #1182 adds, so it can't ship before them. This branch adds no obligation for any of the three (maintainer, conversation, 2026-12-14, approving the fix for PR-053 and PR-054)

## Implementation

Coverage: branch, `pytest --cov --cov-branch` on the three new test files, `tests/test_measure_*.py`, `tests/test_install_skills.py`, and `tests/test_review.py`, read against the changed lines at 2e28b75b.

The test-first commits are 4be89615 (record), cd0d644e (command), 91e4dd67 (measure), and bc30749d (install history). Each failure line below was replayed at its commit, against the stub or the missing code. `F` is `tests/test_findings.py`, `M` is `tests/test_findings_measure.py`, and `I` is `tests/test_install_history.py`. "No refusal" stands for `Failed: DID NOT RAISE FindingsRefused`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | F::test_a_complete_table_is_written_beside_the_reports | failed at 4be89615: `AssertionError: assert 0 == 3`; passes at 8b1fbc82 |
| C2 | F::test_a_table_missing_a_finding_names_it_and_writes_nothing | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C3 | M::test_a_repeat_counts_one_defect_raised_twice | failed at 91e4dd67: `KeyError: 'findings'`; passes at 8b1fbc82 |
| C4 | F::test_a_fix_stores_its_commit_on_the_branch, F::test_a_fix_without_a_commit_on_the_branch_is_refused | failed at 4be89615: `KeyError: 'code/001/c1/1'`, no refusal; passes at 8b1fbc82 |
| C5 | F::test_a_fix_without_a_commit_on_the_branch_is_refused[on-trunk] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C6 | M::test_a_run_with_no_table_reads_unavailable_and_never_zero | failed at 91e4dd67: `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C7 | F::test_a_bad_entry_is_refused_with_its_reason[unnumbered, disposition, kind] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C8 | F::test_a_link_to_a_finding_with_no_earlier_record_is_refused, F::test_a_loop_of_links_is_refused | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C9 | F::test_a_security_entry_refuses_what_would_disclose_it, F::test_a_security_fix_stores_a_count_and_not_its_commit, F::test_a_security_fix_still_has_to_be_on_the_branch, M::test_typed_text_never_reaches_the_records | failed at 4be89615: no refusal; failed at 91e4dd67: `assert ('seeded summary' not in ...)`; passes at 8b1fbc82 |
| C10 | M::test_a_fix_is_verified_only_by_evidence_after_it | failed at 91e4dd67: `KeyError: 'findings'`; passes at 8b1fbc82 |
| C11 | I::test_two_installs_leave_two_events_with_both_bundles | failed at bc30749d: `AssertionError: assert [] == [('base', ...)]`; passes at 8b1fbc82 |
| C12 | I::test_an_install_that_fails_before_the_manifest_leaves_no_event | can't fail before: with no event code, a failed install writes no event; passes at 8b1fbc82 |
| C13 | I::test_a_transcript_only_install_has_an_unknown_hash | failed at bc30749d: `KeyError: 'installs'`; passes at 8b1fbc82 |
| C14 | I::test_an_event_names_the_kind_of_source_and_no_path | failed at bc30749d: `ValueError: not enough values to unpack (expected 1, got 0)`; passes at 8b1fbc82 |
| C15 | I::test_a_detached_head_writes_no_event_and_says_so | failed at bc30749d: `assert ([] == [] and 'names no branch' in ...)`; passes at 8b1fbc82 |
| C16 | F::test_measure_counts_each_report_as_it_did_before_the_parser_moved | can't fail before: shows counts the move keeps; the numbering assertion was added at 8b1fbc82; passes at 8b1fbc82 |
| C17 | walkthrough at 4132eda9 plus the wording fix d5e82f50, on a scratch repo seeding a command injection and a wrong divisor in one commit | One reviewer on each installed skill (c1, s1) found both defects and wfctl numbered their reports with no format refusal. c2, c3, s2, and s3 were written by the implementing agent. It also wrote c2's prose-only concern and then ran Step 4 itself, so step (2) doesn't show that a coordinator would find one unprompted. The walkthrough found that the skill told the coordinator to copy a report aside, which made wfctl refuse the correction; d5e82f50 removed that. Step (3): the malformed line in c3 was refused and kept as `c3.before-format.md`, and the corrected report recorded |
| C18 | F::test_a_run_that_isnt_complete_is_refused | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C19 | F::test_escalated_is_only_for_a_group_that_runs_the_testing_review | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C20 | F::test_a_second_record_replaces_the_first | failed at 4be89615: `KeyError: 'code/001/c1/1'`; passes at 8b1fbc82 |
| C21 | M::test_a_table_that_cant_be_read_is_unavailable_with_a_reason, M::test_counts_are_given_by_disposition_evidence_and_slot | failed at 91e4dd67: `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C22 | I::test_a_run_takes_its_bundle_from_the_latest_install_before_it[from-the-install] | failed at bc30749d: `KeyError: 'bundle'`; passes at 8b1fbc82 |
| C23 | F::test_a_report_wfctl_cant_number_refuses_the_table_and_keeps_the_original[shape-1, shape-2, shape-3] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C24 | F::test_a_report_wfctl_cant_number_refuses_the_table_and_keeps_the_original[change-request-without-findings], F::test_a_clean_report_records_no_entry | failed at 4be89615: no refusal, `AssertionError: assert ([] == [] ...)`; passes at 8b1fbc82 |
| C25 | F::test_prose_that_only_looks_like_a_finding_is_left_alone | failed at 4be89615: `KeyError: 'code/001/c1/1'`; passes at 8b1fbc82 |
| C26 | M::test_security_findings_are_counted_without_disclosing_them | failed at 91e4dd67: `KeyError: 'findings'`; passes at 8b1fbc82 |
| C27 | F::test_a_security_finding_cant_be_deferred | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C28 | F::test_evidence_that_doesnt_fit_its_disposition_is_refused, F::test_a_bad_entry_is_refused_with_its_reason[extra-field, vulnerability] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C29 | F::test_a_report_that_stopped_counting_refuses_the_table | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C30 | I::test_an_event_that_cant_be_written_warns_and_keeps_the_install | failed at bc30749d: `AttributeError: <module 'wfctl.cli'> has no attribute 'append_event'`, escalated: the failure is a missing name rather than an assertion, since `cli.py` didn't import `append_event` yet. Decides: maintainer; passes at 8b1fbc82 |
| C31 | M::test_recording_again_keeps_nothing_of_the_old_entry, M::test_a_report_changed_after_recording_reads_partial | failed at 91e4dd67: `assert ([] == ['code/001/c1/1'] ...)`, `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C32 | F::test_the_latest_completed_run_is_recorded_unless_one_is_named | failed at 4be89615: `AssertionError: assert (False)`; passes at 8b1fbc82 |
| C33 | F::test_escalated_is_only_for_a_group_that_runs_the_testing_review | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C34 | F::test_a_code_finding_called_security_is_withheld, F::test_not_security_keeps_its_summary | failed at 4be89615: no refusal, `KeyError: 'code/001/c1/1'`; passes at 8b1fbc82 |
| C35 | I::test_an_event_and_its_transcript_line_are_one_install[90-seconds] | failed at bc30749d: `KeyError: 'installs'`; passes at 8b1fbc82 |
| C36 | M::test_an_older_wfctl_reads_the_records_with_no_damaged_line, M::test_a_table_with_no_time_to_give_emits_nothing | first can't fail before: with no records, nothing is damaged; second failed at 91e4dd67: `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C37 | F::test_a_correction_that_only_changes_the_format_records | failed at 4be89615: `KeyError: 'c1'`; passes at 8b1fbc82 |
| C38 | F::test_two_entries_for_one_finding_are_refused, F::test_a_bad_entry_is_refused_with_its_reason[slot, n-zero] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C39 | F::test_a_table_that_isnt_a_json_list_is_refused, F::test_the_command_refuses_with_a_line_for_each_problem | failed at 4be89615: no refusal; failed at cd0d644e: `assert 2 == 1`; passes at 8b1fbc82 |
| C40 | F::test_a_refused_table_leaves_the_earlier_record_as_it_was | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C41 | F::test_a_security_group_the_branch_adds_still_withholds, F::test_a_code_finding_called_security_is_withheld, M::test_a_security_fixs_commit_is_in_no_record | failed at 4be89615: no refusal; failed at 91e4dd67: `ValueError: not enough values to unpack (expected 1, got 0)`; passes at 8b1fbc82 |
| C42 | F::test_a_duplicate_of_a_security_finding_is_one_too | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C43 | M::test_a_fix_is_verified_only_by_evidence_after_it[raised-again, failed-verify, verify-before-commit, light-verify] | failed at 91e4dd67: `KeyError: 'findings'`; passes at 8b1fbc82 |
| C44 | M::test_a_duplicate_in_one_run_counts_as_a_duplicate | failed at 91e4dd67: `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C45 | F::test_a_filed_security_finding_records_with_no_ref, M::test_security_findings_are_counted_without_disclosing_them | failed at 4be89615: `KeyError: 'security/001/s1/1'`; failed at 91e4dd67: `KeyError: 'findings'`; passes at 8b1fbc82 |
| C46 | M::test_counts_are_given_by_disposition_evidence_and_slot, M::test_a_plan_pass_has_no_run_folder_to_read | failed at 91e4dd67: `KeyError: 'dispositions'`; passes at 8b1fbc82 |
| C47 | I::test_each_layer_gets_an_event_with_the_one_bundle_hash | failed at bc30749d: `AssertionError: assert [] == ['base', 'claude']`; passes at 8b1fbc82 |
| C48 | I::test_a_run_takes_its_bundle_from_the_latest_install_before_it[the-runs-own] | can't fail before: the run's own bundle already won; passes at 8b1fbc82 |
| C49 | walkthrough at 4132eda9 in a scratch clone | With the two #1125 commits reverted, `tests/test_findings.py` and `tests/test_findings_measure.py` gave 109 passed. With the #1159 code commits reverted, `tests/test_install_history.py` gave 16 passed. The second revert had one conflict in `_summary.py`, on adjacent lines, resolved by hand |
| C50 | F::test_recording_is_not_part_of_completing_a_run, `tests/test_review_agent_sign_off.py` | can't fail before: shows behavior the change keeps; the sign-off tests are unchanged; passes at 8b1fbc82 |
| C51 | F::test_a_fix_stores_its_commit_on_the_branch[accepted], F::test_a_fix_without_a_commit_on_the_branch_is_refused[unknown] | failed at 4be89615: `KeyError: 'code/001/c1/1'`, no refusal; passes at 8b1fbc82 |
| C52 | I::test_a_checkout_source_names_its_commit, I::test_a_vcs_origin_names_its_commit | failed at bc30749d: `IndexError: list index out of range`; the vcs test's stub was changed at f1d77fcc to patch `install.read`, with the same expectation; passes at 8b1fbc82 |
| C53 | I::test_an_install_before_the_interval_is_not_listed | failed at bc30749d: `KeyError: 'installs'`; passes at 8b1fbc82 |
| C54 | I::test_an_event_and_its_transcript_line_are_one_install[121-seconds, another-version, before-the-event] | failed at bc30749d: `KeyError: 'installs'`; passes at 8b1fbc82 |
| C55 | F::test_a_report_wfctl_cant_number_refuses_the_table_and_keeps_the_original[numbered, title-case], F::test_a_correction_that_only_changes_the_format_records | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C56 | F::test_a_correction_that_changes_more_than_format_is_refused, F::test_a_correction_that_only_changes_the_format_records | failed at 4be89615: no refusal, `KeyError: 'c1'`; passes at 8b1fbc82 |
| C57 | M::test_a_table_that_stops_parsing_keeps_what_was_read | failed at 91e4dd67: `AssertionError: assert [] == ['code/001/c1/1']`; passes at 8b1fbc82 |
| C58 | F::test_a_bad_entry_is_refused_with_its_reason[rule] | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C59 | F::test_an_opted_in_repository_keeps_the_full_record, M::test_an_opted_in_security_finding_keeps_its_rule_and_commits | failed at 4be89615: `ValueError: not enough values to unpack`; failed at 91e4dd67: same; passes at 8b1fbc82 |
| C60 | F::test_only_the_trunk_can_opt_a_repository_in, F::test_a_trunk_wfctl_cant_read_withholds | failed at 4be89615: no refusal; passes at 8b1fbc82 |
| C61 | F::test_a_second_refusal_keeps_the_first_copy_and_publishes_none_of_it | failed at 4be89615: no refusal; the measure-output assertion was added at 8b1fbc82; passes at 8b1fbc82 |

Several `KeyError`, `IndexError`, and `ValueError` lines above are a test reading a record the stub never wrote, not a plain assertion.

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | `_findings.py`, a bad group name, a run number with no folder, and a group with no completed run | supplemental: F::test_a_run_that_cant_be_picked_is_refused; can't fail before, added by the gap analysis; passes at 8b1fbc82 |
| G2 | `_findings.py`, a blank `ref`, a non-boolean `security`, non-list `commits`, and `deferred` without an issue | supplemental: F::test_a_field_of_the_wrong_shape_is_refused; can't fail before, same reason; passes at 8b1fbc82 |
| G3 | `_findings.py`, a correction that adds or drops lines after the last flagged one | supplemental: F::test_a_correction_that_changes_the_report_length_is_refused; can't fail before, same reason; passes at 8b1fbc82 |
| G4 | `_findings.py`, a fence closed by fewer marks than opened it | supplemental: F::test_a_fence_opened_with_more_marks_hides_a_shorter_one; can't fail before, same reason; passes at 8b1fbc82 |
| G5 | `_findings.py`, `ReviewError` from reading runs or resolving the trunk | no test: the message is passed through unchanged, and `tests/test_review.py` covers what raises it |
| G6 | `_sources.finding_records`, a `run.json` with no group or number, an entry that isn't a finding, a missing report file, and an unreadable `findings.json` path | no test: each drops a hand-edited record; C21, C31, and C57 cover the outcomes a user sees |
| G7 | `_record_install`, an origin that is a local directory | no test: it sets the same `source_commit` as the `--from` checkout C52 covers |
