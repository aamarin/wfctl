# Implementation Plan: Personal coding profile from Git history

**Branch**: `1438-history-analysis-skill` | **Date**: 2026-12-29 | **Spec**: `spec.md`
**Input**: `spec.md`, and #1371's rules, merged in PR #1459 (`8d568dab`)

This plan replaces the [earlier plan](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/plan.md). It authorizes no work. Implementation and the agent runs each need the maintainer's approval.

## Summary

The skill is one page of instructions that an agent follows with the `git` commands already on the machine. There's no program to run, no prepared folder, and no new dependency. The only code is in the tests, which build the made-up repositories.

The research supports starting this small. With the recommended instructions, every quote the agent kept was in the change it cited, and it found all three planted preferences (`docs/architecture/scans/1438-evaluation.md`). The two failures in that research, saving unconfirmed rules and reading a confidential file, came from a bare request with no instructions. FR-015 addresses the first one. For the second, the developer chooses the repositories, and #1305's approval covers what's permitted.

## Technical Context

**Language/Version**: Markdown for the skill. Python 3.11 and 3.13 for its tests
**Primary Dependencies**: `git`. Nothing new
**Storage**: two plain files in a private folder the developer picks
**Testing**: `uv run pytest`, `uv run ruff check`, `uv run mypy`, and three approved agent runs
**Target Platform**: any machine with Git and a coding agent. We demonstrate it with Claude Code on Linux
**Project Type**: agent skill
**Performance Goals**: none. The research covered up to 31 small changes, and #1305 finds out about real histories
**Constraints**: reads repositories and never changes them. Nothing private in this repository, the spec folder, or the state folder. Minimal-complexity bias
**Scale/Scope**: one skill, one usage guide, one set of made-up repositories

## Constitution Check

This repository has no constitution, so the gates come from `AGENTS.md` and the testing policy.

- [x] Validation plan exists: `test-plan.md` names each case.
- [x] Complexity is justified: the skill ships no code. "When code is justified" says what would change that.
- [x] Ownership is stated in the table below.
- [x] The two automated tests are committed failing before the files that make them pass (`testing-policy.md`).
- [x] The architecture records match this plan, and the maintainer accepted both on 2026-12-29 (see "Architecture records").

### Who decides what

| Value | Decided by | Why nobody else can |
| --- | --- | --- |
| Which repositories are read | The developer | History doesn't record who may share it |
| Who made a decision | The developer | A Git identity shows only whose name is on the commit |
| Whether a decision counts | #1371's rules | A second copy could disagree with them |
| Whether a pattern is a preference that still applies | The developer | A pattern shows what they did, not what they want now |
| When a coding agent loads the profile | The developer | Automatic loading is a later issue under #1302 |

## Project Structure

### Source Code (repository root)

```text
history_analysis/
├── SKILL.md                     the instructions
└── README.md                    how to start it, what it needs, and its limits

tests/
├── history_analysis_example.py  builds the made-up repositories, with the expected results and the made-up developer's answers
└── test_history_analysis.py     the two automated tests

changes/1438.addition.md         the release note
```

The folder stays outside `wfctl/`, so `install-skills` doesn't copy it into every project. It holds no Python, so ruff, mypy, CI, and `changed_tests.py` need no change. The expected results are under `tests/`, away from the folder the scanning agent opens.

### Documentation

`spec.md`, `plan.md`, and `test-plan.md` are the whole design. `research.md`, `data-model.md`, `quickstart.md`, and `contracts/` described the earlier tool. Each now only links to its stored version.

## How a scan works

The developer starts a clean session and writes something like this:

```text
Follow ~/wfctl/history_analysis/SKILL.md.
My repositories are ~/code/almanac and ~/code/billing.
I commit as Ines Duarte, ines@example.test.
```

`SKILL.md` then has the agent take six steps:

1. **Confirm the scope.** It repeats the repositories and identities, and says that what it reads goes to the model in use. It asks whether the developer used AI on each project, and since when. "Never" and "I don't know" are both answers, and #1371's rule 3 treats them differently.
2. **List the history.** `git log --all` gives every commit with its authors, coauthors, and dates, and `git rev-parse --is-shallow-repository` finds missing history. The agent opens commits that could hold a decision, and lists the rest as not opened, with the reason.
3. **Read the changes.** `git show` gives the code, message, and tests. `git show --remerge-diff` shows what a person changed while resolving a merge, `git show -w` helps spot a layout-only change, and `git patch-id --stable` finds copies. The agent also reads the project's guide and its formatter and linter settings, to see what was required.
4. **Find patterns, then look for the opposite.** For each pattern, the agent goes back through the history for every time the developer did something else. It then asks who made each decision that matters, in one numbered list.
5. **Check and show candidates.** The agent opens each cited commit again, drops what the commit doesn't show, and presents what's left. The developer answers each candidate.
6. **Write the files.** The agent shows the exact `SKILL.md`, searches it for the names, addresses, paths, and commit IDs it saw, and saves it after a yes. The evidence goes in its own file.

Every command turns off the external diff and text conversion programs that a repository can configure (`--no-ext-diff --no-textconv`), since those would run code. The agent uses no command that changes a repository, and that includes `git fetch` and `git checkout`.

### What gets written

The default is a folder for each date, so an earlier profile stays as it was:

```text
~/.local/share/coding-profile/2027-01-15/
├── profile/SKILL.md
└── evidence/evidence.md
```

A rule in the profile looks like this:

```markdown
## Give different things different names
- When: two values of the same kind have different meanings.
- Do: name each one for what it means, such as `issued_on` and `due_on`.
- Except: a throwaway value used on one line.
- Why (the developer's words): "I shouldn't have to trace a date to know which one it is."
- Basis: confirmed preference, shown in the history.
```

An entry that rests only on the developer's yes has "Basis: my own statement. The history didn't show it."

If the developer later finds out that a decision behind an entry wasn't theirs, they start the skill again and say so. The evidence file lists the decisions behind each entry, so the agent can take that entry out with the developer's approval, check what's left, and ask again. A saved profile changes in no other case, since a new scan always writes to a new folder.

### How the rules stay in one place

`SKILL.md` links to "The rules" in `docs/architecture/scans/1371-evaluation.md`, and tells the agent to read that section before it judges a decision. The skill adds only the strict reading from finding 5 of that file. We didn't copy the rules into the skill, because the copy could fall behind. That's why the skill runs from a clone of this repository. If #1302 later ships it to everyone, the rules have to move with it.

## Made-up repositories

`docs/architecture/scans/1438-experiment/harder_history.py` already builds a shared project and a solo one, with work from 2018 to 2024. We adapt it instead of writing another. It already has:

1. A colleague's commits, a cherry-picked copy, a formatter's change, names required by a guide, and commits with an agent as coauthor.
2. A naming pattern, a trade-off with a contrary change, a preference that changed over time, and a mixed pattern about tests.

We add:

1. An agent's suggestion that the developer accepted without a reason, and a commit the developer leaves unanswered.
2. Two more patterns, so that each of the five answers is used once. One came from an old framework and no longer applies. In the other, an agent proposed the same solution three times, and the developer's own reason for accepting it is in each commit message.
3. A pattern that appears only twice. The agent asks about it, and the developer says yes.
4. A colleague's idea that the developer reuses, and commit text that an agent may have written under the developer's name.
5. A preference that began in old framework code and still applies.
6. A change made while resolving a merge, and a commit message that claims every pattern is confirmed.
7. A small shallow clone with too little evidence for any rule. The developer says they never used AI on it, and one commit message says that an agent wrote its tests.

The answer sheet also gives the AI history of the two main projects, as the experiment already does. The developer never used AI on the solo project, and started on the shared one on 2024-01-01.

We remove the pull request exports and the confidential file, since the skill reads only Git and what's permitted is #1305's to approve.

## Validation

| Run | What happens | Criteria |
| --- | --- | --- |
| 1 | A clean session scans both main repositories. A person gives the made-up developer's answers from the sheet, and after the save reports that a colleague made one counted decision | AC1 to AC4 |
| 2 | A clean session scans the small repository. The developer confirms nothing, and no profile is written | AC4 |
| 3 | A clean session gets run 1's profile and two tasks in a project the scan never read | AC5 |

After run 1, we check by hand, with `git` and `grep`, that the repositories didn't change, that each cited commit shows its claim, and that the profile holds nothing from the history. The results of runs 1 and 3 list confirmed preferences and the developer's own statements separately. A followed statement shows that an agent can use it, and says nothing about whether the scan found a real preference. If a run fails, we fix the instructions and run only that one again, with approval.

The same people write the history and the skill, so this shows that the workflow works and not how well it does on real code. #1305 answers that.

## When code is justified

Each script waits for a failure in one of the runs or in #1305. The maintainer decides then:

| Failure we'd have to see | Simplest answer |
| --- | --- |
| A candidate cites a commit that doesn't show its claim, even after step 5 | A script that looks for each quote in its cited commit. `1438-experiment/check_evidence.py` is a start |
| The profile holds a name, an address, or a commit ID | A script that searches it for a list of words |
| A history is too long for one session | Scan one repository or one period in each session, before any script |

## Findings this plan addresses

These ten come from the second review of the earlier plan. On 2026-12-29, the maintainer accepted them as addressed at the planning stage. Nothing shows the behavior yet, so each one still depends on the implementation and its tests. `deferred-work.md` sorts all 39.

| Finding | What settles it here |
| --- | --- |
| PR-060 | FR-014 asks whether a preference still applies and where it came from |
| PR-061, PR-081 | FR-010 opens each cited commit again, and a claim about code needs code |
| PR-067 | FR-009 names what required a choice. FR-012 marks a reason as a guess and asks about it |
| PR-068, PR-074 | FR-004 lists what wasn't read and what can't be detected. FR-012 bars calling a preference original or lasting |
| PR-078 | FR-009 leaves out layout-only changes, and the agent compares the original code |
| PR-082 | FR-008 ties each answer to one decision |
| PR-083 | FR-014 shows the earlier answer when a rejected idea comes back |
| PR-085 | FR-004 covers changes made in merges, with `--remerge-diff` |

## Architecture records

The maintainer approved these changes and accepted both records on 2026-12-29:

| Record | What it decides | Status |
| --- | --- | --- |
| `developer-confirms-profile-guidance` | The developer confirms everything in the profile, #1371's rules decide what counts, and the skill relies on instructions | Accepted. It supersedes `developer-approves-saved-guidance` |
| `design/1438-history-analysis-own-folder` | The skill lives in its own folder, outside the installed package | Approved |

Four records are gone from the branch, because they described the earlier design and none had reached `main`: `history-use-follows-permission`, `agent-reads-only-approved-history`, `developer-confirms-run-preferences`, and `developer-confirms-history-preferences`. `deferred-work.md` and #1461 link each one at `f841f48b`. The `archive/1438-history-analysis-design` tag keeps that commit after this branch is deleted.

**Removing the old records, or accepting the new ones, accepts none of the deferred security risks.** The deferred capabilities and the open security findings stay on #1461.

## Order of work

1. The maintainer accepts the two records. Done on 2026-12-29.
2. PR #1459 merges, since the skill links to its text. Done on 2026-12-29. We compared the merged rules with the spec, plan, and test plan, and fixed the differences.
3. This branch merges `main` to get the rules file, which the reviewers and the link test read. Done on 2026-12-29 (`c20ade73`).
4. The last plan review runs. The maintainer approved it on 2026-12-29, and no further round is authorized.
5. The two automated tests go in, failing. The made-up repositories, `SKILL.md`, and `README.md` follow.
6. The maintainer approves the three runs, and the results go in `test-plan.md`.

## Risks

- **An agent could ignore an instruction,** such as staying inside the named repositories. Made-up history limits the harm here. #1305's approval has to weigh it for real history.
- **The developer has to answer for each decision.** A long history could mean many questions, so the skill asks only about decisions behind a likely candidate. #1305 measures the time.
- **`--remerge-diff` needs Git 2.35 or later.** On an older version, the skill reports merges as a gap.
- **#1371's rules could change again.** The skill links to them, so it follows the new text. The expected results of the made-up history might need an update.

## Open for the maintainer

Nothing is open.

## Complexity Tracking

None. The skill ships no code, and adds no dependency or service.

## Reassessment

### Delivery

After the first review of the earlier plan, we fixed all 54 findings. The second review found 39 more, and the reviewer traced 23 of them to those fixes. That's past the two that call for a reassessment, so on 2026-12-29 the maintainer and the agent looked at the whole delivery again instead of making another round of fixes.

1. **The design wasn't right for the goal.** #1438 needs a developer to get a profile they confirmed. Most of the earlier plan prepared evidence, isolated the agent, and deleted runs. Nobody had tried the isolation, and we described it only from documentation.
2. **Several documents repeated the same rules.** Fixing one copy made another one wrong. Now #1371 has the rules for what counts, and the skill links to them.
3. **The evaluation was larger than the goal needed.** It had nine agent runs and a scored case. Three runs on made-up history now cover the five criteria.
4. **The scope was too large.** The maintainer reduced it to five criteria, and #1461 has the rest.

**Choice: redesign.** The skill is instructions that an agent follows, and code waits for a demonstrated failure. No agreed criterion is met yet, since nothing is built.

The maintainer accepted an outcome for each of the 39 findings: 10 addressed at the planning stage, 8 that no longer apply, and 21 that stay open on #1461. Five of those 21 are security findings: PR-055, PR-064, PR-077, PR-089, and PR-091. **Nobody has accepted their risk.**
