# Research: Test planning before implementation

The spec has no open clarification, so this file records the choices the plan
makes and why. Each entry gives the decision, the reason, and the alternatives
we didn't choose.

## R1. The skill follows `testing-strategy`'s layout

**Decision**: `wfctl/agents/skills/test-planning/` holds `SKILL.md`, a
`references/` folder with the plan contract and the techniques and families,
and an `examples/` folder with the three plans. `/test-planning` is a
three-line wrapper in `wfctl/agents/commands/` that points at the skill, as
`testing-strategy.md` does.

**Reason**: `testing-strategy` is the closest skill wfctl ships, and it needs no
registry in code. `install-skills` copies every folder under `wfctl/agents/`,
and the existing tests already check that each file a `SKILL.md` names ships.

**Alternatives**: We didn't put the contract and the families inside `SKILL.md`,
because #877 asks for concise guidance and the families alone run to eleven
definitions with a test shape each. We didn't split the skill into one per
route, because the two routes share every section and differ only in depth.

## R2. The three examples come from merged wfctl changes

**Decision**:

1. The non-behavioral edit is #735, which changed only `README.md`,
   `docs/reference.md`, and its release note.
2. The localized bug is #699's commit `3d967c6f`, which passed the issue key in
   the session report's pointer line through `shlex.quote`. It changed one
   function in `wfctl/_session_report.py` and added one test.
3. The cross-boundary feature is #877 itself, a new skill wired into ten
   existing files.

**Reason**: FR-018 asks for real wfctl changes, and each of these has a diff a
reader can open. #877's plan is the one the walkthrough writes anyway, so the
example and the demonstration are the same file.

**Alternatives**: We didn't use #771's README rewrite as the non-behavioral
case, because it is four times the size and adds drawings, and the example
reads more clearly on a small diff. We didn't use a hypothetical change for any
case, because FR-018 rules it out.

## R3. The skill's reference carries the failure families

**Decision**: `references/techniques-and-families.md` carries P1 to P11, each
with its one-line definition and test shape from
`docs/architecture/scans/871-evaluation.md`, and cites #871. It also lists the
test design techniques the plan draws on: equivalence classes, boundary values,
decision tables, state transitions, and error guessing from the families.

**Reason**: Other repositories don't have the #871 evaluation, so a skill that
pointed at it would work only here. A repository's own testing policy can add
families, and FR-006 makes the plan consider those too.

**Alternatives**: We didn't link to the evaluation file, for the reason above.
We didn't copy the evaluation's full evidence tables, because the plan needs
the definition and the test shape, not the incidents that produced them.

## R4. Input identity uses the piped blob hash

**Decision**: As `877-plan-records-input-identity.md` decides, each input's row
holds `cat <path> | git hash-object --stdin` for a file and
`wfctl issue content <n> | git hash-object --stdin` for the issue.

**Reason**: The record compares this against the no-identity baseline, a `HEAD`
hash, and timestamps. It was checked in this worktree: the guard allows the
piped form on the spec folder. The issue was first hashed from
`wfctl issue view 877`, which printed the same id on two runs a minute apart.
A day later the id had changed with no edit to the body, because `issue view`
prints links, labels, and the comment count beside the text. The `content`
verb prints the title and body alone.

**Alternatives**: The record's `Considered` section covers them. Hashing
`issue view` was the first version, and we replaced it for the reason above.

## R5. Each step's section goes in the file wfctl owns for that step

**Decision**:

| Step | File |
| --- | --- |
| brainstorm | `wfctl/agents/skills/speckit-brainstorm/SKILL.md`, wfctl's layer |
| specify, clarify, plan, tasks, analyze, decompose, implement | the `speckit.<step>.md` wrapper |
| plan review | `wfctl/agents/skills/plan-review/SKILL.md` |
| no-spec route | `wfctl/agents/skills/design-passes/SKILL.md`, step 4 |

**Reason**: The `speckit-*` skills come from Spec Kit, and the next upstream
pull reverts an edit to them with no conflict to notice. The wrappers and the
two wfctl skills are where every earlier layer rule went.

**Alternatives**: We didn't add one shared section that each wrapper includes,
because markdown has no include, and each step does something different with
the plan.

## R6. Analyze reports both findings as HIGH

**Decision**: Clarify settled this. An obligation with no task or reused test,
and an input whose identity doesn't match, are both HIGH.

**Reason**: Analyze's severity table puts "implementation task missing
verification path" at HIGH, which is what an obligation with no task is. A
mismatched input stops implement anyway, so CRITICAL adds nothing.

## R7. Plan review writes `Assessment` on the spec route

**Decision**: `plan-review` reads `test-plan.md` with its verification
readiness pass and writes the plan's `Assessment` section: a verdict and one
line per gap. On the no-spec route, `Assessment` reads as pending until #878
adds an assessor for that route.

**Reason**: `test-plan-in-spec-folder.md` decides that the planning agent never
judges its own plan. Plan review is the independent step the spec route
already runs before tasks.

**Alternatives**: We didn't ask the code review group to write the section on
the no-spec route, because it runs after the code, and the assessment is meant
to come before it. #878 builds that step.

## R8. The test file checks wiring, not prose quality

**Decision**: `tests/test_test_planning_skill.py` checks five things:

1. The skill and the wrapper ship, with the frontmatter keys the other skills
   carry.
2. `SKILL.md` names each of its references and examples, and each one ships.
3. The families reference names P1 to P11.
4. Each of the ten files in R5 names `test-planning`.
5. The plan contract lists the ten sections FR-003 names.

**Reason**: `AGENTS.md` says the suite checks that skills ship and
cross-reference correctly, not that they read well. The walkthrough in
`quickstart.md` checks how the skill reads.

**Alternatives**: We didn't parse the example plans to check their tables,
because that would be the schema FR-019 rules out.
