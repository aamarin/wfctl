# Implementation Plan: Writing an issue

**Branch**: `1057-writing-an-issue-skill` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/home/pfms/wfctl-specs/1057-writing-an-issue-skill/spec.md`

## Summary

Agents file issues from five places today, each with its own rules, and none of them checks for a duplicate. This feature ships a `writing-an-issue` skill that every filing goes through, a `search` tracker verb the skill runs first, and a repository setting that decides whether security findings may be filed.

The work falls into four parts:

1. **Search.** The tracker config gains a `search` verb, GitHub's runs a new `github-issue-search.sh` that calls GitHub's search API, and `wfctl issue search` reports one of eight outcomes so that "found nothing" and "couldn't search" never look alike (`backend-tracker-searches-issues.md`).
2. **The skill.** A short `SKILL.md`, the shared format, and one guidance file per issue type (`1057-issue-guidance-loads-by-type.md`).
3. **Where it's used.** The five filing sites point at the skill, and the rules for choosing a drawing move to one shared reference (`1057-drawing-choice-shared-reference.md`).
4. **Security findings.** The skill decides whether a draft is a security finding before it reads the search results. `wfctl issue create`, `comment`, and `edit` with `--security` write only when the trunk's `wfctl.json` sets `file_security_findings` to `true`, and `install-skills` sets it (`security-findings-filing-opt-in.md`). The check covers the comment and the edit because a search that finds an existing issue sends the finding to a comment instead of a new issue, and without the check that path would publish it (data-model.md, Filing outcome).

The plan review's first round raised four findings that this plan now answers:

1. A security finding is decided before the duplicate step, and every write the skill makes carries the same check (PR-001, above).
2. Decompose runs the whole skill for each issue as user-requested, since the user approved the delivery plan, and the skill doesn't read the feature's parent or the plan's other issues as duplicates (research R8, PR-002).
3. The "Changes since filing" rule lives in `SKILL.md`, and the skill's description triggers on a comment that changes an issue's direction (contracts/skill-files.md, PR-003).
4. Analyze, decompose, and end-session grant the commands the skill runs, so an unattended run doesn't stop on a permission prompt (research R9, PR-004).

## Technical Context

**Language/Version**: Python 3.11+, and bash for the tracker script, like the other tracker scripts.
**Primary Dependencies**: `typer` and `rich`, already in use. The GitHub script needs `gh` and `jq`, as the other GitHub scripts do. No new dependency.
**Storage**: One new key, `file_security_findings`, in the repository's committed `wfctl.json`. Nothing else is stored.
**Testing**: `pytest` with the fake `gh` already in `tests/test_github_tracker_scripts.py`, a fake backend for the search contract, and git fixtures for the trunk read. Walkthroughs on an installed tree for the skill.
**Target Platform**: Linux and macOS shells where wfctl runs today.
**Project Type**: CLI, with skills shipped as package data.
**Performance Goals**: A search returns within the 15-second read timeout every tracker read already has. The skill runs at most 3 searches per draft.
**Constraints**: `core` and `tracker` import no context, so the trunk read stays in `_review.py` (research R5). No new top-level module, no new import baseline line, and no new Context Map arrow. `wfctl.json` is never reformatted (R6). Minimal-complexity bias.
**Scale/Scope**: The wfctl tracker holds about 1,070 issues, and the search reads at most 100 per call. Seven new skill files, one new script, about 11 edited files.

## Design records

Design records: 2 listed in design.md

- `docs/architecture/design/1057-issue-guidance-loads-by-type.md`
- `docs/architecture/design/1057-drawing-choice-shared-reference.md`

The plan also follows the two level-2 records this feature proposes, `docs/architecture/backend-tracker-searches-issues.md` and `docs/architecture/security-findings-filing-opt-in.md`. Both wait on the maintainer's acceptance before the PR opens.

## Constitution Check

_GATE: Must pass before Phase 0 research. Re-check after Phase 1 design._

The repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and the accepted records instead, as Complexity Tracking notes.

- [x] Validation plan exists: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` through `wfctl verify`; `uv run wfctl doctor`, `tracker-check github`, and `check config`; the cases in `test-plan.md`; and the walkthroughs on an installed tree, which `AGENTS.md` asks for any change under `wfctl/agents/`.
- [x] Complexity is justified: the one new abstraction is `SearchResult`, because a search returns lines and a code together and no existing reader returns both on a non-zero exit (R3). Everything else extends a function or file that already exists.
- [x] Ownership is stated: the backend finds matches, wfctl reports the outcome, and the skill judges duplicates (`backend-tracker-searches-issues.md`). The maintainer sets the security setting on the trunk, wfctl checks it, and the skill marks a finding as security (`security-findings-filing-opt-in.md`).
- [x] Imports follow the Context Map (`contexts-are-packages.md`): `tracker.search` imports only `core`; `trunk_security_findings` sits in `_review.py`, which the baseline places in evidence; `cli.py` composes them.
- [x] Every new behavior commits a failing test first (`testing-policy.md`), and the branch commits `changes/1057.addition.md`.
- [x] The records are proposed and committed, and each passes `wfctl arch check-accept`. The security record has a threat model, so only the maintainer can accept it.

Re-checked after Phase 1: still passing. The contracts add one dataclass in each of `_tracker.py` and `_review.py`, three functions in `core/_paths.py`, and options on two existing commands.

## Project Structure

### Documentation (this feature)

```text
/home/pfms/wfctl-specs/1057-writing-an-issue-skill/
├── design.md
├── spec.md
├── plan.md              # this file
├── research.md          # R1 - R10
├── data-model.md        # search outcome, the setting, draft, filing outcome
├── quickstart.md
├── contracts/
│   ├── cli.md           # issue search, --security on create/comment/edit, install-skills, check config
│   ├── tracker-search-verb.md
│   └── skill-files.md
├── test-plan.md
└── scans/clarify.md
```

### Source Code (repository root)

```text
wfctl/
├── tracker/
│   ├── __init__.py              # exports search and SearchResult
│   └── _tracker.py              # ALLOWED["search"], _REQUIRED, _resolve_read, search()
├── core/
│   ├── __init__.py              # exports the three new names
│   └── _paths.py                # SECURITY_FINDINGS_KEY, parse_security_findings, security_findings_problems
├── _review.py                   # TrunkSecurityFindings, trunk_security_findings()
├── _shape.py                    # cites choosing-a-drawing.md
├── cli.py                       # issue search, --security on create/comment/edit, install-skills --security-findings, check config, check-body help
└── agents/
    ├── trackers/
    │   ├── github.json          # "search" verb
    │   └── github-issue-search.sh   # new
    ├── commands/speckit.analyze.md, speckit.decompose.md, end-session.md   # allowed-tools (research R9)
    ├── configs/github/.github/pull_request_template.md
    └── skills/
        ├── writing-an-issue/    # new: SKILL.md + references/ (format, five types)
        ├── design-levels/references/choosing-a-drawing.md   # new
        ├── opening-a-change/SKILL.md
        ├── fanning-out-code-review/SKILL.md
        ├── end-session/SKILL.md
        ├── speckit-delivery-plan/SKILL.md, references/issue-grouping-patterns.md
        └── scaffold-tracker/SKILL.md

tests/
├── test_tracker.py                      # search contract against a fake backend
├── test_github_tracker_scripts.py       # github-issue-search.sh against the fake gh
├── test_issue_security.py               # new: the threat model's forms, with git fixtures
├── test_install_skills.py               # --security-findings and the prompt
├── test_review_config.py or test_paths.py   # check config on the new key
├── test_tracker_records_issue_verbs.py  # search records no action
├── test_skill_cross_references.py       # the cross-references and grants in contracts/skill-files.md
├── test_skill_frontmatter.py            # the new skill's frontmatter
└── test_shape.py                        # the finding cites the shared reference

changes/1057.addition.md
```

**Structure Decision**: The feature extends the existing packages in place. The search lives in the `tracker` shared package, since it's a verb like the others. The setting's parser lives in `core` beside the other `wfctl.json` keys. The trunk read lives in `_review.py` beside `trunk_rounds`, since it reuses that module's trunk resolution, and `cli.py` wires them together.

## Implementation order

Each step commits its failing tests before its code.

1. **Search contract.** `ALLOWED`, `_REQUIRED`, `_resolve_read`, `search`, and `SearchResult`, with `read_text` and the session report unchanged.
2. **`wfctl issue search`.** The command, its last line, and its exit status (contracts/cli.md).
3. **GitHub script.** `github-issue-search.sh`, the `search` line in `github.json`, and the `scaffold-tracker` table.
4. **Security setting.** `core` parser and `check config`, then `trunk_security_findings`, then `--security` on `create`, `comment`, and `edit`, then `install-skills --security-findings` and its prompt.
5. **Shared drawing reference.** `choosing-a-drawing.md`, the shorter section in `opening-a-change`, and the five citations and two tests.
6. **The skill.** `SKILL.md`, `issue-format.md`, and the five type files.
7. **Filing sites.** The five pointers, `speckit-delivery-plan`'s change to Step 7 and its format, and the `allowed-tools` grants in three commands.
8. **Release note, install, and walkthroughs.** `changes/1057.addition.md`, `uv run wfctl install-skills --agent claude --tracker github`, the walkthroughs in `test-plan.md`, and one real issue drafted and not filed.

Steps 1 - 3 and 4 are independent of each other, and step 5 is independent of both. Step 6 needs steps 2 and 4, since the skill names both commands, and step 7 needs step 6.

## Risks

1. **GitHub's search ranks poorly for short titles.** SC-001 asks for 13 of 15 baseline pairs. If the replay in C29 falls short, the skill's guidance on choosing words changes, not the script.
2. **The permission prompt asks on every search.** If Claude Code asks for each `wfctl issue search` in default mode, three searches per draft mean three prompts. C26 records what happens, and an allow rule for reads is left for its own issue (research R9).
3. **The prompt in `install-skills` surprises someone.** It only runs at a terminal, without `--yes`, when the key is absent, and it defaults to no.
4. **E3 in the security record.** An agent that rewrites its local copy of `origin`'s trunk gets past the check. The record accepts this, and the round cap shares it.

## Complexity Tracking

| Item | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates taken from `AGENTS.md` and records instead of a constitution | The repository has no `.specify/memory/constitution.md` | Leaving the gates out would make the check decorative |
| `_resolve_read` split out of `_run_verb` | `search` needs stdout on exit 3, which `_run_verb` discards | A second copy of the resolution logic would drift from the one the session report uses |
| Text edit of `wfctl.json` in `install-skills` | `json.dumps` rewrites a hand-formatted file | A full rewrite hides the one changed line in the diff |
