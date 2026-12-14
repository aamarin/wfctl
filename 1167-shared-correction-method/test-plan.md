# Test plan: Shared method for resolving engineering findings

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 219017851b8c60cd562bbc7fed82726ff4e6287b |
| spec.md | 5e4afb1ff638d80bd1fcffacedec545ed8139916 |
| plan.md | 9c35c2ffc7a50a8abae94462d5b099b50658e71e |
| research.md | e72e4483d34d6639d04fc434cae2b9b051adb47f |
| data-model.md | d391f34d9a8a142388fe23c5bae9b3c89283c6c7 |
| quickstart.md | e39e7d37bcd80aef9aa6f51201d7047dd4c8a39d |
| contracts/fix-commit-trailers.md | c385fdeb2026ffebb4723d3dfa79b00da17cfd53 |
| issue #1167 | 3c5c8e2668b645a8dab64f818850d058a6f0b9fd |
| issue #595 | e1737304178eec396798df54a65ca7b04d9f6ede |
| issue #951 | 12febbffb3995ec8dae86bfad5a61d442221aef1 |
| docs/architecture/findings-resolved-by-shared-method.md | cb1d061d8f8ebaf7afea724f641b1994fa7f07e4 |
| docs/architecture/fix-commit-names-corrected-rule.md | 36f06231532c98fd1f284eab428f410fdadccd33 |
| docs/architecture/design/1167-correction-method-layout.md | 7c43e17f4a50b55c931e6193df5ead56d810dc07 |
| docs/architecture/agent-signs-off-at-round-cap.md | 34dd09f685d78e03cc16e40bcb3f72c0109af750 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

`vendor-upstream-skills.md` and `NOTICES.md` get no row, since this change
edits them.

## Policy

`docs/architecture/testing-policy.md` applies. The change edits
`wfctl/agents/`, so it's agent-facing and claims no exemption. Every case
marked `yes` under `Fails before` commits its failing test before the skill
text that makes it pass. The author also runs `uv run wfctl install-skills
--agent claude` and exercises the changed skills, as the policy's rule for
`wfctl/agents/` says.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1167 AC1; findings-resolved-by-shared-method | `resolving-engineering-findings/SKILL.md` ships and states M1, M2, M3, M4, and evidence-backed rejection, each as its own instruction | unit | planned | C1 |
| O2 | FR-010; 1167-correction-method-layout | `fanning-out-code-review`, `code-review`, `testing-review`, `commands/plan-review.md`, and `commands/speckit.implement.md` each name `.agents/skills/resolving-engineering-findings/SKILL.md` by path, and `reviewing-security` doesn't | unit | planned | C2 |
| O3 | issue #1167 AC2; fix-commit-names-corrected-rule | The skill gives the count commands and says to reassess before a third correction when two earlier commits name the same rule, naming `references/reassessment.md` in that step | unit | planned | C3 |
| O4 | fix-commit-names-corrected-rule | The count commands, run in a repo whose fix commits carry `Corrects` and then `Co-Authored-By`, list one line per earlier correction of the rule, and a distinct rule adds nothing to another's count | integration | planned | C4 |
| O5 | issue #1167 AC2 | Replaying #1128's guard corrections reaches reassessment at the second correction, and a branch with two fixes to distinct rules doesn't | walkthrough | planned | C5 |
| O6 | FR-008; issue #1167 AC3 | `references/reassessment.md` requires the intended outcome and binding decisions, the failure or remaining uncertainty, the earlier corrections and their assumptions, the alternatives with the reason for the choice, and the affected verification obligations; offers continue, redesign, and escalate; and says it never accepts a risk | unit | planned | C6 |
| O7 | issue #1167 AC3 | Replaying #1146's Markdown reader corrections produces a reassessment with all five parts that chooses redesign | walkthrough | planned | C7 |
| O8 | issue #1167 AC4; agent-signs-off-at-round-cap | The skill says a material finding, an unverified material finding, and any security finding can't be deferred, accepted as a risk, or covered by an agent sign-off, and that a nonmaterial finding can be deferred with a follow-up issue | unit | planned | C8 |
| O9 | issue #1167 AC4 | The skill defines materiality by its five consequences: a requirement, security, an accepted record, supported behavior, and a verification obligation | unit | planned | C8 |
| O10 | issue #1167 AC4 | At the round cap, a material finding left unverified isn't deferred or signed off by the agent, and a nonmaterial one is deferred with an issue | walkthrough | planned | C9 |
| O11 | issue #1167 AC5; fix-commit-names-corrected-rule | The skill says a fix that changes an accept or reject rule tests both outcomes (M1), and a fix that handles only some of a finding's cases names each remaining one in a `Left-open` trailer (M3) | unit | planned | C1, C10 |
| O12 | issue #1167 AC5 | Replaying a partial fix from #1088's sample leaves its remaining forms in `Left-open` trailers, and the next round reads them as open | walkthrough | planned | C10 |
| O13 | issue #951 AC1-AC3 | `fanning-out-code-review` Step 5 requires a rejected row to name the check that settled it, a finding that can't be checked to be marked `unverified` with the check that would settle it, and the example table's rejected row names a check | unit | planned | C11 |
| O14 | issue #951 AC4 | The evidence rule lives in wfctl's own skills, and no shipped skill defers it to `receiving-code-review` | unit | planned | C11, C13 |
| O15 | issue #951 Verification | Replaying #945's rejected finding through the disposition step requires running the check, and the check shows the finding is real | walkthrough | planned | C12 |
| O16 | issue #595 | No shipped file tells a reviewer to follow `code-review`, `reviewing-security`, or `testing-review` by name rather than by path | unit | planned | C13 |
| O17 | issue #1167 AC6; findings-resolved-by-shared-method | `requesting-code-review` and `receiving-code-review` and their command wrappers aren't in the bundle, and no shipped file, description included, points at either name | unit | planned | C13, C29 |
| O18 | issue #1167 AC6 | The Claude mirror set holds `resolving-engineering-findings` and not `receiving-code-review`, and a Claude install mirrors the new skill into `.claude/skills/` | integration | planned | C14 |
| O19 | FR-016; issue #1167 AC6 | Upgrading a project that has the two retired skills and their wrappers removes them with `--prune`, and leaves a user's own skill at a retired name that no install recorded | integration | planned | C15, C16 |
| O20 | FR-017; issue #1167 AC6 | `NOTICES.md` and `vendor-upstream-skills.md` list the same derived skills, without the two retired ones, and `brainstorming` and `finishing-a-development-branch` still credit obra/superpowers | unit | planned | C17, C30 |
| O21 | issue #1167 AC6 | A fresh install for each agent layer (base, claude, codex, bob, copilot) carries `resolving-engineering-findings` and none of the retired skills | integration | planned | C18 |
| O22 | 1167-correction-method-layout | `testing-review` keeps its `escalated` disposition and its own authority rules beside the pointer to the core | unit | planned | C19 |
| O23 | FR-003 | The core and `fanning-out-code-review` Step 5 each list exactly `applied`, `accepted`, `rejected`, `unverified`, `deferred` | unit | planned | C20 |
| O24 | issue #1167 AC7; FR-019 | A snapshot exported from one commit installs into another worktree with `install-skills --from`, `doctor` reports it current against that source, the new skill is mirrored into `.claude/skills/`, a later commit on the branch isn't in it, no generated file is edited by hand, and the rollback reinstalls the release bundle | walkthrough | planned | C21 |
| O25 | issue #1167 AC8 | `docs/architecture/scans/1167-evaluation.md` records the replay results, their limits, the research comparison, and method version 1.0, and passes `wfctl arch check` | walkthrough | planned | C22 |
| O26 | FR-018; findings-resolved-by-shared-method | `resolving-engineering-findings` is model-invocable and names the moments it applies in its description | unit | planned | C23 |
| O27 | FR-012 | `fanning-out-code-review` carries the reviewer hand-off rules without naming `requesting-code-review` | unit | planned | C24 |
| O28 | FR-021 | The change adds no `wfctl` command, pipeline step, review group, or default reviewer count | review | planned | C25 |
| O29 | FR-007; FR-022 | The count restarts after a rule's latest `Reassessed` commit, counting that commit when it also corrects the rule | integration | planned | C26 |
| O30 | FR-022 | The skill states the `<component>/<rule>` form and the `Reassessed` trailer | unit | planned | C3 |
| O31 | FR-023 | The skill says an escalated reassessment with no fix commit goes to the user beside the table and is appended under `## In Flight` in `session-summary.md` | unit | planned | C27, C38 |
| O32 | FR-024 | Plan review's revise mode points at the core for checking before editing and doesn't ask for trailers | unit | planned | C27 |
| O33 | contracts/fix-commit-trailers.md | The count matches rule names exactly, and the core's commands are the contract's byte for byte | integration | planned | C4, C28 |
| O34 | quickstart.md | The snapshot commands in `quickstart.md` run as written | walkthrough | planned | C21 |
| O35 | FR-006 | The skill says every fix commit carries `Corrects`, and to reuse a rule name already in the branch's history before choosing a new one | unit | planned | C3 |
| O36 | FR-025 | When the merge base can't be found, the skill says the count has not run and isn't zero, and the first command fails visibly | integration | planned | C3, C31 |
| O37 | FR-027 | The skill states the five practices (verify first, ask about unclear items first, check a suggested feature is used, push back with code or a test, reply in the PR comment's thread) and defines `accepted` as agreed and fixed, never a risk taken | unit | planned | C32 |
| O38 | FR-028 | `code-review` no longer permits deferring a WARNING by justification alone, and the panel's coordinator step checks each fix commit's `Corrects` name against its finding | unit | planned | C33 |
| O39 | FR-026 | The reassessment reference sends a redesign that moves a boundary, changes an accepted record, or changes a threat model through the design levels and records first | unit | planned | C6 |
| O40 | spec US2 scenario 5 | A reassessment that finds a security risk or a material finding it can't fix on the branch is escalated | unit | planned | C6 |
| O41 | spec US3 scenario 3 | A testing review of an obligation listing several places reports each place no test can fail for | walkthrough | planned | C34 |
| O42 | SC-006 | An upgrade with `--prune` gives the same tree as a fresh install on each of the five layers | integration | planned | C29 |
| O43 | FR-029; FR-005 | Both round-cap step lists stop for the user, without filing or signing off, when a material finding wasn't fixed or couldn't be checked in any round since the user's last sign-off, not only the last round, and file only the nonmaterial findings the agent didn't fix | unit | planned | C9, C35 |
| O44 | FR-030 | After a `Reassessed` commit and a later merge of the trunk, the count lists no trunk commit | integration | planned | C36 |
| O45 | FR-029 | The cap refusal line wfctl prints under auto-approve sends a material finding unfixed or unchecked in any round to the user, with nothing filed | unit | planned | C37 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_resolving_findings_skill.py, the core states M1 to M4 and evidence-backed rejection, each matched as its own instruction | O1, O11 | yes |
| C2 | new: tests/test_resolving_findings_skill.py, each caller in O2 names the core by path, and `reviewing-security` doesn't | O2 | yes |
| C3 | new: tests/test_resolving_findings_skill.py, the core gives the three count commands, the stop before a third correction, `references/reassessment.md` in that step, the `Corrects`-on-every-fix and reuse-a-name instructions, the name form, the `Reassessed` trailer, and the not-counted rule | O3, O30, O35, O36 | yes |
| C4 | new: tests/test_resolving_findings_skill.py, a tmp repo with a `Corrects`-less commit, a commit correcting two rules, two `guard/notes-write` fixes, one `guard/push-mirror` fix, and one `guard/notes-write-alias` fix; the skill's commands list the right count for each rule | O4, O33 | yes |
| C5 | walkthrough: replay #1128's guard fix sequence, and a two-rule negative control | O5 | |
| C6 | new: tests/test_resolving_findings_skill.py, the reassessment reference requires each of its parts, the three outcomes, no risk acceptance, the security and material escalation, and the redesign route | O6, O39, O40 | yes |
| C7 | walkthrough: replay #1146's reader corrections through the reassessment | O7 | |
| C8 | new: tests/test_resolving_findings_skill.py, the authority section names the three findings that can't be deferred, the nonmaterial deferral with an issue, and the five materiality consequences | O8, O9 | yes |
| C9 | walkthrough: round-cap scenario with one material unverified finding from an earlier round and one nonmaterial finding | O10, O43 | |
| C10 | walkthrough: replay a partial fix from #1088's sample, with `Left-open` trailers read by the next round | O11, O12 | |
| C11 | new: tests/test_review_fanout_skill.py, Step 5 requires a check on a rejected row, defines `unverified`, and the example's rejected row names a test or a file and line | O13, O14 | yes |
| C12 | walkthrough: replay #945's round-3 finding through the disposition step | O15 | |
| C13 | new: tests/test_skill_cross_references.py, extend `_DROPPED` with the two retired names, and assert no shipped file names any of the three rubrics for a reviewer to follow by name | O14, O16, O17 | yes |
| C14 | new: tests/test_install_skills.py, the mirror set has the new skill and not `receiving-code-review`, and a Claude install creates `.claude/skills/resolving-engineering-findings/SKILL.md` | O18 | yes |
| C15 | tests/test_install_skills.py::test_a_skill_dropped_from_the_bundle_leaves_an_existing_install_on_prune | O19 | |
| C16 | new: tests/test_install_skills.py, two setups. (a) Install a fixture bundle that is the current one plus the two retired skills and their wrappers, then upgrade to the current bundle with `--prune`: they're gone. (b) Install the current bundle, add a user's own skill at a retired name, then run `--prune`: it stays | O19 | yes |
| C17 | tests/test_skill_attribution.py (whole file, reused unchanged) | O20 | |
| C18 | new: tests/test_install_skills.py, parametrized over the five layers, a fresh install carries the new skill and neither retired one | O21 | yes |
| C19 | new: tests/test_testing_review_skill.py, the reconciliation section keeps `escalated` and points at the core by path | O22 | yes |
| C20 | new: tests/test_resolving_findings_skill.py, the core and Step 5 each list exactly the five dispositions | O23 | yes |
| C21 | walkthrough: export the snapshot, commit a marker change on the branch, install the snapshot into an idle worktree with `quickstart.md`'s commands, check the marker is absent and the new skill is mirrored, run `doctor`, record the content hash and that nothing was edited by hand, then roll back | O24, O34 | |
| C22 | review: `wfctl arch check` on the evaluation scan, and its replay table against C5, C7, C9, C10, and C12 | O25 | |
| C23 | new: tests/test_resolving_findings_skill.py, frontmatter has no `disable-model-invocation`, and the description names the four moments | O26 | yes |
| C24 | new: tests/test_review_fanout_skill.py, the hand-off rules appear in Step 2 | O27 | yes |
| C25 | review: `git diff` of `wfctl/` against `main` shows no new command, step, or review default; the only code edits are the mirror-set swap and the cap refusal line | O28 | |
| C26 | new: tests/test_resolving_findings_skill.py, two fixes, a `Reassessed` commit that also corrects, then one more; the skill's commands list 2 lines, then a later fix makes 3 | O29 | yes |
| C27 | new: tests/test_resolving_findings_skill.py, the core names In Flight for an escalated reassessment, and `commands/plan-review.md`'s revise mode points at the core without trailers | O31, O32 | yes |
| C28 | new: tests/test_resolving_findings_skill.py, the core's count commands equal the contract's | O33 | yes |
| C29 | new: tests/test_install_skills.py, parametrized over the five layers: install a fixture bundle that is the current one plus the two retired skills and their wrappers, upgrade to the current bundle with `--prune`, and compare the file list with a fresh install of the current bundle | O17, O42 | |
| C30 | new: tests/test_skill_attribution.py, the skills `NOTICES.md` lists under each upstream equal the record table's rows for it | O20 | |
| C35 | new: tests/test_resolving_findings_skill.py, each of the two round-cap step lists says a material finding unfixed or unchecked in any round since the user's last sign-off stops for the user before anything is filed or signed off, and that only nonmaterial findings the agent didn't fix are filed | O43 | yes |
| C36 | new: tests/test_resolving_findings_skill.py, a `Reassessed` commit, then trunk commits carrying `Corrects` for the rule merged into the branch; the skill's commands list none of them | O44 | yes |
| C37 | new: tests/test_review_agent_sign_off.py, the cap refusal line says a material finding unfixed or unchecked in any round stops for the user with nothing filed | O45 | yes |
| C38 | new: tests/test_resolving_findings_skill.py, `commands/speckit.implement.md` grants `Bash(wfctl state-dir*)` | O31 | yes |
| C31 | new: tests/test_resolving_findings_skill.py, in a repo with no `origin/HEAD` the first count command exits non-zero | O36 | |
| C32 | new: tests/test_resolving_findings_skill.py, the five carried practices and the `accepted` definition | O37 | yes |
| C33 | new: tests/test_resolving_findings_skill.py, `code-review` Step 6 has no defer-by-justification line, and `fanning-out-code-review` Step 4 checks the `Corrects` name | O38 | yes |
| C34 | walkthrough: run the testing review on an obligation listing several places with one test, and record the finding | O41 | |

Changed existing tests: `test_the_panel_skill_names_every_skill_it_layers_over`
(tests/test_review_fanout_skill.py) asserts `code-review` and the core instead
of the two retired names. `_SUPPRESSED_ON_A_MIRRORING_LAYER`
(tests/test_install_skills.py) only loses `receiving-code-review`. The new
skill has no wrapper, so it isn't added there.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C13: the by-name check matches "follow the code-review skill" and "the `code-review` skill" and accepts the by-path form |
| P2 silence reads as success | C31 and C11: a count that couldn't run isn't zero, and an unverified finding isn't read as rejected |
| P3 presence stands in for the condition | C1 and C6 match each required instruction separately |
| P4 two components compute the same fact | C20 and C28: the disposition lists and the count commands agree |
| P5 a gate trusts an input the gated actor can change | C33: the count reads trailers the agent writes, and the coordinator checks each name against its finding |
| P6 a fallback inherits another's state | no: the change has no fallback path |
| P7 a shipped step can't be invoked | C14 and C23; the count uses only `git log` and `git merge-base`, which the implement wrapper grants |
| P8 a second host behaves like the first | C18 and C29 across five layers |
| P9 an install leaves state across versions | C16 and C29 |
| P10 a malformed value crashes | no: the change adds no code that parses input; git reads the trailers |
| P11 instructions contradict the environment | C4 and C31 run the skill's own commands, and `tests/test_skill_cross_references.py` checks every path |

## Escalations

- E1  No source says how a branch already in flight counts fix commits made
      before the trailer convention, which carry no `Corrects`. Decides:
      maintainer. Held: no obligation covers them, and the snapshot notes say
      adoption starts the count at the next fix.

## Assumptions

- The replays use the history kept on `main`, `specs-trunk`, and the #1088
  evaluation. A case whose commits or reports aren't kept is replayed from the
  evaluation's description, and the scan says so.
- Codex, bob, and copilot layers install skills the same way as the base layer
  for a skill that has no command wrapper.
- The walkthroughs run on the model this session runs on, and the scan names it.
- The count failing loudly without a merge base (FR-025) is the agent's choice
  under auto-approve for testing finding TR-004, and the maintainer reviews it
  at the PR.

## Completion criteria

- Every `planned` case passes at the branch's head, and each `yes` case was
  seen failing first.
- Every walkthrough row names the commit it ran at and what it showed.
- E1 is answered or deferred by the maintainer.
- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, the
  release note check, and `uv run wfctl doctor` pass.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) ee2e1c9524baf7a0ed3a476994c3807f33088904 on 2026-12-13T20:52Z

## Open clarifications

- Q1  The maintainer approves the snapshot commit before it's published
      (issue #1167, Decisions). Decides: maintainer.
- Q2  The user accepts the `vendor-upstream-skills` amendment before the PR
      opens (design.md, Level 2). Decides: maintainer.
- answered: Q1, by the maintainer in the session on 2026-12-13: approved the
  snapshot at f543fded7668a3ea27bd54e0887214d7d500849f.
- answered: Q2, by the maintainer at the permission prompt on 2026-12-13:
  accepted the `vendor-upstream-skills` amendment, as its `Log` shows.
- answered: E1, by the maintainer in the review of PR #1174 on 2026-12-13:
  known corrections from before the trailer convention count when a branch
  adopts the method, with no new store. The core lists them from git history
  and the fix commit's body names the ones it counted (75b388c8).

## Implementation

Coverage: read by hand. The only production code changes are one entry in a set and one string literal in `wfctl/cli.py`, so no decision was added.

The failing tests are committed at e93fe76f, before the text that makes them pass. A test of the new skill failed there only on the missing file, which isn't evidence. Each of those rows gives the failure seen against an empty stub of the skill, run at e93fe76f. The stub was never committed, so that failure can't be replayed from git. `resolving` below is `tests/test_resolving_findings_skill.py`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | resolving::test_the_core_states_each_practice_as_its_own_instruction | failed at e93fe76f against the stub: `SKILL.md is missing [...]`; passes at 423c720a |
| C2 | resolving::test_each_caller_names_the_core_by_path, test_the_security_rubric_does_not_point_at_the_core | failed at e93fe76f: `assert '.agents/skills/resolving-engineering-findings/SKILL.md' in ...`; the `reviewing-security` half can't fail before; passes at 423c720a |
| C3 | resolving::test_the_core_gives_the_count_commands_and_stops_before_a_third, test_the_core_names_every_fix_commit_s_rule_and_reuses_names | failed at e93fe76f against the stub: `assert [...] == []`; passes at 423c720a |
| C4 | resolving::test_the_count_lists_each_earlier_correction_of_one_rule | failed at e93fe76f against a stub whose commands list nothing: `assert 0 == 2`; passes at 423c720a |
| C5 | walkthrough | run at 6a332c35: the #937 guard fixes reach two corrections before `0d865f5b`, and two distinct rules count 1 each (`1167-evaluation.md`, findings 2 and 4). Run by the author, who named the rules after the fact |
| C6 | resolving::test_the_reassessment_requires_each_part_and_outcome | failed at e93fe76f against the stub: `reassessment.md is missing [...]`; passes at 423c720a |
| C7 | walkthrough | run at 6a332c35: the #1146 reader's third fix triggers, and the five parts can be written from what was known then (finding 3). Run by the author |
| C8 | resolving::test_the_core_says_what_can_t_be_deferred_and_what_material_means | failed at e93fe76f against the stub; passes at 423c720a |
| C9 | walkthrough | run at 6a332c35: both step lists stop before filing or signing off (finding 6). Run by the author |
| C10 | walkthrough | run at 6a332c35: didn't show O12. The sample's partial fixes missed a second copy the agent didn't know about, so no `Left-open` line could have named it (finding 7). escalated: no sampled fix left a case out on purpose. Decides: maintainer |
| C11 | tests/test_review_fanout_skill.py::test_a_rejected_row_names_the_check_that_settled_it | failed at e93fe76f: `assert 'names the check that settled it' in ...`; passes at 423c720a |
| C12 | walkthrough | run at 6a332c35: the #945 row can't read `rejected` without a check (finding 5). The test from #951 wasn't rerun |
| C13 | tests/test_skill_cross_references.py::test_no_shipped_file_points_at_a_dropped_skill, test_no_shipped_file_sends_a_reviewer_to_a_rubric_by_name | failed at e93fe76f: `assert [...] == []`; changed for O17 after that commit: a GitHub link to an upstream's copy isn't a pointer to a shipped skill; passes at 423c720a |
| C14 | tests/test_install_skills.py::test_the_claude_layer_mirrors_the_shared_method, test_the_pinned_set_is_the_whole_intersection | failed at e93fe76f: `assert False`; passes at 423c720a |
| C15 | tests/test_install_skills.py::test_a_skill_dropped_from_the_bundle_leaves_an_existing_install_on_prune | reused, unchanged; passes at 423c720a |
| C16 | tests/test_install_skills.py::test_the_prune_removes_the_retired_skills_and_their_wrappers, test_the_prune_keeps_a_users_own_skill_at_a_retired_name | failed at e93fe76f: `assert [PosixPath('/...code-review')] == []` and `assert '---\nname: r...' == '# mine\n'`; passes at 423c720a |
| C17 | tests/test_skill_attribution.py | reused, unchanged; passes at 423c720a |
| C18 | tests/test_install_skills.py::test_a_fresh_install_has_the_shared_method_and_neither_retired_skill | failed at e93fe76f on all five layers: `assert '.agents/skills/resolving-engineering-findings/SKILL.md' in {...}`; passes at 423c720a |
| C19 | tests/test_testing_review_skill.py::test_reconciliation_keeps_escalated_and_points_at_the_shared_method | failed at e93fe76f: the path assertion; passes at 423c720a |
| C20 | resolving::test_the_core_and_the_panel_list_the_same_five_dispositions | failed at e93fe76f against the stub: `assert set() == {...}`; passes at 423c720a |
| C21 | walkthrough | run at 6a332c35: exported with `git archive` while the working tree held an uncommitted marker line, installed into a throwaway repository with the snapshot's own wfctl, marker absent, `doctor` current, hash in `snapshot.md`, rollback restored the release. No generated file edited. Differs from the plan: the marker wasn't committed, and the target wasn't a real worktree |
| C22 | review | `wfctl arch check` passes on `1167-evaluation.md` at 6a332c35, and its rows match C5, C7, C9, C10, and C12 |
| C23 | resolving::test_the_core_is_model_invocable_and_names_its_moments | failed at e93fe76f against the stub: `assert 'disable-model-invocation' not in {...}`; passes at 423c720a |
| C24 | tests/test_review_fanout_skill.py::test_the_hand_off_rules_are_the_panel_s_own | failed at e93fe76f: `assert 'requesting-code-review' not in ...`; passes at 423c720a |
| C25 | review | at 423c720a, `git diff origin/main -- wfctl/cli.py` shows the mirror entry and the cap refusal line only; no command, step, or review default added |
| C26 | resolving::test_the_count_restarts_at_a_reassessment | failed at e93fe76f against a stub whose commands list nothing: `assert 0 == 2`; passes at 423c720a |
| C27 | resolving::test_an_escalation_with_no_commit_reaches_in_flight, test_plan_revise_uses_the_core_without_trailers | failed at e93fe76f: the In Flight and path assertions; passes at 423c720a |
| C28 | resolving::test_the_core_gives_the_count_commands_and_stops_before_a_third | failed at e93fe76f against the stub: `assert [...] == []`; passes at 423c720a |
| C29 | tests/test_install_skills.py::test_an_upgrade_with_prune_matches_a_fresh_install | can't fail before: both trees come from the same bundle; passes at 423c720a |
| C30 | tests/test_skill_attribution.py::test_the_skills_notice_lists_the_skills_the_record_does | can't fail before: the notice and the record agreed before this change; passes at 423c720a |
| C31 | resolving::test_the_first_count_command_fails_without_an_origin_head | can't fail before: it runs the contract's command rather than the skill's text, and C28 ties the two together; passes at 423c720a |
| C32 | resolving::test_the_core_keeps_the_practices_taken_from_the_copied_skill | failed at e93fe76f against the stub; passes at 423c720a |
| C33 | resolving::test_code_review_no_longer_defers_a_warning_by_justification, test_the_coordinator_checks_each_corrects_name | failed at e93fe76f: `assert 'defer only ...ustification' not in ...` and `assert 'Corrects' in ...`; passes at 423c720a |
| C34 | walkthrough | the pre-code testing review's TR-006 reported one test covering one of three rubrics. A review of a test plan, not of finished tests |
| C35 | resolving::test_the_round_cap_stops_on_an_unfixed_material_finding | failed at e93fe76f: `SKILL.md is missing [...]`; passes at 423c720a |
| C36 | resolving::test_the_count_leaves_out_trunk_commits_merged_after_a_reassessment | failed at e93fe76f against a stub whose commands list nothing: `assert 0 == 1`; passes at 423c720a |
| C37 | tests/test_review_agent_sign_off.py::test_review_start_at_the_cap_names_the_agent_path_under_auto_approve | failed at e93fe76f: the cap line didn't match; passes at 423c720a |
| C38 | resolving::test_the_implement_command_grants_the_escalation_s_read | failed at e93fe76f: `assert 'Bash(wfctl state-dir*)' in ...`; passes at 423c720a |

The maintainer's review of PR #1174 asked for five more rules. These cases came after the plan was reviewed, so they sit here and not in `Cases`. Each was committed failing at 39c47ebd, before the fix at 75b388c8. `resolving` is `tests/test_resolving_findings_skill.py`, and every case below except C39 and C40 reads the skill's text, so it shows the instruction is there to follow, not that an agent follows it.

| Case | Test | Evidence |
| --- | --- | --- |
| C39 | resolving::test_the_count_stops_in_a_shallow_clone_that_cut_an_earlier_correction | O36. Runs git: in a shallow clone that merged the trunk after two corrections, the count lists 1, and the core's new check prints `true` there and `false` in the full clone. Failed at 39c47ebd: `StopIteration`, the core had no shallow check; passes at 75b388c8 |
| C40 | resolving::test_the_count_lists_the_commits_from_before_the_branch_adopted_trailers | O4, E1. Runs git: the core's two adoption commands list exactly the two commits before the first trailer and not the later one. Failed at 39c47ebd: `StopIteration`; passes at 75b388c8 |
| C41 | resolving::test_squashing_two_corrections_is_ruled_out | O4. Failed at 39c47ebd: the phrase was missing; passes at 75b388c8 |
| C42 | resolving::test_a_rejected_plan_blocker_is_not_revised_again_on_an_unchanged_plan | O32. Failed at 39c47ebd; passes at 75b388c8 |
| C43 | resolving::test_a_handoff_finding_closes_when_it_is_rejected_with_its_check | O31. Failed at 39c47ebd; passes at 75b388c8 |
| C44 | resolving::test_a_private_case_stays_out_of_everything_that_syncs_beyond_the_state_dir | O8. Failed at 39c47ebd; passes at 75b388c8 |
| C45 | resolving::test_the_core_separates_a_code_health_regression_from_a_preference | O9. Failed at 39c47ebd; passes at 75b388c8. O9 lists five material effects, and the core now lists six; the maintainer asked for the sixth |
| C46 | resolving::test_the_count_includes_the_listings_commits_before_any_counted_line | O4, E1. Failed at 59f28b5a; passes at 96fb71d6 |
| C47 | resolving::test_end_session_hashes_the_plan_in_the_feature_folder | O32. Failed at 59f28b5a; passes at fb8cadcb |
| C48 | resolving::test_implement_grants_only_the_stdin_form_of_the_trailer_check | O31. Failed at 59f28b5a; passes at 02105efe |

Two tests that existed before changed with the behavior. `test_the_skills_file_only_unfixed_nonmaterial_findings_and_link_each_issue` now expects "nonmaterial finding you didn't fix" instead of "finding you accepted and didn't fix", for O43. `test_the_panel_applies_a_blocker_or_security_finding_in_the_same_round` finds Step 5 by its new opening, "one of the five dispositions", for O23.

### Gaps

| Decision | Choice |
| --- | --- |
| none | the analysis ran and found no new decision in the changed code |
