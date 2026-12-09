# Feature Specification: Writing an issue

**Feature Branch**: `1057-writing-an-issue-skill`  
**Created**: 2026-12-08  
**Status**: Draft  
**Input**: User description: "Issue #1057, a writing-an-issue skill and a tracker search verb. The approved design is design.md in the feature folder; specify from it."

## Clarifications

### Session 2026-12-08

- Q: wfctl can't tell whether a tracker is public, so how does the skill decide whether it may file a security finding? → A: The repository declares it. A setting in the committed `wfctl.json`, off by default, says whether security findings may be filed in this repository's tracker, and `install-skills` sets it, from a flag or by asking when it runs attended.
- Q: When does the agent add a "Changes since filing" entry to an issue body? → A: In the same step it posts a comment that changes the issue's direction, or when the user asks. It never goes back through older issues on its own.
- Q: How many searches does the agent run per draft before it files anyway? → A: Up to 3. The first uses the draft's main words, and up to two more use narrower or different words. The report lists every search it ran.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Search the tracker before filing (Priority: P1)

Before an agent files an issue, it searches the tracker for open and closed issues that might already cover the work. The search runs the same way every time, through a script the repository's tracker config names, and the agent learns whether the search found matches, found nothing, was incomplete, or couldn't run.

**Why this priority**: About 2% of issues in the #1057 baseline were duplicates, and every original could have been found when the duplicate was filed. Without a search, the skill can't check for duplicates at all, and the rest of the skill builds on this.

**Independent Test**: Run `wfctl issue search` against a stubbed backend for each outcome, and against this repository's GitHub tracker for a known duplicate pair.

**Acceptance Scenarios**:

1. **Given** a repository whose tracker config has a `search` verb, **When** the agent runs `wfctl issue search "budget cents"`, **Then** wfctl passes the words and a limit of 10 to the backend and prints each match the backend returns.
2. **Given** the same repository, **When** the agent runs `wfctl issue search "budget cents" --limit 25`, **Then** wfctl passes a limit of 25.
3. **Given** a backend that finds no match, **When** the agent searches, **Then** wfctl reports `none`.
4. **Given** a backend whose matches fill the limit, or that reports partial results, **When** the agent searches, **Then** wfctl prints the matches and reports `incomplete`.
5. **Given** a repository with no tracker, a config with no `search` verb, a malformed `search` entry, a backend that fails, or one that gives no answer within 15 seconds, **When** the agent searches, **Then** wfctl reports `no-tracker`, `unsupported`, `bad-config`, `failed`, or `timeout`, and never `none`.
6. **Given** this repository's GitHub tracker, **When** the agent searches for the words of #131, **Then** the results include #127.

---

### User Story 2 - File an issue the reader can act on (Priority: P1)

An agent that files an issue, whether the user asked for it or the agent decided to, writes it in one shared format at a depth that fits the issue type. The issue states its goal, its context, a drawing or the reason for none, its scope and dependencies, which premises were checked and which are assumed, and acceptance criteria that say how each is verified. A research issue says what it doesn't authorize.

**Why this priority**: The baseline traced most escaped defects with an issue gap to four missing statements, and most rework to an unchecked premise. This story is what the skill exists for.

**Independent Test**: Install the skill, replay historical issues through it as drafts, and compare each draft with what the baseline found missing.

**Acceptance Scenarios**:

1. **Given** the premise of #364 or #545, **When** the agent drafts the issue, **Then** the draft marks the unchecked premise as assumed.
2. **Given** a change to a guard, stored state, or an input someone can edit, such as #365, #637, or #27, **When** the agent drafts the issue, **Then** the draft names every layout it runs in, who controls each input, what happens when a dependency is absent or fails, and the whole class rather than one example.
3. **Given** a one-line copy fix, **When** the agent drafts the issue, **Then** the draft answers none of those questions and records why it has no drawing.
4. **Given** a review finding like #171 or #807, **When** the agent drafts the follow-up, **Then** the draft holds one finding, says when it's done, and names who decides any open choice.
5. **Given** a research question, **When** the agent drafts the issue, **Then** the draft says it authorizes no code changes or new issues until the findings are reviewed.
6. **Given** a repository with its own issue template, **When** the agent drafts an issue, **Then** the draft follows that template instead of the shared format.

---

### User Story 3 - See what the agent did, and stop it when it shouldn't file (Priority: P1)

The agent tells the user, in plain words, what happened when it tried to file: filed with a link, not filed because an existing issue covers the work, filed although the search couldn't confirm there's no duplicate, waiting for a yes, refused by the permission prompt, or held because it's a security finding on a public tracker.

**Why this priority**: A filing the user can't see, or a duplicate search reported as proof, is the failure #1057 is meant to prevent.

**Independent Test**: Walk the skill through each of the six states on an installed tree, and read what it reports.

**Acceptance Scenarios**:

1. **Given** the user asked for the issue and the search returned `none`, **When** the agent files, **Then** it reports the issue's link and the words it searched for, and says it found no match for those words.
2. **Given** a match covers the work, in an attended session, **When** the agent would file, **Then** it doesn't file, names the existing issue, and asks whether to add the new detail as a comment.
3. **Given** the same match under auto-approve, **When** the agent would file, **Then** it adds the new detail as a comment on the existing issue and reports the comment's link.
4. **Given** the search returned anything other than matches or `none`, **When** the agent files, **Then** it says the search didn't run or was incomplete, and how to fix it where there's a fix.
5. **Given** the agent decided to file on its own, in an attended session, **When** the draft is ready, **Then** it shows the draft and files only after the user says yes.
6. **Given** the permission prompt refuses the filing, **When** the agent tries to file, **Then** it reports the issue as not filed and records the block.
7. **Given** a security finding, in a repository whose `wfctl.json` doesn't allow filing security findings, **When** the agent would file, **Then** it doesn't file and asks the user where to report it privately.
8. **Given** a security finding, in a repository whose `wfctl.json` allows filing security findings, **When** the agent would file, **Then** it files the issue like any other.

---

### User Story 4 - One set of rules everywhere an issue is filed (Priority: P2)

The five skills that file issues today, analyze, decompose, end-session, review follow-ups, and the review round cap, use the issue skill instead of their own rules. Decompose keeps its grouping and its two extra sections. Issues and PRs pick a drawing from one shared reference.

**Why this priority**: Five copies of the rules drifted apart, which is why only decompose's issues reliably had acceptance criteria. This story makes stories 1 to 3 apply to every filing. It's P2 because stories 1 to 3 already deliver value for an issue the user asks for.

**Independent Test**: Check that each filing skill points at the issue skill, and that the PR-body check still finds a hand-aligned table and now cites the shared reference.

**Acceptance Scenarios**:

1. **Given** any of the five filing skills, **When** it files an issue, **Then** it points at the issue skill and says whether the user asked for the issue.
2. **Given** decompose, **When** it creates delivery issues, **Then** they follow the shared format and add Entry Points and Estimate.
3. **Given** a PR body with a hand-aligned table, **When** `check-body` runs, **Then** it reports the finding and names the shared drawing reference.

---

### User Story 5 - Keep the issue body current (Priority: P3)

When a later comment changes an issue's scope, premise, priority, or dependencies, the agent adds a dated "Changes since filing" entry to the issue body, so a reader who opens only the body sees the current direction.

**Why this priority**: The baseline found corrections land in comments while the body goes stale, in both wfctl and PFMS. It's P3 because it edits existing issues rather than filing new ones.

**Independent Test**: Replay PFMS #1415 from its body and comments, and check the edited body.

**Acceptance Scenarios**:

1. **Given** PFMS #1415, whose comments add prerequisites and change its priority, **When** the agent updates the issue, **Then** the body gains a dated "Changes since filing" entry naming the prerequisites and the changed priority, with a link to each comment.

### Edge Cases

- The search returns exactly as many matches as the limit. The outcome is `incomplete`, since more matches may exist.
- The search finds a match that only shares words with the draft. The agent reads it and decides it isn't a duplicate, and says which match it read and why it filed anyway.
- The repository's tracker config was installed before `search` existed. The search reports `unsupported`, and the agent says to run `wfctl install-skills --tracker github`.
- The search is incomplete. The agent can search again with narrower words, and reports both searches.
- A filing succeeds, but the tracker returns no issue key. The agent reports that it can't confirm the issue was created, and doesn't report a link.
- The user's own request is for a security finding, and the repository doesn't allow filing them. The agent still doesn't file, and asks.
- `wfctl.json` has no setting for security findings, or one that can't be read. The agent treats it as off and doesn't file.
- Three searches all come back incomplete or unavailable. The agent files anyway and lists all three searches in its report.
- `--limit` is given something that isn't a positive whole number. wfctl reports the usage error and runs no search.

## Requirements _(mandatory)_

### Functional Requirements

**Search**

- **FR-001**: The tracker config MUST accept a `search` verb whose command uses the `{query}` placeholder and may use `{limit}`, and `{me}` as every verb may. `tracker-check` MUST refuse a `search` command without `{query}`, and any other placeholder in it.
- **FR-002**: `wfctl issue search "<words>"` MUST run the backend's `search` command with the words and a limit of 10, and `--limit <n>` MUST pass `n` instead. A limit that isn't a positive whole number MUST be refused before anything runs.
- **FR-003**: When the backend prints lines and exits 0, wfctl MUST print each non-blank line as the backend gave it, up to the limit.
- **FR-004**: wfctl MUST report `none` only when the backend printed nothing and exited 0.
- **FR-005**: wfctl MUST report `incomplete`, after any matches, when the number of matches reaches the limit or when the backend exits with status 3.
- **FR-006**: wfctl MUST report `no-tracker`, `unsupported`, `bad-config`, `failed`, or `timeout` under the same conditions the session report uses for its tracker lines, with 15 seconds as the timeout, and none of these MUST read as `none`.
- **FR-007**: wfctl MUST NOT log a search as an action.
- **FR-008**: The GitHub tracker config MUST map `search` to a `github-issue-search.sh` script, and `install-skills --tracker github` MUST copy it.
- **FR-009**: The GitHub search script MUST search open and closed issues in the current repository only, print one line per match with its number, state, and title, print nothing when nothing matches, exit 3 when GitHub reports partial results, and exit non-zero otherwise when the search fails.
- **FR-010**: The `scaffold-tracker` skill MUST list `search` with its placeholders, and tell a backend author to pass `{limit}` through and to exit 3 for partial results.

**The skill**

- **FR-011**: wfctl MUST ship a `writing-an-issue` skill that `install-skills` installs like any other.
- **FR-012**: The skill MUST search before filing, report "no match for these words" only on `none`, and never present any outcome as proof that no duplicate exists.
- **FR-013**: The skill MUST decide whether a match is a duplicate by reading it, MAY run up to two more searches with narrower or different words for a total of at most 3 per draft, MUST list every search it ran in its report, and when a match covers the work MUST NOT file a new issue.
- **FR-014**: When a match covers the work, the skill MUST ask whether to comment on the existing issue in an attended session, and MUST add the comment itself under auto-approve. A comment that carries a security finding follows FR-017 first.
- **FR-015**: When the agent decided to file on its own in an attended session, the skill MUST show the draft and file only after the user says yes. When the user asked for the issue, approved a list that names it, or turned on auto-approve, it MUST file without asking.
- **FR-016**: The skill MUST file through `wfctl issue create`, report the issue's key and link only when the tracker returned one, and when the filing is refused MUST report it as not filed and record the block with `wfctl report-block`.
- **FR-017**: The skill MUST decide whether a finding is a security finding before it acts on the search outcome. It MUST NOT publish a security finding unless the repository's committed `wfctl.json` allows it, whether as a new issue, a comment on an existing issue, or an edit to an existing issue's body. When it doesn't publish one, it MUST ask the user where to report it. A missing or unreadable setting MUST count as not allowed.
- **FR-018**: The skill MUST use the repository's own issue template when one exists, and the shared format otherwise. The shared format MUST have Goal, Context, Visualization, Scope (with dependencies), Decisions and constraints (with each premise marked verified or assumed), Acceptance criteria (each saying how it's verified), and References.
- **FR-019**: The skill MUST load guidance for the issue's type, one of bug, enhancement, research, epic, or follow-up, and only that type's guidance.
- **FR-020**: For a change to a guard, stored state, or an input someone can edit, the draft MUST name the layouts it runs in, who controls each input, what happens when a dependency is absent or fails, and the whole class it covers. A small issue MUST skip these questions.
- **FR-021**: A follow-up draft MUST hold one finding, state when it's done, and name who decides any open choice.
- **FR-022**: A research draft MUST state that it authorizes no code changes or new issues until the findings are reviewed.
- **FR-023**: Every draft MUST carry a drawing that adds information, sized to the issue, or a recorded reason for having none. Drawings MUST be mermaid or ASCII.
- **FR-024**: When the agent posts a comment that changes an issue's scope, premise, priority, or dependencies, or when the user asks, the skill MUST add a dated "Changes since filing" entry to the body in the same step, linking the comment. It MUST NOT edit issues it isn't commenting on unless asked.

**Where it's used**

- **FR-025**: The five filing skills MUST point at `writing-an-issue`, say whether the user asked for the issue, and drop their own issue-body rules.
- **FR-026**: `speckit-delivery-plan` MUST keep its grouping rules, use the shared format, and add Entry Points and Estimate.
- **FR-027**: The general rules for choosing a drawing MUST live in one shared reference that `opening-a-change` and `writing-an-issue` both link. `opening-a-change` MUST keep its PR-only rules.
- **FR-028**: The PR-body drawing check, the `check-body` help text, and the PR template MUST name the shared reference, and the check MUST still report a hand-aligned table.

**Security findings setting**

- **FR-029**: `install-skills` MUST let the user turn on filing security findings for the repository, from a flag or by asking when it runs attended, and MUST write the choice into the committed `wfctl.json`. It MUST NOT turn the setting on unless the user chose it.
- **FR-030**: `wfctl check config` MUST validate the setting and report a malformed value.

## Key Entities _(include if feature involves data)_

- **Search outcome**: how one search ended. Either matches, `none`, `incomplete` with matches, or one of `no-tracker`, `unsupported`, `bad-config`, `failed`, and `timeout`.
- **Match**: one line the backend printed for one issue, holding its number, state, and title in the backend's own words.
- **Issue draft**: the title and body the skill writes, in the shared format or the repository's template, before it's filed.
- **Filing outcome**: one of the six states the agent reports: filed, not filed because of a duplicate, filed without a confirmed search, waiting for a yes, refused, or held as a security finding.
- **Security findings setting**: a repository-level choice in `wfctl.json`, off by default, saying whether security findings may be filed in the repository's tracker.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In replays of the baseline's duplicate pairs, starting with #131 and #127, the search returns the original among its results for at least 13 of the 15 pairs.
- **SC-002**: In all eight search outcomes, the agent's report says something different, and none of the seven non-match outcomes reads as "no match".
- **SC-003**: Every replayed follow-up draft (#171, #807) states when it's done and who decides its open choice, compared with 4 of 12 review follow-ups and 1 of 5 analyze findings in the baseline.
- **SC-004**: Every replayed draft for #364 and #545 marks its premise as assumed, and the one-line copy fix answers none of the requirement questions.
- **SC-005**: No draft in the walkthroughs is reported as filed when it wasn't, across the duplicate, refused, and security states.
- **SC-006**: In normal wfctl and PFMS development, issues filed with the skill lead to fewer of the downstream problems in baseline findings 3 to 6, measured through #1055's periodic review.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, through `wfctl verify`.
- Unit tests for the search contract in `tests/test_tracker.py`, for the GitHub script with a stubbed `gh` in `tests/test_github_tracker_scripts.py`, and for the skill's files and cross-references in `tests/test_skill_cross_references.py` and `tests/test_shape.py`, as `test-plan.md` lists.
- `uv run wfctl install-skills --agent claude`, then the walkthroughs in `test-plan.md`: each of the six states, the historical replays, and one real issue drafted with the installed skill and not filed.
- `uv run wfctl doctor`, `uv run wfctl tracker-check github`, and `uv run wfctl check config` with the security findings setting off, on, and malformed.
- A release note at `changes/1057.addition.md`.

## Assumptions

- Pre-specify design context loaded from `design.md` in the feature folder.
- Issues use mermaid or ASCII drawings. SVG drawings in issues are out of scope until the maintainer answers #1057's SVG acceptance criterion.
- No Jira configuration exists to test against. The search contract is tested with a stubbed backend, which covers the tracker-independent half.
- A repository's own search script reaches only the checkout where it was added until #1069 gives tracker changes a committed home. This feature ships the GitHub search script with wfctl.
- The skill installs issue templates into no repository. It carries the shared format, and a repository's own template wins where one exists.
- The outcome evaluation runs through #1055's periodic review, not a process of this feature's own.
