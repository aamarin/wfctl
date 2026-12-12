# Plan review scan for #1109

## Review 2026-12-09T23:29Z

- Verdict: unsatisfied
- Reviewed: plan.md f69378eded148eef34300f984d7a4f46f7234118, spec.md dfb091b603727b5d9cf8e37e602c9430603e1933, .specify/memory/constitution.md absent, design.md b4422d6ca23bdce8d813ade563d74cfacd250881, docs/architecture/template-marks-optional-sections.md b137b13f4ce4558e090352aa158d19cfdf504b90, docs/architecture/doctor-flags-stock-pr-template.md 67d5ab165625eaee7d82f5225028e13795661486, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 198cdd44f7939a8781bce7f2465eee4bb3c4e6f6, data-model.md 5f468462d4adf234641a52590b62bb7bc1baa179, quickstart.md 9a3dab05fe07708459987d26abef5098281254a6, contracts/check-body-visibility.md 561602539ceceea83a30846816b46ff6b325a2d8, contracts/doctor-template-line.md c69801818bdeca7f886f4cae9953028a84b49f87, contracts/template-sections.md 5ac97bef48cf8e952b8f09cad09609222bfb3c43, test-plan.md 7c56ce1534b3c537f965594d4fa73db287b8e47c, testing-review.md ca5e537db94c02003d454f1b568b0c28080195ee
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 2 · MAJOR 6 · MINOR 10 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1109-pr-value-evidence/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-013) |
| Requirements and traceability | Outstanding (PR-012, PR-016) |
| Architecture and boundaries | Outstanding (PR-014) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-017) |
| Testing adequacy | Outstanding (PR-001 to PR-011) |
| Security and reliability | Outstanding (PR-017, PR-018) |

### Findings

- **PR-001, BLOCKER, open.** TR-001: `test-plan.md` O3 and C3 require an omit
  marker on this repo's Engineering details, which `spec.md` FR-004 forbids,
  and C4 doesn't check the section holding the required headings. Stands
  because the cases would pass a template that breaks FR-004 and FR-005.
- **PR-002, BLOCKER, open.** TR-002: no case shows the shipped template's Type
  of Change carries an omit marker (FR-003, FR-004). Stands because C2 checks
  only that the section exists.
- **PR-003 to PR-011, MAJOR and MINOR, open.** TR-003 to TR-011, carried from
  the testing review; each names a gap in `test-plan.md`'s cases. Detail in
  `plan-review.md`.
- **PR-012, MAJOR, open.** `spec.md` SC-002 puts #1085's unmet result in the
  first two sections, while FR-001's order makes Limitations and decisions
  third when Capabilities delivered is present. Stands because O19 and the
  quickstart check only "Summary or Limitations and decisions".
- **PR-013 to PR-018, MINOR, open.** `stock_release`'s argument differs
  between research and data model; the doctor line hardcodes `wfctl`; the
  `CURRENT` label is unstated; the example bodies' home is open; the visible
  text helper can over-hide fenced comments and `<summary>`; a link reference
  definition renders nothing yet counts as visible. Detail in `plan-review.md`.

## Review 2026-12-09T23:37Z

- Verdict: satisfied
- Reviewed: plan.md e7d71b26e8f2a5f503aea8615d51cdac796f4d63, plan-review.plan.md f69378eded148eef34300f984d7a4f46f7234118 (base), spec.md bf2dde25d753803c3bf47dbe8de7a6ef7dbffef3, .specify/memory/constitution.md absent, design.md b4422d6ca23bdce8d813ade563d74cfacd250881, docs/architecture/template-marks-optional-sections.md b137b13f4ce4558e090352aa158d19cfdf504b90, docs/architecture/doctor-flags-stock-pr-template.md 67d5ab165625eaee7d82f5225028e13795661486, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, research.md 22354a5f9c9196fe6148991bdc00e4ce7deff1b5, data-model.md 98c7c0eeb180a863d6f35d5fc3f1eb0b141fa473, quickstart.md ed4f40a106717233a100b7add840daa4f775be8b, contracts/check-body-visibility.md f1acc0ea48781b59318d92e400650d2e3371042b, contracts/doctor-template-line.md e32914f5bdbe80fc89ff2a6bfba0d1bda50a1f8e, contracts/template-sections.md 5ac97bef48cf8e952b8f09cad09609222bfb3c43, test-plan.md 8569fcce5a01a7ec7d2a90c45b9455bb4ed821ea, testing-review.md 24dd757ab6e8373a31ae37b0c9b771ae7ba4a66d
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 9 · Fixed since the earlier review: 18
- Detail: /home/pfms/wfctl-specs/1109-pr-value-evidence/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-013 fixed) |
| Requirements and traceability | Outstanding (PR-027) |
| Architecture and boundaries | Resolved (PR-014, PR-015, PR-016 fixed) |
| Adversarial implementation and verification | Outstanding (PR-026) |
| Testing adequacy | Outstanding (PR-019 to PR-025) |
| Security and reliability | Resolved (PR-017, PR-018 fixed) |

### Findings

- **PR-001 to PR-018, fixed.** The test plan now splits omit markers by
  template, covers Type of Change, both templates' panel output, tag variants,
  the pinned hash table, the examples, and the evaluation body. FR-008 has
  Summary name each unmet criterion, and research, data model, and contracts
  agree on `stock_release(repo_root)`, the runner, `CURRENT`, fences,
  `<summary>`, and the link-reference limit.
- **PR-019 to PR-025, MINOR, open.** TR-012 to TR-018 from the testing review:
  small traceability gaps in `test-plan.md` (O16's disposition, the tag
  cross-check record, FR-009's second sentence, scenario 4, the release range
  in C12, FR-010's collapse rule, the sixth finder in C10).
- **PR-026, MINOR, open.** `_section` still strips comments across fences, so
  a fenced unclosed `<!--` hides later `change_sections` headings, which the
  visibility contract says it shouldn't. Stands because research R1 keeps
  `_section`'s behavior and C27 doesn't test that finder. It fails safe.
- **PR-027, MINOR, open.** `contracts/template-sections.md` and research R4
  don't carry FR-008's new Summary sentence or say how the skill names Summary
  without quoting a heading.
