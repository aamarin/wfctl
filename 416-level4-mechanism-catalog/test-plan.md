# Test plan: One pattern-selection skill for every language

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | dda17b474a1f7f79c0cc4b7edae367d148d1a56b |
| spec.md | d923a12d01af5d7d8ea175830f5f2e8a79b04a2e |
| plan.md | e71b720872dfa26d6c49c993b91d2d70466e54a4 |
| research.md | aa9e557a727e4cb8681f6cf7c22a4fde02f34b18 |
| data-model.md | dcea4aebe2fd8d1c4ef18f9292714117b5a8da4c |
| quickstart.md | f276402e78fc44bda32c52a48368941cb7349d5b |
| contracts/skill-route.md | d24e071bd9f57380029918f1d635b42440f071be |
| issue #416 | 46afdc24b11102cb3d62eb192bad3af61b26823b |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/pattern-selection-routes-by-language.md | b0b713cb9b3ea26d52b3d7d7c4f5f7905bbbc7c0 |

## Policy

`docs/architecture/testing-policy.md` applies. The change has an agent-facing
effect, since it renames a skill agents load and changes what `design-levels`
§4 routes to, so no exemption is claimed. Each behavioral case commits its
failing test before the change that makes it pass.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-008; US1 scenario 1; record Consequences; issue #416 | `design-levels` §4, its level-4 gate row, and its "Where the levels land" level-4 bullet each name `.agents/skills/pattern-selection`, each read from its own part of the file (PR-002) | unit | planned | C1 |
| O2 | FR-001, FR-009, FR-010; SC-002 | No file under `wfctl/agents/` names `python-pattern-selection` | unit | planned | C2 |
| O3 | FR-010 | `pattern-selection` is mirrored to the Claude layer and its wrapper is suppressed there; `python-pattern-selection` is neither | unit | planned | C3 |
| O4 | FR-002; US1 scenario 2; edge case for a language with no reference | The route table in `pattern-selection/SKILL.md` links each file under `references/`, every link resolves, and a row covers a language with no reference | unit | planned | C4 |
| O5 | FR-005; US1 scenario 3; edge case for C++ older than 17 | `references/typescript.md` and `references/cpp.md` say before any guidance that they're unvalidated, that a consuming repository's real decision counts as use, and that a later change removes the note; `references/python.md` doesn't say it's unvalidated; `references/cpp.md` states its C++17 floor (PR-002, PR-003) | unit | planned | C5 |
| O6 | FR-003, FR-006; US2; SC-004, scoped to the skill's own files (PR-004) | The core carries its eight sections in order (Overview, When to Use, Authority, Writing down a departure, Pattern selection constraints, Red flags, Common rationalizations, Verification) and its Verification names `<arch-root>/implementation/`; no file under `references/` names `implementation/` or carries a departure heading. Other skills may point at the core's route; that pointer is not a second route. (PR-002, PR-004) | unit | planned | C6 |
| O7 | FR-009 | `design-passes` step 5 names `.agents/skills/pattern-selection` in its refactor pass | unit | planned | C7 |
| O8 | US4; SC-005 | `install-skills --prune` in a repository that installed the old skill removes `.agents/skills/python-pattern-selection` and its `.claude/skills/` mirror, and installs `pattern-selection` | integration | planned | C8 |
| O9 | FR-011 | `.gitignore` ignores `.bob/skills/pattern-selection`, and drops both old bob entries. Bob installs no commands since #552, so no new command entry is added (PR-007) | walkthrough | planned | C9 |
| O10 | SC-001 | An agent at level 4 on a Python change, reading the installed skill, reaches `references/python.md` from the route table, and every path the skill names exists | walkthrough | planned | C10 |
| O15 | US3 scenario 2 | §4 still names `python-package-layout` beside `pattern-selection` | unit | reused | C14 |
| O11 | FR-013; testing-policy | The branch commits `changes/416.change.md` | unit | reused | C11 |
| O12 | FR-012 | The `pattern-selection` description contains "level 4" and "Not for drawing or moving a boundary", and contains none of "Python", "TypeScript", or "C++" (clarification 2, PR-001) | unit | planned | C12 |
| O13 | FR-007; US3 scenario 1; SC-003 | Each of the old skill's 13 constraints, 14 red flags, sources, and Verification items appears in the core or `references/python.md` | review | planned | C13 |
| O16 | code review round 2 (c3); FR-008 | `clean-code`'s description still names level 4 and no longer claims the mechanism, which `pattern-selection` covers in every language | unit | planned | C15 |
| O14 | FR-004, FR-006; edge cases for several languages and a mixed file | Each reference holds only what its language changes, with no core section restated and no gate or verdict; the route table says it keys on the file being edited and covers a file embedding one language in another (PR-002, PR-003) | review | planned | C13 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_skill_cross_references.py, §4, the level-4 gate row, and the level-4 bullet of "Where the levels land" each name `pattern-selection` | O1 | yes |
| C2 | new: tests/test_skill_cross_references.py, no shipped file names `python-pattern-selection` | O2 | yes |
| C3 | tests/test_install_skills.py::_SUPPRESSED_ON_A_MIRRORING_LAYER pin, changed to the new name, with the tests that read it | O3 | yes |
| C4 | new: tests/test_skill_cross_references.py, the route table links every reference and each link resolves | O4 | yes |
| C5 | new: tests/test_skill_cross_references.py, the unvalidated references say so, name a consuming repository's decision, and say the note comes off, all before their first `##` section; `cpp.md` names C++17 there too | O5 | yes |
| C6 | new: tests/test_skill_cross_references.py, the core's eight sections in order with the shelf in Verification, and no reference naming `implementation/` | O6 | yes |
| C7 | new: tests/test_skill_cross_references.py, the refactor pass names `pattern-selection` | O7 | yes |
| C8 | walkthrough: in a scratch git repo, install the old skill, then run `uv run --project <this worktree> wfctl install-skills --prune --yes --agent claude` there, and list both skill roots | O8 | |
| C9 | walkthrough: `git check-ignore -v .bob/skills/pattern-selection`, and `grep python-pattern-selection .gitignore` printing nothing | O9 | |
| C10 | walkthrough: `uv run wfctl install-skills`, then follow `.claude/skills/pattern-selection/SKILL.md` for a Python mechanism choice and check each path and command it names | O10 | |
| C11 | the `release-note` check in `wfctl verify` | O11 | |
| C12 | new: tests/test_skill_cross_references.py, the description holds "level 4" and the boundary exclusion and no language name | O12 | yes |
| C13 | review: compare the old `python-pattern-selection/SKILL.md` with the new core and `references/python.md` item by item, read each reference for restated core text, gates, or verdicts, and read the route table's note on mixed and embedded languages | O13, O14 | |
| C14 | tests/test_skill_cross_references.py::test_the_level_4_gate_names_the_package_layout_skill | O15 | |
| C15 | new: tests/test_skill_cross_references.py::test_clean_code_does_not_claim_the_level_4_mechanism, added in code review round 2 | O16 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C7: both read the route through the existing `_REFERENCE` pattern for `.agents/skills/<name>`, so a bare mention in prose doesn't satisfy them. C2 matches the bare name, which catches every form. |
| P2 silence reads as success | C4: a route table with no rows, or a reference with no row, fails rather than passing on nothing to check |
| P3 presence stands in for the condition | C5, C6: they read what the file says, not only that it exists |
| P4 two components compute the same fact and disagree | C3: the mirror set and the test's pin must agree, and C2 catches a skill or wrapper that still names the old route |
| P5 a gate trusts an input the gated actor can change | no: the change adds no gate |
| P6 a fallback inherits state that belongs to something else | no: no fallback; a language with no reference reads the core, which is the core's own content |
| P7 a shipped step can't be invoked by the agent told to run it | C3, C10: the skill is mirrored so `Skill(pattern-selection)` resolves, and the walkthrough invokes it the way the agent would |
| P8 second host behaves like the first | C9 for the bob layer's ignore entries; the skill text is the same file on every host |
| P9 install leaves state behind across versions | C8: upgrading from an install of the old name leaves no `python-pattern-selection` behind |
| P10 a hand-edited value crashes code | no: the change adds no parsed value |
| P11 a skill's instructions contradict the environment | C10, with C4 for links inside the skill and C2 for links into it |

## Escalations

- E1, for the maintainer: C15 arrived in code review round 2, after
  43e9edcf changed `clean-code`'s description, so it couldn't be committed
  failing before that change as the policy asks. It was replayed against the
  description at d3928877 instead, where it fails on its assertion.

## Assumptions

- The cross-reference tests' `_REFERENCE` pattern matches `.agents/skills/<name>`
  the way the level-3 and level-4 tests already rely on.
- The TypeScript and C++ references are judged by reading, not by a test. No
  test can show their advice is right, which is why each ships marked
  unvalidated.
- C8 seeds the old install by running `install-skills` from `main` in the
  scratch repo first. If that can't run, it copies the old skill in by hand and
  says so.

## Completion criteria

1. Every `planned` unit case passes, and each one marked `yes` was seen failing
   at a commit before the code.
2. C8, C9, C10, and C13 ran, and their results are recorded under
   `Implementation`.
3. `wfctl verify` passes at HEAD, which covers C11.

## Assessment

Verdict: gaps

- PR-001 (MINOR): C12 doesn't check that the description names no language,
  though O12 and `contracts/skill-route.md` say it does, and it doesn't say
  what string shows the description stays inside `architecture-design`'s
  exclusion.
- PR-002 (MINOR): FR-003, FR-005, FR-006, FR-008 and US3 scenario 2 are only
  partly traced. No obligation covers the Overview, When to Use or Common
  rationalizations sections, FR-005's "what would count as use", or FR-006's
  gate and verdict. FR-008's gate row and "Where the levels land" bullet are
  held only by C2's absence check, and US3 scenario 2 is traced to O10, not
  to the existing package-layout test.
- PR-003 (MINOR): three spec edge cases have no obligation: C++ older than
  C++17, a repository with several languages, and a file that mixes them.
  That leaves `cpp.md`'s C++17 floor and the route table's note on embedded
  languages unchecked.
- PR-004 (MINOR): O6 and C6 narrow SC-004's "exactly one file" to the
  skill's own files without saying so, and C6 checks only for the section
  heading, so a reference that restates the route in prose still passes.
- PR-007 (MINOR): O9 and C9 check an ignore entry for
  `.bob/commands/pattern-selection.md`, which wfctl stopped writing in #552,
  so C9 passes without checking any path an install writes.

Reviewed: plan.md e71b720872dfa26d6c49c993b91d2d70466e54a4 on 2026-12-06T19:03Z

## Open clarifications

None.

## Implementation

The failing tests were committed at 4815c83b, before the code in d3928877.
Each case marked `yes` ran at 4815c83b and failed on an assertion about the
behavior, not on an import or a missing fixture.

| Case | Evidence |
| --- | --- |
| C1 | failed before d3928877: `AssertionError: §4`, `'pattern-selection' in {'clean-code', 'python-package-layout', 'python-pattern-selection'}`. Passes at d3928877 |
| C2 | failed before d3928877: `still names python-pattern-selection: ['commands/python-pattern-selection.md', 'skills/design-levels/SKILL.md', 'skills/design-passes/SKILL.md', 'skills/model-the-domain/references/source-map.md', 'skills/python-package-layout/...']`. Passes at d3928877 |
| C3 | failed before d3928877: `test_every_suppressed_wrapper_still_ships_in_the_bundle` with `Extra items in the left set: 'pattern-selection'`, and `test_the_pinned_set_is_the_whole_intersection` with `'python-pattern-selection'` only in the intersection. Both pass at d3928877 |
| C4 | failed before d3928877: `skills/pattern-selection/SKILL.md doesn't ship`. Passes at d3928877 |
| C5 | failed before d3928877: `typescript.md doesn't ship`, `cpp.md doesn't ship`, and `python.md doesn't ship`, in three tests. All pass at d3928877 |
| C6 | failed before d3928877: `skills/pattern-selection/SKILL.md doesn't ship`. Passes at d3928877 |
| C7 | failed before d3928877: `'pattern-selection' in {'clean-code', 'python-package-layout', 'python-pattern-selection'}` for the step 5 slice. Passes at d3928877 |
| C8 | ran in this worktree, not a scratch repo, because the host refused `install-skills` in a scratch directory twice. The worktree had the old skill installed from `main`. `uv run wfctl install-skills --prune --yes --agent claude` printed `Pruned 3 path(s) this wfctl no longer ships`. Afterwards `.agents/skills/python-pattern-selection`, `.claude/skills/python-pattern-selection`, and `.agents/commands/python-pattern-selection.md` were gone, and `.agents/skills/pattern-selection` and `.claude/skills/pattern-selection` were installed with `references/cpp.md`, `python.md`, and `typescript.md`. `test_a_skill_dropped_from_the_bundle_leaves_an_existing_install_on_prune` covers the same path in the suite |
| C9 | `git check-ignore -v .bob/skills/pattern-selection` printed `.gitignore:99:.bob/skills/pattern-selection`, and `grep python-pattern-selection .gitignore` exited 1 |
| C10 | after the install above, every `.agents/skills/<name>` the installed `SKILL.md` names exists (architecture-decisions, architecture-design, design-levels, and software-design-decisions), all three `references/` links resolve, and `wfctl arch-root` and `wfctl arch context` both run. For a Python file, the route table's first row leads to `references/python.md` |
| C11 | `changes/416.change.md` is committed in d3928877, and the `release-note` check runs in `wfctl verify` |
| C12 | failed before d3928877: `skills/pattern-selection/SKILL.md doesn't ship`. Passes at d3928877 |
| C13 | compared against `main`'s `python-pattern-selection/SKILL.md`. All 13 constraints are in the core, with constraint 2 reworded to "direct construction, with whatever the language offers for named or defaulted arguments". Of the 14 red flags, 12 are in the core word for word, `pickle` moved to `python.md`, and "Pythonic" is generalized in the core and kept in its Python form in `python.md`. All 7 Verification items are in the core, plus a new one for reading the language reference. Both source paragraphs are in `python.md` word for word. No reference names a gate, verdict, or waiver, or restates a core section. The route table keys on the file being edited, and an embedded language reads the row for the language the mechanism is written in |
| C14 | passes at d3928877, unchanged |
| C15 | failed before 43e9edcf: at d3928877 the description reads "level 4 for mechanism in any language", which fails `assert "mechanism" not in description`. Escalated as E1. Passes at 8ba22980 |

Full suite at d3928877: 6866 passed, 1 skipped, and 2 failed. Both failures are
in `tests/test_pipeline_sections.py`, which reads the local spec corpus that CI
doesn't have. They fail on `255-records-amended-vs-skill/plan.md`, which another
session was drafting at the time and which still carried the template
placeholder. This branch doesn't change that folder or those tests. `ruff`,
`mypy`, and `uv run wfctl doctor` all pass.

Gap analysis: `uv run pytest --cov=wfctl.cli --cov-branch` over the two
changed test files. The only changed code lines in `wfctl/` are the two
`_MIRRORED_SKILLS` entries at `cli.py` 4950 and 4957. Both run at import, carry
no branch, and are not in the missing list, so there's no gap.

Refactor pass: inspected the diff against `main`, which moves one set entry in
`wfctl/cli.py`, adds the new tests, and changes Markdown. The pass selected no
moves. The new tests use the file's existing helpers and slicing, and the only
production code change is a set entry.
