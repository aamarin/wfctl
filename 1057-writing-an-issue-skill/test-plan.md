# Test plan: Writing an issue

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | ae6e944d80e8365aff7325ef00623f6f82fe65ab |
| spec.md | b2828349b27d58de61fff781c0d7f136972fd2d2 |
| issue #1057 | 0e3a618327717c54cfe318de5f1810da7e115165 |
| docs/architecture/backend-tracker-searches-issues.md | bc754e02a485b47620c5c1a44f88d003bab9f03d |
| docs/architecture/security-findings-filing-opt-in.md | fd23d85599a163db221089ea9bc233d888a12a6d |
| scans/clarify.md | afd1a85f040ef5ff4adbbe680c9cd8ab6b647980 |
| plan.md | 4572e213ab1e453a700edd43f3e3f33d6b4437d6 |
| research.md | 1ffee2596321a6fa9863cadbb446f9db29cfcfe7 |
| data-model.md | a6199b114b5390ed2a2879675e824baaee889ed7 |
| quickstart.md | 91dd13085000b07bf52cccf7523621ff999e8eda |
| contracts/cli.md | 8fcbcee5d64ecd9c38753e2e7670c062e590d07e |
| contracts/tracker-search-verb.md | d1138bfbed3e018ec57ae7806e2abb0a95646fdb |
| contracts/skill-files.md | 01d22cf23d3ec939846ec9d398865feb9743826d |
| docs/architecture/design/1057-issue-guidance-loads-by-type.md | d60ac5c4c92ea3bedd9dace39d948312d7bdd152 |
| docs/architecture/design/1057-drawing-choice-shared-reference.md | 5febd936db194a27ef3b7ed4a6ceb3930afbbc7d |
| docs/architecture/tracker-reads-report-failure.md | 4ae2a0acfeea8c78c04b08b1bf1acfa83218c44e |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior and edits `wfctl/agents/`, so no exemption applies. Each new behavior commits a failing test before its code, the change passes `wfctl verify` and the six required checks, and the author runs `uv run wfctl install-skills` and exercises the changed skills.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | backend-tracker-searches-issues, Consequences | A tracker config with a `search` verb using `{query}` and `{limit}` passes `tracker-check`, and one using any other placeholder in `search` except `{me}`, which every verb may use, is refused | unit | planned | C1 |
| O2 | backend-tracker-searches-issues, Decision | `wfctl issue search "<words>"` passes the words and a limit of 10 to the backend, and `--limit <n>` passes `n` | unit | planned | C2 |
| O3 | backend-tracker-searches-issues, Owns truth | A backend that prints lines and exits 0, with fewer lines than the limit, gives the non-blank lines as printed and no other outcome | unit | planned | C3 |
| O4 | backend-tracker-searches-issues, Owns truth | A backend that prints nothing and exits 0 gives `none` | unit | planned | C3 |
| O5 | backend-tracker-searches-issues, Owns truth | Matches that fill the limit give the matches and `incomplete` | unit | planned | C4 |
| O6 | backend-tracker-searches-issues, Owns truth | A backend that exits with status 3 gives `incomplete`, with any matches it printed | unit | planned | C4 |
| O7 | backend-tracker-searches-issues, Owns truth | No tracker, no `search` verb, a malformed `search` entry, any other non-zero exit, and no answer within 15 seconds give `no-tracker`, `unsupported`, `bad-config`, `failed`, and `timeout`, and none of them prints the words "no match" or reads as `none` | unit | planned | C5 |
| O8 | backend-tracker-searches-issues, Consequences | The GitHub config's `search` runs `github-issue-search.sh` with the words and the limit, and `install-skills --tracker github` copies the script | unit | planned | C6, C7 |
| O9 | backend-tracker-searches-issues, Context and Direct baseline | `github-issue-search.sh` searches open and closed issues in the current repository only, prints one line per match with the number, the state, and the title, and prints nothing for no match | unit | planned | C7 |
| O10 | backend-tracker-searches-issues, Owns truth | `github-issue-search.sh` exits 3 when GitHub reports partial results, and exits non-zero other than 3 when the call fails | unit | planned | C7 |
| O11 | backend-tracker-searches-issues, Consequences | The `scaffold-tracker` skill's verb table lists `search` with its placeholders and tells a backend author to pass `{limit}` through and to exit 3 for partial results | unit | planned | C8 |
| O12 | backend-tracker-searches-issues, Consequences | A search isn't logged as an action | unit | planned | C9 |
| O13 | issue #1057, acceptance criterion 1 | `writing-an-issue` ships in the bundle and `install-skills` installs it | unit | planned | C10 |
| O14 | 1057-issue-guidance-loads-by-type, Decision | The core names `references/issue-format.md` and one reference file each for bug, enhancement, research, epic, and follow-up, and each file it names exists | unit | planned | C11 |
| O15 | 1057-issue-guidance-loads-by-type, Decision; design.md, state 4; research R8 | Each of the five filing sites points at `writing-an-issue` and says whether the user asked for the issue: `speckit-delivery-plan` says user-requested, and the other four say agent-initiated. None keeps its own issue-body rules | unit | planned | C12 |
| O16 | design.md, MVP Scope 3 | `speckit-delivery-plan` points at the shared format and keeps Entry Points and Estimate as its own sections | unit | planned | C12 |
| O17 | 1057-drawing-choice-shared-reference, Decision | `design-levels/references/choosing-a-drawing.md` holds the form-selection table and the "Tabular content goes in a table" rule, and both `opening-a-change` and `writing-an-issue` link it | unit | planned | C13 |
| O18 | 1057-drawing-choice-shared-reference, Decision | The PR-body check's finding, the `check-body` help text, and the PR template name the shared file, and the PR check still finds a hand-aligned table | unit | planned | C14, C15 |
| O19 | design.md, states 1 and 3 | The skill reports "no match for these words" only on `none`, and on any other outcome says the search didn't run or was incomplete, and still files | walkthrough | planned | C16, C19 |
| O20 | design.md, state 2; issue #1057, acceptance criterion 7 | When a match covers the work, the skill doesn't file and doesn't report an issue as created | walkthrough | planned | C16 |
| O21 | design.md, state 4 | In an attended session, an agent-initiated issue is shown as a draft and filed only after a yes | walkthrough | planned | C17 |
| O22 | design.md, state 5; issue #1057, acceptance criterion 7 | When the permission prompt refuses the filing, the skill reports it as not filed and records the block | walkthrough | planned | C18 |
| O23 | design.md, state 6; FR-017; security-findings-filing-opt-in | A security finding isn't filed when the trunk's `wfctl.json` doesn't allow it, including when the setting is missing or unreadable, and the skill reports it as held | unit, walkthrough | planned | C18, C32 |
| O24 | issue #1057, acceptance criterion 10; design.md body lines | A research draft states that it authorizes no code changes or new issues | walkthrough | planned | C19 |
| O25 | design.md, Key Assumptions 1 | A replay of #364 and #545 marks the unchecked premise as assumed | walkthrough | planned | C20 |
| O26 | design.md, Key Assumptions 2 | A replay of #365, #637, and #27 answers the requirement questions, and a trivial bug as a negative control answers none of them | walkthrough | planned | C21 |
| O27 | design.md, Key Assumptions 3 | Replays of #171 and #807 give each follow-up a done condition, one finding, and a decision owner | walkthrough | planned | C22 |
| O28 | design.md, Key Assumptions 5 | A replay of PFMS #1415 writes its prerequisites and changed priority into a dated "Changes since filing" section | walkthrough | planned | C23 |
| O29 | issue #1057, acceptance criterion 5; design.md body lines | Each issue type's draft has a drawing that adds information, or a recorded reason for none, and a small issue's drawing stays small | walkthrough | planned | C24 |
| O30 | issue #1057, acceptance criterion 2 | When the repository has its own issue template, the draft follows it instead of the shared format | walkthrough | planned | C25 |
| O31 | testing-policy, Rules; issue #1057 definition of done | A real issue drafted with the installed skill, without filing it | walkthrough | planned | C26 |
| O32 | issue #1057, acceptance criterion 5 | SVG as the preferred authored format, the SVG creator skill, and rendering in the tracker | — | escalated | E1 |
| O33 | issue #1057, acceptance criterion 8 | The tracker-independent behavior validated against a Jira configuration | — | escalated | E2 |
| O34 | FR-002 | `--limit` given 0, a negative number, or a word is refused before the backend runs | unit | planned | C27 |
| O35 | FR-016; spec edge case | A filing whose tracker returns no issue key is reported as unconfirmed, with no link | walkthrough | planned | C18 |
| O36 | FR-014 | Under auto-approve, a match that covers the work gets a comment on the existing issue instead of a new issue | walkthrough | planned | C28 |
| O37 | SC-001 | Searches built from the baseline's 15 duplicate pairs return the original for at least 13 | walkthrough | planned | C29 |
| O38 | spec edge case | A match the agent judges not to be a duplicate is named in its report with the reason it filed anyway | walkthrough | planned | C16 |
| O39 | FR-013 | The agent runs at most 3 searches per draft and lists each one in its report | walkthrough | planned | C19 |
| O40 | FR-029 | `install-skills` writes the security findings setting into `wfctl.json` only when the user turns it on with the flag or answers yes when asked, and leaves it off otherwise | unit | planned | C30 |
| O41 | FR-030 | `check config` reports a malformed security findings setting and accepts on, off, and absent | unit | planned | C31 |
| O44 | security-findings-filing-opt-in, Threat model | Every form under `Must keep catching`, I5's comment and edit included, is refused without running the backend, and every form under `Must let through` files | unit | planned | C32 |
| O42 | FR-017; spec clarification | With the setting on, a security finding is filed like any other issue | walkthrough | planned | C18 |
| O43 | FR-024; spec clarification | The agent adds a "Changes since filing" entry only to an issue it's commenting on or was asked to update | walkthrough | planned | C23 |
| O45 | contracts/cli.md, `wfctl issue search` | The command ends with one `search:` line naming the outcome, exits 0 for `matches`, `none`, and `incomplete`, 1 for the five codes where the search didn't run or failed, and 2 for a usage error, and `unsupported` names `install-skills --tracker <name>` | unit | planned | C33 |
| O46 | research R3 | A `search` template without `{query}` is refused by `tracker-check` and reported as `bad-config` by the search | unit | planned | C1, C5 |
| O47 | research R3 | Splitting `_run_verb` leaves `read_text`, `read_fields`, `read_state`, and the session report's tracker lines unchanged, including a verb that exits 3 reading as `failed` | unit | planned | C34 |
| O48 | research R1 and R2; contracts/tracker-search-verb.md | `github-issue-search.sh` drops `repo:`, `org:`, and `user:` words, caps `per_page` at 100, exits 3 when `total_count` is larger than the lines it printed, and exits 1 when `gh` exits 3 | unit | planned | C35 |
| O49 | research R6; contracts/cli.md, `install-skills` | `install-skills` changes only the `file_security_findings` line of a hand-formatted `wfctl.json`, leaves the file alone when it doesn't parse or the key isn't a boolean, and asks only at a terminal without `--yes` when the key is absent. A `--security-findings` value other than `on` or `off` is a usage error that installs nothing | unit | planned | C36 |
| O50 | contracts/cli.md, `--security` on create, comment, and edit | `--security` on any verb other than `create`, `comment`, and `edit` is a usage error that runs nothing. A refusal names its verb (`not filed`, `not commented`, `not edited`) and is followed by the line naming the setting, and a refused `edit` writes neither field | unit | planned | C37 |
| O51 | research R8 | The skill reads the mode with `wfctl auto-approve`, takes "agent-initiated" or "user-requested" from the filing site, and treats a trunk branch as attended | walkthrough | planned | C17, C28, C44 |
| O52 | research R7 | The skill picks a template from `.github/ISSUE_TEMPLATE/` (Markdown or a YAML form), then `.github/ISSUE_TEMPLATE.md`, then `.gitlab/issue_templates/`, and uses the shared format when none exists | walkthrough | planned | C25 |
| O53 | FR-014, FR-017; data-model.md, Filing outcome; security-findings-filing-opt-in I5 | Under auto-approve, a security finding whose search returns an issue that covers it, with the setting off on the trunk, is marked as a security finding before the duplicate step, posts no comment, and is reported as held with the question about where to report it | walkthrough | planned | C39 |
| O54 | FR-024; contracts/skill-files.md | When the agent posts a comment that changes an issue's scope, premise, priority, or dependencies without being asked to update the body, it adds a dated "Changes since filing" entry linking that comment in the same step | walkthrough | planned | C40 |
| O55 | contracts/skill-files.md | The skill's description triggers on posting a comment that changes an existing issue's direction, `SKILL.md` holds the section on commenting on an existing issue, and `end-session`'s comment step points at it | unit | planned | C41 |
| O56 | FR-018 | `issue-format.md` has the seven sections in order (Goal, Context, Visualization, Scope, Decisions and constraints, Acceptance criteria, and References) and says each acceptance criterion ends in how it's verified | unit | planned | C42 |
| O57 | FR-019 | A draft reads only its own type's reference file, besides `issue-format.md` | walkthrough | planned | C24 |
| O58 | SC-002 | The agent's report differs across all eight search outcomes, and only `none` gives "no match for these words" | walkthrough | planned | C16, C19, C43 |
| O59 | FR-015; research R8 | Decompose runs the skill for each issue as user-requested, asks no per-issue question after the delivery plan's, and doesn't read the feature's parent or another issue the plan names as a duplicate. When the skill files nothing, Step 7 writes the existing key with `(existing)` if no other feature claims it, or writes `_(TBD)_ held` or `_(TBD)_ declined` with the reason in the `Closes With` cell, and `decompose` reads finished only in the first case | unit, walkthrough | planned | C12, C44, C46, C47 |
| O60 | research R9; contracts/skill-files.md, check 6 | `speckit.analyze.md`, `speckit.decompose.md`, and `end-session.md` grant the commands research R9 lists, and none grants `Bash(wfctl auto-approve*)` | unit | planned | C45 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: `tests/test_tracker.py` — a config with `search: [..., "{query}", "{limit}"]` passes `tracker-check`, one with `{id}` in `search` is refused, and one leaving out `{query}` is refused | O1, O46 | yes |
| C2 | new: `tests/test_tracker.py` — `wfctl issue search "budget cents"` hands the backend the words and `10`, and `--limit 25` hands it `25` | O2 | yes |
| C3 | new: `tests/test_tracker.py` — a fake backend printing two lines gives both lines and `matches`, and one printing nothing gives `none` | O3, O4 | yes |
| C4 | new: `tests/test_tracker.py` — a backend printing exactly the limit gives the lines and `incomplete`, and one exiting 3 after one line gives that line and `incomplete` | O5, O6 | yes |
| C5 | new: `tests/test_tracker.py`, parametrized — no tracker, no `search` verb, `"search": 3`, a template without `{query}`, exit 1, and a backend that sleeps past the timeout each give their code, and the output never contains "no match" or `none` | O7, O46 | yes |
| C6 | new: `tests/test_tracker.py` — the shipped `github.json` maps `search` to `github-issue-search.sh` with `{query}` and `{limit}`, every script `github.json` names is in `_GITHUB_TRACKER_FILES`, and `install-skills --tracker github` leaves `github-issue-search.sh`, named in the test, in the installed tree | O8 | yes |
| C7 | new: `tests/test_github_tracker_scripts.py` — with a stubbed `gh`, the script asks for this repository and both states, prints `#<n> <state> <title>` per match, prints nothing for no match, exits 3 when the response is marked incomplete, and exits 1 when `gh` fails | O8, O9, O10 | yes |
| C8 | tests/test_tracker.py::test_scaffold_skill_documents_every_verb_the_contract_allows, plus new: the table's `search` row names `{query}` and `{limit}` and the exit status 3 rule | O11 | yes |
| C9 | new: `tests/test_tracker_records_issue_verbs.py` — a search that succeeds writes no `issue-search` event | O12 | |
| C10 | new: `tests/test_skill_frontmatter.py` or the bundle test — `writing-an-issue/SKILL.md` ships with valid frontmatter and is installed by `install-skills` | O13 | yes |
| C11 | new: `tests/test_skill_cross_references.py` — every reference file the core names exists, and the five type files and `issue-format.md` are named | O14 | yes |
| C12 | new: `tests/test_skill_cross_references.py` — each of the five filing sites names `writing-an-issue` and states whether the user asked, `speckit-delivery-plan`'s Step 7 says user-requested and names the parent and the plan's other issues as not duplicates, names the four row forms research R8 lists for an issue it didn't file without sending them to `report-block`, puts each reason in the `Closes With` cell, and names the two reads that check whether an existing key is already claimed, and it names the shared format and keeps Entry Points and Estimate | O15, O16, O59 | yes |
| C13 | new: `tests/test_skill_cross_references.py` — `choosing-a-drawing.md` holds the form-selection table and the tabular rule, and both skills link it | O17 | yes |
| C14 | tests/test_shape.py, the test at line 78 (changed for O18: the finding and template name `choosing-a-drawing.md` instead of the `opening-a-change` section) | O18 | yes |
| C15 | tests/test_skill_cross_references.py, the test at line 66 (changed for O18: Step 4 still points at "Choosing a drawing", now the short section that links the shared file) | O18 | |
| C16 | walkthrough: draft an issue that #127 covers, as the #131 replay, once against the installed GitHub search and once with `search` removed from the config, and read how the skill reports a match it judges not to be a duplicate | O19, O20, O38, O58 | |
| C17 | walkthrough: an attended review follow-up reaches the draft-and-ask state and files only after yes, having read the mode with `wfctl auto-approve` | O21, O51 | |
| C18 | walkthrough: a filing the permission prompt refuses, a security finding with `file_security_findings` off on the trunk and then on in a scratch repository, and a create command stubbed to print no issue key | O22, O23, O35 | |
| C19 | walkthrough: a research issue with search returning `incomplete` | O19, O24, O58 | |
| C20 | walkthrough: replay #364 and #545 | O25 | |
| C21 | walkthrough: replay #365, #637, #27, and a one-line copy fix | O26 | |
| C22 | walkthrough: replay #171 and #807 | O27 | |
| C23 | walkthrough: replay PFMS #1415 from its body and comments | O28 | |
| C24 | walkthrough: one draft per issue type, read for its drawing or its no-drawing reason, recording which reference files each draft read | O29, O57 | |
| C25 | walkthrough: draft against repository fixtures with `.github/ISSUE_TEMPLATE/bug.md`, with a YAML issue form, with `.gitlab/issue_templates/Bug.md`, and with no template | O30, O52 | |
| C26 | walkthrough: `uv run wfctl install-skills --agent claude`, then draft a real issue without filing it | O31 | |
| C27 | new: `tests/test_tracker.py`, parametrized — `--limit 0`, `--limit -1`, and `--limit ten` each exit with a usage error and the fake backend records no call | O34 | yes |
| C28 | walkthrough: under auto-approve in a scratch repository, draft an issue an existing open issue covers, and read the comment the skill adds | O36, O51 | |
| C30 | new: `tests/test_install*.py` — `install-skills` with the flag writes the setting on, without it leaves `wfctl.json` unchanged, and an attended run that's answered no leaves it off | O40 | yes |
| C31 | new: `tests/test_check_config*.py`, parametrized — the setting on, off, absent, and given a string, a number, and a list | O41 | yes |
| C32 | new: `tests/test_issue_security.py`, parametrized over the record's threat model with a fake backend that records whether it ran — I1 trunk off and trunk missing the key, I5 `comment --security` and `edit --security` with the trunk off, I2 a string, a number, and a list on the trunk, I3 an unparseable trunk `wfctl.json` and a clone with no `origin/HEAD`, E1 the branch on with the trunk off: each refuses, exits non-zero, and never runs the backend; L1 no `--security` with the setting off, and L2 the trunk on for `create`, `comment`, and `edit` each: each runs the backend, and `edit` writes both the title and the body | O23, O42, O44 | yes |
| C33 | new: `tests/test_tracker.py`, parametrized over the eight outcomes and two usage errors — the last stdout line and the exit status match `contracts/cli.md` | O45 | yes |
| C34 | the existing `read_text`, `read_fields`, and `read_state` tests in `tests/test_tracker.py`, unchanged, plus new: a `parent` backend that exits 3 reads as `failed` | O47 | |
| C35 | new: `tests/test_github_tracker_scripts.py` — with the fake `gh`, `repo:other/x budget` sends `budget repo:<this> is:issue`, `--limit 250` sends `per_page=100`, a response with `total_count` 5 and 2 items exits 3, and a `gh` that exits 3 makes the script exit 1 | O48 | yes |
| C36 | new: `tests/test_install_skills.py` — a hand-formatted `wfctl.json` gains or changes only the `file_security_findings` line, an unparseable file and a string value are left byte-for-byte alone with a warning, the prompt appears only with a terminal, no `--yes`, and no key, and `--security-findings maybe` exits 2 before anything is installed | O49 | yes |
| C37 | new: `tests/test_issue_security.py` — `wfctl issue label 1 --action add --label x --security` and `wfctl issue close 1 --comment x --security` exit 2 and run no backend, each refusal in C32 names its verb and prints the line naming `file_security_findings`, and a refused `edit 1 --title t --body b --security` writes neither field | O50 | yes |
| C29 | walkthrough: for each of the 15 duplicate pairs in `scans/1057-baseline-data.md`, search with words from the duplicate's title and record whether the original is returned | O37 | |
| C39 | walkthrough: under auto-approve in a scratch repository with `file_security_findings` off on the trunk, ask the skill to file a review finding describing an injection path that an existing open issue covers, and read that it marks the finding as a security finding before reading the search results, posts no comment, and reports it as held | O53 | |
| C40 | walkthrough: in a scratch repository, have the agent post a comment on an existing issue that moves a dependency, without asking it to update the body, and read the body for a dated "Changes since filing" entry linking the comment | O54 | |
| C41 | new: `tests/test_skill_cross_references.py` — the `writing-an-issue` description names commenting on an existing issue, `SKILL.md` has the section on commenting on an existing issue, and `end-session`'s comment step points at it | O55 | yes |
| C42 | new: `tests/test_skill_cross_references.py` — `issue-format.md` has the seven FR-018 headings in order and the rule that each acceptance criterion ends in how it's verified | O56 | yes |
| C43 | walkthrough: draft one issue with the backend stubbed to give `none`, `no-tracker`, `bad-config`, `failed`, and `timeout` in turn, and read that each report names its outcome and its remedy, and that only `none` says "no match for these words" | O58 | |
| C44 | walkthrough: run decompose attended on a scratch feature whose parent issue shares its words, answer yes to the delivery plan once, and read that each issue is searched, no per-issue question follows, and the parent isn't reported as a duplicate | O51, O59 | |
| C45 | new: `tests/test_skill_cross_references.py`, parametrized over the three commands — each `allowed-tools` line has the grants research R9 lists, and none has `Bash(wfctl auto-approve*)` | O60 | yes |
| C46 | walkthrough: run decompose under auto-approve on a scratch feature with `file_security_findings` off on the trunk, where one slice matches an existing open issue that isn't the parent and another slice describes an injection path. Read that the first row holds the existing key with `(existing)` and a `Closes With` cell that references it, that the second row reads `_(TBD)_ held` with wfctl's reason in its `Closes With` cell, that no block is recorded, and that `wfctl status` reads `decompose` unfinished until the second row gets a key. Then repeat with a second scratch feature whose `delivery.md` already names the existing issue, and read that the first row is held with a `Closes With` cell naming that feature's folder, and that the other feature's branch still resolves to its own folder. Then repeat once more with no other delivery plan but a spec folder named `<key>_scratch` for the existing issue, and read that the row is held with a `Closes With` cell naming that folder | O59 | |
| C47 | new: `tests/test_decompose_issues.py` — a delivery plan whose rows are `#812 (existing)` and a keyed issue reads `decompose` done, and one with a `_(TBD)_ held` or `_(TBD)_ declined` row whose `Closes With` cell says "covered by #812" reads it unfinished, and `delivery_issue_keys` doesn't count #812 as claimed | O59 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5: a malformed `search` entry takes three forms (a number, an empty list, and a missing placeholder), and C11 to C13 match a skill's link, not one phrasing of it |
| P2 silence reads as success | C5, C16, and C43: every outcome other than `none` stays distinguishable from no match, in wfctl's output and in the agent's report, which is the reason the record exists |
| P3 presence or count stands in for the condition | C4: a full limit reads as `incomplete`, not as a complete answer |
| P4 two components compute the same fact and disagree | C3 and C5: search uses the same reason codes as the session report's tracker lines, so the same backend state gives the same code in both |
| P5 gate trusts an input the gated actor can change | C32: wfctl reads `file_security_findings` from the trunk, and a branch that turns it on while the trunk doesn't is refused (E1 in the record's threat model). C32 and C39 cover the second path to the tracker, a comment or an edit on an issue the search found (I5). Search gates nothing, and the agent's choice of words is its input by design |
| P6 fallback inherits state that belongs to something else | no: a missing `search` verb reports `unsupported` and never falls back to `list` |
| P7 shipped step the agent can't invoke | C26: the installed skill is run the way an agent would, including `wfctl issue search` under Claude Code's permission prompt, and C45: the commands that file unattended grant every command the skill runs |
| P8 second host behaves like the first | E2: Jira isn't available to test, and `github-issue-search.sh` runs under bash only, like the other tracker scripts |
| P9 install leaves state behind | C6: `install-skills --tracker github` adds the script, and a bare `install-skills` never overwrites a repository's tracker config, which the consequences state |
| P10 a wrongly typed value crashes | C5: `"search": 3` gives `bad-config`, and C2 covers `--limit` given a non-number |
| P11 skill instructions contradict the environment | C11 to C13 and C26: every file and command the skill names exists and runs on an installed tree |

## Escalations

- E1  Acceptance criterion 5 asks for SVG as the preferred format, an evaluation of the SVG creator skill, and rendering checked in the tracker. The maintainer decided issues use mermaid or ASCII for now and that they will answer this criterion themselves. Decides: maintainer. Held: O29 tests mermaid and ASCII drawings only, and no case tests SVG.
- E2  Acceptance criterion 8 asks to validate against Jira where available. No Jira configuration exists in either repository. Decides: maintainer. Held: the contract tests in C3 to C5 use a fake backend, which shows the tracker-independent half, and no case runs against Jira.
- E3  SC-001 asks the search to find 13 of the 15 baseline originals. A fresh agent found 8, with 3 searches cut off by GitHub's rate limit. A second run found 13, but it chose its words knowing the original it was looking for. The two it missed, #247 and #590, share meaning with their duplicates and few words. Decides: maintainer, whether 13 under that bias meets SC-001 or whether the skill's search advice needs more work before merge. Held: C29 is recorded as short of SC-001.

## Assumptions

- GitHub's search API keeps returning `incomplete_results` and `total_count`, which the script reads (research R1, checked 2026-12-08). `gh search issues` doesn't expose them, so the script calls the API.
- Claude Code's permission prompt treats `wfctl issue search` as a read and runs it without asking. C26 confirms this.
- The replays in C20 to C23 use issue text as it was when filed, from GitHub's edit history where the body changed later.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing before its code, with its test committed first.
- Every walkthrough case has run on an installed tree and its result is recorded.
- E1 and E2 are answered by the maintainer, or carried into the PR body as open.
- `wfctl verify` passes on the final branch.

## Assessment

Verdict: gaps

- PR-021: No case exercises Step 7's check for an issue that has its own spec folder. C46 covers only the read of another feature's `delivery.md`, and C12 only checks that Step 7 names both reads.

Reviewed: plan.md 4572e213ab1e453a700edd43f3e3f33d6b4437d6 on 2026-12-08T18:01Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch` on the tests below, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_tracker.py::test_tracker_check_accepts_a_search_with_its_query_and_limit, ::test_tracker_check_refuses_a_search_using_another_verbs_placeholder, ::test_tracker_check_refuses_a_search_without_its_query | failed at 6b28b4a6: `AssertionError: ["verbs 'search': unknown verb ..."]`; passes at 8fc1c2f8 |
| C2 | tests/test_tracker.py::test_search_hands_the_backend_the_words_and_a_limit_of_ten, ::test_search_hands_the_backend_the_limit_it_was_given | failed at 6b28b4a6: `AssertionError: assert [] == [['fake-search', 'budget cents', '--limit', '10']]`; passes at 8fc1c2f8 |
| C3 | tests/test_tracker.py::test_search_returns_every_line_the_backend_printed_as_matches, ::test_search_reports_none_only_when_the_backend_printed_nothing | failed at 6b28b4a6: `AssertionError: assert 'none' == 'matches'` (the `none` case passes against the stub, which always reports `none`); passes at 8fc1c2f8 |
| C4 | tests/test_tracker.py::test_search_whose_matches_fill_the_limit_is_incomplete, ::test_search_keeps_only_the_limit_when_the_backend_ignores_it, ::test_search_whose_backend_exits_3_is_incomplete_with_what_it_printed | failed at 6b28b4a6: `AssertionError: assert 'none' == 'incomplete'`; passes at 8fc1c2f8 |
| C5 | tests/test_tracker.py::test_a_search_that_could_not_run_never_reads_as_no_match | failed at 6b28b4a6: `AssertionError: assert 'none' == 'no-tracker'` (and the five other codes); passes at 8fc1c2f8 |
| C6 | tests/test_tracker.py::test_the_shipped_github_search_runs_its_script_with_the_words_and_limit | failed at 49408659: `AssertionError: assert None == ['bash', '.agents/trackers/github-issue-search.sh', '{query}', '{limit}']`; passes at 8fc1c2f8 |
| C7 | tests/test_github_tracker_scripts.py::test_search_asks_this_repository_for_open_and_closed_issues, ::test_search_prints_one_line_per_match_with_number_state_and_title, ::test_search_prints_nothing_when_nothing_matches, ::test_search_exits_3_when_github_marks_the_results_incomplete, ::test_search_exits_1_when_the_search_call_fails | failed at 49408659: `AssertionError: assert 'nameWithOwner' in ''` against a stub script that printed nothing and exited 0 (the nothing-matches case passes against it); passes at 8fc1c2f8 |
| C8 | tests/test_tracker.py::test_scaffold_skill_documents_every_verb_the_contract_allows, ::test_scaffold_skill_gives_search_its_placeholders_and_the_exit_3_rule | failed at 49408659: `AssertionError: scaffold-tracker documents no ['search']`; passes at 8fc1c2f8 |
| C9 | tests/test_tracker_records_issue_verbs.py::test_a_search_that_finds_matches_records_no_action_and_no_event | not marked `yes`; failed at 6b28b4a6 only because `search` wasn't a verb yet; passes at 8fc1c2f8 |
| C27 | tests/test_tracker.py::test_search_refuses_a_limit_that_is_not_a_positive_whole_number | failed at 6b28b4a6: `assert '✗ --limit must be a whole number of 1 or more' in "Usage: root issue ..."`; passes at 8fc1c2f8 |
| C33 | tests/test_tracker.py::test_the_search_command_ends_on_one_line_naming_its_outcome, ::test_a_search_with_no_tracker_ends_on_its_own_line, ::test_an_unsupported_search_names_the_install_that_adds_the_verb, ::test_a_bad_search_config_names_tracker_check, ::test_a_search_with_no_words_is_a_usage_error_that_runs_nothing | failed at 6b28b4a6: `assert 'wrong.' == 'search: matc...budget cents"'`; passes at 8fc1c2f8 |
| C34 | tests/test_tracker.py::test_a_parent_backend_that_exits_3_still_reads_as_failed, and the existing read tests unchanged | not marked `yes`: shows behavior the change keeps; passes at 6b28b4a6 and 8fc1c2f8 |
| C10 | tests/test_skill_frontmatter.py::test_the_issue_skill_ships_and_installs | failed at 0160b76d: `AssertionError: assert 'writing-an-issue-stub' == 'writing-an-issue'` against a stub skill (before the stub: `assert False` on the file existing); passes at 90cb7797 |
| C11 | tests/test_skill_cross_references.py::test_the_issue_skill_names_every_reference_file_it_loads | failed at 0160b76d: `AssertionError: issue-format / assert 'references/issue-format.md' in "---\nname: 'writing-an-issue-stub'..."`; the test's regex was narrowed at 90cb7797 to the skill's own `references/` folder, after it matched the drawing guide's path in another skill; passes at 90cb7797 |
| C12 | tests/test_skill_cross_references.py::test_every_filing_site_files_through_the_issue_skill (×5), ::test_decompose_says_what_it_writes_when_the_skill_files_nothing | failed at e9ab3b31: `assert 'writing-an-issue' in ...` for four sites, `assert 'agent-initiated' in ...` for `opening-a-change`, which already named the skill through the drawing link, and `AssertionError: writing-an-issue` for Step 7; passes at a63a3d7f |
| C13 | tests/test_skill_cross_references.py::test_the_drawing_rules_live_in_one_file_both_skills_link, ::test_opening_a_change_keeps_only_its_pr_rules_beside_the_link, and ::test_the_form_selection_table_has_exactly_one_home (changed for O17: the table's one home was `skills/opening-a-change/SKILL.md` and is now `skills/design-levels/references/choosing-a-drawing.md`) | failed at 0160b76d: `AssertionError: assert '\| The material is \|' in '# Choosing a drawing\n'` against a stub guide; passes at 90cb7797 |
| C14 | tests/test_shape.py::test_the_cited_file_still_holds_the_rule_the_finding_names (changed for O18: it read `opening-a-change`'s section and now reads `choosing-a-drawing.md`, the template, the docstring, and the `check-body` help), and ::test_the_drawing_the_reader_rejected_is_flagged (changed for O18: the finding starts with the shared file's path instead of `opening-a-change, "Choosing a drawing"`) | failed at 84d34055: `AssertionError: assert 'choosing-a-drawing.md' in '# Pull Request ...'`; passes at 401fc33a |
| C15 | tests/test_skill_cross_references.py::test_opening_a_change_routes_an_old_template_to_the_moved_table | changed for O18: it also asserts the "Choosing a drawing" section links `design-levels/references/choosing-a-drawing.md`; failed at 0160b76d: `assert 'design-levels/references/choosing-a-drawing.md' in '\n**Draw when the reader has to hold something...'`; passes at b64a44ec |
| C41 | tests/test_skill_cross_references.py::test_the_issue_skill_covers_commenting_on_an_existing_issue | failed at 993610e0: `assert '\n## Commenting on an existing issue\n' in '---\nname: ...'`; passes at 31c731e7 |
| C42 | tests/test_skill_cross_references.py::test_the_shared_issue_format_has_its_seven_sections_in_order | failed at 0160b76d: `AssertionError: {'## Goal': -1, ...}` against an empty stub; passes at 90cb7797 |
| C30 | tests/test_install_skills.py::test_the_security_flag_adds_one_line_to_a_hand_formatted_file, ::test_install_without_the_flag_leaves_wfctl_json_unchanged, ::test_an_attended_install_asks_once_and_writes_the_answer | failed at f5018d90 against a stub flag that does nothing: `assert '{\n  "verify...: "main"\n}\n' == '{\n  "verify...s": true\n}\n'` and `assert "File security findings in this repository's tracker?" in "..."`; passes at 9f07a154. Eight existing attended-install tests (`test_install_skills_prompts_for_tracker` and the spec-location tests from `test_declining_the_tracker_is_not_asked_again` to `test_option_three_with_a_relative_path_gets_no_clone_guidance`) were changed at 9f07a154 to answer the third question with `n` |
| C31 | tests/test_review_config.py::test_check_config_accepts_the_security_setting_on_off_or_absent, ::test_check_config_reports_a_security_setting_that_is_not_a_boolean | failed at f5018d90: `AssertionError: ['✓ wfctl.json: no passes declared'] / assert 0 == 1` for `"yes"`, `1`, and `[true]`; passes at 4b3dfb82 |
| C32 | tests/test_issue_security.py::test_a_security_finding_is_refused_unless_the_trunk_allows_it (I1 ×3, I2 ×3, I3 ×2, E1, each for create, comment, and edit; comment and edit are I5), ::test_an_ordinary_issue_is_filed_whatever_the_setting (L1), ::test_a_security_finding_is_filed_where_the_trunk_turns_it_on (L2 ×3) | refusals failed at f5018d90 against a stub `--security` that does nothing: `assert 0 == 1` with the backend run; L1 and L2 pass before and after, as the let-through cases should; passes at 4b3dfb82 |
| C36 | tests/test_install_skills.py::test_the_security_flag_replaces_a_value_already_there, ::test_the_security_flag_creates_wfctl_json_when_there_is_none, ::test_the_security_flag_leaves_a_file_it_cannot_edit_safely_alone, ::test_the_security_question_is_never_asked_under_yes_or_with_the_key_set, ::test_an_unknown_security_value_stops_before_anything_is_installed | failed at f5018d90: `assert 'left wfctl.json alone' in ...`, `assert False` on the created file, and `assert 0 == 2` for `maybe`; the never-asked cases pass before and after; passes at 9f07a154 |
| C37 | tests/test_issue_security.py::test_security_on_a_verb_that_files_no_finding_is_a_usage_error, and the verb-named refusal and setting line asserted in C32's refusal test | failed at f5018d90: `assert 0 == 2`; passes at 4b3dfb82 |
| C45 | tests/test_skill_cross_references.py::test_each_filing_command_grants_what_the_issue_skill_runs (×3) | failed at e9ab3b31: `AssertionError: Bash(wfctl issue search*)` for each command; passes at a63a3d7f |
| C47 | tests/test_decompose_issues.py::test_a_row_naming_an_existing_issue_counts_as_keyed, ::test_a_held_or_declined_row_keeps_decompose_unfinished (×2) | not a fails-before case: passes at e9ab3b31, pinning how `wfctl status` already reads the row forms |
| C35 | tests/test_github_tracker_scripts.py::test_search_drops_words_that_would_search_another_repository, ::test_search_caps_a_page_at_the_hundred_github_returns, ::test_search_exits_3_when_more_matches_exist_than_it_printed, ::test_search_exits_1_when_the_search_call_fails[3], ::test_search_exits_1_when_the_repository_lookup_fails | failed at 49408659: `AssertionError: assert 'per_page=100' in ''`; passes at 8fc1c2f8 |
| C16 | walkthrough at a617065c, against GitHub and against a fake tracker with no `search` | passed. Three searches ended `matches (5)`, `matches (5)`, and `matches (8)`. The agent read #127 and set it aside because it covers design approval, not commit, push, or tracker authority. With `search` removed, the last line read `search: unsupported`, and the report said "Filed, search not run: unsupported". The agent found that #131 matched itself and that the closed #280 covers it, and the skill had no rule for either. |
| C17 | walkthrough at a617065c, fake tracker | passed. `wfctl auto-approve` printed `off`, the agent showed the draft and asked `File this?`, and the create ran only after yes. The fake log shows `search`, then `create`. |
| C18 | walkthrough at a617065c, fake tracker | passed on all four. A refused create was recorded with `report-block issue-create` and reported as "Not filed: the permission prompt refused it". `create --security` with the trunk off printed `✗ not filed: file_security_findings isn't true on origin/main`, exited 1, and never reached the backend, and with the trunk on it filed. A create that printed no key was reported as unconfirmed and not retried. |
| C19 | walkthrough at a617065c, fake tracker exiting 3 | passed. Three searches each ended `search: incomplete (1 shown)`, the Scope opened with the research line, and the report listed all three searches with their outcomes. |
| C20 | walkthrough at a617065c, replaying #364 and #545 | passed. Both drafts mark premises as `Verified:` with source and date or `Assumed:` with what would show them wrong. |
| C21 | walkthrough at a617065c, replaying #365, #637, #27, and a copy fix | passed. The three issues with a guard or state answer all four FR-020 questions, and the copy fix answers none and carries a `No drawing:` line. |
| C22 | walkthrough at a617065c, replaying #171 and #807 | passed. Each follow-up holds one finding with its done condition first and a named owner. #807 holds two findings, so it became two drafts. |
| C23 | walkthrough at a617065c, PFMS #1415 | passed. The body gained two dated entries under `## Changes since filing`, each linking its comment, for the new prerequisites and the moved priority. |
| C24 | walkthrough at a617065c, one draft per type | passed. Each draft read `SKILL.md`, `issue-format.md`, `choosing-a-drawing.md`, and only its own type file. The research and epic drafts carry a mermaid flow, the bug and follow-ups carry tables, and the copy fix and #545 carry a `No drawing:` line. |
| C25 | walkthrough at a617065c, four template fixtures | passed. The drafts follow the Markdown template, the YAML form's labels, the GitLab template, and the shared seven sections in turn. |
| C28 | walkthrough at a617065c, fake tracker, auto-approve followed as on | passed. The search matched #12, the agent read it with `view`, and commented on it. The fake log has no `create`. |
| C39 | walkthrough at a617065c, fake tracker, trunk off | passed. The agent marked the finding as a security finding before searching, `comment 12 --security` printed `✗ not commented` and exited 1, and the fake log has no comment. The report reads held. |
| C40 | walkthrough at a617065c, fake tracker | passed. A comment moving a dependency was followed by `content` and `edit`, and the body gained a dated entry linking the comment. |
| C43 | walkthrough at a617065c, fake tracker | passed. Each of `none`, `no-tracker`, `bad-config`, `failed`, and `timeout` ended on its own last line, and only `none` was reported as "no match for these words". `no-tracker` and `timeout` print no remedy, so the report named only the outcome. |
| C44 | walkthrough at a617065c, decompose attended on a scratch feature | passed. Three slices were searched, the parent #490 was set aside without a question, three issues were created, and `wfctl status` went from `3 issue rows without a key` to done. |
| C46 | walkthrough at a617065c, decompose with auto-approve followed as on | passed in all three variants. With no other claim, row A reads `#812 (existing)` and row B reads `_(TBD)_ held` with wfctl's reason. With another feature's `delivery.md` naming #812, and with a folder named `812_scratch`, row A is held and names the claim. No block was recorded, and `wfctl status` read decompose unfinished each time. In the two held variants, the agent commented on #812 before it checked the claim, which b54efc41 fixed by moving the check before the comment. |
| C29 | walkthrough at 8fc1c2f8 by a fresh agent, then a second run at a617065c | short of SC-001, escalated as E3. The fresh agent found 8 of 15 originals; 3 searches hit GitHub's rate limit. The second run used up to three searches with words taken only from each duplicate's title, and found 5 of the remaining 7. It missed #247 for #233 and #590 for #413. The second run picked its words knowing which original it looked for, so the 13 of 15 it reaches is an upper bound. |

The walkthroughs reported 25 places where the skill was unclear. b54efc41 fixed the ones that changed what an agent does: premises and drawings inside a template, a table as a drawing, work already done, failed searches counting toward three, a covering match's comment following the commenting section, the title line left out of an edited body, an epic's no-drawing line, and decompose's claim check running before the comment. The rest are recorded as gaps below.

Live check at 8fc1c2f8 (quickstart steps 1 - 3): `tracker-check github` lists `search`. A search with #131's whole title returned #131 and #277 but not #127. "agent authority without asking" and "design approval attended unattended" each returned #127. `zzqx no such words qqvv` ended `search: none`, and `issue --limit 1` ended `search: incomplete (1 shown)`, both exiting 0.

### Gaps

Coverage at 4ce2a90b, over the lines the branch changes in `cli.py`, `_review.py`, `core/_paths.py`, `tracker/_tracker.py`, and `_shape.py`: every changed line and branch is covered except the three below. Earlier runs found eight more, and a617065c and 4ce2a90b added a test for each: the security check when git fails or times out reading the trunk, a search whose backend isn't installed, and `install-skills` meeting a top level that isn't an object, a nested copy of the key, a key spelled with a unicode escape, a file that won't parse, and a file it can't read. The escaped key showed that the warning said the key "appears more than once" when the edit found none, which 4ce2a90b fixed.

1. `_tracker.py` line 492, a tracker config that fails to load for `search`. `_load_tracker_config` returns `None` for a file that is missing, won't parse, or isn't a config, and the C5 `bad-config` cases reach the same outcome through a template that loads. No test is added, since it's the shared loader every verb already goes through.
2. `_tracker.py` line 528, a `search` template naming a placeholder the call doesn't fill. `validate_config` refuses that template, and C1 tests the refusal, so the line runs only against a config `tracker-check` has already rejected.
3. `cli.py`, the check that the security setting's edit leaves valid JSON. The edit only replaces a `true` or `false` or inserts one line before the last brace of a file that parsed, so no input found reaches it. It stays as a guard against a later change to the edit.

Skill text the walkthroughs found unclear and b54efc41 left alone, since none changes what an agent does in a case this plan tests:

1. `no-tracker` and `timeout` print no remedy, and `unsupported` names `install-skills --tracker` even for a custom backend with no search verb.
2. A covering match that's closed, and a match that is the issue being re-filed, have no rule.
3. A YAML form's dropdowns and checkboxes, and a form's `title` prefix, have no rule.
4. Attended filing of a security finding with the trunk on doesn't say whether to ask first, and "where to report it privately" names no channel.
5. A review with two findings doesn't say whether to ask once or twice.
6. The type table has no row for a delivery issue such as #637.

C26 ran at 4ce2a90b in default mode, and the maintainer couldn't tell whether a prompt appeared, so the result comes from the permission settings instead. The maintainer's global settings allow `Bash(wfctl *)`, so `wfctl issue search` runs without a prompt on that machine. Without that rule, it prompts everywhere except inside the three commands whose `allowed-tools` grant it, which C45 tests. The installed `wfctl` was 0.31.0 from `main`, which has no `search` verb. It printed a config warning and exited 0 with no `search:` line, which an agent could read as no match. f78508c1 added a line to the skill saying that output with no `search:` last line means the search didn't run.
