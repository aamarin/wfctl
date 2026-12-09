# Contract: skill files and cross-references

These are the files the feature ships under `wfctl/agents/`, and the links between them that `tests/test_skill_cross_references.py` checks.

## New files

```
wfctl/agents/skills/writing-an-issue/
├── SKILL.md                    flow, six states, when to ask before filing,
│                               commenting on an existing issue (FR-024)
└── references/
    ├── issue-format.md         the shared format
    ├── bug.md
    ├── enhancement.md
    ├── research.md
    ├── epic.md
    └── follow-up.md
wfctl/agents/skills/design-levels/references/choosing-a-drawing.md
wfctl/agents/trackers/github-issue-search.sh
```

`SKILL.md` has `name: 'writing-an-issue'` and a description that triggers on filing, opening, or raising an issue, on a follow-up, a finding to file, or an idea to log, and on posting a comment that changes an existing issue's scope, premise, priority, or dependencies. It names each reference file and when to read it, links `choosing-a-drawing.md`, and stays under 200 lines.

The FR-024 rule lives in `SKILL.md`, in a section on commenting on an existing issue, because it applies to the duplicate step's comment and to a comment posted from anywhere else. The section decides whether the comment carries a security finding before it posts anything, since a comment from `end-session` or another skill doesn't pass through the filing flow where that decision otherwise happens. If it does carry one, the section passes `--security` on the comment and on the edit both. The section also says to add a dated `## Changes since filing` entry in the same step as a comment that changes the issue's direction, linking the comment. The description's comment trigger is what loads it when another skill, or the agent on its own, posts such a comment.

## Changed files

| File | Change |
| --- | --- |
| `wfctl/agents/trackers/github.json` | adds the `search` verb |
| `wfctl/agents/skills/scaffold-tracker/SKILL.md` | adds `search` to the verb table, with `{query}` required, `{limit}` passed through, and exit 3 for partial results |
| `wfctl/agents/commands/speckit.analyze.md` | the filing rule points at `writing-an-issue` as agent-initiated, and `allowed-tools` gains the grants in research R9 |
| `wfctl/agents/commands/speckit.decompose.md` | `allowed-tools` gains the grants in research R9 |
| `wfctl/agents/commands/end-session.md` | `allowed-tools` gains the grants in research R9 |
| `wfctl/agents/skills/speckit-delivery-plan/SKILL.md` | Step 7 runs `writing-an-issue` for each issue as user-requested, since Step 6 asked the user to approve the delivery plan. It tells the skill which issues are the feature's parent and the plan's other issues, so a search that returns one of them isn't read as a duplicate (research R8). Step 7 also says what goes in the `Issue` cell when the skill files nothing, as research R8 lists, so `decompose` reads finished only when every slice has an issue. Grouping stays here |
| `wfctl/agents/skills/speckit-delivery-plan/references/issue-grouping-patterns.md` | "Issue Body Quality Rules" becomes a pointer to `issue-format.md` plus the Entry Points and Estimate sections |
| `wfctl/agents/skills/end-session/SKILL.md` | the filing step points at `writing-an-issue` as agent-initiated, and the comment step points at its section on commenting on an existing issue |
| `wfctl/agents/skills/fanning-out-code-review/SKILL.md` | the follow-up filing step points at `writing-an-issue` as agent-initiated. If the skill judges a finding to be a security finding, even one no review group labeled, the step stops and asks the user, as the round cap's rule says, so this step never passes `--security` |
| `wfctl/agents/skills/opening-a-change/SKILL.md` | the round-cap filing points at `writing-an-issue`; "Choosing a drawing" keeps only its PR-only rules and links `choosing-a-drawing.md` |
| `wfctl/_shape.py` | the docstring and the finding text cite `choosing-a-drawing.md` |
| `wfctl/cli.py` | the `check-body` help text cites `choosing-a-drawing.md` |
| `wfctl/agents/configs/github/.github/pull_request_template.md` | the drawing comment cites `choosing-a-drawing.md` |

The round cap keeps its own rule that it never files a security finding. Its pointer to `writing-an-issue` covers the other findings it files.

## Cross-references the tests check

1. Every reference file `writing-an-issue/SKILL.md` names exists.
2. Each of the five filing sites names `writing-an-issue`, and none still carries its own list of body sections.
3. `opening-a-change` and `writing-an-issue` both link `choosing-a-drawing.md`.
4. The rule `_shape.py` quotes in its finding text appears in `choosing-a-drawing.md`.
5. The `scaffold-tracker` verb table and `ALLOWED` in `wfctl/tracker/_tracker.py` list the same verbs and placeholders.
6. `speckit.analyze.md`, `speckit.decompose.md`, and `end-session.md` each grant the commands research R9 lists, and none grants `Bash(wfctl auto-approve*)`.
