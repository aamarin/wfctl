# Contract: the `search` verb

This is what a tracker backend has to do for `wfctl issue search` to work. The `scaffold-tracker` skill's verb table carries the same contract for a backend author.

## In the tracker config

```json
"search": ["bash", ".agents/trackers/github-issue-search.sh", "{query}", "{limit}"]
```

1. `{query}` is required. It's the words the agent searched for, passed as one argument.
2. `{limit}` is optional, and a backend should pass it through. wfctl always fills it with a whole number of 1 or more.
3. `{me}` is allowed, as for every verb.

## What the backend prints and returns

| Situation | stdout | Exit |
| --- | --- | --- |
| Matches found, and the backend has them all up to the limit | one line per match, best match first | 0 |
| Nothing matched | nothing | 0 |
| The tracker reported partial results, or more matches exist than were printed | the matches it has | 3 |
| Anything else went wrong | anything; wfctl ignores it | any other non-zero |

Each line names one issue in the backend's own words. wfctl doesn't parse it. A backend should put the issue's key first, then its state, then its title, so the agent can read it.

A backend searches open and closed issues, in the current repository or project only.

## The GitHub backend

`wfctl/agents/trackers/github-issue-search.sh <words> <limit>`:

1. Reads the repository with `gh repo view --json nameWithOwner --jq .nameWithOwner`.
2. Drops words starting with `repo:`, `org:`, or `user:`.
3. Calls `gh api search/issues --method GET -f q='<words> repo:<owner/repo> is:issue' -f per_page=<min(limit, 100)>`.
4. Prints `#<number> <state> <title>` per item.
5. Exits 3 when `incomplete_results` is true or `total_count` is larger than the number of lines printed.
6. Exits 1 with `gh`'s stderr when either `gh` call fails.

It needs only the `repo` scope that `gh auth login` grants, and makes no write.
