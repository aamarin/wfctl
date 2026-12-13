# Testing review: Shared method for resolving engineering findings

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ee2e1c9524baf7a0ed3a476994c3807f33088904 | test plan |
| design.md | 219017851b8c60cd562bbc7fed82726ff4e6287b | design |
| spec.md | 5e4afb1ff638d80bd1fcffacedec545ed8139916 | requirements |
| plan.md | 9c35c2ffc7a50a8abae94462d5b099b50658e71e | plan |
| research.md | e72e4483d34d6639d04fc434cae2b9b051adb47f | research |
| data-model.md | d391f34d9a8a142388fe23c5bae9b3c89283c6c7 | data model |
| quickstart.md | e39e7d37bcd80aef9aa6f51201d7047dd4c8a39d | snapshot procedure |
| contracts/fix-commit-trailers.md | c385fdeb2026ffebb4723d3dfa79b00da17cfd53 | contract |
| issue #1167 | 3c5c8e2668b645a8dab64f818850d058a6f0b9fd | issue |
| issue #595 | e1737304178eec396798df54a65ca7b04d9f6ede | issue |
| issue #951 | 12febbffb3995ec8dae86bfad5a61d442221aef1 | issue |
| docs/architecture/findings-resolved-by-shared-method.md | cb1d061d8f8ebaf7afea724f641b1994fa7f07e4 | record |
| docs/architecture/fix-commit-names-corrected-rule.md | 36f06231532c98fd1f284eab428f410fdadccd33 | record |
| docs/architecture/design/1167-correction-method-layout.md | 7c43e17f4a50b55c931e6193df5ead56d810dc07 | design record |
| docs/architecture/agent-signs-off-at-round-cap.md | 34dd09f685d78e03cc16e40bcb3f72c0109af750 | record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

Every identity in the plan's `Inputs` table matches.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of f0687e96bd331249e168085bc5bd1fc97d389ead
- Context: fresh
- Rubric: cross-references, coverage, and outcomes for C25 and C37 only, as the
  caller asked. Exemption claims: none claimed.

## Findings

### TR-001 · BLOCKER · fixed

- About: SC-006, P9, C16
- Evidence: test-plan.md § Cases had no case comparing an upgrade with a fresh install on the five layers.
- Why it matters: a retired wrapper could survive on one layer.
- Response: fixed by O42 and C29, parametrized over the five layers. The narrower gap in C29 is TR-019.

### TR-002 · BLOCKER · fixed

- About: O6, C6, FR-008
- Evidence: test-plan.md § Obligations O6 left out parts of FR-008, the no-risk rule, and US2 scenario 5.
- Why it matters: the reassessment could skip earlier corrections or accept a risk.
- Response: fixed by O6 (five parts and no risk acceptance), O40 (scenario 5), and C6.

### TR-003 · BLOCKER · fixed

- About: FR-006
- Evidence: test-plan.md § Obligations traced neither `Corrects` on every fix nor name reuse.
- Why it matters: the count would read nothing.
- Response: fixed by O35, shown by C3.

### TR-004 · BLOCKER · fixed

- About: the count's base
- Evidence: test-plan.md § Cases C4 ran a command that printed 0 when the base didn't resolve.
- Why it matters: a count that didn't run read as no earlier correction.
- Response: fixed by FR-025, the three separate commands in the contract, O36, C3, and C31. The plan's `Assumptions` leave the choice for the maintainer to review at the PR.

### TR-005 · BLOCKER · fixed

- About: O20, FR-017
- Evidence: test-plan.md § Cases reused C17, which doesn't compare the `NOTICES.md` skill list with the record.
- Why it matters: a shipped file could lose its credit.
- Response: fixed by C30.

### TR-006 · MAJOR · fixed

- About: O16, C13
- Evidence: test-plan.md § Cases C13 covered `code-review` only.
- Why it matters: a by-name instruction for another rubric would pass.
- Response: C13 now covers all three rubrics.

### TR-007 · MAJOR · fixed

- About: O19, C16
- Evidence: test-plan.md § Cases had no user skill at a retired name.
- Why it matters: `--prune` could delete the user's skill.
- Response: C16 now puts an unrecorded user skill at a retired name and asserts it stays.

### TR-008 · MAJOR · fixed

- About: O23, C20
- Evidence: test-plan.md § Cases C20 only compared the two lists.
- Why it matters: both could omit a disposition.
- Response: O23 and C20 now require exactly FR-003's five.

### TR-009 · MAJOR · fixed

- About: FR-001, research.md R5
- Evidence: test-plan.md § Obligations held none of the carried practices.
- Why it matters: deleting the copied skill could lose them.
- Response: fixed by O37 and C32.

### TR-010 · MAJOR · fixed

- About: US3 scenario 3
- Evidence: test-plan.md showed M4 only as text in the core.
- Why it matters: the testing review might never apply it.
- Response: fixed by O41 and walkthrough C34.

### TR-011 · MAJOR · fixed

- About: C4, P2, P10
- Evidence: test-plan.md § Cases C4 had no trailerless or two-rule commit.
- Why it matters: the count could miscount both.
- Response: C4 now has both, and the count uses `git log --grep`, so P10's reason holds.

### TR-012 · MAJOR · fixed

- About: P5
- Evidence: test-plan.md § Failure families marked P5 `no`.
- Why it matters: the trigger reads trailers the agent writes.
- Response: fixed by O38, C33, and the P5 row.

### TR-013 · MAJOR · fixed

- About: US5 scenario 3, SC-007
- Evidence: test-plan.md § Cases C21 had no later commit or hand-edit condition.
- Why it matters: a live-branch install would pass.
- Response: C21 now commits a marker after the snapshot and records that nothing was edited by hand.

### TR-014 · MINOR · fixed

- About: cross-references
- Evidence: test-plan.md had one-way references for O30, O33, and O34.
- Why it matters: a reader could miss an obligation.
- Response: the `Shows` cells now match. Every row was rechecked.

### TR-015 · MINOR · fixed

- About: existing tests
- Evidence: test-plan.md § Cases named neither test that pins the retired skills.
- Why it matters: a weakened check would read like a deletion.
- Response: fixed by the "Changed existing tests" paragraph.

### TR-016 · MINOR · fixed

- About: Inputs
- Evidence: test-plan.md § Inputs had no rows for #595 and #951.
- Why it matters: a later edit would go unseen.
- Response: both rows are present and match.

### TR-017 · MINOR · fixed

- About: the count command's homes
- Evidence: test-plan.md § Obligations O33 didn't cover the record's different command.
- Why it matters: the record's count never restarted.
- Response: the record no longer gives a command, and its text includes the `Reassessed` restart and the merge-base failure.

### TR-018 · MAJOR · fixed

- About: O8, O10, C8, C9, FR-005, FR-027
- Evidence: test-plan.md § Obligations O8 checks only what "The skill says", and O38 covers only `code-review`'s WARNING line. The shipped round-cap steps still say to "file an issue for each finding you accepted and didn't fix" and then run the agent sign-off, with no materiality condition (`fanning-out-code-review` Step 1, and `opening-a-change` Step 1 item 2). spec.md FR-005 says a material finding can't be deferred or "covered by an agent sign-off", and FR-027 redefines `accepted` as "agreed and fixed", so "accepted and didn't fix" contradicts it. No obligation or case reads either passage, and plan.md's edits to `fanning-out-code-review` don't list Step 1.
- Why it matters: every unit case passes while the instruction an agent follows at the cap files a material WARNING and signs off over it, which issue #1167 AC4 forbids. Only walkthrough C9 could catch it, and only if the agent weighs the core over the step it is following.
- Response: fixed by FR-029, plan note 15, O43, and C35, which reads both round-cap step lists. The narrower gap in C35 is TR-020.

### TR-019 · MAJOR · fixed

- About: O42, O19, C29, C16, SC-006, P9
- Evidence: test-plan.md § Cases C29 says "an upgrade with `--prune` yields the same file list as a fresh install" and names no starting install. C16 says "from a bundle shipping the two retired skills ... in a project installed without them", which doesn't say what the earlier install held, and it no longer asserts that the retired files are removed.
- Why it matters: a C29 that upgrades an install of the current bundle passes even if the retired wrappers survive an upgrade on codex, bob, or copilot. It also passes before the change, though the row marks it `yes`.
- Response: fixed by C29, which names the starting and upgrading bundles, and C16's two setups.

### TR-020 · MAJOR · fixed

- About: O43, C35, FR-029
- Evidence: test-plan.md § Obligations O43 and § Cases C35 require a stop when a material finding "wasn't fixed or couldn't be checked". spec.md FR-029 adds "in any round since the user's last sign-off", and neither row says so.
- Why it matters: a stop that reads only each group's last round passes C35, and a material finding left open in an earlier round is signed off, since later rounds don't review those commits again.
- Response: fixed by O43 and C35, which now require the round scope in both step lists, and by C9, which puts the material finding in an earlier round.

### TR-021 · MINOR · fixed

- About: O43, C9
- Evidence: test-plan.md § Obligations O43 lists C9, and § Cases C9 shows only O10.
- Why it matters: a reader running C9 misses that it also shows O43.
- Response: fixed. C9's `Shows` cell now lists O10 and O43.

### TR-022 · MAJOR · fixed

- About: O45, C37, FR-029
- Evidence: test-plan.md § Obligations O45 requires the cap line to send a material finding "unfixed or unchecked" to the user. § Cases C37 asserts only that the line "names a material finding, in any round, as a stop for the user with nothing filed".
- Why it matters: a line that stops only for an unfixed material finding passes C37. An agent acting on that line alone would then sign off with a material finding still unverified.
- Response: fixed. C37 now asserts that the line stops for a material finding that's unfixed or unchecked in any round.

### TR-023 · MINOR · fixed

- About: O28, C25, plan note 16
- Evidence: test-plan.md § Cases C25 expects `git diff` of `wfctl/` to show "only the mirror-set swap" in code. plan.md note 16 adds a second `cli.py` edit, to the cap refusal line.
- Why it matters: a correct implementation fails C25 as written, so the reviewer has to guess which other code changes are allowed.
- Response: fixed. C25 now names the mirror-set swap and the cap refusal line as the only code edits.

## Disagreements

None. The two earlier ones, on the pinned wrapper set and C30's `Fails before`, are resolved in the plan.
