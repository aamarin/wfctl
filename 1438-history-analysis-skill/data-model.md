# Data model: History analysis skill

One run's data lives in one private folder that the developer names. The analysis skill stays in the clone, and nothing from a run is written there. Only the developer can read it.

```text
<private folder>/
├── sources.toml          the developer writes this
├── to-send.txt           what prepare listed
├── prepared/             the only folder the agent is told to read
│   ├── analysis-skill/   the analysis skill, copied in
│   ├── changes/          one file for each approved change
│   ├── reviews/          approved reviews from exports
│   └── work/             the agent's notes, candidates.json, and stopped.md
├── agent/                the agent's own sessions and temporary files
├── decisions.json        answers, approvals, rejections, and limits
├── report.md
├── SKILL.md              the personalized skill, confirmed rules only
├── SKILL.new.md          written instead if the developer edited SKILL.md
├── set-aside/            withdrawn material until its storage time ends
└── removals.json         what was removed, and what couldn't be
```

## Source

| Field | Meaning |
| --- | --- |
| `id` | A short name, such as `ledger` |
| `location` | A full path. A relative path is refused |
| `kind` | `git`, `github-export`, or `gerrit-export` |
| `side` | `personal` or `professional` |
| `access`, `model_analysis`, `storage`, `publication` | Each is empty until granted. `model_analysis` names the model, and `storage` holds an end date |
| `shared` | The folders that are the developer's to share |
| `others` | Folders the developer says belong to someone else, with the owner |
| `cleared` | Changes or files the developer read and cleared by name |
| `ai_since` | The date they started using AI on this project, or `never`. Empty means unknown |

A professional source also needs the owner's answers and an approval for each run, as step 1 of #1371's procedure says. Without them, it isn't read.

## Part reference

Every item below carries `came_from`, a list of `{source, part, change}`. An item with an empty list is refused. A part is a folder in `shared` or `others`, or a single file the developer or the agent named later.

## Candidate, written by the agent

| Field | Meaning |
| --- | --- |
| `id` | `r1`, `r2`, and so on. Never reused |
| `type` | `pattern` or `reasoning` |
| `kinds` | One or more of `naming`, `domain-modeling`, `decomposition`, `responsibility`, `state`, `error-handling`, `tests` |
| `action`, `applies_when`, `except_when` | The rule |
| `supports`, `against` | Choices, each with a change ID and a quote |
| `other_explanation` | The strongest one |
| `reason` | `{text, said_by, change}`, or `unknown` |

`finish` ignores any field that claims an approval.

## Question, written by the agent

`{id, change, date, choice, alternative, asks, deferred}`. It never becomes a rule by itself.

## Decision, in `decisions.json`

| Field | Meaning |
| --- | --- |
| `about` | A choice, a candidate, or a question |
| `answer` | `yes`, `no`, `unknown`, `accepted`, `narrowed`, `rejected`, or `deferred` |
| `words` | What the developer said. This is content, so a removal can delete it |
| `rests_on` | `memory`, or the parts that prompted it |
| `date` | When they said it |
| `approved` | Set only by `finish`, after `save` |

A limit is `{choice, kind, source, date}`, and holds no content.

## Rule, in `SKILL.md`

```markdown
<!-- rule r3 · kinds: error-handling · side: personal -->
### When a lookup by key finds nothing, raise an error named for the missing thing

- Applies when: …
- Except when: …
- Reason: "…" (your words, 2027-01-04), or "not recorded"
- Example: …
- Approved: 2027-01-04 · Evidence: r3 in the private report
<!-- end r3 -->
```

The file opens with an ID line for finding copies, and with the line that project rules and checks come first.

## States

**A candidate**: proposed → accepted, narrowed, rejected, or deferred. An accepted or narrowed one becomes a rule at `save`.

**A rule after a loss**: in `SKILL.md` → out. With three or more choices left, it's a candidate again and needs new approval. With fewer, it's a question.

**Material after a loss**: in use → deleted, or in use → set aside → deleted when storage ends.

**The folder**: ready → stopped, when `stopped.md` appears or a removal is unfinished → ready, when `remove` finishes. While it's stopped, `prepare` and `finish` refuse to run.
