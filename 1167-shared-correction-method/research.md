# Research: shared method for resolving engineering findings

Sources were read on 2026-12-13. GitHub sources are pinned to a commit. The two
web sources show no commit, so each carries its page date.

| Source | Pin |
| --- | --- |
| obra/superpowers `skills/systematic-debugging/SKILL.md` | `522986dabe61efd8bee711a6ffe30df679cf6195` |
| obra/superpowers `skills/receiving-code-review/SKILL.md` | `3fb75974186ea7fada621d8ab77b3b02169baf57` |
| google/eng-practices `review/reviewer/standard.md` | `deaff2f9ff28501df657f37a73ed72afa57cb2e0` |
| Google SRE book, ch. 12 "Effective Troubleshooting" | 2017 edition, no revision shown |
| NASA SEH 6.8 "Decision Analysis" | page updated 2023-07-26, from a fetched summary rather than verbatim text |
| NASA SEH 6.7 "Technical Assessment" | page updated 2023-07-26 |
| #873 evaluation and convention, #1088 evaluation | `main` at `79c1ae02` |

## R1. When to stop patching

- **Decision**: reassess before a third correction to the same rule, counted
  from `Corrects` trailers, restarting at the rule's latest `Reassessed`
  trailer.
- **Rationale**: `systematic-debugging` stops at three failed fixes ("If ≥ 3:
  STOP and question the architecture"). The maintainer set the threshold one
  earlier on 2026-12-13, and #1167 records it as wfctl's policy, not an
  external result. #873 finding 3 picked a countable trigger so two runs can't
  disagree on whether it fired.
- **Alternatives**: "the same area keeps producing findings" (#873 finding 8),
  rejected as uncountable; superpowers' three, rejected by the maintainer's
  decision.

## R2. What a reassessment establishes

- **Decision**: five parts, in order: the intended outcome and binding
  decisions; a reproduction of the failure; the earlier corrections and the
  assumption each made; competing explanations, each with the test that would
  tell them apart; and the choice to continue, redesign, or escalate, with the
  verification obligations it affects.
- **Rationale**: SRE ch. 12 gives reproduction ("a solid reproducible test case
  makes debugging much faster"), hypotheses tested with "mutually exclusive
  alternatives", the warning against "latching on to causes of past problems",
  and "negative results should not be ignored". `systematic-debugging` Phase 1
  adds "check recent changes", which is where earlier corrections come from.
  NASA 6.8 requires recording the alternatives, the criteria, and the rationale
  for the final decision, "even if only one option is viable". NASA 6.7 feeds
  an unfavorable trend into decision analysis, which is the shape of M2.
- **Alternatives**: `systematic-debugging` whole, rejected because it targets
  one bug from symptom to root cause and has no step for an approach that keeps
  needing corrections, or for escalation to a person; NASA 6.8's full decision
  matrix, rejected as heavier than one rule needs.

## R3. Materiality and deferral

- **Decision**: material means a requirement, security, an accepted record,
  supported behavior, or a verification obligation is affected. A nonmaterial
  improvement can be deferred with an issue.
- **Rationale**: the Google review standard approves a change once it
  "definitely improves the overall code health … even if the CL isn't perfect",
  and marks optional suggestions as nits. #1167 lists the five consequences
  and says a nonmaterial finding can be deferred under existing rules.
  `agent-signs-off-at-round-cap` already refuses an agent sign-off over a
  blocker or any security finding.
- **Alternatives**: severity alone (BLOCKER, WARNING, NIT), rejected because a
  WARNING can break an accepted record and a reviewer's severity is a claim to
  verify.

## R4. Evidence for a rejection

- **Decision**: a rejection names the file and line read or the test run and
  its result. A finding that can't be checked is `unverified` and stays open.
- **Rationale**: #951 and #945. `receiving-code-review` already says "IF can't
  easily verify: Say so", but gives it no disposition, so it reads as a
  rejection in the table.
- **Alternatives**: a confidence score, rejected because it carries no check a
  reader can repeat.

## R5. What carries over from the copied skills

- **Decision**: from `receiving-code-review`, keep verify-before-implementing,
  clarifying all unclear items before implementing any, the YAGNI check on a
  suggested feature, pushback with code or a test rather than an argument, and
  replying in the PR comment's thread. Drop the forbidden-phrases list, which
  the user's own instructions and `conversation-response-shape` cover. From
  `requesting-code-review`, keep the hand-off rules (diff, intent, project
  rules, never session history) in `fanning-out-code-review`, and drop "when to
  request", since the pipeline's review step decides that.
- **Rationale**: these are the parts #1088's attributions and the panel skill
  rely on. The rewrite is wfctl's own text and cites the source.
- **Alternatives**: keep both files and layer over them, rejected in
  `findings-resolved-by-shared-method.md`.

## R6. Recording the rule

- **Decision**: `Corrects`, `Left-open`, and `Reassessed` git trailers, rule
  names as `<component>/<rule>`.
- **Rationale**: `fix-commit-names-corrected-rule.md`. `git interpret-trailers
  --parse` and `git log --format='%(trailers:key=…,valueonly)'` read them, and
  a key can't contain a space.
- **Alternatives**: handoff lines, a ledger file, or a wfctl command, all
  rejected in that record.

## Limits

1. The two NASA pages are about program decisions, not debugging, and add only
   the recording discipline.
2. None of the sources shows that this synthesis reduces fix-introduced
   defects. The replay is bounded and checks behavior on known cases. Rates
   come from later deliveries under #1062 and #1038.
