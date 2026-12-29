# Data model: History analysis skill

Everything from a run is in one private folder, `~/.local/share/history-analysis/`. The analysis skill stays in the clone, and nothing from a run is written there. Only the developer can read the private folder.

```text
~/.local/share/history-analysis/
├── lock                  held by the open command. A command takes it before it does anything else
├── sources.toml          the developer writes this for one run. It moves into run/ when the first copy starts
├── discarded.json        the date and kind of reason for each discarded run, and whether anything was sent
├── run/                  temporary, and deleted when the run ends
│   ├── sources.toml      the list and answers for this run
│   ├── copies/           each project, with all of its branches. Deleted before the agent starts
│   ├── example/          the made-up projects, with --example only. Deleted with the copies
│   ├── prepared/         the approved material. The agent can read it and not change it
│   │   ├── analysis-skill/   the analysis skill, copied in
│   │   ├── changes/          one file for each change
│   │   └── reviews/          reviews from exports
│   ├── sent.json         the project names and change IDs that were sent. Deleted last
│   ├── agent.lock        held open for as long as the agent runs
│   ├── work/             choices.json, candidates.json, questions.json, decisions.json, notes, and stopped.txt
│   ├── agent/            the agent's own sessions
│   ├── report/           report.md, until everything else in run/ is deleted
│   └── result/           SKILL.md, until everything else in run/ is deleted
├── report/
│   └── report.md
└── result/
    └── SKILL.md          the personalized skill, approved rules and descriptions only
```

The agent's process can open only `prepared/`, `work/`, `agent/`, and the programs it needs. It can change files only in `work/`, `agent/`, and an empty temporary folder that disappears with it.

If there's no `sources.toml`, `analyze` writes a blank one. Every run needs a new one, since answers don't carry over. It has these settings for the whole run:

| Setting | Meaning |
| --- | --- |
| `agent` | The name of an agent the analysis skill knows, such as `claude`. It's never a command |
| `mine` | The developer's own addresses and accounts |
| `not_people` | Addresses and accounts that belong to a bot, a service, or an AI tool, each marked as one of those |
| `never_write` | Names that neither file may contain, such as a client's |
| `public_ran_short` | `yes` if an earlier run on the public projects found too little. Without it, a list with both public and private projects is refused |

## Known agent, in `_agents.py`

The developer picks an entry by name, so they can't leave out a setting that keeps the sessions in `run/agent/`.

| Field | Meaning |
| --- | --- |
| `name` | What the developer writes in `sources.toml` |
| `program` | The program to start |
| `settings` | Fixed environment settings, including where sessions are saved |
| `first_prompt` | Tells the agent to read `prepared/analysis-skill/SKILL.md` and follow it |
| `extra_files` | Files outside `run/` that the agent needs, read only, each with a reason |
| `session_files` | The pattern a saved session matches. For Claude Code, that's `projects/**/*.jsonl` in its settings folder. Another file there isn't a session |
| `shown_on` | The date, version, and evidence of the approved run on made-up history. While it's empty, only `--example` accepts the agent |

## The list, and what was sent

The list in memory has one entry for each file that would be sent: its project, its change ID, and a fingerprint of its text after names and secrets are replaced. `_prepare.py` writes only those files.

`sent.json` is `[{project, changes: [ID, …]}]`, with no other content. It's written after `send` and before the agent starts. If it's there, something may have been sent. A damaged one still counts as sent.

## Replaced text

| Text | Replaced with | Where |
| --- | --- | --- |
| The name, address, or login of an account in the project | `[developer]`, `[bot]`, `[service]`, or `[AI tool]` | Every text that's sent, as a whole word, in any case |
| A name in `never_write` | `[name removed]` | The same |
| The project's path or remote address | `[location removed]` | The same |
| A likely password or key | `[secret 1 removed]`, numbered | The same, before the list is shown |

Quotes are checked against the text after these replacements. A commit ID isn't flagged as a secret, and it stays.

## Source

| Field | Meaning |
| --- | --- |
| `id` | A short name, such as `ledger` |
| `location` | A full path to a Git repository. A relative path is refused |
| `exports` | GitHub files with this project's pull requests, reviews, comments, and the accounts on its issues. If the project was ever on GitHub, all of them are needed, with the full list of its issue and pull request numbers. Gerrit files are accepted only in the made-up example |
| `owner` | `me`, or the project is refused |
| `visibility` | `public` or `private` |
| `others_wrote` | Whether another person ever wrote anything in it, a comment included. Anything but `no` is refused |
| `client_material` | Whether it ever held client or employer material. Anything but `no` is refused |
| `access`, `model_analysis`, `storage`, `publication` | Each is empty until granted. `model_analysis` names the model |
| `ai_before_2023` | Whether AI helped with any work from before January 1, 2023. Anything but `no` leaves out the project |
| `forks_and_copies` | Other listed projects that are forks or copies of this one. They're left out together |

## Choice, in `choices.json`

The agent writes one entry for each choice, and `_rules.py` turns it into the labels #1371's script needs. **A missing field, or a value that isn't listed, gets the value that stops the choice from counting.**

| Field | Values | If it's missing | Script's label |
| --- | --- | --- | --- |
| `id` | `c1`, `c2`, and so on | The entry is dropped | |
| `problem`, `picked`, `passed_over` | Plain words. `passed_over` is the other version the developer could have used | Unknown in the report | |
| `pieces` | A list, each with `change`, `kind`, `quote`, `disputed`, and `shows_choice` | Doesn't count | `Choice.records` |
| `kind` | `code` or `words` | `words` | `Record.kind` |
| `disputed` | `yes` or `no`, for anything that says someone else wrote the piece | `yes` | `Record.disputed` |
| `shows_choice` | `yes` or `no`. It's `no` if the quote isn't in the change | `no` | `Record.shows_choice` |
| `shaping_conflict` | `yes` or `no`, for anything that disagrees with what the developer says they did | `yes` | `Choice.shaping_conflict` |
| `alternative` | `yes`, `no`, or `unknown` | `unknown` | `Choice.alternative` |
| `constraint` | `none`, `found`, or `unknown`, with what it was | `unknown` | `Choice.constraint`, with `required_by` below |
| `independent` | `yes` or `no` | `no` | `Choice.independent` |

`Choice.constraint` is `none` only if the agent found none and the developer said `nothing` required the choice. If either one names something, it's `found`. For a Python file, the scripts also compare the parsed code before and after. If only the layout changed, the choice doesn't count.

A piece whose code isn't in the project is listed in the report as a gap, and doesn't count.

## Candidate, written by the agent

| Field | Meaning |
| --- | --- |
| `id` | `r1`, `r2`, and so on. Never reused |
| `type` | `pattern`, `reasoning`, or `description`. A `pattern` needs three choices with the script's `coding` result, and a `reasoning` needs three with its `judgment` result. Words alone never support a `pattern` |
| `kinds` | One or more of `naming`, `domain-modeling`, `decomposition`, `responsibility`, `complexity`, `state`, `error-handling`, `tests` |
| `action`, `applies_when`, `except_when` | The rule |
| `supports`, `against` | IDs of choices in `choices.json` |
| `other_explanation` | The strongest one |
| `reason` | `{text, said_by, change}`, or `unknown` |
| `explains` | For a description, the IDs of the rules it explains. It needs at least one |
| `text` | For a description, its wording |

`analyze` ignores any field that claims an approval. The quotes are only for checking, and they're deleted with the run.

## Question, in `questions.json`

`{id, change, date, choice, alternative, asks, deferred}`. It never becomes a rule by itself.

## Decision, in `decisions.json`

| Field | Meaning |
| --- | --- |
| `about` | A choice, a candidate, a question, or a project |
| `answer` | `yes`, `no`, `unknown`, `accepted`, `narrowed`, `rejected`, or `deferred` |
| `words` | What the developer said |
| `wrote` | For each piece of a choice: `wrote_it`, `did_not`, `none`, or `conflicting`. If they claim only part of a commit, also who or what wrote the rest. Only `wrote_it` counts |
| `shaped` | For a choice, one or more of `proposed`, `reasoned`, and `followed`. `followed` alone doesn't count |
| `required_by` | For a choice, what required it, or `nothing` |
| `still_holds` | For a rule: `yes`, `no`, or `not sure`. Only `yes` can be saved |
| `came_from` | For a rule: `me`, `language`, `framework`, `tool`, or `not sure`. `not sure` keeps it in the report |
| `ai_helped` | For a project: `helped` or `not sure`, if the developer or the agent finds early AI help during the run. The project and its forks then count toward nothing, and the run goes on |
| `date` | When they said it |

Approvals aren't in this file, since the agent can write to it. `analyze` holds them in memory after `save`. If `decisions.json` can't be read, nothing in it counts, and `analyze` says so.

## Stop note, in `stopped.txt`

It holds one word, and any stop note deletes the run:

| Word | When |
| --- | --- |
| `private_found` | The content is, or may be, private |
| `out_of_scope_found` | It is, or may be, another person's, a client's, or an employer's |
| `permission_ended` | The developer says a permission ended |
| `deletion_asked` | Someone asked for evidence to be deleted |

An empty note, or one with anything else in it, counts as `private_found`. The command never prints what the file says.

## Candidate, in `report.md`

```markdown
### r3 · accepted · changes: ledger 57c1fe3, ledger 9a0b2d4, atlas 1c22e07
```

Each candidate has the project, commit IDs, and dates, the choice in plain words, the evidence against it, and what the developer decided. A question has the same kind of heading. The report also has the counts, the gaps, the limits, how many changes and projects were left out and why, the private folder's location, and each discarded run's kind of reason. Its last section lists every change that was sent, by project name and ID, with nothing else about it. `discard` reads that section.

## Rule, in `SKILL.md`

```markdown
<!-- rule r3 · kinds: error-handling -->
### When a lookup by key finds nothing, raise an error named for the missing thing

- Applies when: …
- Except when: …
- Reason: "…" (your words, 2027-01-04), or "not recorded"
- Example: …
- Approved: 2027-01-04 · Evidence: r3
<!-- end r3 -->
```

## Description, in `SKILL.md`

```markdown
<!-- description d1 · explains: r3 -->
### How I think about failures

"I'd rather see the program stop with a clear name than guess what went wrong later."

- My own statement, approved: 2027-01-04. The history doesn't prove it
- Explains: r3
<!-- end d1 -->
```

The file opens with an ID line for finding copies, and the line that project rules and checks come first. It says next that old code shows how the developer thinks and isn't a model to copy. The quoted reason is what the developer said during the run, never a commit message. The file doesn't say where the report is.

## States

**A candidate**: proposed → accepted, narrowed, rejected, or deferred. An accepted or narrowed one becomes a rule at `save`, if it still holds. A description is saved only with a rule it explains.

**A run**: listed → sent → waiting for `save` → finished, or listed → finished when the developer types `finish`, once both files are in their final place. `report/` moves first and `result/` last, also when there's no `SKILL.md` in it. Until then, an account that is or may be another person's, a stop note, an ended permission, a copy that can't be read, Ctrl-C, or a closed terminal takes it to deleted. `back` returns it from waiting to sent.

**A finished run**: kept → deleted, when the developer runs `discard`. The reasons are `private_found`, `permission_ended`, `deletion_asked`, `ai_help_found`, `wrongly_counted`, and `no_longer_needed`.

**A crashed run**: `run/` is still there and no process holds `lock` → deleted by the next start, before anything else. It first ends a process that still holds `run/agent.lock` open, and no other program. If `sent.json` is there, it shows the list before it deletes anything. If `run/result/` is there, the run didn't finish, so a report that already moved is deleted too. If it isn't, the finished files don't belong to that run, and they stay.
