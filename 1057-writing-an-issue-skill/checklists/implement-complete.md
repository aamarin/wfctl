Implementation complete: 2026-12-09

## Tasks at completion

~~~~markdown
# Tasks: Writing an issue

**Input**: Design documents from `/home/pfms/wfctl-specs/1057-writing-an-issue-skill/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md, test-plan.md

**Tests**: Every new behavior commits its failing test before its code (`testing-policy.md`). A test task carries the obligation IDs from `test-plan.md` after its story label, and the case ID it implements. Walkthrough tasks run on a tree installed with `uv run wfctl install-skills --agent claude --tracker github`, and their results go in `test-plan.md`'s `## Implementation` section.

**Organization**: One phase per user story, in the order the stories depend on each other. US3's wfctl code doesn't depend on US2, but its skill sections extend the `SKILL.md` that US2 writes.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel with the other [P] tasks in its group, since it edits a different file and depends on no incomplete task.
- **[Story]**: The user story from spec.md.

---

## Phase 1: Setup

**Purpose**: The release note every branch commits.

- [x] T001 Create `changes/1057.addition.md` with `uv run towncrier create 1057.addition.md --content "…"`, saying what a wfctl user notices: the `writing-an-issue` skill, `wfctl issue search`, and the `file_security_findings` setting. Verify with `uv run wfctl verify --light`, whose release-note check passes.

---

## Phase 2: Foundational

None. Each story extends modules that already exist, and no story waits on shared groundwork. The one ordering constraint is that US2's `SKILL.md` comes before the sections US3 and US5 add to it.

---

## Phase 3: User Story 1 - Search the tracker before filing (Priority: P1) 🎯 MVP

**Goal**: `wfctl issue search` reports one of eight outcomes, and "found nothing" never looks like "couldn't search".

**Independent Test**: Run `wfctl issue search` against a stubbed backend for each outcome, and against this repository's GitHub tracker for #131 and #127.

### Verification

- `uv run pytest -q tests/test_tracker.py tests/test_github_tracker_scripts.py tests/test_tracker_records_issue_verbs.py`
- `uv run wfctl tracker-check github` lists `search`.
- quickstart.md steps 2 - 4.

### Tests (commit failing first)

- [x] T002 [US1] [O1, O46] C1 in `tests/test_tracker.py`: a config whose `search` uses `{query}` and `{limit}` passes `tracker-check`, one using `{id}` in `search` is refused, and one without `{query}` is refused.
- [x] T003 [US1] [O2, O34] C2 and C27 in `tests/test_tracker.py`: `wfctl issue search "budget cents"` hands the fake backend the words and `10`, `--limit 25` hands it `25`, and `--limit 0`, `-1`, and `ten` each exit 2 with no backend call.
- [x] T004 [US1] [O3, O4, O5, O6] C3 and C4 in `tests/test_tracker.py`: two printed lines give `matches` with both lines, no output gives `none`, a full limit gives `incomplete`, and exit 3 after one line gives that line and `incomplete`.
- [x] T005 [US1] [O7, O46] C5 in `tests/test_tracker.py`, parametrized: no tracker, no `search` verb, `"search": 3`, a template without `{query}`, exit 1, and a backend that sleeps past 15 seconds each give their own code, and the output never contains "no match" or `none`.
- [x] T006 [US1] [O45] C33 in `tests/test_tracker.py`, parametrized over the eight outcomes and the two usage errors: the last stdout line and the exit status match `contracts/cli.md`, and `unsupported` names `install-skills --tracker <name>`.
- [x] T007 [US1] [O47] C34 in `tests/test_tracker.py`: a `parent` backend that exits 3 still reads as `failed`. The existing `read_text`, `read_fields`, and `read_state` tests stay unchanged.
- [x] T008 [P] [US1] [O12] C9 in `tests/test_tracker_records_issue_verbs.py`: a search that succeeds writes no `issue-search` event.

### Implementation

- [x] T009 [US1] Split `_run_verb` in `wfctl/tracker/_tracker.py` into `_resolve_read(repo_root, section, verb, params)`, which returns the argv or the `no-tracker`, `bad-config`, or `unsupported` code and detail, and `_run_verb`, which calls it and runs the argv as today (research R3). Verify with T007 and the existing read tests.
- [x] T010 [US1] Add `"search"` to `ALLOWED` with `{query}` and `{limit}`, and no entry for `{me}`, since `_check_section` already allows it on every verb. Add `("verbs", "search"): {"query"}` to `_REQUIRED` in `wfctl/tracker/_tracker.py`. Verify with T002.
- [x] T011 [US1] Add the frozen `SearchResult` dataclass and `search(repo_root, query, limit)` to `wfctl/tracker/_tracker.py`, applying research R3's outcome rules in order, and export both from `wfctl/tracker/__init__.py`. Verify with T004 and T005.
- [x] T012 [US1] Add `search` to `issue_cmd` in `wfctl/cli.py`: the words come from the `issue_id` positional, `--limit` defaults to 10 and refuses anything but a whole number of 1 or more with exit 2, each match line prints as given, then the `search:` line, exiting 0 or 1 as `contracts/cli.md` says. Verify with T003, T006, and T008.

### GitHub backend

- [x] T013 [P] [US1] [O8, O9, O10, O48] C7 and C35 in `tests/test_github_tracker_scripts.py`, with the fake `gh`: the script asks for this repository and both states, prints `#<n> <state> <title>` per match and nothing for no match, sends `budget repo:<this> is:issue` for `repo:other/x budget`, caps `per_page` at 100 for `--limit 250`, exits 3 when the response is incomplete or `total_count` is 5 with 2 items, and exits 1 when `gh` fails, including when `gh` exits 3.
- [x] T014 [US1] [O8] C6 in `tests/test_tracker.py`: the shipped `github.json` maps `search` to `github-issue-search.sh` with `{query}` and `{limit}`, every script `github.json` names is in `_GITHUB_TRACKER_FILES`, and `install-skills --tracker github` leaves `github-issue-search.sh` in the installed tree.
- [x] T015 [US1] Write `wfctl/agents/trackers/github-issue-search.sh` as `contracts/tracker-search-verb.md` lists, calling `gh api search/issues` (research R1, R2). Verify with T013.
- [x] T016 [US1] Add the `search` line to `wfctl/agents/trackers/github.json`, and `github-issue-search.sh` to `_GITHUB_TRACKER_FILES` in `wfctl/cli.py`. Verify with T014.
- [x] T017 [US1] [O11] C8 in `tests/test_tracker.py`: `test_scaffold_skill_documents_every_verb_the_contract_allows` covers `search`, and a new test checks that its row names `{query}`, `{limit}`, and the exit 3 rule.
- [x] T018 [US1] Add `search` to the verb table in `wfctl/agents/skills/scaffold-tracker/SKILL.md`, with `{query}` required, `{limit}` passed through, and exit 3 for partial results. Verify with T017.
- [x] T019 [US1] Validate US1 with the Verification commands above, after `uv run wfctl install-skills --agent claude --tracker github` — merge gate.

**Checkpoint**: `wfctl issue search` works on its own, against any backend that follows the contract.

---

## Phase 4: User Story 2 - File an issue the reader can act on (Priority: P1)

**Goal**: The `writing-an-issue` skill drafts in one shared format, loads only its type's guidance, and picks drawings from one shared reference.

**Independent Test**: Install the skill and replay historical issues through it as drafts, without filing.

### Verification

- `uv run pytest -q tests/test_skill_frontmatter.py tests/test_skill_cross_references.py`
- The walkthroughs in T030 - T034.

### Tests (commit failing first)

- [x] T020 [P] [US2] [O13] C10 in `tests/test_skill_frontmatter.py`: `writing-an-issue/SKILL.md` ships with valid frontmatter and `install-skills` installs it.
- [x] T021 [US2] [O14] C11 in `tests/test_skill_cross_references.py`: every reference file the core names exists, and the core names `issue-format.md` and the five type files.
- [x] T022 [US2] [O56] C42 in `tests/test_skill_cross_references.py`: `issue-format.md` has the seven FR-018 headings in order, and the rule that each acceptance criterion ends in how it's verified.
- [x] T023 [US2] [O17] C13 in `tests/test_skill_cross_references.py`: `choosing-a-drawing.md` holds the form-selection table and the "Tabular content goes in a table" rule, and both `opening-a-change` and `writing-an-issue` link it.
- [x] T024 [US2] [O18] C15: change the test at line 66 of `tests/test_skill_cross_references.py` so Step 4 still points at "Choosing a drawing", now the short section that links the shared file.

### Implementation

- [x] T025 [US2] Move the form-selection table and the general drawing rules from "Choosing a drawing" in `wfctl/agents/skills/opening-a-change/SKILL.md` into the new `wfctl/agents/skills/design-levels/references/choosing-a-drawing.md`. Leave only the PR-only rules in `opening-a-change`, with a link to the shared file (FR-027). Open `choosing-a-drawing.md` with a line saying it answers which drawing to pick, and make `drawing-style.md`'s opening say it answers how to render an SVG, as the record's Consequences ask. Verify with T023 and T024.
- [x] T026 [US2] Write `wfctl/agents/skills/writing-an-issue/references/issue-format.md`: the seven sections, `Verified:` and `Assumed:` premises, acceptance criteria ending in how each is verified, a `No drawing: <reason>` line, the research line that opens Scope, and the shape of a `## Changes since filing` entry (data-model.md, Issue draft). Verify with T022.
- [x] T027 [P] [US2] Write the five type files under `wfctl/agents/skills/writing-an-issue/references/`: `bug.md` and `enhancement.md` carry the FR-020 questions (layouts, who controls each input, a dependency that's absent or fails, the whole class) and say a small issue skips them; `research.md` carries the line that it authorizes no code changes or new issues; `epic.md`; and `follow-up.md` asks for one finding, a done condition, and who decides each open choice. Verify with T021 and T030 - T032.
- [x] T028 [US2] Write `wfctl/agents/skills/writing-an-issue/SKILL.md`, under 200 lines: `name: 'writing-an-issue'`, a description that triggers on filing, opening, or raising an issue, a follow-up, a finding to file, an idea to log, and a comment that changes an existing issue's direction; the template lookup from research R7; choosing the type and reading only its file; the search step with up to 3 searches through `wfctl issue search`, each listed in the report, with matches judged by reading them; and the link to `choosing-a-drawing.md` with mermaid or ASCII only. Verify with T020, T021, and T023.
- [x] T029 [US2] Run `uv run wfctl install-skills --agent claude --tracker github` and the Verification tests above.

### Walkthroughs (on the installed tree)

- [x] T030 [US2] [O25] C20: replay #364 and #545 as drafts, and read that each marks its unchecked premise as assumed.
- [x] T031 [US2] [O26] C21: replay #365, #637, #27, and a one-line copy fix, and read that the first three answer the FR-020 questions and the copy fix answers none and records why it has no drawing.
- [x] T032 [US2] [O27] C22: replay #171 and #807 as follow-ups, and read that each holds one finding, a done condition, and a decision owner.
- [x] T033 [US2] [O29, O57] C24: draft one issue of each type, and record each drawing or no-drawing reason and which reference files each draft read.
- [x] T034 [US2] [O30, O52] C25: draft against repository fixtures with `.github/ISSUE_TEMPLATE/bug.md`, with a YAML issue form, with `.gitlab/issue_templates/Bug.md`, and with no template.
- [x] T035 [US2] Validate US2 with the Verification block — merge gate.

**Checkpoint**: The skill drafts well-formed issues of every type. Filing states come in US3.

---

## Phase 5: User Story 3 - See what the agent did, and stop it when it shouldn't file (Priority: P1)

**Goal**: The agent reports each of the six filing states in plain words, and wfctl refuses a security finding unless the trunk's `wfctl.json` allows it.

**Independent Test**: Walk the skill through the six states on an installed tree, and run `wfctl issue create|comment|edit --security` against git fixtures for every form in the record's threat model.

### Verification

- `uv run pytest -q tests/test_review_config.py tests/test_issue_security.py tests/test_install_skills.py`
- `uv run wfctl check config` with `file_security_findings` absent, `true`, `false`, and `"yes"`.
- quickstart.md step 5, and the walkthroughs in T046 - T052.

### Tests (commit failing first)

- [x] T036 [P] [US3] [O41] C31 in `tests/test_review_config.py`, parametrized: `check config` accepts the setting on, off, and absent, and reports a string, a number, and a list as `file_security_findings must be true or false`.
- [x] T037 [P] [US3] [O23, O42, O44] C32 in the new `tests/test_issue_security.py`, parametrized over the threat model with a fake backend that records whether it ran: I1, I2, I3, I5, and E1 each refuse, exit non-zero, and never run the backend; L1 and L2 for `create`, `comment`, and `edit` each run it, and `edit` writes both fields.
- [x] T038 [US3] [O50] C37 in `tests/test_issue_security.py`: `--security` on `label` and `close` exits 2 and runs no backend, each refusal names its verb and prints the line naming `file_security_findings`, and a refused `edit 1 --title t --body b --security` writes neither field.
- [x] T039 [P] [US3] [O40, O49] C30 and C36 in `tests/test_install_skills.py`: the flag writes the setting, no flag leaves `wfctl.json` unchanged, an attended no leaves it off, a hand-formatted file changes on the `file_security_findings` line only, an unparseable file or a string value is left byte-for-byte alone with a warning, the prompt appears only at a terminal without `--yes` and with no key, and `--security-findings maybe` exits 2 before anything is installed (`contracts/cli.md`).

### Implementation

- [x] T040 [US3] Add `SECURITY_FINDINGS_KEY`, `parse_security_findings`, and `security_findings_problems` to `wfctl/core/_paths.py`, export them from `wfctl/core/__init__.py`, and report the problem in `check config` in `wfctl/cli.py`. Verify with T036.
- [x] T041 [US3] Add the frozen `TrunkSecurityFindings` and `trunk_security_findings(repo_root)` to `wfctl/_review.py`, beside `trunk_rounds`. It refuses when `review_trunk` returns no `source`, and reads `wfctl.json` through `_trunk_config` (research R5). Verify with the trunk forms in T037.
- [x] T042 [US3] Add `--security` to `issue_cmd` in `wfctl/cli.py` for `create`, `comment`, and `edit`: check the trunk before any tracker call, print the refusal and the setting line from `contracts/cli.md` with the verb's own wording, exit 1, and make it a usage error on every other verb. One check covers both fields of `edit`. Verify with T037 and T038, and with `uv run python .github/scripts/check_imports.py`, which shows no new baseline line.
- [x] T043 [US3] Add `--security-findings on|off` and the attended prompt to `install-skills` in `wfctl/cli.py`, writing `wfctl.json` as text as research R6 lists, and printing that the setting takes effect once the change merges. Verify with T039.
- [x] T044 [US3] Add the filing states to `wfctl/agents/skills/writing-an-issue/SKILL.md`, with the reports in data-model.md's Filing outcome table: read the mode with `wfctl auto-approve`; take user-requested or agent-initiated from the caller and treat a trunk branch as attended; decide whether the draft is a security finding before reading the search results, mark it when unsure, and pass `--security` on every write after that; ask before an agent-initiated filing in an attended session; on a covering match, ask in an attended session or comment under auto-approve; report "no match for these words" only on `none`; report a host refusal as not filed with `wfctl report-block issue-create`, or a refused comment as not commented with `wfctl report-block issue-comment`; and report a filing with no returned key as unconfirmed. Verify with T046 - T052.
- [x] T045 [US3] Run `uv run wfctl install-skills --agent claude --tracker github` and the Verification tests and `check config` runs above.

### Walkthroughs (on the installed tree)

- [x] T046 [US3] [O19, O20, O38, O58] C16: draft an issue #127 covers, as the #131 replay, once with the GitHub search and once with `search` removed from the config, and read how the skill reports a match it judges not to be a duplicate.
- [x] T047 [US3] [O21, O51] C17: an attended review follow-up reaches the draft-and-ask state, reads the mode with `wfctl auto-approve`, and files only after a yes.
- [x] T048 [US3] [O22, O23, O35, O42] C18: a filing the permission prompt refuses; a security finding with the setting off on the trunk, then on, in a scratch repository; and a create stubbed to print no issue key.
- [x] T049 [US3] [O19, O24, O39, O58] C19: a research issue whose search returns `incomplete`, read for the authorizes-nothing line and every search listed.
- [x] T050 [US3] [O36, O51] C28: under auto-approve in a scratch repository, an issue an existing open issue covers gets a comment instead of a new issue.
- [x] T051 [US3] [O53] C39: under auto-approve with the setting off on the trunk, a review finding describing an injection path that an open issue covers is marked as security before the search results are read, posts no comment, and is reported as held.
- [x] T052 [US3] [O58] C43: the backend stubbed to give `none`, `no-tracker`, `bad-config`, `failed`, and `timeout` in turn, and only `none` reads "no match for these words".
- [x] T053 [US3] Validate US3 with the Verification block and `uv run mypy` — merge gate.

**Checkpoint**: Filing through the skill is complete for an issue the user asks for.

---

## Phase 6: User Story 4 - One set of rules everywhere an issue is filed (Priority: P2)

**Goal**: The five filing sites point at the skill, decompose keeps its grouping and two sections, and the PR-body check cites the shared drawing reference.

**Independent Test**: Check that each filing site names the skill, run `check-body` on a hand-aligned table, and run decompose on a scratch feature.

### Verification

- `uv run pytest -q tests/test_skill_cross_references.py tests/test_shape.py tests/test_decompose_issues.py`
- The walkthroughs in T063 and T064.

### Tests (commit failing first)

- [x] T054 [US4] [O15, O16, O59] C12 in `tests/test_skill_cross_references.py`: each of the five sites names `writing-an-issue` and says whether the user asked; `speckit-delivery-plan`'s Step 7 says user-requested, names the parent and the plan's other issues as not duplicates, names research R8's four row forms without `report-block`, puts each reason in `Closes With`, and names the two claimed-key reads; and the delivery plan names the shared format and keeps Entry Points and Estimate.
- [x] T055 [US4] [O60] C45 in `tests/test_skill_cross_references.py`, parametrized over the three commands: each `allowed-tools` line has research R9's grants, and none has `Bash(wfctl auto-approve*)`.
- [x] T056 [P] [US4] [O18] C14: change the test at line 78 of `tests/test_shape.py` so the finding and the PR template name `choosing-a-drawing.md`.
- [x] T057 [P] [US4] [O59] C47 in `tests/test_decompose_issues.py`: rows of `#812 (existing)` and a keyed issue read `decompose` done; a `_(TBD)_ held` or `_(TBD)_ declined` row whose `Closes With` says "covered by #812" reads it unfinished; and `delivery_issue_keys` doesn't count #812 as claimed.

### Implementation

- [x] T058 [US4] Rewrite Step 7 of `wfctl/agents/skills/speckit-delivery-plan/SKILL.md` as research R8 says: run `writing-an-issue` per issue as user-requested, pass the parent and the plan's other issues, write one of the four row forms when the skill files nothing with the reason in `Closes With`, and run the two reads under the spec root before writing an existing key. Point `references/issue-grouping-patterns.md`'s "Issue Body Quality Rules" at `issue-format.md`, keeping Entry Points and Estimate. Verify with T054 and T057.
- [x] T059 [P] [US4] In `wfctl/agents/commands/`, point `speckit.analyze.md`'s filing rule at `writing-an-issue` as agent-initiated, and add research R9's grants to the `allowed-tools` lines of `speckit.analyze.md`, `speckit.decompose.md`, and `end-session.md`. Verify with T055.
- [x] T060 [P] [US4] Point the filing steps at `writing-an-issue` as agent-initiated in `wfctl/agents/skills/end-session/SKILL.md`, `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, and the round-cap filing in `wfctl/agents/skills/opening-a-change/SKILL.md`, and drop each one's own body rules. The review step stops and asks the user on a security finding and never passes `--security`, and the round cap keeps its rule that it never files one. Verify with T054.
- [x] T061 [P] [US4] Cite `choosing-a-drawing.md` in the docstring and finding of `wfctl/_shape.py`, the `check-body` help in `wfctl/cli.py`, and the drawing comment in `wfctl/agents/configs/github/.github/pull_request_template.md`. Verify with T056.
- [x] T062 [US4] Run `uv run wfctl install-skills --agent claude --tracker github` and the Verification tests above.

### Walkthroughs (on the installed tree)

- [x] T063 [US4] [O51, O59] C44: run decompose attended on a scratch feature whose parent shares its words, answer yes once, and read that each issue is searched, no per-issue question follows, and the parent isn't called a duplicate.
- [x] T064 [US4] [O59] C46: run decompose under auto-approve with the setting off, with one slice an open issue covers and one injection-path slice, then the two claimed-key variants, and read each row form and whether `wfctl status` reads `decompose` finished.
- [x] T065 [US4] Validate US4 with the Verification block — merge gate.

---

## Phase 7: User Story 5 - Keep the issue body current (Priority: P3)

**Goal**: A comment that changes an issue's direction adds a dated "Changes since filing" entry to the body in the same step.

**Independent Test**: Replay PFMS #1415 from its body and comments.

### Verification

- `uv run pytest -q tests/test_skill_cross_references.py`
- The walkthroughs in T069 and T070.

- [x] T066 [US5] [O55] C41 in `tests/test_skill_cross_references.py`: the description names commenting on an existing issue, `SKILL.md` has that section, and `end-session`'s comment step points at it.
- [x] T067 [US5] Add the section on commenting on an existing issue to `wfctl/agents/skills/writing-an-issue/SKILL.md`: decide whether the comment carries a security finding before posting, pass `--security` on the comment and the edit when it does, add a dated `## Changes since filing` entry linking the comment in the same step when the comment changes scope, premise, priority, or dependencies, report a comment the host refuses as not commented with `wfctl report-block issue-comment`, and edit no other issue unless asked. Verify with T066.
- [x] T068 [US5] Point `end-session`'s comment step in `wfctl/agents/skills/end-session/SKILL.md` at that section, then run `uv run wfctl install-skills --agent claude --tracker github`. Verify with T066.
- [x] T069 [US5] [O28, O43] C23: replay PFMS #1415, read with `env -u GH_TOKEN /usr/bin/gh issue view 1415 --repo MarinVentures/pfms --comments`, and read the dated entry naming the prerequisites and the changed priority.
- [x] T070 [US5] [O54] C40: in a scratch repository, the agent comments on an issue to move a dependency without being asked to update the body, and the body gains a dated entry linking the comment.
- [x] T071 [US5] Validate US5 with the Verification block — merge gate.

---

## Phase 8: Polish and cross-cutting checks

- [x] T072 [O31] C26: with the installed skill, draft one real issue without filing it, and run `wfctl issue search` under Claude Code's default permission mode to record whether it prompts (plan Risk 2).
- [x] T073 [O37] C29: for each of the 15 duplicate pairs in `scans/1057-baseline-data.md`, search with words from the duplicate's title, record whether the original is returned, and check SC-001's 13 of 15.
- [x] T074 Run `uv run wfctl doctor`, `uv run wfctl tracker-check github`, `uv run wfctl check config`, and `uv run wfctl arch check`, and fix what they report.
- [x] T075 Record each case's result in the `## Implementation` section of `test-plan.md`, including that each case marked `yes` was seen failing before its code.
- [ ] T076 Validate the branch with `uv run wfctl verify` — merge gate.

---

## Dependencies and execution order

```
Setup (T001)
   │
   ├──► US1 search (T002-T019) ──────────────┐
   │                                          ▼
   ├──► US2 skill + drawing ref (T020-T035) ─► US3 states + security (T036-T053) ─► US4 filing sites (T054-T065) ─► US5 (T066-T071) ─► Polish (T072-T076)
   │                                          ▲
   └──► US3 wfctl code (T036-T043) ───────────┘
```

1. US1, US2's files, and US3's wfctl code (T036 - T043) are independent of one another.
2. US3's skill sections (T044) need US2's `SKILL.md` and the commands from US1 and US3.
3. US4 needs the finished skill, since every filing site points at it.
4. US5 extends `SKILL.md` and `end-session`, so it runs after US4's edit to `end-session`.
5. Inside a phase, each test task is committed failing before the implementation task that verifies against it.

## Parallel opportunities

- US1: T008 and T013 edit their own test files and can be written beside T002 - T007.
- US1 and US3: the search contract (T009 - T012) and the security gate (T040 - T043) edit different functions in different modules, though both touch `issue_cmd` in `wfctl/cli.py`, so commit them one after the other.
- US2: T027's five type files can be written in parallel.
- US4: T056, T057, T059, T060, and T061 each edit different files.

## Implementation strategy

1. **MVP**: US1, since `wfctl issue search` is useful on its own and everything else builds on it.
2. Then US2 and US3 together give a skill that files correctly for an issue the user asks for.
3. US4 brings every filing site under the skill, and US5 adds the body rule.
4. Each phase ends in a merge gate. How the phases split into PRs is decompose's call, not this file's.
~~~~
