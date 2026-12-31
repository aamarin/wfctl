# Research for #1499

## R1. Where the check goes

- **Decision**: at the three-word condition in `_runs_in`, in `wfctl/_review_gate.py`. The condition is `if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]):`.
- **Rationale**: the record allows only this condition to change. `_names_wfctl` is also called at two other places, which skip words to find the real arguments and look for a write to the review settings.
- **Alternatives considered**: putting the check inside `_names_wfctl`. That would change the other two checks too, and nobody has measured them.

## R2. What counts as a fixed file name

- **Decision**: the whole word is a plain variable (`$K` or `${K}`), then one or more parts, each a slash and one or more of the ASCII letters, digits, and `_ . @ % + , : -`. The last part holds more than dots, and doesn't contain `wfctl` in any letter case.
- **Rationale**: the shell changes none of these characters in that position, in bash or zsh. Any other character leaves the guard's answer as it is today, so a mistake here can only refuse more.
- **Alternatives considered**: any character the shell reads as plain text. Each one would need its own check in both shells.

## R3. When something else in the command could change what the path runs

- **Decision**: keep today's answer in four cases, each read from something the guard already has:
  1. `substituted`, an argument of `_runs_in`, is true. The text holds a substitution anywhere.
  2. `nested`, an argument of `_runs_in`, isn't empty. The text comes from inside another command.
  3. `piped`, an argument of `_runs_in`, is true. A shell is among the text's commands.
  4. `_REDIRECT` matches the word before the path.
- **Rationale**: the first plan review showed that a flag kept inside `_runs_in` misses an earlier command in the same substitution, because the guard splits the text at `;`, `&`, `|`, and newlines before `_runs_in` reads it. The arguments cover the whole text, so they don't have that gap. They add no shell reading, and the check takes 0.76 s of CPU on the linear-time test's command, against 0.7 s today.
- **Why `nested` as well as `substituted`**: the guard reads the inside of a substitution as a text of its own, and that text no longer holds the `$(`. Without `nested`, 60 of 56,160 generated commands got through, such as `$($K/x $A accept)`. With it, none that holds a substitution does.
- **Alternatives considered**:
  1. A flag in the loop that turns on at an earlier word holding `$(` or a backtick. It lets through `$(true; dirname $K/x $A/z $C/z)` and `wfctl > $K/log $A $C`.
  2. Work out where a substitution closes. That needs more shell reading, which the user ruled out.
  3. Leave out the shell or the redirect case. Neither one clears any more of the 68 harmless commands, so leaving it out only gives up more forms.

## R4. What the change gives up

- **Decision**: the forms E15 - E22 in `guard-skips-fixed-file-paths.md`, which the user is asked to accept with the record.
- **Rationale**: the guard now reads `$K/x` as it already reads a path with its folder written out. Two runs on 2026-12-31 support that:
  1. Of 56,160 generated commands, 13,458 are newly allowed. Today's guard allows every one of them once the paths are written out.
  2. Of 26,448 generated commands run with a stand-in, 61 newly allowed ones reached it with arguments the real command takes. Each one has a simpler version that passes today.
- **Alternatives considered**: refusing them one at a time. Each would need its own shell rule.

## R5. Where the measurement's inputs are

- **Decision**: the measurement reads these, and copies none of them into the repository or the spec folder:
  1. The baseline of 70 refused commands: `roadmap-kit/everyday.json` in the state folder of `1128-compare-guard-approaches`. Its sha256 starts with `60844c78`.
  2. Three saved sets, in the same state folder: `holdout/holdout.json`, `holdout2/holdout2.json`, and `holdout3/holdout3.json`.
  3. Four saved sets, in `evaluation-kit/` in the state folder of `1128-shell-analyzer-evaluation`: `cases.json`, `corpus.json`, `others.json`, and `docs.json`.
  4. The scoring script: `design-checks/nested/score_trial.py` in this branch's state folder.
- **Rationale**: the baseline and the sets come from private sessions. `wfctl state-dir` prints this branch's state folder, and the other two sit beside it.
- **Limit**: one baseline command names #1128's worktree, whose PR has merged. The measurement needs that worktree to exist, so take it before a cleanup removes it. If it's gone, the count from this worktree is one higher, and the PR says so.

## R6. Long file lists slow today's guard

The guard takes much longer on a very long list of files, because doubling the list takes about four times as long. The second plan review found this as PR-013, with the stricter rule on. We timed today's guard at 23886bdf on 2026-12-31, and it has the same problem without that rule:

| Form of the path | 100 paths | 1,000 paths | 2,000 paths |
| --- | --- | --- | --- |
| Through a variable, such as `$K/f1.txt` | 0.03 s | 0.94 s | 3.59 s |
| Relative | 0.01 s | 1.14 s | 4.09 s |
| Full path outside any worktree | 0.03 s | 1.56 s | 7.37 s |
| Full path in the agent's own worktree | 0.06 s | 5.42 s | 17.08 s |

- **Cause**: for each path, the `_word` function in `wfctl/guard/_guard.py` rereads the command from its start. `refusal` calls it once per path.
- **Effect**: an agent waits longer before a command with thousands of paths runs. Ordinary commands are far shorter, so they aren't affected.
- **Decision**: the maintainer decided on 2026-12-31 that this needs no issue of its own for now.
- **Limits**: each figure is CPU time from a single run, on a machine that other sessions were using. We only gave the commands to the guard, and didn't run them. We didn't check what Claude Code does if the guard runs past the host's time limit for a hook.
