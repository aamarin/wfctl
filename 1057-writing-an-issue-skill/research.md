# Research: Writing an issue

Each entry answers one question the spec or the clarify scan left to planning. The facts were checked against the code and against GitHub on 2026-12-08.

## R1. How the GitHub script learns that results are partial

Decision: `github-issue-search.sh` calls GitHub's search API through `gh api search/issues`, not `gh search issues`.

Rationale: The search API returns `incomplete_results` and `total_count` with every response. A query on this repository returned `{"incomplete": false, "total": 2, ...}`. `gh search issues --json` doesn't expose either field, so a script built on it can't tell partial results from complete ones.

The script exits 3 in two cases:

1. GitHub sets `incomplete_results` to `true`, which it does when its own query times out.
2. `total_count` is larger than the number of lines the script printed. This covers a limit above 100, since the API returns at most 100 results per page, and it lets the backend report a cut-off list without relying on wfctl's limit check.

Alternatives considered:

- `gh search issues --json number,state,title`. It's simpler, but it can't report partial results, so FR-009's exit 3 would never fire on GitHub.
- Paging past 100 results. A duplicate check reads the best matches first, and more than 100 matches means the words are too broad, which `incomplete` already tells the agent.

## R2. What the GitHub script sends and prints

Decision:

1. The script finds the repository with `gh repo view --json nameWithOwner --jq .nameWithOwner`.
2. It drops any word starting with `repo:`, `org:`, or `user:`, so the search stays in the current repository whatever words the agent passes (FR-009).
3. It sends `q=<words> repo:<owner/repo> is:issue` with `per_page` set to the limit, capped at 100. With no `state:` qualifier, GitHub searches open and closed issues. With no `sort`, GitHub returns the best matches first.
4. It prints one line per match, `#<number> <state> <title>`, with the state in lower case, such as `#127 closed Budget cents round down`.
5. It prints nothing when nothing matches, and exits 0.
6. When `gh` fails, the script prints `gh`'s error to stderr and exits 1, whatever `gh` exited with. That keeps exit 3 for partial results only, so a `gh` failure that happens to exit 3 can't read as `incomplete`.

Alternatives considered:

- Passing the words through untouched. An agent that copies an issue's text into the search could include `repo:` and search another repository, and the answer would look like this repository's.
- Keeping `gh`'s own exit status. `gh` has used exit codes other than 1, and one colliding with 3 would turn a failure into a partial result.

## R3. Where wfctl reads exit status 3

Decision: `wfctl/tracker/_tracker.py` gains a `search(repo_root, query, limit)` function, exported from `wfctl.tracker`, that returns a `SearchResult` with the match lines, the outcome code, and a detail. It shares the resolution half of `_run_verb` (the tracker name, the config, the verb's template, and the placeholders) and runs the command itself, so it can keep stdout on exit 3.

`_run_verb` is split into two functions:

1. `_resolve_read(repo_root, section, verb, params)` returns either the argv or the code and detail that stop it. It covers `no-tracker`, `bad-config`, and `unsupported`.
2. `_run_verb` calls it, then runs the argv as it does today.

`read_text`, `read_fields`, `read_state`, and the session report keep their behavior, since `_run_verb` still turns any non-zero exit into `failed`.

The outcome rules, in order:

1. `no-tracker`, `bad-config`, `unsupported`, and `timeout` come from the same conditions `_run_verb` uses, with the same 15-second timeout.
2. Exit 3 is `incomplete`, with the lines the backend printed.
3. Any other non-zero exit is `failed`, with no lines.
4. Exit 0 with no non-blank lines is `none`.
5. Exit 0 with at least as many lines as the limit is `incomplete`. wfctl keeps the first `limit` lines, since a backend whose template leaves out `{limit}` may print more.
6. Otherwise the outcome is `matches`.

`search` also needs `{query}`, so `_REQUIRED` gains `("verbs", "search"): {"query"}`. A template without it would return issues unrelated to the words, and the agent would read them as matches. `{limit}` stays optional, as FR-001 and the scaffold-tracker table say.

`search` isn't in `_RECORDED_VERBS`, and `_run_verb` never calls `append_event`, so a search is never logged as an action (FR-007).

Alternatives considered:

- Teaching `_run_verb` about exit 3 for every verb. The session report would then read a `parent` backend that happens to exit 3 as a partial answer, which no other verb defines.
- Running search through `dispatch`. `dispatch` prints the backend's output and returns an exit code, and it treats an unsupported verb as a quiet exit 0, which is the case the record rules out.

## R4. How `wfctl issue search` prints its outcome

Decision: The command prints each match line as the backend gave it, then one last line starting with `search:` and the outcome code:

```
#127 closed Budget cents round down
#131 open Rounding cents in the budget view
search: matches (2) for "budget cents"
```

The other last lines are `search: none for "<words>"`, `search: incomplete (<n> shown) for "<words>"`, and `search: <code> — <detail or remedy>` for the five codes where the search didn't run or failed. `unsupported` names the remedy, `wfctl install-skills --tracker <name>`, with the active tracker's name.

The command exits 0 when the search ran (`matches`, `none`, `incomplete`), 1 when it didn't (`no-tracker`, `unsupported`, `bad-config`, `failed`, `timeout`), and 2 for a usage error, such as missing words or a `--limit` that isn't a positive whole number. A usage error runs nothing.

Rationale: An agent reads the last line, so the outcome sits in one fixed place whatever the backend printed. The exit status separates "searched" from "couldn't search", which is the distinction the record exists for. `incomplete` exits 0, because the matches it printed are real answers.

The words go in the `issue_id` positional that `issue_cmd` already has, so the command reads `wfctl issue search "budget cents" --limit 25`. A second positional would break every existing verb's usage line for one verb's sake.

## R5. Where the trunk's security findings setting is read

Decision:

1. `wfctl/core/_paths.py` gains `SECURITY_FINDINGS_KEY = "file_security_findings"`, `parse_security_findings(value)`, and `security_findings_problems(repo_root)`. They sit beside `TRUNK_KEY` and `declared_trunk_problems`, which already read `wfctl.json` keys from the working tree.
2. `wfctl/_review.py` gains `trunk_security_findings(repo_root)`, beside `trunk_rounds` and `trunk_commands`. It calls `review_trunk` and refuses when `source` is `None`, because that means the clone has no default branch on `origin` and the trunk came from the working tree's resolution, which a branch can name. Otherwise it reads `wfctl.json` through `_trunk_config` and returns `allowed`, the ref it read, and a reason.
3. `issue_cmd` in `wfctl/cli.py` handles `--security` on `create`, `comment`, and `edit`. It calls `trunk_security_findings` before any tracker call, and on a refusal prints `✗ not filed: <reason>` (or `not commented`, `not edited`) and exits 1 without calling `tracker.dispatch`. On `edit`, it checks once before either field is written. `NoTrunk`, `ReviewError`, and a git failure are refusals, each with its own reason.

Only the value `true` allows filing. A missing key, `false`, any other type, an unreadable file, and a missing trunk all refuse.

Rationale: `core` and `tracker` are shared packages, and neither may import a context (`contexts-are-packages.md`). The trunk reader lives in `_review.py`, which the import baseline places in the evidence context and which already holds `_read_config_at` and `_trunk_config`. `cli.py` is wiring, so it may import both. This adds no module, no baseline line, and no arrow on the Context Map, so it needs no `wfctl arch approve-imports`.

Alternatives considered:

- Moving `_read_config_at` into `core`. It's the cleaner home for a reader of `wfctl.json` at a ref, but it's a refactor of the review code with its own risk, and nothing else in this feature needs it.
- Checking in the tracker package. The tracker may not import `_review`, and it would have to learn what a trunk is.

## R6. How `install-skills` writes the setting

Decision: `install-skills` gains `--security-findings on|off`. When the flag is left out, `install-skills` asks once, but only when stdin is a terminal, `--yes` wasn't given, and `wfctl.json` has no `file_security_findings` key. The question defaults to no, and either answer is written, so the same repository isn't asked again.

The write never reformats `wfctl.json`, since this repository's own file is formatted by hand and `json.dumps` would rewrite every line of it:

1. If `wfctl.json` doesn't exist, `install-skills` creates `{\n  "file_security_findings": <value>\n}\n`.
2. If the key exists with a boolean value, `install-skills` replaces that value in place.
3. If the key is missing, `install-skills` inserts `"file_security_findings": <value>` before the object's closing brace, with the indent of the file's first key.
4. After the edit, `install-skills` parses the result and checks that every other key is unchanged. If the file didn't parse before, the key holds something other than a boolean, or the check fails, `install-skills` writes nothing and prints why.

`install-skills` prints that the setting takes effect once the change merges into the trunk.

Rationale: The worktree's `post_create` hook and `/start-session` run `install-skills` with no terminal or with `--yes`, so neither is ever asked. A person running it by hand is asked once.

Alternatives considered:

- Asking on every attended install. That repeats a question the repository already answered.
- Writing the key with `json.dumps`. It's simpler, but it rewrites a hand-formatted file, and the diff hides the one line that changed.

## R7. Where the skill finds a repository's issue template

Decision: The skill uses the first template it finds:

1. `.github/ISSUE_TEMPLATE/`, either a Markdown template or a YAML issue form. For a form, each field's label becomes a heading.
2. `.github/ISSUE_TEMPLATE.md`.
3. `.gitlab/issue_templates/`.

When several templates exist, the skill picks the one whose name or description matches the issue type, and otherwise the shared format. A tracker with no template in the repository, such as Jira, uses the shared format.

Rationale: These are the places GitHub and GitLab read templates from. Jira keeps its templates in the tracker, where wfctl has no verb to read them, so the shared format applies there. This answers the second Deferred item in `scans/clarify.md`.

## R8. How the skill knows the mode and who asked

Decision: The skill runs `wfctl auto-approve` with no argument, which prints the branch's mode. The caller says whether the user asked, and there are two answers:

1. "user-requested" means the user asked for this issue, or approved a list that names it. A request the user typed counts, and so does `speckit-delivery-plan`, since its Step 6 asks the user to approve the delivery plan, which lists every issue it creates.
2. "agent-initiated" means the agent decided to file on its own. `speckit.analyze`, `end-session`, `fanning-out-code-review`, and `opening-a-change` pass it.

On a trunk branch, where `auto-approve` has no feature, the skill treats the session as attended.

Decompose runs the whole skill for each issue it creates: the security check, the search, and the format. It doesn't ask again per issue, because the delivery plan's question already covered it. A search during decompose often returns the feature's parent issue, or another issue the delivery plan names, since they share its words. The skill reads neither as a duplicate. A parent covers the whole feature rather than one slice, and an issue the plan names is one the user already approved beside this one. A match that is neither still goes through the duplicate step, and in an attended session the skill asks about that one issue.

Before this change, Step 7 either created each issue or recorded a host refusal with `wfctl report-block`. Now the skill can also finish without filing, so Step 7 writes one of these into the row:

1. If the skill commented on an existing issue that covers the slice, and no other feature claims that issue, the `Issue` cell takes the issue's key followed by `(existing)`, such as `#812 (existing)`. The row's `Closes With` cell says the PR references that issue rather than closing it, since the existing issue may cover more than this slice. `wfctl status` reads the key, so `decompose` can finish.
2. If the skill held a security finding, the `Issue` cell reads `_(TBD)_ held`, and the `Closes With` cell holds the reason wfctl gave, such as `held: file_security_findings isn't set on origin/main`. `wfctl status` still reads the row as unkeyed, so `decompose` stays unfinished, even under auto-approve. That's the intended result, because only a person can decide where to report the finding. Once the user files it, they write the key in, or remove the row if they drop the slice.
3. If the user declines both the comment and a new issue, the `Issue` cell reads `_(TBD)_ declined`, the `Closes With` cell holds the user's reason, and `decompose` stays unfinished the same way.
4. If the existing issue in case 1 is already claimed, the row is held the same way as case 2, with the `Closes With` cell naming the issue and the spec folder that claims it.

The reason goes in the `Closes With` cell, never the `Issue` cell, because wfctl reads a `#<key>` anywhere in the `Issue` cell as this feature claiming that issue. A reason such as "covered by #812" would then claim #812 while `wfctl status` still read the row as unkeyed. Nothing parses the `Closes With` cell.

Step 7 records none of these with `wfctl report-block`, since that verb means the host refused an action, and here nothing was refused.

A key in the `Issue` cell is also how a branch finds its spec folder. A branch started for the existing issue in case 1 finds this feature's spec folder and the row's tasks through the key, the same way a sub-issue does (#263). That's the intended result, since the existing issue now tracks this slice. It fails in two cases:

1. If the existing issue already has its own spec folder, its branch uses that folder, and no branch reaches this slice's tasks, though `decompose` reads finished.
2. If another feature's delivery plan names the same key, its branch finds no folder at all, which breaks that feature's branch while it's in progress.

That's why Step 7 checks before writing an existing key, and treats a claimed key as case 4. The check is two reads under the spec root, the parent of `FEATURE_DIR` that `wfctl feature-paths` prints:

1. A folder whose name starts with the key and a hyphen or an underscore, such as `812-*` or `812_*`, means the issue has its own spec folder. Both separators count because `resolve_spec_dir` matches both.
2. A `delivery.md` in another feature's folder that contains the key, `#812` on GitHub or `PROJ-123` on a tracker whose keys carry no `#`, means that feature may claim it.

The second read matches the key anywhere in the file, which is looser than wfctl's own reading of the `Issue` cell. A false match costs only a held row that the user resolves, while a missed match breaks a branch, so the check errs toward holding.

Rationale: The mode belongs to wfctl, so the skill reads it rather than inferring it. Who asked is known only to the caller. Decompose keeps its one question because asking again for each issue repeats a question the user answered seconds earlier.

## R9. Permission prompts

Finding: wfctl's installed Claude settings carry no allow rule for `wfctl issue`, so each `wfctl issue search` goes through Claude Code's own decision, which can ask the user in default mode. The walkthrough in C26 records what happens in each mode. Adding an allow rule for reads to the settings is out of scope, since a rule that matched `wfctl issue search` by prefix would also need to exclude every write verb.

Decision: The commands that file issues grant what the skill runs, in their `allowed-tools` line, the same way `start-session` grants its reads (`tests/test_start_session_commands.py`). Analyze and decompose often run with nobody at the prompt, and an ungranted search would stop them before they file anything. Three commands carry an `allowed-tools` line and file issues:

| Command | Grants it gains |
| --- | --- |
| `speckit.analyze.md` | `Bash(wfctl issue search*)`, `Bash(wfctl auto-approve)`, `Bash(wfctl issue comment*)`, `Bash(wfctl issue edit*)` |
| `speckit.decompose.md` | the same four |
| `end-session.md` | `Bash(wfctl issue search*)`, `Bash(wfctl auto-approve)`, `Bash(wfctl issue edit*)`, `Bash(wfctl issue content*)`, which reads the body before an edit and writes nothing, and `Bash(wfctl issue create*)`, which its filing step already runs without a grant |

`wfctl auto-approve` is granted with no wildcard. `Bash(wfctl auto-approve*)` would also grant `wfctl auto-approve on`, which the installed settings ask the user about. The other two filing sites, `fanning-out-code-review` and `opening-a-change`, have command files with no `allowed-tools` line, so they gain nothing.

## R10. Jira

Finding: No Jira configuration exists in wfctl or PFMS (E2 in the test plan). The `scaffold-tracker` skill's table gives a Jira example, `jira issue list --jql 'text ~ "{query}"' --paginate 0:{limit} --plain`, marked as unverified. The contract tests use a fake backend, which covers the tracker-independent half.
