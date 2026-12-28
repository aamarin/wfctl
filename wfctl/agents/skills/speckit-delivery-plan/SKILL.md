---
name: speckit-delivery-plan
description: Delivery decomposition skill for the speckit workflow. Use when a complete tasks.md exists and the next step is deciding PR boundaries, grouping tasks into GitHub issues, and mapping parallelization waves before creating issues. Enforces the canonical workflow with decompose as the default terminus.
---

# Speckit Delivery Plan

**Purpose:** Transform a completed `tasks.md` into a structured delivery plan — PR
boundaries, issue grouping map, parallelization waves — and create GitHub issues using
that plan via `/speckit.decompose`.

**Position in workflow:** After `analyze`, before issue creation.

---

## Canonical Speckit Workflow

This is the enforced order. Do not skip steps.

```
brainstorm → specify → clarify → plan → tasks → analyze → decompose
     ↓          ↓         ↓        ↓       ↓        ↓          ↓
design.md   spec.md  clarified plan.md tasks.md quality  delivery.md
                     spec.md                    gate     + issues,
                                                         if needed
```

**`brainstorm` is the recommended entry point** — run `/speckit.brainstorm`
before `specify`. It writes to `specs/<branch>/design.md`; `specify` picks it up
automatically (step -1 gate).

**`analyze` is mandatory** — it is the quality gate that catches numbering bugs,
wrong file paths, and missing verification. Always run it before decompose.

**`decompose` is the default terminus** for features.

**Branch/spec naming is `{key}-{slug}`** — `speckit-specify` never mints a
number; the branch must already be named for an issue that exists. The branch
`251-extract-api-routes` and spec dir `specs/251-extract-api-routes/` match the
issue key exactly (GitHub `251`, or a configured `key_pattern` like `PROJ-123`
for other trackers). See `speckit-specify` for details.

### Pre-decompose Checklist

```
Before running /speckit.decompose, verify all of these:
- [ ] spec.md exists with no [NEEDS CLARIFICATION] markers
- [ ] plan.md exists with Constitution Check all ticked
- [ ] tasks.md exists with at least one task
- [ ] /speckit.analyze was run — checklists/requirements.md updated, no CRITICAL issues open
```

---

## When to Use This Skill

- You have a complete `tasks.md` and are about to create GitHub issues
- You need to decide: one PR or multiple?
- You need to decide which `tasks.md` tasks form each PR-sized deliverable issue
- You need to plan which tasks can fan to parallel agents
- You are invoking `/speckit.decompose` and want the decision framework

**Do NOT use when:**
- `tasks.md` does not exist yet → run `/speckit.tasks` first
- `analyze` has CRITICAL issues open → resolve them first
- You want simple 1:1 task→issue mapping → use `/speckit.decompose` (it handles that case)

---

## Process (7 Steps)

**Step 1 — Read artifacts** (read-only, no code changes)
Load `tasks.md`, `spec.md`, `plan.md`. Do not write anything yet.

**Step 2 — Build file-touch matrix**
For each task, list which files it creates or modifies. This drives PR sizing.

```
Example matrix:
T004 → CREATE src/routes/index.{ext}
T005 → MODIFY src/entry-point.{ext}
T006 → READ ONLY (type or build check)
```

**Step 3 — Apply PR boundary signals** → output PR count with rationale

**Step 4 — Apply issue grouping rules** → output task→issue map

**Step 5 — Build parallelization wave table** → output wave assignments,
then write `delivery.md`.

**Step 6 — Create the issues, if the plan promises any that do not exist.**
A plan whose Issue Grouping Map names issues already open — the branch's own
issue, most often — has nothing to create; skip to the checklist.

Creating an issue tells the people watching the tracker, and deleting it later
does not un-tell them. wfctl does not decide whether this run may do that: the
host's permission layer does, and it refuses before wfctl starts
(`wfctl-records-outward-actions-and-never-gates-them`). So ask as a person would
be asked; a run where nobody answers creates them rather than stopping on the
question. So when you ask, say what you'll do if nobody answers, and that the
approved plan permits it.

Before you ask, read `.agents/skills/start-session/references/asking-the-user.md` (or `../start-session/references/asking-the-user.md` relative to this file, if `.agents/skills` isn't present) and follow it.

**Step 7 — Create the issues and write their keys back.** Run the
`writing-an-issue` skill once for each issue the plan creates, as
user-requested, since the user approved the plan that lists it. The skill
drafts the body, decides whether it's a security finding, searches, and files
with `wfctl issue create`. It doesn't ask again for each issue. Each created
key replaces the placeholder in the Issue Grouping Map's `Issue` column.

Pass the skill the feature's parent issue and the plan's other issues. A
search often returns them, since they share the slice's words, and none of
them is a duplicate. The parent covers the whole feature, and the user
approved the others beside this one.

`wfctl issue` and not `gh issue create`: `wfctl issue` records the write as
`issue-create`, which is what lifts a hold filed against it, and reaching for
the backend directly is also how a host refusal gets routed around rather than
reported.

**When the skill files nothing, the row says why.** Write one of these four
forms, with the reason in the `Closes With` cell and never in the `Issue` cell,
since wfctl reads any key in the `Issue` cell as this feature claiming it:

1. The skill commented on an existing issue that covers the slice: the `Issue`
   cell reads the key and `(existing)`, such as `#812 (existing)`. If the
   existing issue asks for exactly this slice, `Closes With` gives the
   tracker's closing keyword, such as `Closes #812`. That's the plan, and
   `opening-a-change` Step 4 decides the form when the PR opens. If the
   existing issue covers more work, `Closes With` says the PR references that
   issue rather than closing it, since the rest of its work is still open.
2. The skill held a security finding: the `Issue` cell reads `_(TBD)_ held`,
   and `Closes With` holds the first line of the reason wfctl gave.
3. The user declined both the comment and a new issue: the `Issue` cell reads
   `_(TBD)_ declined`, and `Closes With` holds the user's reason.
4. The existing issue in form 1 is already claimed: the row is held as in form
   2, and `Closes With` names the issue and the spec folder that claims it.

When the skill finds an existing issue that covers a slice, check that
nothing else claims it before the skill comments, so a held row leaves no
comment behind. Run two reads under the spec root, the parent of the
`FEATURE_DIR` that `wfctl feature-paths` prints:

1. A folder named `<key>-*` or `<key>_*` means the issue has its own spec
   folder.
2. Another feature's `delivery.md` containing the key, such as `#812`, means
   that feature may claim it. This feature's own `delivery.md` doesn't count.

Either one makes the row form 4. A false match costs a held row the user
resolves, while a missed one breaks the other feature's branch.

None of these is a host refusal, so none is recorded with `wfctl
report-block`. A held or declined row stays unkeyed, and `decompose` stays
unfinished until a person resolves it.

**If the host refuses the create**, report it rather than working around it:

```bash
wfctl report-block issue-create --reason "<what the host said>"
```

It holds `decompose` so the pipeline reads the plan as unfinished rather than as
complete with an unkeyed row nobody explained. A later successful `wfctl issue
create` lifts the hold by itself; a person who creates the issue outside wfctl
lifts it with `wfctl report-action issue-create`, then fills the key in.

**A plan with unkeyed rows is a legitimate state, not a failed run.** `wfctl
status` reads `decompose` as unfinished while any row lacks a key, which is
exactly right: the issues do not exist yet. What would be wrong is a run that
reported `decompose` complete having quietly skipped the half of it that reaches
people.

---

## PR / Task Sizing Guidelines

| Size | Files Touched | PR Strategy | Issue Strategy |
|------|--------------|-------------|----------------|
| XS | 1–2 | Single PR | 1 issue |
| S | 3–5 | Single PR | 1 issue |
| M | 5–8 | Single PR | 1 issue |
| L | 8–12 | **Flag for discussion** — do not auto-split | Present scope to user; if split agreed: 1 issue + 1 PR per sub-feature |
| XL | 12+ | Break down further first | Cannot decompose until smaller |

---

## PR Boundary Decision Framework

Apply all 4 signals. If any YES → consider splitting into multiple PRs.

1. **File conflict risk** — Do two groups of tasks edit the same file?
   If yes and they can be sequenced, keep in one PR. If concurrent edits
   to the same file are unavoidable, split.

2. **Reviewability** — Would a reviewer need all tasks together to assess
   correctness? If yes → bundle. A reviewer should be able to understand
   the full change from a single PR.

3. **Mergeable increment** — Can a subset be merged without leaving the
   feature broken or untestable? If no → bundle.

4. **Story independence** — Are user stories truly independent (separate
   acceptance criteria, separate runtime paths, no shared state)? If yes
   → split candidate.

**Default**: bundle into one PR. If signals suggest a split is warranted, **stop and
flag it** — present the scope concern to the user and discuss whether two issues and
two PRs make sense. Do not auto-split. If a split is agreed: each PR gets exactly one
issue. **Never close multiple issues from one PR.**

---

## Issue Grouping Rules

**The rule: plan one issue for each PR.** A PR closes at most one issue, plus its
parent epic if it finishes the epic. When the PR opens, `opening-a-change` Step 4
decides whether it closes the issue or says "Part of", and the parent epic follows
the same rule.

| Pattern | When to use | Result |
|---------|------------|--------|
| **Single issue** *(default)* | All XS/S/M features; one PR delivers the full feature | 1 issue, 1 PR |
| **Sub-feature split** | L features too large for one PR; decompose into sub-features | 1 issue per sub-feature, 1 PR each — tracked under a parent epic issue |
| **Phase-grouped** | Infrastructure/refactor with no clear user stories | 1 issue per phase, 1 PR each |

**Do not use:**
- Story-grouped (N issues → 1 PR) — creates tracking ambiguity; hard to see what's done
- Task-per-issue (N issues = N tasks) — issue noise; tasks belong in the issue body, not as separate issues

**Issue key format**: the Issue Grouping Map's `Issue` column must lead with the
tracker's native key exactly as returned (GitHub `#251`; other trackers per their
`key_pattern`, e.g. `PROJ-123`, no `#`). See `assets/delivery-plan-template.md`.

---

## Parallelization Opportunities

| Type | Signal | Action |
|------|--------|--------|
| **Safe (parallel)** | Tasks touch different files, no shared state | Mark [P] in wave table |
| **Safe (parallel)** | Grep / type-check / read-only verification tasks | Mark [P] in same wave |
| **Sequential** | B reads the output of A | A must complete before B |
| **Sequential** | Build/test gate (fan-in) | All Wave N tasks complete before Wave N+1 |
| **Coordinate** | Tasks share an API contract or type boundary | Draft together, type-check together |

**Wave numbering convention:**
- Wave 0: prerequisites (baseline checks, no edits)
- Wave 1+: implementation waves (parallel where possible)
- Final wave: polish and validation sweep

---

## Common Rationalizations

| Excuse | Rebuttal |
|--------|---------|
| "It's a small change, no need to decompose" | Small changes still need PR strategy and issue grouping; decompose takes 2 minutes |
| "All tasks are clearly sequential, no parallelism" | Even sequential flows have parallel verification tasks; wave analysis prevents missed opportunities |
| "One issue per task is fine" | 13 issues for a 2-file refactor creates noise; one issue per PR is the rule |
| "Multiple issues make it easier to track stories" | Multiple issues per PR make it harder — you can't tell what's done until all close; put stories in the issue body |
| "We can figure out PR boundaries during implementation" | Mid-implementation PR decisions cause history rewrites and confusing reviews |
| "analyze is optional for small features" | analyze catches task-count and numbering errors a human reading the same file skims past — always run it |
| "I'll skip clarify, the spec is clear enough" | Unclarified specs generate plans that need rework; clarify is the cheapest step |
| "I don't need decompose for a simple feature" | decompose handles simple 1:1 cases too and writes delivery.md — always use it |

---

## Red Flags

Stop and reassess if any of these appear:

- File-touch matrix shows 8+ files → L/XL scope; flag for user discussion before proceeding
- All tasks land in one wave (no parallelism detected) → re-examine task definitions
- Issue count > PR count → a PR closes multiple issues → restructure; split or merge issues
- PR count > issue count → an issue spans multiple PRs → restructure; one issue per PR
- `analyze` has CRITICAL issues open → do not proceed to decompose
- `delivery.md` already exists and was not reviewed → verify it matches current tasks.md

---

## Verification Checklist

Before marking decompose complete:

- [ ] `delivery.md` written to `specs/{key}-{feature}/delivery.md`
- [ ] PR count justified with rationale (single vs. multiple)
- [ ] Issue count equals PR count, since the plan gives each PR one issue
- [ ] Every task assigned to exactly one wave
- [ ] Issues created and numbered, or none were needed, or the host refused and
      a `wfctl report-block issue-create` says so
- [ ] Each created key written back into the Issue Grouping Map's `Issue`
      column, replacing the placeholder it was drafted with — `wfctl status`
      reads decompose as unfinished while any row still lacks a key, and
      re-running this skill is not what fills them in
- [ ] Each issue's `Closes` line references exactly one PR. That's the plan, and
      a PR that turns out partial says "Part of" instead. `opening-a-change`
      Step 4 decides the form when the PR opens
- [ ] Sub-feature issues linked to parent epic issue (if L-size split)

---

## When to Load References

**Load [references/pr-boundary-criteria.md](references/pr-boundary-criteria.md) when:**
- Feature has 8+ files touched and the split decision is non-obvious
- Two user stories share a file but could potentially be separate PRs
- You need a worked example of the 4-signal framework

**Load [references/issue-grouping-patterns.md](references/issue-grouping-patterns.md) when:**
- Unsure whether to use single-issue, sub-feature split, phase-grouped, or hierarchical pattern
- Multi-PR feature where parent/child relationships need clarification
- Feature has user stories that don't map cleanly to tasks

**Load [references/agent-fanning-guide.md](references/agent-fanning-guide.md) when:**
- Feature is M or larger and real parallelism is available
- You need copy-paste agent prompts for Wave 2+ fanning
- Coordinating 3+ parallel agents across shared type boundaries

**Load `assets/delivery-plan-template.md` when:**
- Writing `delivery.md` manually (not via `/speckit.decompose`)
- Verifying that a generated delivery.md has all required sections

---

## References

- **references/pr-boundary-criteria.md** — detailed PR split signals with examples
- **references/issue-grouping-patterns.md** — 1:1 / grouped / hierarchical patterns
- **references/agent-fanning-guide.md** — wave-based parallelization and agent prompts
- **assets/delivery-plan-template.md** — blank `delivery.md` template to copy
