# Deferred work from #1438

On 2026-12-29, the maintainer changed #1438 to a skill that reads authorized Git repositories directly and writes a private coding profile. Its larger design is deferred, and #1461 tracks it. This file says where each open finding belongs now, so a later effort can resume without repeating the investigation.

**All 39 findings below are still open.** Superseding or deferring one doesn't fix it. Only a change that's been checked can turn one into `fixed`. The 54 findings that were fixed are in the [plan review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/plan-review.md), PR-001 to PR-054.

| Result | Findings | What it means |
| --- | --- | --- |
| Resolved | 54, PR-001 to PR-054 | Fixed in the earlier plan |
| Open, still applies | 10 | #1438's new spec addresses it, and the next review checks that |
| Open, superseded | 8 | The approved scope removed the requirement it was about |
| Open, deferred | 21 | It has to be settled on #1461 before the matching work resumes |

Five of the deferred findings are about security: PR-055, PR-064, PR-077, PR-089, and PR-091. Nobody has accepted their risk.

**None of the superseded or deferred findings blocks #1438.** An [earlier version of this file](https://github.com/aamarin/wfctl/blob/28280337/1438-history-analysis-skill/deferred-work.md) gave eight findings to #1305 as preparation work. #1305 no longer prepares anything. PR-074 and PR-085 came back to #1438, PR-063, PR-065, PR-080, and PR-084 are superseded, and PR-055 and PR-064 are on #1461.

## Where the existing work is

| Work | Where |
| --- | --- |
| Method research, two made-up histories, scripts, and results | [`1438-evaluation.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/scans/1438-evaluation.md) and [`1438-experiment/`](https://github.com/aamarin/wfctl/tree/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/scans/1438-experiment) |
| Proposed isolation record, with its threat model and the alternatives turned down | [`agent-reads-only-approved-history.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/agent-reads-only-approved-history.md) |
| Two earlier confirmation records, both superseded before the scope changed | [`developer-confirms-run-preferences.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/developer-confirms-run-preferences.md), [`developer-confirms-history-preferences.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/developer-confirms-history-preferences.md) |
| Permissions and saving records, accepted for the earlier design | [`history-use-follows-permission.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/history-use-follows-permission.md), [`developer-approves-saved-guidance.md`](https://github.com/aamarin/wfctl/blob/f841f48bcb7d00cc30c325a02d7aab145a89d8cf/docs/architecture/developer-approves-saved-guidance.md) |
| Spec, design, plan, commands, data model, research, and correction strategy | [Spec folder at `d8b9cab7`](https://github.com/aamarin/wfctl/tree/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill) |
| Second review: [plan review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/plan-review.md), [testing review](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/testing-review.md), [scan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/scans/plan-review.md), and the [test plan](https://github.com/aamarin/wfctl/blob/781807552ffacbcf5c243eee381b568d888fdb06/1438-history-analysis-skill/test-plan.md) it assessed | Spec folder at `78180755` |

**Four of these records were removed from the branch on 2026-12-29,** with the maintainer's approval: the isolation record, the permissions record, and the two confirmation records. They described the earlier design, and none had reached `main`. Removing them accepts no risk and settles no finding. A risk that one of them listed as accepted was accepted only for the earlier tool. The `archive/1438-history-analysis-design` tag points at `f841f48b`, so these links keep working after the branch is deleted.

## When to revisit the design

#1461 lists each deferred part with the work that's kept. It's revisited only when a specific run or a proposed use shows a gap. The maintainer decides then, starting from the simplest option that exists. Keeping the current workflow is a valid outcome.

## Results worth keeping

1. **Landlock isn't enough here.** It blocked direct reads, but a process could ask `systemd-run --user` to open the blocked file (2026-12-29, made-up files).
2. **Cleanup worked while a stand-in agent ran:** 80 closed terminals, 25 presses of Ctrl-C, and 5 requests to end (2026-12-28). After `kill -9`, the agent could keep running.
3. **A mirror of a shallow clone hides the missing commits.** The skill checks the original.
4. **bubblewrap is untested.** It isn't installed, and it needs an administrator and an AppArmor profile on Ubuntu 24.04. It can't hide abstract sockets while it shares the machine's network (PR-077).
5. **An agent's sessions haven't been tested either.** Claude Code documents a setting for where they're saved.

## Findings that still apply to #1438

| Finding | Status | Priority | What it says | What the new spec does |
| --- | --- | --- | --- | --- |
| PR-060 (TR-046) | Open, still applies | MAJOR | No case checks that the instructions tell the agent to write a stop note | Its first half was about a stop note and is deferred. FR-014 now asks whether a preference still applies and where it came from |
| PR-061 (TR-047) | Open, still applies | MAJOR | C45 has no quote cited to the wrong change | FR-010 opens each cited commit again |
| PR-067 (TR-053) | Open, still applies | MAJOR | No case reads the hypothesis or the framework's name in the report | FR-009 names what required a choice, and FR-012 marks a reason as a guess and asks about it |
| PR-068 (TR-054) | Open, still applies | MAJOR | No case shows which changes weren't read, or how a claim of originality is kept out | FR-004 lists what was not read, and FR-012 bars calling a preference original or lasting |
| PR-074 (TR-060) | Open, still applies | MINOR | O81 leaves out two limits the guide has to state | FR-004 says what the scan cannot detect, such as a branch nobody fetched. Exports are gone from the scope |
| PR-078 | Open, still applies | MAJOR | The layout-only check needs code that's gone or changed by the time it runs | FR-009 leaves out layout-only changes. The agent compares the original code, so nothing has been replaced in it |
| PR-081 | Open, still applies | MAJOR | The agent decides whether a quote is code, and nothing checks it | FR-010 requires code for a claim about code |
| PR-082 | Open, still applies | MAJOR | `decisions.json` can't say which piece an answer is about, or which answer is current | FR-008 ties each answer to one decision. There is no `decisions.json` |
| PR-083 | Open, still applies | MAJOR | Nothing says how a turned-down rule is recognized when it comes back | FR-014 shows the earlier answer when a rejected idea comes back |
| PR-085 | Open, still applies | MAJOR | The listed Git commands miss files added in a merge and people who made tags | FR-004 covers changes made in merges. The half about listing everyone in a project is superseded |

## Findings the new scope supersedes

They apply again only if the requirement comes back.

| Finding | Status | Priority | What it says | Why |
| --- | --- | --- | --- | --- |
| PR-058 (TR-044) | Open, superseded | MAJOR | C102 expects one result for fields that have several | There is no evidence format for a script to read. Under #1371, missing support is Unknown |
| PR-063 (TR-049) | Open, superseded | MAJOR | C15 never separates the author date from the commit date | There is no cutoff, so no date leaves out a change |
| PR-065 (TR-051) | Open, superseded | MAJOR | C100 never answers `no` about a missing number | No missing issue number leaves out a project |
| PR-066 (TR-052) | Open, superseded | MAJOR | C74 leaves out three ways a candidate can be wrong | There is no scored independent case. The expected results still fail a run that cites too few decisions, states a guess as fact, or credits someone else |
| PR-076 | Open, superseded | BLOCKER | E2 and E4 are reserved for the maintainer with no recorded answer | The passing bar went with the independent case. Its second question, about session storage, is on #1461 |
| PR-080 | Open, superseded | MAJOR | The GitHub export doesn't have the last-edit date the cutoff needs | There is no cutoff and no GitHub export |
| PR-084 | Open, superseded | MAJOR | A service account is treated as a bot, so ordinary merges can be left out | No account leaves out a change. The developer's answer settles each decision |
| PR-087 | Open, superseded | MINOR | Step 4 of the order of work needs rules that step 5 builds | It is about the build order of the earlier tool |

## Findings deferred to #1461

| Finding | Status | Priority | What it says | What has to be settled first |
| --- | --- | --- | --- | --- |
| PR-055 (TR-041) | Open, deferred | BLOCKER | No case gives a disqualifying answer about ownership or client material | Before any repository with several owners or client material is read, say how it is refused. #1305 reads only what is permitted |
| PR-056 (TR-042) | Open, deferred | BLOCKER | C110 tests a rule for a damaged `discarded.json` that nobody decided | Decide what a damaged log of discarded runs does |
| PR-057 (TR-043) | Open, deferred | MAJOR | C96 and C27 miss four ways a run can be deleted after `send` | List every way a run can end after sending, and what each one reports. |
| PR-059 (TR-045) | Open, deferred | MAJOR | The test plan doesn't say which cases need bubblewrap | Say which tests need the real isolation |
| PR-062 (TR-048) | Open, deferred | MAJOR | C26 leaves out whether anything was sent | Record whether anything was sent. Until then, everything supplied is assumed sent |
| PR-064 (TR-050) | Open, deferred | MAJOR | C95 plants only keys, and no document lists the patterns | If secret scanning becomes relevant, cover passwords as well as keys, and check #1432 for overlap |
| PR-069 (TR-055) | Open, deferred | MAJOR | Two changes to this repository's checks have no obligation | A skipped isolation test must fail in CI. Its other half does not apply while the skill ships no code |
| PR-070 (TR-056) | Open, deferred | MAJOR | No case shows the extra files in the list | Show the developer the extra files an agent can open |
| PR-071 (TR-057) | Open, deferred | MAJOR | No case has an edited report when `discard` reads the sent list | Read the sent list from an edited report |
| PR-072 (TR-058) | Open, deferred | MAJOR | C20 contradicts the spec for an agent that reads Ctrl-C as a key | Say what Ctrl-C does when the agent handles it itself. |
| PR-073 (TR-059) | Open, deferred | MINOR | Five threats aren't cited by the obligations that show them | Add the missing threat references |
| PR-075 | Open, deferred | BLOCKER | E5, the new permissions record is still proposed | The record was removed with the design it describes. Isolation would need a new record, and PR-077 comes first |
| PR-077 | Open, deferred | BLOCKER | The agent can still reach the developer's desktop through abstract sockets | Block desktop programs reached through abstract sockets, and correct the claim in the record. |
| PR-079 | Open, deferred | MAJOR | A crash after `save` loses the list of what was sent | Keep the sent list through a crash after saving. |
| PR-086 | Open, deferred | MINOR | Nothing says how a command finds the open run, or the agent that's still running | Say how to find an open run or its agent |
| PR-088 | Open, deferred | MINOR | Installing bubblewrap may not be enough in CI, and one check can pass for the wrong reason | Set up isolation in CI, and make its test show both sides |
| PR-089 | Open, deferred | MINOR | The terminal refusal has no message, and a Linux console has a second way to type | Explain the terminal refusal, and cover text consoles |
| PR-090 | Open, deferred | MINOR | `back` leaves out how the agent learns what to change | Say how a restarted agent learns what to change |
| PR-091 | Open, deferred | MINOR | The plan never says that scripts ignore links the agent leaves | Ignore links and pipes the agent leaves. |
| PR-092 | Open, deferred | MINOR | Two cases list folder contents that don't match the data model | Match two test cases to the data model |
| PR-093 | Open, deferred | MINOR | Nothing marks a finished report as coming from the example | Mark a report that came from the example |
