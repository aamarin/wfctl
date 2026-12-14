# Finding records and install history (#1159, #1125)

Contexts: evidence-and-derivation, install-and-drift, design-method

Mode: auto-approve. Each gate's answer is written here with its basis, and the maintainer approves at the PR. Two decisions belong to the maintainer by the issues' own text, the record format (#1159) and where install history goes (#1125). Both are written as proposed records with a recommendation, and neither is accepted by the agent.

## Problem Statement

After a review run is reconciled, the branch holds a record of every finding the run raised, what was decided about it, and which commit fixed it. Every skill install leaves a record that a later install doesn't overwrite. As a result, `wfctl measure` counts distinct, duplicate, rejected, and fixed findings per stage and reviewer, and names the bundle each review ran on, without anyone reading a transcript.

## Level 1: what changes for the user

Two issues, delivered together and verified separately:

1. **#1159, finding records.** After `wfctl review check` completes a run, the agent records its disposition table with `wfctl review findings <group> --file <table.json>`. wfctl numbers the findings in each counted report, refuses a table that leaves one out, and writes `findings.json` in the run folder. `wfctl measure` then reports, per group and per reviewer slot, how many findings were raised, how many were distinct defects, how many repeated an earlier run's, and how many were applied, accepted, rejected, unverified, or deferred, with the correcting commits. A run nobody recorded reads as unavailable, never zero.
2. **#1125, install history.** Each `wfctl install-skills` appends one `install` event per layer to the branch's event log after the manifest is saved. `wfctl measure` lists every install in the measured interval with its hash, and dates each review run's bundle from the install before it. An install made before this change, seen only in a transcript, reads its hash as unknown.

The "minimal stage and reviewer attribution" in the handoff is read as these two joins, and nothing more:

1. **Stage.** A finding's stage is its review group (`security`, `code`, `testing`, or a custom group). Plan-review findings and PR comments aren't in scope, since they have no run folder.
2. **Reviewer.** A finding's reviewer is its slot, joined to the model `run.json` requested and the model the transcript observed, which measurement already reads.

Basis: the #1143 PR body says "Until #1159 ships, new, repeated, and resolved findings read as `unavailable`", and `_summary.py` already joins slots to requested and observed models (`_mismatches`). No other attribution gap is named in either issue. If the maintainer meant the token-stage classifier in `_summary._stage`, that's a separate change and is listed under Not Doing.

Level 1 gate: the behavior is complete, since both issues' acceptance criteria map to one item each above, and every acceptance criterion has a test named in the test plan.

## Level 2: what moves

Two records, both proposed and waiting on the maintainer:

1. **Finding records** (`finding-records-beside-reports`). The agent decides dispositions and links. wfctl numbers findings, checks coverage and commits, and writes `findings.json` in the run folder. Measurement copies only structured fields into the published spec folder. Recommended over a Markdown table in the run folder (no completeness check), the spec folder (publishes typed text), and commit trailers (no home for rejected or deferred findings).
2. **Install history** (`install-history-in-event-log`). Recommended over a history file beside the manifest, because the worktree, and the history file with it, is removed before the measurement that compares branches runs.

Gate answers per context:

1. evidence-and-derivation: both records.
2. install-and-drift: `install-history-in-event-log`.
3. design-method: `finding-records-beside-reports`, since `fanning-out-code-review` Step 5 gains the recording step.

### Security findings and #1175

A security finding is any finding in the `security` group, or one the agent marks `security` in another group. It uses the same finding model as every other finding, and no separate vulnerability record exists.

Not every security finding is a vulnerability. A finding can be a false positive, a duplicate, a hardening recommendation, or a concern that needs more checking. The disposition says what was done about a finding, so it can't say which of these it was. That's why each entry gains an optional `vulnerability` field: `confirmed`, `weakness`, or `not-security`, read as unknown when absent. The agent sets it from the check it already makes in `resolving-engineering-findings` ("Leaves a security weakness"). wfctl stores it without judging it, and #1088 and #871 keep the judgment of whether it's right.

Until #1175 sets a storage policy, a security finding's record keeps only metadata that discloses nothing: its ID, group, run, slot, severity, disposition, evidence kind, `same_as`, `vulnerability`, and its count of correcting commits. wfctl refuses a summary, an evidence ref, and a rule name, checks each commit is on the branch, and stores the count instead of the SHAs. A commit SHA beside "security finding" says which commit fixed a vulnerability, which breaks coordinated disclosure before the fix ships. The details stay in the conversation, as `resolving-engineering-findings` already requires.

Each security entry lists what wfctl withheld, as `withheld`, so a reader reports "withheld" rather than "not recorded". The fields stay in the `findings 1` format, and the rule that picks the withheld fields lives in one function. As a result, #1175 replaces that function with the project's policy, and no reader or format changes. This is an interim storage rule, not a limit of the model.

Until #1175 ships, the rule applies in every repository whose trunk leaves `file_security_findings` off. A repository whose trunk sets it to `true`, such as this one, already publishes its security findings to the tracker, so its records keep every field and list nothing as withheld. wfctl reads the setting from the trunk, as `wfctl issue create` does, so a branch can't turn it on for itself. Other projects may need stricter rules, and #1175 sets each project's policy in its configuration, with local-only storage as the default. This branch doesn't change where the state directory syncs, doesn't add a destination, and doesn't wait on #1175. A non-security record's summary sits in the run folder beside the report it came from, which is the same exposure the report already has, and #1175 covers both.

### What measurement gets for security findings

1. Security findings raised, per slot and per run.
2. Confirmed vulnerabilities, counted once per defect through `same_as`.
3. Rejected, duplicated, corrected (`applied` or `accepted`), deferred, and unresolved (`unverified`) counts. A security finding can't be deferred under `resolving-engineering-findings`, so an unfixed one reads `unverified` with evidence kind `issue` when filed, or `held` when held for the maintainer.
4. The evidence kind behind each disposition, from a fixed list.
5. Effort: each finding's correcting commit count, and each run's tokens, review time, and commits before the next run, which measure already reports. Token effort per finding needs the stage classifier in #1180, so it reads `not-attributable`. A security finding's verification reads `withheld`, since it needs the commit SHAs.

## Level 3: structure

1. evidence-and-derivation: `1159-finding-identity-from-report-position`. A finding's ID is its group, run, slot, and position among the report's severity lines. A repeat or duplicate carries `same_as`, and the chain's root is the defect's identity. The severity parser moves from `_measure/_sources.py` into `wfctl/evidence/_findings.py`, beside the review code, so the coverage check and the measurement count with one rule.
2. install-and-drift: no structural choice. The change is one `append_event` call after `_save_manifest`, with no credible alternative shape.
3. design-method: no structural choice. The change is one added step in `fanning-out-code-review` Step 5.

## Level 4: implementation notes

1. `wfctl review findings <group> [--run N] --file <path>` takes a JSON list. Each entry has `slot`, `n`, `disposition`, an `evidence` object with a `kind` and a `ref`, and optionally `same_as`, `rule`, `commits`, `summary`, `security`, and `vulnerability`. A security entry is stored with `commit_count` and `withheld` in place of the withheld fields. `--run` defaults to the group's latest completed run. The command refuses a run that isn't complete.
2. The command refuses the whole table, writing nothing, when a counted report holds a malformed finding line or ends in `Verdict: Request changes` with no recognized finding (spec FR-012a, FR-012b), when an entry names a finding wfctl didn't number, a numbered finding has no entry, a disposition isn't one of the six (`escalated` is allowed for a `testing-review` group only), `applied` or `accepted` names no commit, a commit isn't on the branch, or `same_as` is invalid. Re-recording a run replaces its `findings.json`, so the agent can correct a table.
3. `findings.json` holds `format: "findings 1"`, the run, each numbered report's SHA-256, and the entries. A field nobody gave is left out, never written as null or zero.
4. Measurement gets a `finding` record kind with `id`, `group`, `run`, `slot`, `severity`, `disposition`, `evidence_kind`, `same_as`, `security`, `vulnerability`, `rule`, `commits`, `commit_count`, and `withheld`. It copies no summary and no evidence ref. The summary adds counts per run, per group, and per slot, and a security block with confirmed vulnerabilities.
5. Verification later is derived and not written. A correcting commit counts as verified when a later completed run of the same group covers it and no finding in that run has `same_as` pointing back to the fixed finding, or when a `verify` event after the commit exited 0. With neither, it reads as unverified.
6. The `install` event carries `layer`, `wfctl_version`, `content_hash`, `source_kind`, and `source_commit` when there is one. `_EVENT_FIELDS` in `_sources.py` gains those names, and `_method_at` reads the hash from install events.

## Recommended Direction

Build both records as proposed, because each fixes its issue with one writer and one reader and changes no existing gate. The finding record keeps the agent's judgment and wfctl's bookkeeping on separate sides, and that split is what makes the first acceptance criterion testable. The install event reuses the log measurement already reads. As a result, #1125 needs no new reader, and its acceptance criteria don't depend on #1159's.

Variations set aside:

1. Recording findings inside `review check`, so a run can't complete without them. Set aside because it changes what review completion requires, which this batch's rules forbid.
2. One shared "evidence record" type for findings and installs. Set aside because the two have separate owners, and the handoff requires that neither depends on the other.
3. A finding identity from a text fingerprint. Set aside in the level-3 record.

## Key Assumptions to Validate

- [x] Reviewers start each finding with one severity line. Checked on 2026-12-14 over the 7,323 reports in this machine's state directories: 128 lines are findings in an unrecognized form, so the table check refuses a report holding one (spec FR-012a).
- [ ] The state directory exists or can be created when `post_create` runs `install-skills`. `resolve_agent_dir` creates it (`core/_paths.py:1535`), so the open question is only a worktree with no branch. Test by running `workmux add` in a scratch repository.
- [ ] #696 can brief a later round from `findings.json` without needing a reviewer's own text beyond the summary. Confirm with #696's owner before implementation.

## MVP Scope

1. `wfctl review findings`, `findings.json`, and the moved severity parser.
2. `fanning-out-code-review` Step 5: record the table after reporting it.
3. `install` events from `install-skills`.
4. `wfctl measure` reading both: finding counts per run, group, and slot, and installs per interval.
5. Tests for each acceptance criterion of #1159 and #1125, kept in separate test files so each issue's criteria are verified on their own.

## Not Doing (and Why)

- Plan-review findings and PR comments. They have no run folder, and #1039 owns the plan-review method.
- Judging whether a finding was a real defect, or which stage should have caught it. #1088 and #871 own that.
- The token-stage classifier in `_summary._stage`. The maintainer left it out, and #1180 tracks it.
- Where security findings are stored and synced. #1175 owns that.
- A gate that refuses to complete a run without findings. Changing review requirements is out of scope.
- Editing `resolving-engineering-findings`. #1167 owns its rules, and Step 5 of `fanning-out-code-review` points at it.

## Contract with other streams

- **Produces:** `findings.json` (format `findings 1`) in each run folder, and `install` events in `events.jsonl`.
- **Consumes:** run folders and reports (review context), `events.jsonl`, the `#1167` disposition vocabulary.
- **#696 reads** `findings.json` and must not write it. A new field is added only by a format bump agreed on #1159.
- **Shared files this branch changes:** `wfctl/evidence/_findings.py` (new: the parser and the finding code), `wfctl/_review.py` (one function to read a run by number), `wfctl/evidence/_measure/_sources.py`, `_records.py`, and `_summary.py`, `wfctl/cli.py` (install event and the new command), and `wfctl/agents/skills/fanning-out-code-review/SKILL.md` Steps 4 and 5. #696 likely edits the same skill's Step 2, so Step 5 alone is this branch's.
- **Needs from others:** the maintainer's accept on the two proposed records, and #696's agreement on the contract. Nothing needs another stream merged first.

## Open Questions

1. Answered by the maintainer on 2026-12-14: finding records go in `findings.json` in each run's folder, as recommended.
2. Answered by the maintainer on 2026-12-14: install history goes in the branch's event log as `install` events, as recommended.
3. Answered by the maintainer on 2026-12-14: "minimal stage and reviewer attribution" means only the two joins in Level 1. The token-stage classifier stays out of this branch and is tracked in #1180.

## Software design decisions

- docs/architecture/design/1159-finding-identity-from-report-position.md — a finding's ID is its place in a report, and repeats link with `same_as`

The install-and-drift and design-method contexts make no structural choice at level 3, and each has a claim saying so.
