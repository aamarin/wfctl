# Data model: History analysis skill

Everything from a run is in one private folder, `~/.local/share/history-analysis/`. The analysis skill stays in the clone, and nothing from a run is written there. Only the developer can read the private folder.

```text
~/.local/share/history-analysis/
├── sources.toml          the developer writes this for one run. It moves into run/ when the first copy starts
├── discarded.json        the date and kind of reason for each discarded run, and whether anything was sent
├── run/                  temporary, and deleted when the run ends
│   ├── sources.toml      the list and answers for this run
│   ├── state.json        process IDs and start times
│   ├── copies/           each project at a fixed commit
│   ├── prepared/         the only folder the agent is told to read
│   │   ├── analysis-skill/   the analysis skill, copied in
│   │   ├── changes/          one file for each change
│   │   ├── reviews/          reviews from exports
│   │   └── work/             notes, candidates.json, decisions.json, and stopped.md (the stop note)
│   ├── agent/            the agent's own sessions and temporary files
│   └── result/           the two files below, until everything else in run/ is deleted
└── result/
    ├── report.md
    └── SKILL.md          the personalized skill, confirmed rules only
```

If there's no `sources.toml`, `analyze` writes a blank one. Every run needs a new one, since answers don't carry over. It has two settings for the whole run: `agent`, the command that starts the agent, and `my_emails`, the developer's own author addresses.

## Source

| Field | Meaning |
| --- | --- |
| `id` | A short name, such as `ledger` |
| `location` | A full path to a Git repository. A relative path is refused |
| `exports` | GitHub files with this project's pull requests and reviews, if any. Gerrit files are accepted only in the made-up example |
| `owner` | `me`, or the project is refused |
| `visibility` | `public` or `private` |
| `contributors_agreed` | Addresses of the other contributors who agreed. Needed for a private project |
| `client_material` | Whether it ever held client or employer material. Anything but `no` is refused |
| `access`, `model_analysis`, `storage`, `publication` | Each is empty until granted. `model_analysis` names the model |
| `ai_since` | The date they started using AI on this project, or `never`. Empty means the whole project is an unknown period |
| `include` | `before-ai` unless the developer adds `ai-assisted` or `unknown` |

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

`analyze` ignores any field that claims an approval. The quotes are only for checking, and they're deleted with the run.

## Question, written by the agent

`{id, change, date, choice, alternative, asks, deferred}`. It never becomes a rule by itself.

## Decision, in `decisions.json`

| Field | Meaning |
| --- | --- |
| `about` | A choice, a candidate, or a question |
| `answer` | `yes`, `no`, `unknown`, `accepted`, `narrowed`, `rejected`, or `deferred` |
| `words` | What the developer said |
| `date` | When they said it |

Approvals aren't in this file, since the agent can write to it. `analyze` holds them in memory after `save`.

A limit is `{choice, kind, source, date}`, and holds no content.

## Candidate, in `report.md`

```markdown
### r3 · accepted · changes: ledger 57c1fe3, ledger 9a0b2d4, atlas 1c22e07
```

Each candidate has the project, commit IDs, and dates, the period of each choice, the choice in plain words, the evidence against it, and what the developer decided. A question has the same kind of heading. The report also has the counts, the gaps, the limits, the commits that weren't read, the private folder's location, and each discarded run's kind of reason.

## Rule, in `SKILL.md`

```markdown
<!-- rule r3 · kinds: error-handling -->
### When a lookup by key finds nothing, raise an error named for the missing thing

- Applies when: …
- Except when: …
- Reason: "…" (your words, 2027-01-04), or "not recorded"
- Example: …
- Approved: 2027-01-04 · Evidence: r3 in the private report
<!-- end r3 -->
```

The file opens with an ID line for finding copies, and the line that project rules and checks come first. The quoted reason is what the developer said during the run, never a commit message.

## States

**A candidate**: proposed → accepted, narrowed, rejected, or deferred. An accepted or narrowed one becomes a rule at `save`.

**A run**: listed → sent → waiting for `save` → finished, once `result/` is in its final place. Until then, a stop note, an ended permission, a copy that can't be read, Ctrl-C, or a closed terminal takes it to deleted. `back` returns it from waiting to sent.

**A finished run**: kept → deleted, when the developer runs `discard`.

**A crashed run**: `run/` is still there and no process holds the lock → deleted by the next start, before anything else.
