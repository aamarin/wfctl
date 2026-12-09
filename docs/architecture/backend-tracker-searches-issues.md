---
status: accepted
diagram: data-flow
governs: trackers, design-method
---

# The tracker backend searches issues, and wfctl reports the outcome

## Decision

The tracker config has a `search` verb, and `wfctl issue search "<words>" --limit <n>` runs it, with a default limit of 10. The backend runs the search in its tracker's own syntax, usually through a script, and prints one line per matching issue, or nothing. wfctl runs the backend and reports how the search ended, either with the matches or with a reason code. The `writing-an-issue` skill picks the search words and decides whether a match is a duplicate. No outcome proves that no duplicate exists, and that includes a search that found nothing.

## Boundary

![The backend searches, wfctl reports how the search ended, and the skill decides whether a match is a duplicate.](drawings/backend-tracker-searches-issues-data-flow.svg)

The red edge is the claim nobody makes. wfctl reports that the search found nothing for these words, and the skill never turns that into "no duplicate exists".

## Context

Before an agent files an issue, it should check whether an open or closed issue already covers the work. In the #1057 baseline, 15 of 740 issues were duplicates. In all 15, the original was open and could have been found when the duplicate was filed (`scans/1057-evaluation.md`, finding 6).

Currently, an agent can't search through wfctl. The tracker config has no search verb, and `wfctl issue list` returns at most 20 open issues assigned to the current user. When a backend leaves a verb out, `wfctl issue` prints a notice and exits 0. This means a skill reading the output could mistake a search that never ran for one that found nothing.

Each tracker searches differently:

- GitHub: `gh search issues`, with qualifiers such as `repo:` and `state:`. GitHub's search API also marks its results incomplete when its own query times out.
- Jira: a JQL query, such as `project = PFMS AND text ~ "budget cents"`.

The maintainer wants as much of the deterministic behavior as possible in code, while keeping wfctl independent of any one tracker and letting each repository customize its backend. The business-engineering method, the issue format, the drawings, and the judgment about duplicates stay in the skill.

## Direct baseline

Add no verb. The skill tells the agent to search with the tracker's own client, for example `gh search issues "<words>" --repo <owner>/<repo> --state all --limit 10`. This needs no code changes. However, it has three problems:

1. The skill names one tracker's commands, so a repository on Jira gets instructions it can't follow.
2. The agent writes the command from prose each time. Whether it searches closed issues, which repository it searches, and how many results it reads can change from one run to the next.
3. The agent has to recognize a failure from each client's own error output, so a failed search can read as an empty one.

That's why the decision moves the search into a backend operation that runs the same way every time.

## Owns truth

The backend finds which issues in its tracker match the words. wfctl can't do this, because matching takes the tracker's query syntax and API, and wfctl never reads a tracker's vocabulary (`tracker-reads-report-failure.md`). The skill can't either, since it has to work the same way on every tracker. A repository can point `search` at its own script in its tracker config. That config is gitignored today, so the change reaches only the checkout where it was made, and #1069 tracks giving it a committed home.

wfctl reports how the search ended, using the same codes as the session report's tracker lines, plus `incomplete`:

| Code | Meaning |
| --- | --- |
| matches | The search ran, and wfctl prints each match as the backend gave it. |
| `none` | The search ran and matched nothing for these words. |
| `incomplete` | The search ran, but it may have missed matches. Either the matches filled the limit, or the backend exited with status 3 because its tracker reported partial results. |
| `unsupported` | The backend has no `search` verb, for example because its config predates it. |
| `no-tracker` | The repository has no tracker configured. |
| `bad-config` | The tracker config can't be read, or its `search` entry is malformed. |
| `failed` | The backend exited with any other non-zero status. |
| `timeout` | The backend gave no answer within 15 seconds. |

The backend can't report these itself in four cases:

1. A backend that isn't configured, or has no `search` verb, never runs.
2. A backend that crashed or hung can't report its own failure.
3. A backend whose config leaves out the `{limit}` placeholder doesn't know the limit, so only wfctl can tell that the matches filled it.
4. Only the backend knows its tracker returned partial results. That's why it signals them with exit status 3, and wfctl turns the status into `incomplete`.

The skill decides whether a match is a duplicate, and it picks new words when the first search finds nothing useful. Neither wfctl nor the backend can do this, because it means reading each match against the business context of the issue being drafted. The skill also never reports `none` as proof that no duplicate exists. It says that the search found nothing for these words.

## Considered

- **The skill tells the agent to run the tracker's client directly.** This is the direct baseline. We didn't choose it because the behavior that should be the same every time, such as which repository and which states are searched, how many results come back, and how a failure looks, would live in prose that the agent reinterprets on each run. A script behind the verb does those things the same way every time, and each repository can still replace the script with its own, once #1069 gives that replacement a committed home.
- **An optional query on `list`.** A backend that ignores the query would return the current user's open issues, and the agent would read them as search results. One verb with two meanings also makes every existing `list` entry ambiguous.
- **wfctl fetches every issue and matches the words itself.** wfctl would have to parse each tracker's output, which `tracker-reads-report-failure.md` rules out. Fetching 740 or more issues for every draft is also slow.
- **Search reports a missing verb the way the other `wfctl issue` verbs do, with a notice and exit 0.** This is simpler, but a skill reading the output can't tell a search that never ran from one that found nothing.

## Consequences

- The verb contract gains `search`, taking the `{query}` and `{limit}` placeholders. The GitHub config runs a new `github-issue-search.sh`, and the `scaffold-tracker` skill's verb table lists `search` and tells a backend author to pass `{limit}` through.
- A GitHub repository gets the verb when it upgrades wfctl, since the GitHub backend runs from wfctl's own package (`github-backend-is-built-in.md`). A repository with its own backend reports `unsupported` until its author adds the verb, and the skill says so in its report instead of skipping the check.
- A search is a read, so wfctl doesn't log it as an action.

## Log

- 2026-12-08  proposed    — #1057: the issue skill searches before filing, since the baseline found every duplicate could have been found
- 2026-12-09  accepted    — approved at the permission prompt · drawing drawings/backend-tracker-searches-issues-data-flow.svg sha256:592b4c062fb8
- 2026-12-09  amended     — #1057 merge of #266: a GitHub repository gets `search` by upgrading wfctl, since the backend now runs from wfctl's package; only a repository's own backend can lack the verb
- 2026-12-09  accepted    — approved at the permission prompt · drawing drawings/backend-tracker-searches-issues-data-flow.svg sha256:592b4c062fb8
