# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | e71b720872dfa26d6c49c993b91d2d70466e54a4 | technical strategy |
| spec.md | 405c4e3bbfd674ca8b18e0d8ee3e83876dc6680d | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | dda17b474a1f7f79c0cc4b7edae367d148d1a56b | design-record index |
| docs/architecture/pattern-selection-routes-by-language.md | b0b713cb9b3ea26d52b3d7d7c4f5f7905bbbc7c0 | design record (level 2, proposed) |
| docs/architecture/level-4-owns-pattern-selection.md | 4aa3b3b0be0c49bba8fc418fd3b27a092387ed9b | design record (accepted, superseded by the one above) |
| research.md | aa9e557a727e4cb8681f6cf7c22a4fde02f34b18 | planning evidence |
| data-model.md | dcea4aebe2fd8d1c4ef18f9292714117b5a8da4c | planning artifact |
| quickstart.md | f276402e78fc44bda32c52a48368941cb7349d5b | planning artifact |
| contracts/skill-route.md | d24e071bd9f57380029918f1d635b42440f071be | planning artifact |
| test-plan.md | d65eafa46dcf731b9a6f320859d97938b15d6496 | test plan |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy (accepted) |
| AGENTS.md | 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14 | repository conventions (gates the plan substitutes for a constitution) |

## Review scope

- Full review: no earlier report and no plan copy.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (with the test plan read through
  the verification lens against the spec), dependency and feasibility, scope
  and simplicity.
- Conditional lenses: security and reliability did not apply. The change is
  markdown under `wfctl/agents/` plus one `_MIRRORED_SKILLS` entry; it adds no
  `allowed-tools` grant, no command, and no trust boundary. The one destructive
  path, `install-skills --prune` in a consuming repository, is the existing
  recorded-path deletion, and the plan changes no code in it (research R4,
  checked by C8).
- Existing code inspected, to check plan claims only:
  `wfctl/agents/skills/python-pattern-selection/SKILL.md`,
  `wfctl/agents/commands/python-pattern-selection.md`,
  `wfctl/agents/skills/design-levels/SKILL.md` (gate table, §4, "Where the
  levels land"), `wfctl/agents/skills/design-passes/SKILL.md` §5,
  `wfctl/agents/skills/python-package-layout/SKILL.md`,
  `wfctl/agents/skills/model-the-domain/references/source-map.md`,
  `wfctl/agents/skills/clean-code/SKILL.md` (route-table form),
  `wfctl/cli.py` (`_MIRRORED_SKILLS`, `_AGENT_TARGETS`, `_plan_source`'s mirror
  rows, the install-skills prune block, `_scan_owns`, `_ensure_gitignored`),
  `tests/test_skill_cross_references.py`, `tests/test_install_skills.py`
  (`_SUPPRESSED_ON_A_MIRRORING_LAYER`), `.gitignore`,
  `docs/architecture/vendor-upstream-skills.md`, and
  `git grep -n python-pattern-selection` over the whole repository.
  `uv run wfctl arch check-accept pattern-selection-routes-by-language` was run
  as a dry run and reported the record would accept and mark
  `level-4-owns-pattern-selection` superseded.
- Reviewers: the lenses above, run in sequence by one agent.
- The invoking command then replaced `test-plan.md`'s `## Assessment` section,
  after the identity above was taken, so that file's identity on disk now
  differs from its row here.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 9

No BLOCKER findings identified in this review. Every FR and SC has a place in
the plan, and the file list matches a `git grep` of the old name. The findings
are about the test plan tracing only part of several requirements (PR-001 to
PR-004), prose the rename makes stale that no check reads (PR-005, PR-006),
a `.gitignore` entry for a path wfctl stopped writing (PR-007), and the
release note and `doctor` steps (PR-008, PR-009).

## Findings

### PR-001: C12 doesn't check that the description names no language

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §Clarifications` (second Q) and `§FR-012`: the description says
    the skill applies in any language and names no language.
  - `test-plan.md` O12: expected outcome includes "names no language
    (clarification 2)".
  - `test-plan.md` C12: "the description names level 4 and the work
    `architecture-design` excludes". Nothing about language names.
  - `contracts/skill-route.md`: the C12 row promises the description "names no
    language".
  - `wfctl/agents/skills/python-pattern-selection/SKILL.md` frontmatter:
    today's description says "Choose the Python mechanism" and "while writing
    Python".
- Finding: The obligation and the contract say C12 checks for no language
  name, but the case as written doesn't. A description that keeps the
  current "Python mechanism" wording would pass C12. C12 also gives no test
  for "stays inside `architecture-design`'s exclusion". The current
  description doesn't contain "local pattern selection", so the implementer
  has to decide what string counts.
- Why it matters: The clarification was a recorded decision, and the
  description is the field most likely to keep its old wording after a
  rename. The contract says a test holds something that no test checks.
- Suggested response: State C12's assertions: no `Python`, `TypeScript`, or
  `C++` in the description, `level 4` present, and the exact "Not for"
  phrases kept.
- Corroborated by: single reviewer

### PR-002: Parts of FR-003, FR-005, FR-006, FR-008 and US3 have no obligation

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-003`: the core holds Overview, When to Use, Authority,
    Writing down a departure, constraints, red flags, Common
    rationalizations, and Verification. `test-plan.md` O6 checks Authority and
    the departure section. O13 checks constraints, red flags, sources, and
    Verification. No obligation names Overview, When to Use, or Common
    rationalizations, and FR-007 doesn't protect the five rationalization
    rows.
  - `spec.md §FR-005`: references say "what would count as that use".
    `test-plan.md` O5 and C5 check only that the reference says it's
    unvalidated.
  - `spec.md §FR-006` and US2 scenario 2: no reference adds "a gate, a
    verdict, or a departure route". `test-plan.md` O6 and C6 check only the
    departure section, and O14 checks for restated core text.
  - `spec.md §FR-008`: the level-4 gate row and the "Where the levels land"
    bullet must name `pattern-selection` in every language. `test-plan.md` O1
    and C1 read §4 only. The other two places are held only by C2's absence
    check, which a row reading "in Python the mechanism is chosen with
    `.agents/skills/pattern-selection`" would pass.
  - `spec.md §US3` scenario 2: `test-plan.md` traces it to O10, the Python
    walkthrough. The test that actually holds it is the existing
    `test_the_level_4_gate_names_the_package_layout_skill`, which isn't listed
    as a `reused` case.
- Finding: Each of these requirements is only partly traced. Each untraced
  part is a clause the spec states and no obligation, case, or review item
  checks.
- Why it matters: An implementer working from the test plan has no check to
  fail on these clauses. FR-008 matters most, since the old route went stale
  twice in prose nobody tested, which is the record's own reason for testing
  the route.
- Suggested response: Widen O6/C6 and O14/C13 to cover the FR-003 sections
  and FR-006's gate and verdict. Add FR-005's second clause to O5. Extend C1,
  or add a case, to read the gate row and the bullet. List the existing
  package-layout test as `reused` for US3 scenario 2.
- Corroborated by: single reviewer

### PR-003: Three spec edge cases have no obligation

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §Edge Cases`: C++ older than C++17 ("the C++ reference says
    which of its notes need C++17"), several languages in one repository (pick
    by file), and a file mixing languages (a Vue single-file component reads
    the reference for the mechanism's language).
  - `data-model.md §Language reference`: "`cpp.md` states its C++17 floor and
    marks each note that needs C++17".
  - `research.md` R2: the route table carries a note for an embedded language.
  - `test-plan.md` Obligations: only the no-reference edge case is traced
    (O4).
- Finding: The data model and research each turn two of these edge cases into
  a rule for a specific file. No obligation, case, or review item checks
  either rule.
- Why it matters: The Vue case is the one that started #416 (a TypeScript
  screen in a consuming repository). A route table without the
  embedded-language note leaves that agent to guess.
- Suggested response: Add the C++17 floor and the embedded-language note to
  C13's review items, or to C4's assertions for the route table note.
- Corroborated by: single reviewer

### PR-004: SC-004's "exactly one file" is narrowed without saying so

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §SC-004`: "The departure route is stated in exactly one file,
    the core."
  - `wfctl/agents/skills/python-package-layout/SKILL.md §Authority`: states
    the route itself ("in the commit message for a one-off, or under
    `<arch-root>/implementation/` when the next reader will ask why").
  - `wfctl/agents/skills/design-levels/SKILL.md` §4 and "Where the levels
    land": both restate where a departure goes.
  - `test-plan.md` O6 and C6 check only that no file under
    `pattern-selection/references/` carries a departure section.
    `data-model.md` defines that as having no `## Writing down a departure`
    heading.
- Finding: Read over the shipped tree, SC-004 is false today and stays false
  after the plan. The plan and test plan read it as the skill's own files,
  which matches US2's Independent Test, but no artifact says so. C6 checks
  only the heading, so a reference that restates the route in prose under
  another heading still passes.
- Why it matters: The criterion's count can't be measured as written, and
  the check under it would miss the drift the record names ("a departure in
  one language would land somewhere different").
- Suggested response: Scope SC-004 to the skill's files in the plan or test
  plan. Have C6 also assert that no reference mentions `implementation/` or
  the commit-message route.
- Corroborated by: single reviewer

### PR-005: The plan doesn't say how the core's prose drops Python and the superseded record

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `wfctl/agents/skills/python-pattern-selection/SKILL.md §When to Use`: "Use
    it while writing Python, when:".
  - Same file, `§Overview`: "`level-4-owns-pattern-selection` is the accepted
    record behind that placement". This change supersedes that record.
  - `wfctl/agents/commands/python-pattern-selection.md` frontmatter
    description: "Writing Python and a pattern name arrived before the
    pressure".
  - `research.md` R1 says how the constraints, red flags, and sources split,
    and `data-model.md` gives the section order. Neither covers When to Use,
    the Overview's record citation, or the wrapper's description.
    `contracts/skill-route.md` gives the wrapper's name and
    `disable-model-invocation` but not its description.
- Finding: Three pieces of text name Python or the superseded record, and no
  artifact says what replaces them. C2 doesn't catch them, since none of the
  three contains the string `python-pattern-selection`.
- Why it matters: An agent in TypeScript that opens the skill and reads "Use
  it while writing Python" can reasonably stop there, which defeats US1. The
  wrapper's description appears in command listings on every layer except
  Claude's.
- Suggested response: Add When to Use, the Overview's record citation, and
  the wrapper description to R1 or the data model, and to C13's review items.
- Corroborated by: single reviewer

### PR-006: Stale comments and test docstrings outside `wfctl/agents/`

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `wfctl/cli.py` `_MIRRORED_SKILLS`: `clean-code`'s comment says "like
    `python-pattern-selection` below", `python-package-layout`'s says
    "`python-pattern-selection`'s case, below", and the entry's own comment
    says "`clean-code` and `python-package-layout` above do too". The set is
    alphabetical, so `pattern-selection` sorts ahead of
    `python-package-layout`, and "below" and "above" flip.
  - `tests/test_skill_cross_references.py`, the docstring of
    `test_the_level_4_gate_names_the_structural_heuristics_skill`:
    "`python-pattern-selection` is Python's alone and says so". This change
    makes that false. `test_the_refactor_pass_names_the_package_layout_skill`'s
    docstring names the old skill in `design-passes`.
  - `plan.md §Source Code` lists `cli.py` for "entry and its comments", and
    lists the cross-reference test file for new tests only. C2 scans
    `wfctl/agents/` only.
- Finding: The plan says to rename the comments but doesn't mention their
  positional wording. It also leaves out two existing docstrings that become
  untrue.
- Why it matters: AGENTS.md says docstrings record why a test exists and
  comments carry rationale. Neither kind of text is checked, so stale wording
  stays.
- Suggested response: List the positional comment fixes and the two
  docstrings in the plan's file list.
- Corroborated by: single reviewer

### PR-007: The bob command ignore entry is for a path wfctl no longer writes

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `spec.md §FR-011`, `design.md §Level 3` claim 3, `quickstart.md` step 3,
    and `test-plan.md` O9/C9 all name `.bob/commands/pattern-selection.md`.
  - `wfctl/cli.py` `_AGENT_TARGETS["bob"]`: skills only. Its comment says
    "a `.bob/commands/` copy added nothing (#552)".
  - `wfctl/cli.py` install-skills: every path it installs is passed to
    `_ensure_gitignored`, so a bob install adds its own
    `.bob/skills/pattern-selection` line unless an existing pattern already
    covers it.
- Finding: The requirement and C9 assume wfctl writes the bob command file,
  and since #552 it doesn't. C9 runs `git check-ignore` on a path nothing
  creates, so it passes on any ignore line and doesn't show that an installed
  path stays out of git.
- Why it matters: It adds a dead ignore line, and a walkthrough that observes
  nothing. Nothing breaks.
- Suggested response: Drop the command entry, or say it's kept only to match
  the existing `.bob/commands/` lines. Point C9 at the skill path, or at a
  `--agent bob` install.
- Corroborated by: single reviewer

### PR-008: The release note's content doesn't say `--prune` is needed

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §US4`: "a leftover copy would match every Python change
    alongside the new skill", and the maintainer runs `install-skills
    --prune`.
  - `spec.md §FR-013` asks only that the note name the new command.
  - `plan.md §Constitution Check` and `research.md` R5 choose the category,
    not the content.
  - `wfctl/cli.py`, install-skills without `--prune`: keeps the old paths on
    record and on disk, and prints "Re-run with --prune".
- Finding: A user who upgrades and runs a plain `install-skills` keeps the
  old skill, mirrored and model-invocable on the Claude layer. The note the
  plan describes doesn't have to tell them how to remove it.
- Why it matters: The double load US4 exists to prevent is still there until
  someone prunes. The install's warning and `doctor` both report it, which is
  why this is MINOR.
- Suggested response: Say in the plan that the note names `install-skills
  --prune` as the step that removes the old name.
- Corroborated by: single reviewer

### PR-009: The plan's gates leave out `uv run wfctl doctor`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `AGENTS.md §Definition of done`: after the three commands and the release
    note, "Then `uv run wfctl doctor`… Exit 1 means a finding that still
    stands".
  - `plan.md §Constitution Check` takes its gates from AGENTS.md and lists
    pytest, ruff, mypy, the walkthroughs, `wfctl verify`, and the release
    note, but not `doctor`. `quickstart.md` doesn't name it either.
- Finding: The plan says its gates come from AGENTS.md, then leaves one of
  AGENTS.md's steps out. A rename is the change most likely to leave this
  repository's own installed tree out of date.
- Why it matters: Without `doctor`, nothing confirms the worktree's installed
  tree matches what the branch ships, beyond the one quickstart prune.
- Suggested response: Add `uv run wfctl doctor` after the install in
  quickstart step 2 and in the Constitution Check.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Summary, §Source Code (skill dir, command wrapper) | covered; PR-005 for the wrapper's description |
| FR-002 | plan.md §Source Code (`SKILL.md` route table); data-model.md §Route table; research.md R2 | covered; PR-003 for the embedded-language note |
| FR-003 | plan.md §Summary; data-model.md §Neutral core; research.md R1 | covered; PR-002, PR-005 |
| FR-004 | plan.md §Source Code (three references); data-model.md §Language reference; research.md R3 | covered |
| FR-005 | data-model.md §Language reference, §State; contracts/skill-route.md (C5) | covered; PR-002 |
| FR-006 | data-model.md §Language reference rules | covered; PR-002 |
| FR-007 | research.md R1 | covered |
| FR-008 | plan.md §Source Code (`design-levels`); §Technical Context constraints | covered; PR-002 |
| FR-009 | plan.md §Source Code (`design-passes`, `python-package-layout`, `source-map.md`) | covered; the file list matches `git grep` |
| FR-010 | plan.md §Summary (`_MIRRORED_SKILLS`); §Source Code (`cli.py`, `test_install_skills.py`) | covered; PR-006 for the comments |
| FR-011 | plan.md §Source Code (`.gitignore`) | PR-007 |
| FR-012 | data-model.md §Neutral core frontmatter; contracts/skill-route.md (C12) | covered; PR-001 |
| FR-013 | plan.md §Constitution Check; research.md R5 | covered; PR-008 |
| SC-001 | contracts/skill-route.md (C1, C4); quickstart.md step 2 | covered |
| SC-002 | contracts/skill-route.md (C2) | covered |
| SC-003 | research.md R1 | covered (C13 review) |
| SC-004 | data-model.md §Neutral core rules; contracts/skill-route.md (C6) | PR-004 |
| SC-005 | research.md R4; quickstart.md step 4 | covered (C8) |

## Assumptions challenged

- Research R4 credits `_scan_owns` for removing the Claude mirror copy. In
  `wfctl/cli.py`, `_scan_owns` decides whether `doctor` reports an
  *unrecorded* mirror. What `--prune` removes is the mirror row
  `_plan_source` records under the `claude` layer. R4's conclusion (no code
  change) still holds on that path, and C8 checks it, but the stated reason
  names the wrong function.
- The test plan's Assumption under P8 holds the bob and copilot layers'
  copies of the old skill (`.bob/skills/`, `.github/skills/`) to the same
  prune logic, with no walkthrough. The prune diff is layer-generic, so this
  is plausible, but nothing checks it. SC-005 names only `.agents/` and
  `.claude/`.
- `docs/architecture/vendor-upstream-skills.md` (accepted) explains why
  `python-pattern-selection` has no upstream row. After the rename,
  `pattern-selection` falls under that record's default instead of its named
  paragraph. design.md §Level 3 claim 6 says accepted records aren't edited.
  The default gives the same answer for the core, and the TypeScript and C++
  references draw on no source (R3), so this changes nothing today.
- The domain page `docs/architecture/domain/wfctl.md` facts 11 and 12, and
  its line saying `level-4-owns-pattern-selection` created
  `python-pattern-selection`, go stale. design.md §Not Doing leaves them to
  `model-the-domain`. That's explicit and not a plan defect.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- research.md R1 decides where every constraint and red flag goes, down to the
  two reworded ones, and SC-003 can count the result.
- C1 and C7 read the route through `_REFERENCE` inside the section, not the
  prose. That's the same test shape the record cites for why the old "no
  equivalent skill" sentence went stale without a failure.
- research.md R4 doesn't ship a `python-pattern-selection` stub, and its
  reason is the record's double-load argument. It doesn't trade the upgrade
  path's correctness for convenience.
- The plan's file list matches a `git grep` of the old name in every shipped
  file, test, `cli.py` and `.gitignore`. It leaves accepted records and
  `docs/references/README.md` as history on purpose.
- The Complexity Tracking row says the constitution is absent and where the
  substitute gates come from, so nobody has to guess.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
