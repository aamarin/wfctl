# CLI contract: Run the full test suite once per branch

The text below is what tests pin. Tests set `NO_COLOR`. `<sha>` is the first 7
characters of the commit.

## `wfctl verify --light`

| `verify_light` | Prints | Writes | Exit |
| --- | --- | --- | --- |
| non-empty list, all pass | `✓ verified (light) — N of N passed at <sha>` | `verify-light.json` and an event with `kind: "light"` | 0 |
| non-empty list, some fail | `✗ failed (light) — F of N at <sha>`, then each failed command | the same | 1 |
| non-empty list, tree moved | `✗ inconclusive — the tree changed while verifying; re-run` | the same | 1 |
| `[]` | `ℹ wfctl.json sets verify_light to [], so this repository runs the full list every round.`, then the output of `wfctl verify` | `verify.json` and an event with `kind: "full"` | the same as `wfctl verify` |
| missing | the notice below | nothing | 1 |
| malformed | `✗ wfctl.json: 'verify_light' …` for each problem | nothing | 1 |

## `wfctl verify`

Its output, record, and exit codes are unchanged. The event gains `kind:
"full"`. When `verify_light` is missing, the notice prints after the verdict,
and when it's malformed, its problems print there instead.

## The notice

It prints only when `verify` is a valid non-empty list and `verify_light` is
missing. A malformed `verify_light` prints its problems instead.

```
ℹ wfctl.json declares no verify_light, so every review round runs the full list.
  Declare a light list to run between rounds, or set "verify_light": [] to keep full runs.
```

## `wfctl check config`

| `verify_light` | Output | Exit |
| --- | --- | --- |
| valid list, empty or not | nothing extra | unchanged |
| missing, with a valid `verify` list | the notice | unchanged, so 0 when nothing else is wrong |
| missing, with no `verify` list | nothing extra | unchanged |
| malformed | a problem under `✗ wfctl.json:`, and no notice | 1 |
| declared, with no `verify` list | a problem under `✗ wfctl.json:` | 1 |

`wfctl doctor` prints none of this.

## `wfctl status`

The `review` step carries one more substep, below the step's own row. While it
is in progress, `review` rolls up to `in_progress` and prints `▶`, the same as
`plan` does while `plan-review` is outstanding:

```
review       ▶  ← current
  full-verify  ▶  light pass at 4f2c1a9; the PR needs a full pass — run `wfctl verify`
pre-open     ○
next: /full-verify
```

The substep row prints the pass's text, the same as any pass that has some.

The payload's `review` state is the roll-up, not the guard's answer. The guard
reads review coverage directly, so `gh pr create` isn't refused because
`full-verify` is outstanding.

The `definition of done` row reads as `data-model.md` says. The `next:` line
names one of these:

| Where the branch is | `next:` |
| --- | --- |
| `implement` held for a pass, light list in use | `wfctl verify --light` |
| `implement` held for a pass, no light list | `wfctl verify` |
| `full-verify` in progress | `/full-verify` |

## `wfctl status --json`

No key is added or removed. `steps[name=review].sub_steps` holds one entry,
`{"name": "full-verify", "command": "/full-verify", …}`, with the same fields as
every other substep. The `definition of done` fact's `state` and `detail` match
the row. `auto` is `true` when `full-verify` is current, so
`speckit-orchestrate` emits `EXECUTE_COMMAND: full-verify`.

## `wfctl check-body`

The `verification:` finding reads `full_verification_block`, not
`verification_block`, and reads no review state.

1. A full pass at HEAD gives no finding.
2. A full record at HEAD that failed or was inconclusive gives that reason,
   whether or not a PR is open.
3. A light pass at HEAD and no full pass: `check-body` asks the tracker. With an
   open PR there's no finding. Otherwise the finding is `verification: light
   pass at <sha>; the PR needs a full pass — run \`wfctl verify\``.
4. Anything else gives `full_verification_block`'s reason, as today.

## `wfctl timings`

The `Verify` block becomes `Verify (full)`. A `Verify (light)` block in the same
shape follows it when the window holds at least one light run. An event with no
`kind` counts as full.

## `.github/scripts/changed_tests.py`

```
python .github/scripts/changed_tests.py [--base REF] [--dry-run]
```

`--dry-run` prints one selected path per line, or `whole suite`, or `no tests
match the change`, and exits 0. Without it, the script runs pytest on the
selection and exits with pytest's code. When nothing is selected, it prints `no
tests match the change` and exits 0.
