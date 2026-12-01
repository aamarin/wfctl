# Plan review scan for #893

## Review 2026-12-01T02:10Z

- Verdict: unsatisfied
- Reviewed: plan.md c81923ed9c8490249026290393013a218acff45b, spec.md 78b5d8f5d6dbfc5d03e27841ca558334d0ebe485, .specify/memory/constitution.md absent, design.md e1663b8ef5b619a0e825a81a57bd21b4cb333eff, docs/architecture/design/893-testing-strategy-grants-uv-run.md 3309a751820dd5406a840323162512f55c2ed14a, research.md 845c4f62df0fe80bd9776076ad0f392400ddf555, data-model.md 61b9c2863459280c97d6aaed32822a5888c0983c, contracts/skill-output.md bf76c99285a4295d01b3c58ca7ad9af5f4af22af, quickstart.md 3ba0fe44bf306abc58f29fffc6b46c87f3335a1d, scans/clarify.md 4394b0b2401a622f8c9f879b822e63b11f33b48e, checklists/requirements.md da72868f422033c31937ae86ef30b72acfeb5a62, exceptions/design-method/boundary.md 7c26c46dae74d4ef698677e4ab9f1604d3c30da7, wfctl/agents/skills/testing-strategy/SKILL.md 3c40f1710502e2fb81118579a52eaf1aa00e832d, wfctl/agents/skills/testing-strategy/policy-record-template.md ba325a98612a031c88d041a8f1d384d6aa8bbd2c, wfctl/agents/skills/testing-strategy/references/question-bank.md 00e95629878019aa3dc32746350586162354af56, wfctl/agents/commands/testing-strategy.md 6d413c92bbd098bd2934398a8e35379e5ca651e9, tests/test_testing_strategy_skill.py f69e8645b98c3cd21f0874fae60ead2f209a4040, .github/workflows/ci.yml e5c5cc132071b9ee959f8565119245f971e72633
- Review type: full (no earlier report)
- Open: BLOCKER 1 · MAJOR 5 · MINOR 6 · Fixed since the earlier review: 0
- Detail: /workspaces/wfctl-specs/893-testing-strategy-outside-wfctl/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001) |
| Requirements and traceability | Outstanding (PR-002, PR-003, PR-010, PR-011) |
| Architecture and boundaries | Outstanding (PR-009) |
| Adversarial implementation and verification | Outstanding (PR-004, PR-005, PR-007, PR-008, PR-012) |
| Security and reliability | Outstanding (PR-006) |

### Findings

- **PR-001, BLOCKER, open.** `test_no_shipped_file_names_the_wfctl_repository`
  fails on any `uv run` in a skill file, and the plan adds `uv run` to
  `SKILL.md` without naming that test. Stands because the suite can't pass as
  planned.
- **PR-002, MAJOR, open.** Section 2 item 6 and section 8 step 1 stop a run
  with a proposed policy before section 8 step 2, where the plan puts the
  records closing line. Stands because FR-002 needs the line on a first run.
- **PR-003, MAJOR, open.** The question bank's E2E question is compound, so
  "the same question" doesn't separate `AGENTS.md:294` from `:363`, and
  design.md and research R2 name different pfms conflicts. Stands because the
  plan doesn't define a question or the stricter reading for a question of
  fact.
- **PR-004, MAJOR, open.** pfms's project settings already allow bare
  `wfctl status*`, and the uv line sits in a file the skill reads late, so an
  empty `permission_denials` doesn't show that `uv run wfctl` ran. Stands
  because the quickstart asserts no `uv run wfctl` call.
- **PR-005, MAJOR, open.** The section 7 test runs `git show main:…`, which a
  shallow CI checkout lacks, and it fails on #891's branch. Stands because
  research R3 picks it.
- **PR-006, MAJOR, open.** Plain `uv run` in a uv project builds and runs the
  working tree's wfctl, which the skill can edit. Stands because the design
  record doesn't state that trust assumption.
- **PR-007, MINOR, open.** `_section` strips fenced blocks, and the pinned
  lines sit inside fences.
- **PR-008, MINOR, open.** No test holds `policy-record-template.md`
  unchanged, though the plan says one does.
- **PR-009, MINOR, open.** Section 4 step 4 and section 9's "state no rule
  elsewhere" don't follow the new validator rule.
- **PR-010, MINOR, open.** The quickstart runs no attended path and no
  `CODEOWNERS` branch.
- **PR-011, MINOR, open.** SC-002 has no expected list of pfms records.
- **PR-012, MINOR, open.** `git -C /workspaces/pfms status --short` already
  prints `?? .vscode-screenshots/`, so step 5 needs a baseline.

## Review 2026-12-01T02:20Z

- Verdict: satisfied
- Reviewed: plan.md b80503f1ce32eebff76e41c12167ee6522f572fd, spec.md 78b5d8f5d6dbfc5d03e27841ca558334d0ebe485, .specify/memory/constitution.md absent, design.md e1663b8ef5b619a0e825a81a57bd21b4cb333eff, docs/architecture/design/893-testing-strategy-grants-uv-run.md 3309a751820dd5406a840323162512f55c2ed14a, research.md c2a61ebe30e10ac70925d1e550a16b56cf82b885, data-model.md 4e530ba6b88979e120d02b7c61c41be2d9641c43, contracts/skill-output.md 2ffac4c5bb79c350d8fc37a3927918323b9dee4b, quickstart.md 0106d2f0af4b86333cb652187a1ccba24b6a3072, scans/clarify.md 4394b0b2401a622f8c9f879b822e63b11f33b48e, checklists/requirements.md da72868f422033c31937ae86ef30b72acfeb5a62, exceptions/design-method/boundary.md 7c26c46dae74d4ef698677e4ab9f1604d3c30da7, wfctl/agents/skills/testing-strategy/SKILL.md 3c40f1710502e2fb81118579a52eaf1aa00e832d, wfctl/agents/skills/testing-strategy/policy-record-template.md ba325a98612a031c88d041a8f1d384d6aa8bbd2c, wfctl/agents/skills/testing-strategy/references/question-bank.md 00e95629878019aa3dc32746350586162354af56, wfctl/agents/commands/testing-strategy.md 6d413c92bbd098bd2934398a8e35379e5ca651e9, tests/test_testing_strategy_skill.py f69e8645b98c3cd21f0874fae60ead2f209a4040, .github/workflows/ci.yml e5c5cc132071b9ee959f8565119245f971e72633, plan-review.plan.md c81923ed9c8490249026290393013a218acff45b (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 4 · Fixed since the earlier review: 12
- Detail: /workspaces/wfctl-specs/893-testing-strategy-outside-wfctl/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-001 fixed) |
| Requirements and traceability | Outstanding (PR-013, PR-014) |
| Architecture and boundaries | Resolved (PR-005 fixed) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-017) |
| Security and reliability | Outstanding (PR-016) |

### Findings

- **PR-017, MAJOR, open.** The skill treats a run as unattended only when
  `wfctl status --json` reports `auto_approve: true`, and the quickstart's
  fresh copy never sets it. Stands because the headless run then follows the
  attended rules, and the case 2 and 3 checks fail.
- **PR-013, MINOR, open.** The new section 2 item prints the records line
  before anything is drafted, while section 12, the contract, and quickstart
  step 5.2 expect it among the closing lines. `§Section 1 step 3` still says
  section 8 step 2 reads the list.
- **PR-014, MINOR, open.** The conflict step comes before section 3's "skip a
  question that changes no rule" step, and the pfms item states a fact where
  section 9's items are rules.
- **PR-015, MINOR, open.** The FR-014 diffs compare against the tip of
  `origin/main` instead of the merge base, so they fail falsely if #891, #877,
  or #890 merges first.
- **PR-016, MINOR, open.** The trust paragraph says the agent can already run
  code it writes, which doesn't hold in a `--permission-prompts none` run.
- **PR-001, BLOCKER, fixed.** Fixed by `plan.md §Frontmatter and the wrapper`,
  which narrows the needle to `uv run(?! wfctl)`, and its Test mapping row.
- **PR-002, MAJOR, fixed.** Fixed by `plan.md §Sections 2 and 8`, which adds a
  section 2 item that runs on every run.
- **PR-003, MAJOR, fixed.** Fixed by `plan.md §Section 3`, which splits a
  question into parts and defines the stricter reading for a fact.
- **PR-004, MAJOR, fixed.** Fixed by quickstart steps 2 and 4, which add the
  `CLAUDE.md` line, strip the copy's `wfctl` allow rules, and assert a
  `uv run wfctl` call.
- **PR-005, MAJOR, fixed.** Fixed by `plan.md §Section 7` and research R3,
  which move the check to a quickstart `git diff`.
- **PR-006, MAJOR, fixed.** Fixed by `plan.md §Frontmatter and the wrapper`,
  which states the trust assumption for the maintainer.
- **PR-007, MINOR, fixed.** Fixed by `plan.md §Test mapping`, which slices raw
  section text.
- **PR-008, MINOR, fixed.** Fixed by quickstart step 1's template diff.
- **PR-009, MINOR, fixed.** Fixed by `plan.md §Section 4 steps 4 and 5` and
  `§Section 9`.
- **PR-010, MINOR, fixed.** Fixed by quickstart step 7.
- **PR-011, MINOR, fixed.** Fixed by quickstart step 3.
- **PR-012, MINOR, fixed.** Fixed by quickstart steps 2 and 6.
