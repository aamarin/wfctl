# Research: Finding records and install history (#1159, #1125)

Each entry settles one question the spec left to the plan. The spec, `design.md`, and the three records this branch proposes are the inputs, and none of their decisions is reopened here.

## R1. Where the finding code lives

- Decision: a new module, `wfctl/evidence/_findings.py`, holds the severity parser, the format check, the numbering, the table validation, the withheld-field rule, and the `findings.json` writer. `wfctl/evidence/_measure/_sources.py` imports the parser from it, and `wfctl/evidence/__init__.py` re-exports the names `cli.py` calls.
- Rationale: the level-3 record moves the parser "into the review context". wfctl has no review context. Review code is part of evidence and derivation, and `_review.py` is a top-level module that the import baseline places there. A new top-level module would need a new placement line in `.github/scripts/check_imports.baseline`, and that waits on `wfctl arch approve-imports`. A module inside the `evidence` package needs none, since `_sources.py` already imports `wfctl._review` from the same context. `_review.py` is already 2,407 lines, so adding about 300 more there makes it harder to read for no gain.
- Alternatives considered:
  1. `wfctl/_review.py`. We didn't choose this because of its size, and because the finding code reads the run folder and git but changes nothing `_review.py` owns.
  2. A top-level `wfctl/_findings.py`. We didn't choose this because of the baseline line and the approval it needs.
- Follow-up: the level-3 record `1159-finding-identity-from-report-position` says "into the review context". Its Decision sentence is amended on this branch to name `wfctl/evidence/_findings.py`, since the record is still proposed.

## R2. The severity parser and the format check

- Decision: `_SEVERITY_LINE` moves unchanged. Numbering counts the lines it matches, in order, exactly as `run_records` counts them today, including a match inside a fenced block. The format check is separate and runs only in `wfctl review findings`. It skips fenced blocks and lines indented by 4 spaces, and runs three patterns over every line that `_SEVERITY_LINE` didn't match:
  1. Shape 1, a line that opens like a finding: `^(?! {4})[\s*_#>|\-\[(.\d)]*(?:(BLOCKER|...|LOW|Blocker|...|Low)|(?<=\d\. )(?i:(blocker|...|low)))\b[*_]*\s*(:|—|–|-\s|\.\s|\|)`. The prefix class carries no backtick, so a severity word inside backticks never matches.
  2. Shape 2, a `Severity` field with a value outside the vocabulary: `^[\s*_#>|\-\[(.\d)]*Severity[*_]*\s*:[*_\s]*([A-Za-z]+)`, refused when the word isn't one of the nine.
  3. Shape 3, a heading `^#{1,4}\s+Finding\s+\d+\b` with no `_SEVERITY_LINE` match before the next heading or the end of the report.
- Rationale: these are the patterns the scan on 2026-12-14 ran over 7,323 reports, which flagged 134 lines with 6 false positives (spec, Known limitation). The scan scripts lived in a scratch folder that may be cleared, so the patterns are copied here. Leaving numbering unchanged keeps every historical count the same (FR-012c, test plan O27), and C16 compares the two.
- The agent sign-off's own reader, `last_run_blocker` with `_BLOCKER` and `_SEVERITY` in `_review.py`, stays separate. We planned to leave it unchanged, as the file list in `plan.md` still says. During implementation, we widened `_BLOCKER` to also match `Severity: Blocker`, since findings are numbered from that line and the sign-off could miss an open blocker written that way. `wfctl review findings` also refuses a format correction that removes a line the sign-off stops on. Both changes make the check stricter. It is case-blind on purpose, so it stops on forms the numbering parser doesn't count, and a gate that reads more lines than the count is the safe direction. "One rule" in the level-3 record means numbering and measurement, not the sign-off (plan review PR-013).
- `rule` is checked as a rule name: lower-case letters, digits, `/`, `.`, `_`, and `-`, starting with a letter or digit, at most 80 characters, such as `guard/notes-write`. A value that isn't a rule name is refused, so free text can't reach the published records through it (plan review PR-009).
- Edge: a report that quotes a finding in a fenced block gets that line numbered, as today. The reconciling agent sees it in the table and gives it a disposition such as `rejected` with evidence kind `doc`. Changing the count to skip fences would change historical counts, which FR-012c rules out. This means measure counts that quoted line as a rejected finding (plan review PR-010). The scan on 2026-12-14 skipped fenced blocks, so it didn't measure how often this happens. Implementation counts it over the same reports, and the count goes in the PR body.
- Alternatives considered: a group-specific vocabulary, such as no `MAJOR` in a code report. We didn't choose this because it changes the counts of historical reports that mixed words.

## R3. Which run, and which reports count

- Decision: `--run N` names a run folder. Without it, the command takes the group's highest-numbered run whose `run.json` has `completed_at`. The command refuses a run with no `completed_at`. It then judges each report again with `_review._roster`, and refuses the table when a report the run counted no longer counts, naming the report and the reason.
- Rationale: `check` leaves a run complete when a report changes afterwards (`_review.check` docstring). A report that no longer counts can't be numbered against the run's head, so the table would number findings in text the run never accepted.
- A `_review.run_at(agent_dir, group, number)` function reads one run by number, beside `latest_run`, so `_findings.py` never builds run paths itself.

## R4. Commits on the branch

- Decision: each `commits` value is resolved with `git rev-parse --verify <sha>^{commit}`, so an abbreviation of 7 or more hex digits is accepted and the full SHA is stored. The commit counts as on the branch when `_review.branch_commits(repo_root, "HEAD", refs)` lists it, with `refs` from `_review.trunk_refs`. An unknown SHA, an ambiguous abbreviation, or a commit the trunk reaches is refused.
- Rationale: FR-006 asks git, not the table. `branch_commits` is the same list the review check reads, so a commit the review counts as the branch's is the one the table may name.
- With no trunk found, the command stops with `_review.TRUNK_MESSAGE`, as `review start` does.

## R5. `escalated` and the security group

- Decision: `escalated` is accepted only when the trunk's review groups (`_review.trunk_config`) give the group the `testing-review` skill. The trunk alone decides this, since the branch's `wfctl.json` is the agent's to edit, and a branch that gave its `code` group that skill would otherwise allow `escalated` anywhere.
- Decision: whether a finding is a security finding is decided the other way, and fails closed. One function, `is_security_finding`, returns true when any of these holds:
  1. The group is security by `_review._is_security`, which checks the name and the `reviewing-security` skill, in the trunk's groups or in the branch's own `wfctl.json` at HEAD, as `_review_config.required` joins them. A group the branch adds with the `reviewing-security` skill is a security group on that branch, since its reviewers run that rubric there (plan review PR-040).
  2. The entry sets `security: true`.
  3. The entry sets `vulnerability` to `confirmed` or `weakness`. An agent that calls a `code` finding a vulnerability has said it's a security finding (plan review PR-003).
  4. The entry's `same_as` chain, followed in either direction within the run and back to earlier runs, reaches a security finding. A duplicate of a security finding describes the same defect, so its details are withheld too (plan review PR-039).
  `not-security` makes no entry a security finding, so it can't take a finding of a security group out of the rule.
- Decision: `review start` stores the group's skill in the `skill` field of `run.json`. `wfctl review findings` treats a run whose `skill` is `reviewing-security` as a security group's run. The group can come from an uncommitted `wfctl.json`, and once the run is over there's no way to read that file as it was. The field can only make wfctl withhold more.
- Rationale for the split: `escalated` loosens a rule, so a branch must not be able to widen it. Withholding protects disclosure, so any source that says "security" turns it on, and a branch that adds a security group can only make the record hold less.
- Rationale: the agent can edit the branch's `wfctl.json`, so a branch that renamed its testing group's skill could otherwise allow `escalated` anywhere. `_is_security` is the rule the agent sign-off already uses, so the two can't disagree on which group is security.
- Decision: a security finding with disposition `deferred` is refused. `resolving-engineering-findings` step 3 says a security finding can't be deferred, and this is the one place that rule is visible in an artifact, so it becomes a check (`a-rule-is-expressed-as-a-check`). The refusal tells the agent to use `unverified` with evidence kind `issue` or `held`. This adds one refusal the spec didn't list, and the test plan gains a case for it.

## R6. `same_as`

- Decision: a `same_as` value is a finding ID. It must name either another entry in the same table, or an entry in the `findings.json` of an earlier run of the same group. The command refuses an ID in a later run, in another group, in an earlier run with no `findings.json`, or in one that doesn't parse. Within one table, it follows `same_as` links and refuses a loop. The root of a chain is the first ID with no `same_as`.
- Rationale: the level-3 record. An earlier run's table is the only place the target can have a record, so a target without one is refused rather than accepted on trust.
- Consequence: runs are recorded in order. If the agent never recorded run 1, a run-2 entry can't link to it. The agent records run 1 first, which Step 5 asks for after every run.

## R7. Evidence kinds

- Decision: the fixed list is `test`, `check`, `code`, `issue`, `held`, `doc`, and `none`, as FR-008d proposes. Each kind maps to what `resolving-engineering-findings` section 5 says a row names:
  1. `test`: a test you ran and its result, for `applied` and `rejected`.
  2. `check`: a command or CI check you ran, such as `wfctl verify` or `ruff`.
  3. `code`: the file and line you read, for `rejected`.
  4. `issue`: the follow-up issue, for `deferred`, and for a filed security finding.
  5. `held`: a security finding held for the maintainer.
  6. `doc`: a record, a style guide, or a spec section, for `accepted` and for a rejected preference.
  7. `none`: no evidence, which fits `unverified` only.
- Pairings the command checks: `deferred` needs `issue`; `held` needs a security finding with disposition `unverified`; `none` needs `unverified`. An entry needs a `ref` unless its kind is `none` or `withheld_fields` withholds its `ref` (R8). No other pairing is checked, since the skill lets one disposition carry several kinds of evidence.
- Rationale: these pairings are the ones the skill states as rules. Any further pairing would be wfctl judging the evidence, which the record leaves to the agent.

## R8. The withheld-field rule

- Decision: `withheld_fields(entry, security, opted_in) -> tuple[str, ...]` is the one function that decides it. For a security finding in a repository that doesn't opt in, it returns `("summary", "evidence.ref", "rule", "commits")`. For any other finding, and for every finding when `opted_in` is true, it returns an empty tuple. Validation calls it twice. First it refuses a security entry that gives `summary`, `evidence.ref`, or `rule`. Then it stores `commit_count` in place of `commits`, and writes the returned list as `withheld`.
- Rationale: FR-008b. #1175 replaces the body of this function with the project's policy, and the format stays `findings 1`.
- A security entry that gives `commits` isn't refused, since wfctl needs them to check the branch and to count. When wfctl withholds, the SHAs are never written.
- Decision: `opted_in` is `_review.trunk_security_findings(repo_root)`, the same reader `wfctl issue create --security` uses, and it's true only when that reader allows filing. Every refusal that reader makes, such as a missing key, a branch that is the trunk, or a clone with no default branch on `origin`, counts as not opted in, so the command withholds instead of failing. The branch's own `wfctl.json` is never read for this (FR-008e).
- Rationale: the maintainer asked on 2026-12-14 that a repository opted in to filing security findings keep the full record, since filing already publishes the same details to the tracker. Reusing the filing reader keeps one setting and one trunk rule, and its refusals already cover the cases where a branch could turn the setting on for itself (`security-findings-filing-opt-in`, E1 and E4).

## R9. Writing `findings.json`

- Decision: the command validates the whole table first and writes once with `core.write_atomic`. A refusal writes nothing and leaves any earlier `findings.json` in place. Recording again replaces the file. The command prints the number of entries written and the path.
- Each counted report's SHA-256 is taken over its bytes as read, and stored under `reports` keyed by slot.

## R10. What measurement reads

- Decision: `_sources.finding_records(agent_dir)` reads every `reviews/*/runs/*/findings.json`. It emits one `finding-table` record per run, with `group`, `run`, `availability`, and a `reason` when a table is unreadable (`unparsable`, `unknown-format`) or partial (`report-changed`, when a report's SHA-256 no longer matches). It emits one `finding` record per entry, with the FR-013 fields. It never copies `summary` or `evidence.ref`. Both kinds carry `ts`, set to the table's `recorded_at`, or to the run's `completed_at` when a table that doesn't parse has no `recorded_at`. A table with neither time emits no record, and the run reads `not-recorded`.
- Rationale for the time: `read_records` in an older wfctl puts any record with no `ts` whose kind isn't in its `_UNTIMED` list into `damaged`, and the summary then warns that totals are partial (plan review PR-005). A record with a `ts` and an unknown kind is stored and ignored by the older summary. So giving both kinds a time keeps a records file written by this wfctl readable by the previous one, and `_UNTIMED` doesn't change.
- `merge` gives both kinds wholesale replacement, but only from a table that parses. Once a new read holds a `measured` or `partial` `finding-table` for a run, stored `finding` records for that run that the new read lacks are dropped, and a field the new entry left out isn't kept from the old one. Otherwise an entry re-recorded without `vulnerability` would keep the old value, which FR-010 rules out. A table that no longer parses replaces only its `finding-table` record, which then reads `unavailable`, and the stored `finding` records stay, since the records file keeps what it read once its source is gone (plan review PR-041).
- The records file format stays `measure-records 2`, since both kinds are timed and an older reader stores and ignores them.
- A run with no `finding-table` record reads, in the summary, as `{"availability": "unavailable", "reason": "not-recorded"}`.

## R11. The summary

- Decision: each run entry in `reviews` gains `dispositions`, either the unavailable value or an object with `raised`, `distinct`, `repeated`, `by_disposition`, `by_evidence`, and `slots`. Each slot holds the same counts plus `requested` and `observed` model, taken from the run entry's `reviewers`. A top-level `findings` block holds per-group totals, a `security` block, and the per-finding effort and verification list.
- Definitions:
  1. `raised`: entries in the run.
  2. `repeated`: entries whose `same_as` names a finding in an earlier run.
  3. `distinct`: chain roots counted once per group over every recorded run, so the group total is `raised - linked`. Per run, `distinct` counts roots first raised in that run.
  4. Security: `raised` per slot and run, `confirmed` as roots whose chain has an entry with `vulnerability: confirmed`, `unknown_classification` for entries with none, and each disposition with its evidence kind.
- `duplicates`: entries whose `same_as` names a finding in the same run, counted per run and per group beside `repeated`, since #1038 counts duplicates and repeats separately (plan review PR-008).
- Plan and testing pass entries, which `_entry` also builds, carry `dispositions: {"availability": "unavailable", "reason": "no-run-folder"}`, since they have no run folder to hold a table (plan review PR-007).
- Verification (FR-016) is worked out in `_summary.py` at read time. Only a `verify` event of the full kind counts. A light verify runs only the tests whose names match the changed files, so its exit 0 doesn't show a fix holds (plan review PR-011). A correcting commit is verified when a later completed run of the same group lists it in `commits`, has a `finding-table`, and has no entry whose chain root is the fixed finding's root, or when a `verify` event after the commit's time has `exit` 0. Otherwise it's unverified. A later run with no table doesn't verify, since nothing shows the finding wasn't raised again. A security finding whose entry lists `commits` as withheld reads `withheld`. In an opted-in repository the entry keeps its commits, so its verification is worked out like any other finding's.
- Effort: each finding carries `commit_count`, and `tokens` is `unavailable` with reason `not-attributable` (#1180).

## R12. The install event

- Decision: `install_skills_cmd` calls one new function after the final `_save_manifest(repo_root, manifest)`. When `core.is_detached(repo_root)` is true, it prints `⚠ HEAD names no branch, so this install isn't on the measurement timeline` and writes nothing. Otherwise it appends one `install` event per layer written in this run, to `resolve_agent_dir(repo_root, resolve_branch(repo_root))`.
- Fields: `layer`, `wfctl_version`, `content_hash`, `source_kind`, and `source_commit` when there is one. `source_kind` is `directory` for `--from`. Otherwise it's the running wfctl's `install._provenance.read().kind.value`, one of `vcs`, `directory`, `archive`, `index`, or `unreadable`. `content_hash` is the one whole-bundle hash the install already computes, so every layer's event carries the same value.
- `source_commit`: for `vcs`, the origin's recorded commit. For `directory`, only from `--from` or an editable install such as `uv run`, since the checkout behind a copied install can move on after the copy. The value is the output of `git -C <checkout> rev-parse HEAD` when the directory is inside a git checkout, and absent otherwise, such as for a snapshot folder (plan review PR-014). A checkout with uncommitted edits still records its HEAD, and the content hash is what tells the two apart. No other kind has one.
- Rationale: the provenance reader is the one place the install origin is parsed (`install-origin-parsed-once`), and its kinds name a shape, never a path. A failure while appending is printed as a warning and doesn't fail the install, since the manifest is already saved and the files are in place.
- `_EVENT_FIELDS` gains `layer`, `wfctl_version`, `content_hash`, `source_kind`, and `source_commit`.
- Measurement: `_method_at` reads the hash from `install` events, and the transcript `install` record keeps its hash unknown.
- One install, two records: after this change, a Claude Code install leaves both an `install` event and a transcript `install` record (plan review PR-002). The summary treats a transcript record as the same install as an event when the event's `wfctl_version` equals the record's `version` and the two times are within 120 seconds of each other, and lists the event alone. Install output is printed after the manifest save and the event append, so the transcript time follows the event's by the length of one tool call. A transcript record with no matching event is listed with `hash: unknown`. The summary's `identity` gains `installs`, listing each install in the interval with `ts`, `layer`, `version`, `hash` (a value or `unknown`), and `source` (`event` or `transcript`). A run whose `run.json` has no `method.bundle` takes its bundle from the latest install event before its start.

## R13. Skills this branch edits

- `fanning-out-code-review` Step 5: after the table is reported, record it, with the command, the file shape, and what to do on each refusal. Step 4 gains the check for concerns written outside the format (FR-012e) and the format-correction request (FR-012f). Step 2 is left alone, since #696 is likely to edit it.
- `code-review` and `reviewing-security`: one rule each, saying every actionable finding uses the recognized severity form whatever the verdict (FR-012d). Neither skill is upstream-derived. `vendor-upstream-skills` was checked, and their frontmatter names no upstream source.
- `testing-review` and `plan-review` are left alone. Plan-review findings are out of scope, and a testing group's reports use the same severity lines, which the existing rubric already asks for.

## R14. How a format correction reaches the run folder

- Decision: when `wfctl review findings` refuses a report for its format, the refusal copies `<slot>.md` to `<slot>.before-format.md` in the same run folder. As a result, a corrected report can't skip the comparison below (plan review PR-043, decided by the user on 2026-12-14). The refusal writes the copy only when none exists, since a second refusal would otherwise save a partly corrected report as the original. The coordinator then asks the reviewer that wrote the report to rewrite its format only, and writes the corrected report over `<slot>.md` with its own file tools. `relay` isn't used, since it refuses to overwrite a report and acts only on the latest run. For a one-shot reviewer, such as a Codex reviewer, the coordinator starts the same model again with the original report and an instruction to change only the format.
- The check that only the format changed is wfctl's, not the coordinator's, since the coordinator would be checking its own request (plan review PR-037). When `<slot>.before-format.md` exists, `wfctl review findings` compares it with `<slot>.md` line by line and refuses the table unless all of these hold:
  1. Every line the original's format check didn't flag is unchanged, including `Relayed`, `Relayed-at`, and `Reviewed` lines, every recognized severity line, and the verdict (plan review PR-038).
  2. Each flagged line of shape 1 or 2 is replaced by exactly one line that `_SEVERITY_LINE` matches. For shape 1, the severity word is the original's, compared case-blind, and the text after the word and its separator is unchanged. For shape 2, whose original word is outside the vocabulary, the reviewer picks the word, and the text after it is unchanged.
  3. For each flagged heading of shape 3, the only change is one inserted line right after it that `_SEVERITY_LINE` matches.
  As a result, a correction can't drop a finding, add one, or lower a recognized BLOCKER, which `last_run_blocker` reads for the agent sign-off. A correction that fails the comparison is a new review, so the coordinator restores the original and starts a new run. The refusal names the first line that differs.
- A correction can also add lines in two cases, and every original line still stays. A report that ends `Request changes` with no numbered finding takes one severity line for each concern it wrote as prose, since none of its lines are flagged and no other rewrite would be accepted. A flagged heading takes its severity line after a blank line too, as the security rubric lays it out.
- The corrected report still has to count. `wfctl review findings` judges it again against the run's head (R3), and the `Reviewed` line and the verdict are unchanged, so it counts.
- The roster reads only `<id>.md`, so the copy is never counted. `findings.json` stores the corrected report's SHA-256.
- The copy is stored the same way as the original report. It stays in the run folder, which `wfctl store state` pushes with the reports, and nowhere else. wfctl never copies its text into `findings.json`, the spec folder, or the output of `wfctl measure`. This means the copy adds no new place where a security report's details could be published, and #1175's storage policy covers both files (`finding-records-beside-reports`, A4).
- Rationale: FR-012f asks for a correction without a new review, and plan review PR-001 found no write path for it. This path adds no command.

## R15. The threat model for the withholding rule

- Decision: the withholding rule is a security control, since it keeps an unfixed vulnerability's details out of files that can be pushed. So `security-change-needs-threat-model` applies, and `finding-records-beside-reports` gains a `## Threat model` section on this branch before any code (plan review PR-004). The repository's `THREAT_MODEL.md` is committed, so `security-record-needs-baseline` adds no pass.
- Consequence: `wfctl arch agent-accept` refuses a record with a threat model, so the maintainer accepts `finding-records-beside-reports`. The maintainer accepted it on 2026-12-14, after the threat model gained W9 and W10 for the opt-in setting (R8) and A5 for the full record it keeps.

## Not resolved here

- #696's agreement to read `findings.json` and never write it. This blocks implementation, not the plan.
