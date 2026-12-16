# Plan review scan for #1167

## Review 2026-12-13T20:37Z

- Verdict: unsatisfied
- Reviewed: plan.md edc6283002c59bb401c89ae4b4a5f8ddaa2199d9, spec.md 6ce91f6395f61f975c71d38953f3aaebda44a01b, .specify/memory/constitution.md absent, design.md e2b153219bbf660e7945759a15abde801a7d54d7, docs/architecture/design/1167-correction-method-layout.md 7c43e17f4a50b55c931e6193df5ead56d810dc07, docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/fix-commit-names-corrected-rule.md 74b324e18987d22992bba4b3470aed22276fdfe2, research.md e72e4483d34d6639d04fc434cae2b9b051adb47f, data-model.md 65afd7a9db3fa8ead5e70b67345fa2fb77f38407, quickstart.md 035c744c3587c5be53f431b5583abf27ea23a62b, contracts/fix-commit-trailers.md 9bb764cd70f9ea5c158b6765f46a6027a22e1c7e, test-plan.md 11bf16be95fe2fb1cdf408c9ce75b0e023de2d37, testing-review.md 16cd2be85935478f3d81e359717c888a5c395e92
- Review type: full (first review)
- Open: BLOCKER 5 · MAJOR 15 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1167-shared-correction-method/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-022, PR-024, PR-026, PR-028) |
| Architecture and boundaries | Outstanding (PR-018, PR-019, PR-020, PR-021) |
| Adversarial implementation and verification | Outstanding (PR-023, PR-025, PR-027) |
| Testing adequacy | Outstanding (PR-001 to PR-017) |
| Security and reliability | Outstanding (PR-012) |

### Findings

- **PR-001, BLOCKER, open.** No case shows an upgrade with `--prune` equals a fresh install on each layer. Stands because C16 checks one layer and only removed paths.
- **PR-002, BLOCKER, open.** The reassessment obligation leaves out FR-008's parts and the no-risk rule.
- **PR-003, BLOCKER, open.** FR-006's two instructions trace to no obligation.
- **PR-004, BLOCKER, open.** The count prints 0 with exit 0 when `origin/main` doesn't resolve.
- **PR-005, BLOCKER, open.** The reused attribution test doesn't compare `NOTICES.md`'s skill list with the record.
- **PR-006 to PR-017, MAJOR and MINOR, open.** Carried from the testing review; detail in `plan-review.md`.
- **PR-018, MAJOR, open.** A snapshot installed with the released `wfctl` doesn't mirror the new skill on the Claude layer.
- **PR-019, MAJOR, open.** `doctor` prints no bundle hash.
- **PR-020, MAJOR, open.** The implement wrapper's `allowed-tools` doesn't grant the count's pipe.
- **PR-021, MAJOR, open.** `reviewing-security` has no paragraph for the planned pointer.
- **PR-022, MAJOR, open.** `code-review` Step 6's deferral rule contradicts materiality.
- **PR-023, MAJOR, open.** How an escalation reaches In Flight is unspecified.
- **PR-024, MAJOR, open.** A redesign has no route to the design and approval path.
- **PR-025 to PR-028, MINOR, open.** Wording and edit-list gaps; detail in `plan-review.md`.

## Review 2026-12-13T20:49Z

- Verdict: satisfied
- Reviewed: plan.md ab97bee8b37a14b4fbf058a0ce316f92b9373262, spec.md bb79c48a7869168519eeddb249a8e54ef5489f41, .specify/memory/constitution.md absent, design.md d98f1bd40ebf3799407f3edd72f7f9bdf0f64bf4, docs/architecture/design/1167-correction-method-layout.md 7c43e17f4a50b55c931e6193df5ead56d810dc07, docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/fix-commit-names-corrected-rule.md 36f06231532c98fd1f284eab428f410fdadccd33, docs/architecture/agent-signs-off-at-round-cap.md 34dd09f685d78e03cc16e40bcb3f72c0109af750, research.md e72e4483d34d6639d04fc434cae2b9b051adb47f, data-model.md d391f34d9a8a142388fe23c5bae9b3c89283c6c7, quickstart.md 1ae575e18824483c96c4dddc6cad70ea563f67ed, contracts/fix-commit-trailers.md ae7bae5f52bc3a3f3f1f47191241d5eb82219877, test-plan.md d5d4cc5591163e6617b6fa335100b922e3bbdbdb, testing-review.md 482001e54f5127d03acbb6a17265786cc39bf973, plan-review.plan.md edc6283002c59bb401c89ae4b4a5f8ddaa2199d9 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 4 · Fixed since the earlier review: 26
- Detail: /home/pfms/wfctl-specs/1167-shared-correction-method/plan-review.md
- Reason: correction
- From fixes: 2

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-031) |
| Architecture and boundaries | Outstanding (PR-019, PR-020) |
| Adversarial implementation and verification | Outstanding (PR-029, PR-030, PR-032) |
| Testing adequacy | Resolved (TR findings carried as PR-001 to PR-017, fixed) |
| Security and reliability | Resolved (PR-012 fixed) |

### Findings

- **PR-029, MAJOR, open.** After a `Reassessed` commit, `git log <commit>^..HEAD` also counts trunk commits merged in later. Stands because the command doesn't exclude `<base>`.
- **PR-030, MAJOR, open.** The cap refusal line in `wfctl/cli.py` still says to file and sign off, with no stop for a material finding.
- **PR-031, MINOR, open.** Both round-cap lists file "accepted and didn't fix" findings, a set FR-027 makes empty.
- **PR-032, MINOR, open.** `quickstart.md` sets `$dest` in one worktree and reads it in another.
- **PR-019, MINOR, open.** `design.md`'s snapshot items still use a bare `wfctl` and a hash from `doctor`.
- **PR-020, MINOR, open.** The implement wrapper doesn't grant `wfctl state-dir`, which the escalation needs.
- **PR-001 to PR-018 and PR-021 to PR-028, fixed.** Fixed by the revised spec, plan, test plan, and records; detail in `plan-review.md`.

## Review 2026-12-13T20:54Z

- Verdict: satisfied
- Reviewed: plan.md 9c35c2ffc7a50a8abae94462d5b099b50658e71e, spec.md 5e4afb1ff638d80bd1fcffacedec545ed8139916, .specify/memory/constitution.md absent, design.md 219017851b8c60cd562bbc7fed82726ff4e6287b, docs/architecture/design/1167-correction-method-layout.md 7c43e17f4a50b55c931e6193df5ead56d810dc07, docs/architecture/findings-resolved-by-shared-method.md cb1d061d8f8ebaf7afea724f641b1994fa7f07e4, docs/architecture/fix-commit-names-corrected-rule.md 36f06231532c98fd1f284eab428f410fdadccd33, docs/architecture/agent-signs-off-at-round-cap.md 34dd09f685d78e03cc16e40bcb3f72c0109af750, research.md e72e4483d34d6639d04fc434cae2b9b051adb47f, data-model.md d391f34d9a8a142388fe23c5bae9b3c89283c6c7, quickstart.md e39e7d37bcd80aef9aa6f51201d7047dd4c8a39d, contracts/fix-commit-trailers.md c385fdeb2026ffebb4723d3dfa79b00da17cfd53, test-plan.md 0c2cb9a992fa0514ae0983f9e9726f617444f592, testing-review.md 31184948ebd035e4ab338771b5c76e27a5bb3bd4, plan-review.plan.md ab97bee8b37a14b4fbf058a0ce316f92b9373262 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 1 · Fixed since the earlier review: 6
- Detail: /home/pfms/wfctl-specs/1167-shared-correction-method/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Resolved (PR-031 fixed) |
| Architecture and boundaries | Resolved (PR-019, PR-020 fixed) |
| Adversarial implementation and verification | Outstanding (PR-033) |
| Testing adequacy | Resolved (TR findings fixed) |
| Security and reliability | Resolved (PR-012 fixed) |

### Findings

- **PR-033, MINOR, open.** Two exact assertions in `tests/test_review_agent_sign_off.py` will fail once the cap line changes. Stands because the test plan doesn't name them; T013 does now.
- **PR-019, PR-020, PR-029 to PR-032, fixed.** Fixed by the revised contract, spec, plan, design, and quickstart.
