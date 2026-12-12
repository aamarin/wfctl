# Testing review: A test plan refinement fixes only what its caller asked for

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | ef7c32884bc3745787ca35bbadc873e4a87eca7b | test plan |
| design.md | b1c25d5ec8f5db2ac619f91b6f55cbc1c169d15d | design |
| spec.md | 477988c0e3fa515eb3d44487a5421a5c6de3c81e | requirements |
| plan.md | ccc6871d7fded433a4c332914a6eb2bce2eeab0f | implementation plan |
| research.md | adddcabf51b61e4022307efb81398b1268fd7171 | research |
| data-model.md | 3605f16c132b8491fd3b8c4eed3d0a83439b37dc | data model |
| quickstart.md | 006eb4c8fa93f3521eb00921c19cd081d596ea64 | walkthrough steps |
| contracts/refinement-call.md | 5122915126463a53e4b3888e3377ac9c0cfa26bd | contract |
| issue #1065 | ac23a6248788f30653287c0b6941103a49bf8ec1 | issue |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| docs/architecture/design/refinement-fixes-named-findings.md | 8fa69b81e067e94b30c333fea875a4d7de072fab | design record |

Every identity matches the row in the plan's `Inputs` table.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of c4b0f5e3e8307d8118bcc50d671844d279dd49fe
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · MAJOR · fixed

- About: Requirement and risk coverage, a fifth caller of `/test-planning`
- Evidence: the earlier report found plan review's revise mode ("run
  `/test-planning` with the finding for the test plan's half") covered by no
  obligation. test-plan.md § Obligations now carries O13 (FR-011, "Plan review's
  revise mode passes `/test-planning` the ID of a BLOCKER that cites both
  plans, and no longer says 'with the finding'") with case C15, and spec.md has
  FR-011. `wfctl/agents/commands/plan-review.md` section 3 item 3 holds the
  sentence plan.md edit 2.2 rewrites.
- Why it matters: the gap is closed, so a test now shows what revise mode
  passes.
- Response: fixed by O13 and C15, with plan.md edit 2.2 as the text change.
- Decides: maintainer

### TR-002 · MAJOR · fixed

- About: Failure families P1 and P11, cases C1, C2, C3, C4, C7, C8, C13
- Evidence: test-plan.md § Cases now has C1 asserting the two old step 2
  sentences are gone, C4 and C7 asserting the old "pass `/test-planning` the
  open BLOCKERs" and "pass it each open BLOCKER" forms are gone, and C8 and C15
  asserting their old sentences are gone. § Failure families P1 names C1, C4,
  C5, C6, C7, C8, C15 as each asserting the old sentence is gone.
- Why it matters: a text edit that leaves the old sentences in place can no
  longer pass.
- Response: fixed by the C1, C4, C7, C8, C15 assertions and the extended P1 row.

### TR-003 · MAJOR · fixed

- About: O2, O3, O12, failure family P2, cases C2, C3, C13
- Evidence: test-plan.md § Cases now has C16, a fresh-agent walkthrough for a
  plan review refinement after a changed `spec.md` with only a MAJOR and a
  MINOR open, hashing their lines before and after (O14, `quickstart.md`
  "Plan review route, nothing named"). § Failure families P2 says the
  unmatched-ID branch is checked in the text only, since a walkthrough of it
  shows only an output line, which is a reason that holds.
- Why it matters: the no-named-finding branch, the change's main risk, is now
  shown by an agent following the installed text.
- Response: fixed by C16 and O14.

### TR-004 · MINOR · fixed

- About: C11, C14, `Fails before`
- Evidence: test-plan.md § Cases marks C11 and C14 `yes`, each "fails before
  because its new assertions name the ID".
- Why it matters: the completion check now covers them.
- Response: fixed by marking both `yes`.

### TR-005 · MINOR · fixed

- About: C5, C11, C14
- Evidence: test-plan.md § Cases C5 now says "Owns item 2 and the restart line;
  C11 owns line 174 and C14 owns the line after a person lifts the stop", and
  O5 lists all three.
- Why it matters: each step 4 point has one owner.
- Response: fixed by the ownership sentence in C5.

### TR-006 · MINOR · open

- About: Failure family P11, case C1, `test-planning/SKILL.md` "When to run it"
- Evidence: test-plan.md § Failure families P11 says its cases "pin one wording"
  where instructions would contradict themselves, and C1 checks only step 2.
  `wfctl/agents/skills/test-planning/SKILL.md` § When to run it item 2 reads
  "step 5 runs it again with the testing review's findings", and plan.md's
  Edits change step 2 only. After the edit, the skill's own opening list uses
  the "with the findings" form the change removes from every caller.
- Why it matters: a test written from the plan passes with item 2 untouched,
  so the skill still describes a step 5 run that carries all the findings
  while step 2 says it fixes only the named ones.
- Response: have plan.md name item 2 in its edits, and have C1 or a new case
  assert it no longer says "with the testing review's findings", or record in
  the plan why item 2 is left alone.

## Disagreements

None.
