# Plan review scan for #696

## Review 2026-12-14T13:09Z

- Verdict: unsatisfied
- Reviewed: plan.md 61afe7bcabb2be4229ffc88f1a9a5ffd72d006d9, spec.md f7ad47aa94dd8d5fb4faa149ca58cc29caf84ed1, .specify/memory/constitution.md absent, design.md 89b71450ebfe36ac05bd887c4e4153b3da55fe35, docs/architecture/design/696-brief-written-at-start.md 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5, docs/architecture/review-brief-from-records.md e058b1296aeb01dd574fbca96f687baa55d21271, docs/architecture/review-covers-unreviewed-commits.md 24c4b0e1c20ef1fa397c6e861eaf907785b28769, research.md 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17, data-model.md 55912ee57391b983a0d452c1b8bcbf8e3dba1d92, quickstart.md d3dfda2380c01b6cd9f0e05f0ad33f6b70444685, contracts/brief-file.md 0930d66b36d22b8212c090edfb9ccfea0f3c5b0e, contracts/review-start-output.md 5c9cff4ab13767d4586ec0ea757a898c40fd31e9, contracts/dispatch-bullet.md 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf, test-plan.md 153ba166333ae0c4461271ce5b03f2983a8606f1, testing-review.md f116c2315c66a81dc7264224ddc95c6e9ad1a8c2
- Review type: full (no earlier report, and no plan copy)
- Open: BLOCKER 1 · MAJOR 7 · MINOR 9 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/696-rereview-context/plan-review.md
- Reason: first

The worktree guard refused the plan copy (`cp` into the spec folder), and it wasn't worked around. The report's `## Review scope` says so, and the next run reviews in full.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-012, PR-016) |
| Architecture and boundaries | Outstanding (PR-017) |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Testing adequacy | Outstanding (PR-001 to PR-010, carried from TR-001 to TR-010) |
| Security and reliability | Outstanding (PR-013, PR-014) |

### Findings

- **PR-001, BLOCKER, open.** TR-001: FR-011 keeps `review start`'s refusal when the latest run's `run.json` can't be read, and no obligation or case shows it. A lenient reader used for the latest run would pass every planned case and change run numbering.
- **PR-002, MAJOR, open.** TR-002: the dispatch contract doesn't place the `Brief:` line, and `judge` needs the verdict on a report's last line, so a trailing `Brief:` line leaves the report uncounted.
- **PR-003, MAJOR, open.** TR-003: the missing `earlier` line on a first run is tested below the CLI, the up-to-date and sign-off paths have no CLI case, and C7 has no way to inject recorded findings.
- **PR-004, MAJOR, open.** TR-004: no case shows the `sha256` field matches the file's bytes, or that the same inputs build the same bytes.
- **PR-005, MAJOR, open.** TR-005: the brief is written before the new run has reports, so the current-run half of C4 can't fail.
- **PR-006, MAJOR, open.** TR-006: no case shows a run recorded with zero findings, and C22 covers only the contract's four example lines.
- **PR-007, MAJOR, open.** TR-007: a parseable `run.json` of the wrong shape isn't covered, and the builder would raise after `_tally_round` and the folder `mkdir`, refusing the run.
- **PR-008, MINOR, open.** TR-008: the `(in this run)` and `(earlier)` markers, a missing commit object, and an unavailable reviewer have no case.
- **PR-009, MINOR, open.** TR-009: FR-016 relies on an existing test the plan doesn't name, and C12 doesn't pin the three `Brief:` values.
- **PR-010, MINOR, open.** TR-010: SC-005 has no row, and C3 doesn't say what it compares against.
- **PR-011, MAJOR, open.** FR-006 lists every commit, but R-005 and contract rule 5 replace the list with one line when no findings were recorded, which is every run on this branch. The `no recorded finding` label isn't in the spec either.
- **PR-012, MINOR, open.** The contracts leave three shapes open: what `## Findings` shows for an unreadable run, how a run list with both a range and a gap is written, and where the heading's `<branch>` comes from when `start` gets `branch=None`.
- **PR-013, MINOR, open.** R-008 quotes only summary, reason, and check. `path`, `id`, `priority`, and `issue` reach the brief unquoted, only `\n` and `\r` are folded, and backslashes aren't escaped.
- **PR-014, MINOR, open.** The lenient read covers `start` only. `reviewed_commits` still reads every `run.json` strictly on `review check`'s note path, so with a broken earlier record the run starts but its note isn't written, and R-003 doesn't say so.
- **PR-015, MINOR, open.** `changed_tests.py` maps `wfctl/evidence/_brief.py` to `tests/test_brief*.py`, so `tests/test_review_brief.py` isn't run by a light verify of that module.
- **PR-016, MINOR, open.** Quickstart step 3 expects a line without `none completed`, but run 001 never completes there. Step 1 points at a session handoff, and the walkthrough spends real rounds against the cap.
- **PR-017, MINOR, open.** The dispatch-bullet contract updates one of the fan-out skill's two "six" counts, and the existing test's number words stop at "seven". R-011's one-hunk claim couldn't be checked, since no #1174 branch is in the clone.

## Review 2026-12-14T13:17Z

- Verdict: satisfied
- Reviewed: plan.md 61afe7bcabb2be4229ffc88f1a9a5ffd72d006d9, spec.md f7ad47aa94dd8d5fb4faa149ca58cc29caf84ed1, .specify/memory/constitution.md absent, design.md 89b71450ebfe36ac05bd887c4e4153b3da55fe35, docs/architecture/design/696-brief-written-at-start.md 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5, docs/architecture/review-brief-from-records.md e058b1296aeb01dd574fbca96f687baa55d21271, docs/architecture/review-covers-unreviewed-commits.md 24c4b0e1c20ef1fa397c6e861eaf907785b28769, research.md 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17, data-model.md 55912ee57391b983a0d452c1b8bcbf8e3dba1d92, quickstart.md d3dfda2380c01b6cd9f0e05f0ad33f6b70444685, contracts/brief-file.md 0930d66b36d22b8212c090edfb9ccfea0f3c5b0e, contracts/review-start-output.md 5c9cff4ab13767d4586ec0ea757a898c40fd31e9, contracts/dispatch-bullet.md 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf, test-plan.md df9c764c1845b1111165ca0e8f780653725f4650, testing-review.md 53bc0177e8468393f01eca9990d08c89b370c7c1
- Review type: full (the earlier review made no plan copy)
- Open: BLOCKER 0 · MAJOR 7 · MINOR 10 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/696-rereview-context/plan-review.md
- Reason: correction
- From fixes: 1

The plan copy was made this time, and it hashes to the `plan.md` identity above. TR-011, the new finding that PR-018 carries, came from the fix for TR-001, which is why `From fixes` is 1.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-011, PR-012, PR-016) |
| Architecture and boundaries | Outstanding (PR-017) |
| Adversarial implementation and verification | Outstanding (PR-015) |
| Testing adequacy | Outstanding (PR-002 to PR-010, PR-018; PR-001 fixed) |
| Security and reliability | Outstanding (PR-013, PR-014) |

### Findings

- **PR-001, BLOCKER, fixed.** Fixed by `test-plan.md` O24 and C23, which show `review start` still refuses on an unparsable latest `run.json` and writes no run folder or brief, and by O16 and C15, which now break an earlier run with a readable later run on disk.
- **PR-002 to PR-017, open as in the earlier section.** Only `test-plan.md` and `testing-review.md` changed since that review, and each of these still holds against the current inputs. The report gives each one's evidence.
- **PR-018, MINOR, open.** TR-011: C23 triggers the latest-run refusal with unparsable JSON only. `latest_run` also refuses a non-object and a record with no string `head`, and no case shows those.

## Review 2026-12-14T13:29Z

- Verdict: satisfied
- Reviewed: plan.md 9c0ca3968217f23c16e8fc2f7a5eed0be929ca73, plan-review.plan.md 61afe7bcabb2be4229ffc88f1a9a5ffd72d006d9 (base), spec.md 3631191c5c088f7b28ef0efeab3de18143e4962f, .specify/memory/constitution.md absent, design.md 89b71450ebfe36ac05bd887c4e4153b3da55fe35, docs/architecture/design/696-brief-written-at-start.md 7339f91b3fdd961c34be33adf7d3c5aa9eb626d5, docs/architecture/review-brief-from-records.md e058b1296aeb01dd574fbca96f687baa55d21271, docs/architecture/review-covers-unreviewed-commits.md 24c4b0e1c20ef1fa397c6e861eaf907785b28769, research.md 0c76ab2fcf65ba36654a5a1b894d18fa736c7a17, data-model.md 55912ee57391b983a0d452c1b8bcbf8e3dba1d92, quickstart.md d3dfda2380c01b6cd9f0e05f0ad33f6b70444685, contracts/brief-file.md 0930d66b36d22b8212c090edfb9ccfea0f3c5b0e, contracts/review-start-output.md 5c9cff4ab13767d4586ec0ea757a898c40fd31e9, contracts/dispatch-bullet.md 1e85ccdc42971b1c6d64737afdae7e5baa1b38cf, test-plan.md b3ef8691126e73900bbfe1f30b92d04b3ad96fa5, testing-review.md 830f7e813ccc0449402e960e6ab7d94f18bcc210
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 6 · MINOR 11 · Fixed since the earlier review: 2
- Detail: /home/pfms/wfctl-specs/696-rereview-context/plan-review.md
- Reason: changed-input
- From fixes: 2

Analyze changed `spec.md` FR-006 and the plan's test file name, which is why this review ran. The worktree guard refused the plan copy again, so `plan-review.plan.md` still holds the base, and the next run reviews in full. TR-012 (PR-019) and PR-020 both came from analyze's fixes.

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-016, PR-020; PR-011 fixed) |
| Architecture and boundaries | Outstanding (PR-017) |
| Adversarial implementation and verification | Resolved (PR-015 fixed) |
| Testing adequacy | Outstanding (PR-002 to PR-010, PR-018, PR-019; PR-001 fixed) |
| Security and reliability | Outstanding (PR-013, PR-014) |

### Findings

- **PR-011, MAJOR, fixed.** The amended `spec.md` FR-006 now states R-005's rule, including `no recorded finding` and the one-line case.
- **PR-015, MINOR, fixed.** `plan.md` names `tests/test_brief.py`, which `changed_tests.py` selects for `wfctl/evidence/_brief.py`.
- **PR-017, MINOR, open, narrowed.** #1174 merged and left the dispatch list at six, so only the second count, "with the six instructions above", is still missed by the contract. `tasks.md` T037 names both counts.
- **PR-019, MINOR, open.** TR-012: O19 gives two outcomes when no earlier run was recorded, and C18 doesn't pin the contract's fixed sentence.
- **PR-020, MINOR, open.** User Story 2's lead paragraph, the spec's Validation Strategy, and the plan's Structure Decision still describe the state before the FR-006 amendment and the rename.
- **PR-002 to PR-010, PR-012 to PR-014, PR-016, PR-018, open** as in the earlier section. The report gives each one's evidence.
