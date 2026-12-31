# Plan review scan for #1488

## Review 2026-12-30T22:53Z

- Verdict: unsatisfied
- Reviewed: plan.md fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae, spec.md 7124c44410666c151a5d73d76d4a2b6e6b8ad961, .specify/memory/constitution.md absent, design.md 4826c6cb03d1ba8ce766bdf65a074fda5023d725, docs/architecture/design/1488-minimum-before-overrides.md 43be294647983d4589ac2f6e51482766e295e69a, docs/architecture/design/1488-run-saves-trusted-skills.md 04c44a218808c86231df1517cc1cb77b9013a726, docs/architecture/review-panel-from-trunk.md 597445f8dd1af58216a214ff88ed0e603a9ab49d, docs/architecture/review-commands-from-trunk.md 943c104e9b83e3870bf595b1ed3d9906331a88d5, docs/architecture/local-review-overrides.md 16309318b1c290e733d6abbf33aec7b6af7c99e1, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/design/1154-override-applied-once.md 3c7b02108202c4f40661e01de2f2687f7b2fecdb, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, research.md 33c5e12d05e07a01ca0b6fdacaf794b03dfc641a, data-model.md e35489e056f3bbed89fe5692559dfa79ac345f85, contracts/cli.md 9adccce054b23332e54e436391aa669b31003418, quickstart.md c7ee44582031d53513f783785ca602ab88aebc67, agreed-scope.md 2f74e728975a81c2b279f5948078f334a07ae44b, test-plan.md (planned part) 61bcbee8a9a82c1d241a213ae7ee22d00c732e32, testing-review.md 2821ee5c140c2d9a51c30ce50371e3f20fc303a1
- Review type: full (no earlier report)
- Open: BLOCKER 2 · MAJOR 9 · MINOR 11 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1488-review-panel-minimum/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-012, PR-018, PR-022) |
| Architecture and boundaries | Outstanding (PR-011, PR-015, PR-021) |
| Adversarial implementation and verification | Outstanding (PR-013, PR-014, PR-016, PR-017, PR-019, PR-020) |
| Testing adequacy | Outstanding (PR-001 to PR-010, carried from TR-001 to TR-010) |
| Security and reliability | Outstanding (PR-001, PR-011, PR-013) |

### Findings

- **PR-001, BLOCKER, open.** `review-panel-from-trunk` refuses a rubric that points to a skill with no trusted copy, and `test-plan.md` has no case for it. Stands because C20 covers only the rubric itself.
- **PR-011, BLOCKER, open.** `review-commands-from-trunk` refuses when `refs/remotes/origin/<trunk>` is missing. `plan.md` step 1 refuses only when `review_trunk` returns no `source`. Stands because two clones get past that check and read a local branch.
- **PR-002 to PR-007, MAJOR, open.** The test plan checks "no run, no round" for one refusal, checks links only in the rubric's own files, has no case for a trunk version of a shipped skill, keeps a test result that contradicts FR-020, has no case for a trunk file that doesn't list the group, and leaves out the edit to `threat-model.md`. Each stands because no case fills it.
- **PR-012, MAJOR, open.** `research.md` R2 reuses `required_at`, which returns no groups when `review.rounds` on the trunk is invalid. Stands because the other three commands would then stop or show the smaller panel.
- **PR-013, MAJOR, open.** Only the rubric's direct links are checked. Stands because a link from a linked skill can still lead to the worktree with no warning.
- **PR-014, MAJOR, open.** No document defines which text counts as a link to a skill. Stands because a wrong match refuses the whole review.
- **PR-008 to PR-010 and PR-015 to PR-022, MINOR, open.** `plan-review.md` gives the evidence for each. They stand because no document has changed since the review.

## Review 2026-12-30T23:32Z

- Verdict: satisfied
- Reviewed: plan.md 9e9c852cd7810d80724c997cd2c367541806add9, spec.md 73c97a9287fd71b5752739df85b9bb5c2c151562, .specify/memory/constitution.md absent, design.md 2a49cf721f5c0ca7b6c774d937cb0ecef5c2aa6e, docs/architecture/design/1488-minimum-before-overrides.md 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee, docs/architecture/design/1488-run-saves-trusted-skills.md aede9eff1270ba4cb9c77072cfacf04712dce165, docs/architecture/review-panel-from-trunk.md 597445f8dd1af58216a214ff88ed0e603a9ab49d, docs/architecture/review-commands-from-trunk.md 943c104e9b83e3870bf595b1ed3d9906331a88d5, docs/architecture/local-review-overrides.md 16309318b1c290e733d6abbf33aec7b6af7c99e1, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/design/1154-override-applied-once.md 3c7b02108202c4f40661e01de2f2687f7b2fecdb, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, research.md f2572e6493307bf4d7eee89ce323d8c6bb882667, data-model.md d78c8c79e185217c7252db508476c59dfb299098, contracts/cli.md 801a9d89c530c42323e84783dd2a292ad3101540, quickstart.md fb2ca0afc215b6085b15c4d21a8b08f2214d6b7a, agreed-scope.md 2f74e728975a81c2b279f5948078f334a07ae44b, test-plan.md (planned part) e91008db6c399ca77e8df4871be0c468de9ac7ce, testing-review.md 136a5ae3c0fdd14a440cc6888e5cbfce05787b57, plan-review.plan.md fb1b5ad3edbf2e4e0e108ea8496bd0a19546beae (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 16 · Fixed since the earlier review: 22
- Detail: /home/pfms/wfctl-specs/1488-review-panel-minimum/plan-review.md
- Reason: correction
- From fixes: 0

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-039, PR-040, PR-042) |
| Architecture and boundaries | Resolved (PR-011, PR-015, PR-021 fixed) |
| Adversarial implementation and verification | Outstanding (PR-037, PR-038, PR-041, PR-043) |
| Testing adequacy | Outstanding (PR-023 to PR-036, carried from TR-011 to TR-024) |
| Security and reliability | Outstanding (PR-023, PR-041) |

### Findings

- **PR-023 to PR-027, MAJOR, open.** No case checks the path on the printed `rubric:` line, C34 relies on a command that doesn't list reports, no case runs the other panel commands in a clone whose trunk can't be trusted, nothing covers a start that stops while it saves the copy, and C48 to C50 never check the rubric. Each stands because no case fills it.
- **PR-037, MINOR, open.** `research.md` R8 checks the trunk ref before origin's default branch, so the clone in C57 gets the wrong message. Stands because C57 expects the other one. The fix for PR-011 caused it.
- **PR-036, MINOR, open.** The link rule in `data-model.md` matches an absolute path that `1488-run-saves-trusted-skills` says to ignore. The fix for PR-014 caused it.
- **PR-035, PR-038, and PR-043, MINOR, open.** A refusal has no message, the wrong message, or a suggested command that wfctl refuses. They stand because `contracts/cli.md` has one message for several causes.
- **PR-028 to PR-034 and PR-039 to PR-042, MINOR, open.** `plan-review.md` gives the evidence for each. They stand because no document has changed since the review.
- **PR-001 to PR-022, fixed.** `plan-review.md` says what fixed each one.

## Review 2026-12-31T00:53Z

- Verdict: satisfied
- Reviewed: plan.md 055a036b720c83c69ad1dac1b5a9365496ad5cd0, spec.md 5e8fc47ac6a9365ca0b568d051b7687c4aae7a5b, .specify/memory/constitution.md absent, design.md ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20, docs/architecture/design/1488-minimum-before-overrides.md 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee, docs/architecture/design/1488-run-saves-trusted-skills.md e2a244422ebeaa5242d615dad269d56c5bbad7fd, docs/architecture/review-panel-from-trunk.md 4ca47b08b9e3d18d378a5169b926bc7a90159a40, docs/architecture/review-commands-from-trunk.md 943c104e9b83e3870bf595b1ed3d9906331a88d5, docs/architecture/local-review-overrides.md 16309318b1c290e733d6abbf33aec7b6af7c99e1, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/design/1154-override-applied-once.md 3c7b02108202c4f40661e01de2f2687f7b2fecdb, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/install-origin-parsed-once.md 5f765c1dbbd4cb6be04f31a98d3b7cd825438f27, research.md 458640c02cd8034ba49214ee575a525cd4211924, data-model.md 0dc7cb7c221436b5774fdafbae2be5d859c3e33b, contracts/cli.md 7e0abfc6499f60dbafb2020cd73d4100b1bd3e2e, quickstart.md 58cb963b47866d4a2002057fc15c2e404d6b06e4, agreed-scope.md f7a5e3b53677ee180a2f5ca64f69363929309f00, test-plan.md (planned part) 331c1c9efb5ec112417839e034cfd0b78419fee9, testing-review.md 047200b585fb4b621feb2b6ebb3a02895d266af9, plan-review.plan.md 9e9c852cd7810d80724c997cd2c367541806add9 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 6 · Fixed since the earlier review: 21
- Detail: /home/pfms/wfctl-specs/1488-review-panel-minimum/plan-review.md
- Reason: correction
- From fixes: 11

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Outstanding (PR-048, PR-053) |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-051, PR-052, PR-054) |
| Testing adequacy | Outstanding (PR-044 to PR-050, carried from TR-025 to TR-031) |
| Security and reliability | Outstanding (PR-044, PR-046, PR-052) |

### Findings

- **PR-044 to PR-048, MAJOR, open.** No case breaks a linked skill the package ships, C76 leaves out two metadata failures, no case records the source through a symbolic link, no case checks which reinstall command prints, and nothing checks the release note's text. Each stands because no case fills it.
- **PR-049 and PR-050, MINOR, open.** C24 can be read as a clone where C71 can't pass, and C77 doesn't check the copy's text. They stand because the test plan hasn't changed since the review.
- **PR-051, MINOR, open.** The printed reinstall command fails for two kinds of broken install, and can bring back the branch's own build for a third. Stands because `contracts/cli.md` prints one command for every cause.
- **PR-052, MINOR, open.** The source rule and C75 disagree about a Git repository nested in the checkout. Stands because `data-model.md` doesn't say whether the folder or the commit decides.
- **PR-053, MINOR, open.** In a partial clone, the commit check makes Git contact `origin`. Stands because FR-022 says no network.
- **PR-054, MINOR, open.** No document says how wfctl knows which installer was used. Stands because neither file it reads names the installer.
- **PR-023 to PR-043, fixed.** `plan-review.md` says what fixed each one.

## Review 2026-12-31T02:01Z

- Verdict: satisfied
- Reviewed: plan.md 349642a487aee04a824bf16a2dc2795202d47058, spec.md 65cda9afbcbfc6cdec12283caa6d3e555f6fa04c, .specify/memory/constitution.md absent, design.md ffb4d2c4d15ebe951ab8cb94d97c087cc5ecef20, docs/architecture/design/1488-minimum-before-overrides.md 5cb99aad56ff0287fdf59ad85f32210dd2cba1ee, docs/architecture/design/1488-run-saves-trusted-skills.md e2a244422ebeaa5242d615dad269d56c5bbad7fd, docs/architecture/review-panel-from-trunk.md 4ca47b08b9e3d18d378a5169b926bc7a90159a40, docs/architecture/review-commands-from-trunk.md 943c104e9b83e3870bf595b1ed3d9906331a88d5, docs/architecture/local-review-overrides.md 16309318b1c290e733d6abbf33aec7b6af7c99e1, docs/architecture/testing-policy.md bca40e56c003a79802cd74d70cfe1add7656ed4b, docs/architecture/design/1154-override-applied-once.md 3c7b02108202c4f40661e01de2f2687f7b2fecdb, docs/architecture/design/1175-review-folders-value.md 13441f8a7da21535a355cefefaee3d9080a18e0e, docs/architecture/design/install-origin-parsed-once.md 5f765c1dbbd4cb6be04f31a98d3b7cd825438f27, research.md 54cceff80b9cf37593c7a24ee56bee81e38adab8, data-model.md 62a0c3ab9312dce5e4a660008a7ccbbd491b351b, contracts/cli.md 0cb322e7c29a53a483009bc532acf6758cffa14a, quickstart.md 3bcae1ba16f35d590aace5c4b25539a60ddcbf1e, agreed-scope.md f7a5e3b53677ee180a2f5ca64f69363929309f00, test-plan.md (planned part) 0661d6b766f31934b017704704299d2f976d4d7b, testing-review.md ceaa345c3219cfb5226fbbb84ba2217662801612, plan-review.plan.md 055a036b720c83c69ad1dac1b5a9365496ad5cd0 (base)
- Review type: re-review, limited by the maintainer to the check on the installed wfctl package, its tests, and its recovery instructions
- Open: BLOCKER 0 · MAJOR 1 · MINOR 2 · Fixed since the earlier review: 11
- Detail: /home/pfms/wfctl-specs/1488-review-panel-minimum/plan-review.md
- Reason: correction
- From fixes: 11

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Clear |
| Requirements and traceability | Clear |
| Architecture and boundaries | Clear |
| Adversarial implementation and verification | Outstanding (PR-057) |
| Testing adequacy | Outstanding (PR-055 and PR-056, carried from TR-032 and TR-033) |
| Security and reliability | Outstanding (PR-055) |

### Findings

- **PR-055, MAJOR, open.** No case uses the checkout itself as the package's source, which is what `uv tool install .` records. Stands because C75 names only folders and files below the checkout.
- **PR-056, MINOR, open.** C78 doesn't clearly cover a wfctl built from the branch's commit. Stands because "a source in the checkout" can be read as a folder.
- **PR-057, MINOR, open.** The printed command fails for an editable uv install whose `direct_url.json` isn't valid. Stands because the `rm` line doesn't print for that install.
- **PR-044 to PR-054, fixed.** `plan-review.md` says what fixed each one.
