# Data model

No stored state. Two values are read on each run.

| Value | Source | Invalid when |
| --- | --- | --- |
| Rules commit | `HEAD` of `trusted/`, passed by the workflow | empty, not a commit, or not in the checkout |
| `main` commits in the head | `git merge-base --all <head> origin/<default>` | the ref is missing or there is no common commit |

The rules hold when every `main` commit in the head is the rules commit or one of its ancestors.
