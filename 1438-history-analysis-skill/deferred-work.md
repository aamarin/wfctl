# Deferred work from #1438

On 2026-12-29, the maintainer narrowed #1438 to a skill that analyzes prepared material, and deferred its larger design. This file sorts the existing work into what's needed now, what waits, and what no longer applies, so a later effort can resume without repeating the investigation.

**All 39 findings below are still open.** This file says where each one belongs and closes none. Each table has a status column, and only a change that's been checked can turn one into `fixed`. The 54 findings that were fixed are in the [plan review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/plan-review.md), PR-001 to PR-054.

Five of the open findings are about security: PR-055, PR-064, PR-077, PR-089, and PR-091. The maintainer deferred the design that PR-077, PR-089, and PR-091 describe. Nobody has accepted their risk.

| Result | Findings |
| --- | --- |
| Resolved | 54, PR-001 to PR-054 |
| Open in #1438 | 11 |
| Open in #1305 | 8 |
| Open, deferred | 19 |
| Open, no longer applies | 1 |

**Automatic deletion didn't change.** #1305 has to meet it, and nobody has shown yet that existing tools can.

**Reporting what was sent is deferred.** On 2026-12-29, the maintainer replaced it with an assumption: everything supplied to the agent may have reached the authorized model. PR-057, PR-062, PR-071, and PR-079 are about that design. They stay open and deferred.

The design existed because content sent to a model can't be taken back, and its owner may need to be told what was exposed. When one developer owns and approves everything supplied, the supplied material already answers that. It wouldn't if permissions differed between sources.

## Where the existing work is

| Work | Where |
| --- | --- |
| Method research, two made-up histories, scripts, and results | [`1438-evaluation.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/scans/1438-evaluation.md) and [`1438-experiment/`](https://github.com/aamarin/wfctl/tree/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/scans/1438-experiment) |
| Proposed isolation record, with its threat model and the alternatives turned down | [`agent-reads-only-approved-history.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/agent-reads-only-approved-history.md) |
| Accepted permissions and saving records | [`history-use-follows-permission.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/history-use-follows-permission.md), [`developer-approves-saved-guidance.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/developer-approves-saved-guidance.md) |
| Spec, design, plan, commands, data model, research, and correction strategy | [Spec folder at `d8b9cab7`](https://github.com/aamarin/wfctl/tree/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill) |
| Second review: [plan review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/plan-review.md), [testing review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/testing-review.md), [scan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/scans/plan-review.md), and the [test plan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/test-plan.md) it assessed | Spec folder at `78180755` |

## When to revisit each part

| Deferred | What's kept | Revisit when |
| --- | --- | --- |
| Collecting and screening history | [Research](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/research.md) 1 to 3 and 11, and the [plan](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/plan.md) | Preparation doesn't fit #1305's effort limit, the rehearsal misses a contributor, a date, or a secret, or more developers or projects need it |
| Isolating the agent | [Proposed record and threat model](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/agent-reads-only-approved-history.md), and [research](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/research.md) 10, with the Landlock result | An existing container can't pass #1305's rehearsal, the agent opens something it shouldn't, or developers without a container need the skill |
| Cleanup after a stop or a crash | [Research](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/research.md) 4 and 5, with the 110 cleanup trials | Existing tools can't meet #1371's step 8 and the maintainer keeps it as it is, evidence is left behind, or runs become routine |
| Tracking and reporting what was sent, and a command that discards a finished run | [Commands](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/contracts/commands.md) and [data model](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/data-model.md) | Permissions get more complex, so assuming everything was sent is no longer enough. Examples are several owners, permission for part of a project, or more than one model. For discarding, runs become routine |
| Scripts that control saving and check the final text | [Accepted record](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/developer-approves-saved-guidance.md) and the [plan](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/plan.md) | A run on made-up history puts an unconfirmed rule, copied text, or a private name in `SKILL.md` |

**Meeting a condition starts a decision, not the work.** The maintainer decides then, with what happened as the evidence.

## Results worth keeping

1. **Landlock isn't enough here.** It blocked direct reads, but a process could ask `systemd-run --user` to open the blocked file (2026-12-29, made-up files).
2. **Cleanup worked while a stand-in agent ran:** 80 closed terminals, 25 presses of Ctrl-C, and 5 requests to end (2026-12-28). After `kill -9`, the agent could keep running.
3. **A mirror of a shallow clone hides the missing commits.** Preparation has to check the original.
4. **bubblewrap is untested.** It isn't installed, and it needs an administrator and an AppArmor profile on Ubuntu 24.04. It can't hide abstract sockets while it shares the machine's network (PR-077).
5. **An agent's sessions haven't been tested either.** Claude Code documents a setting for where they're saved.

## No longer applies

These depended on one tool doing everything, and wouldn't be reused as they are:

1. The layout and build order of the single `analyze` tool. Its parts remain as designs.
2. The nine-run validation plan. The independent case and its scoring rules are kept.
3. The statement that the agent gets no way to reach the developer's session. PR-077 disproves it, whatever happens to the design.

## Findings for the analysis skill

These still apply to #1438, and its new spec and plan have to settle them.

| Finding | Status | Priority | What it says | What still has to be settled |
| --- | --- | --- | --- | --- |
| PR-058 (TR-044) | Open in #1438 | MAJOR | C102 expects one result for fields that have several | The result of each missing field in the evidence format |
| PR-060 (TR-046) | Open in #1438 | MAJOR | No case checks that the instructions tell the agent to write a stop note | The instructions say when to stop, and ask whether a rule still holds and where it came from |
| PR-061 (TR-047) | Open in #1438 | MAJOR | C45 has no quote cited to the wrong change | The evidence check needs a quote cited to the wrong change |
| PR-066 (TR-052) | Open in #1438 | MAJOR | C74 leaves out three ways a candidate can be wrong | Scoring the independent case |
| PR-067 (TR-053) | Open in #1438 | MAJOR | No case reads the hypothesis or the framework's name in the report | What the report shows for a hypothesis and a required choice |
| PR-068 (TR-054) | Open in #1438 | MAJOR | No case shows which changes weren't read, or how a claim of originality is kept out | What the report says it did not read |
| PR-076 | Open in #1438 | BLOCKER | E2 and E4 are reserved for the maintainer with no recorded answer | The passing bar (E2) is still the maintainer's. The question about session storage (E4) moves to #1305 |
| PR-078 | Open in #1438 | MAJOR | The layout-only check needs code that's gone or changed by the time it runs | Layout-only changes must not support a rule. The check may move to preparation |
| PR-081 | Open in #1438 | MAJOR | The agent decides whether a quote is code, and nothing checks it | The evidence check must tell code from words |
| PR-082 | Open in #1438 | MAJOR | `decisions.json` can't say which piece an answer is about, or which answer is current | Answers must name the piece they are about, and which answer is current |
| PR-083 | Open in #1438 | MAJOR | Nothing says how a turned-down rule is recognized when it comes back | A rejected rule stays rejected during the run |

## Findings for #1305's preparation

The hazard is the same whoever prepares the material, so the checklist and the rehearsal have to cover it.

| Finding | Status | Priority | What it says | What the checklist has to cover |
| --- | --- | --- | --- | --- |
| PR-055 (TR-041) | Open in #1305 | BLOCKER | No case gives a disqualifying answer about ownership or client material | A project marked as a client's, or owned by someone else, is refused |
| PR-063 (TR-049) | Open in #1305 | MAJOR | C15 never separates the author date from the commit date | The author date and the commit date both count for the cutoff |
| PR-064 (TR-050) | Open in #1305 | MAJOR | C95 plants only keys, and no document lists the patterns | The scanner must cover passwords as well as keys |
| PR-065 (TR-051) | Open in #1305 | MAJOR | C100 never answers `no` about a missing number | "No" about a missing issue number leaves out the project |
| PR-074 (TR-060) | Open in #1305 | MINOR | O81 leaves out two limits the guide has to state | The checklist names what a fetch or an export can miss |
| PR-080 | Open in #1305 | MAJOR | The GitHub export doesn't have the last-edit date the cutoff needs | GitHub's usual export has no last-edit date |
| PR-084 | Open in #1305 | MAJOR | A service account is treated as a bot, so ordinary merges can be left out | A merge made on GitHub is not a bot's work |
| PR-085 | Open in #1305 | MAJOR | The listed Git commands miss files added in a merge and people who made tags | Files added in a merge, and people who made tags, must be listed |

## Findings deferred with the design

Settle each one before the matching work resumes.

| Finding | Status | Priority | What it says | What has to be settled first |
| --- | --- | --- | --- | --- |
| PR-056 (TR-042) | Open, deferred | BLOCKER | C110 tests a rule for a damaged `discarded.json` that nobody decided | Decide what a damaged log of discarded runs does |
| PR-057 (TR-043) | Open, deferred | MAJOR | C96 and C27 miss four ways a run can be deleted after `send` | List every way a run can end after sending, and what each one reports. #1305's rehearsal covers only the deletion |
| PR-059 (TR-045) | Open, deferred | MAJOR | The test plan doesn't say which cases need bubblewrap | Say which tests need the real isolation |
| PR-062 (TR-048) | Open, deferred | MAJOR | C26 leaves out whether anything was sent | Record whether anything was sent. Until then, everything supplied is assumed sent |
| PR-069 (TR-055) | Open, deferred | MAJOR | Two changes to this repository's checks have no obligation | A skipped isolation test must fail in CI. Its other half, which tests the light run picks, applies now to any code the skill ships |
| PR-070 (TR-056) | Open, deferred | MAJOR | No case shows the extra files in the list | Show the developer the extra files an agent can open |
| PR-071 (TR-057) | Open, deferred | MAJOR | No case has an edited report when `discard` reads the sent list | Read the sent list from an edited report |
| PR-072 (TR-058) | Open, deferred | MAJOR | C20 contradicts the spec for an agent that reads Ctrl-C as a key | Say what Ctrl-C does when the agent handles it itself. #1305's rehearsal tests this too |
| PR-073 (TR-059) | Open, deferred | MINOR | Five threats aren't cited by the obligations that show them | Add the missing threat references |
| PR-075 | Open, deferred | BLOCKER | E5, the new permissions record is still proposed | Accept or reject the record. It stays proposed, and PR-077 comes first |
| PR-077 | Open, deferred | BLOCKER | The agent can still reach the developer's desktop through abstract sockets | Block desktop programs reached through abstract sockets, and correct the claim in the record. #1305's environment must not share the machine's network for the same reason |
| PR-079 | Open, deferred | MAJOR | A crash after `save` loses the list of what was sent | Keep the sent list through a crash after saving. #1305's rehearsal still tests deletion after a crash |
| PR-086 | Open, deferred | MINOR | Nothing says how a command finds the open run, or the agent that's still running | Say how to find an open run or its agent |
| PR-088 | Open, deferred | MINOR | Installing bubblewrap may not be enough in CI, and one check can pass for the wrong reason | Set up isolation in CI, and make its test show both sides |
| PR-089 | Open, deferred | MINOR | The terminal refusal has no message, and a Linux console has a second way to type | Explain the terminal refusal, and cover text consoles |
| PR-090 | Open, deferred | MINOR | `back` leaves out how the agent learns what to change | Say how a restarted agent learns what to change |
| PR-091 | Open, deferred | MINOR | The plan never says that scripts ignore links the agent leaves | Ignore links and pipes the agent leaves. #1305 needs this too when files leave the environment |
| PR-092 | Open, deferred | MINOR | Two cases list folder contents that don't match the data model | Match two test cases to the data model |
| PR-093 | Open, deferred | MINOR | Nothing marks a finished report as coming from the example | Mark a report that came from the example |

## Finding that no longer applies

It isn't fixed. The plan it describes is being replaced.

| Finding | Status | Priority | What it says | Why |
| --- | --- | --- | --- | --- |
| PR-087 | Open, no longer applies | MINOR | Step 4 of the order of work needs rules that step 5 builds | It is about the build order of the single tool, and that plan is replaced |
