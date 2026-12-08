#!/usr/bin/env bash
# Set an issue's `Status` column on a GitHub Projects v2 board.
#
# This exists because a board write cannot be one argv, and a tracker verb is
# one argv. `gh project item-edit` addresses an item by its node id and has no
# by-issue-number form, so the write is two calls: one query that resolves the
# item, project and field ids together with the issue's state and the column it
# is in now, and one mutation that sets the value.
#
# Called as argv tokens from `.agents/trackers/github.json` — never through a
# shell — so the issue key arrives as `$1` rather than inside a command string.
# The numeric check below is not what makes that true; it is what keeps a
# hand-typed `wfctl issue start '$(...)'` from reaching `gh` as an issue number
# and coming back as a confusing API error.
#
# Requires a `gh` token carrying the `project` scope, which `gh auth login` does
# not grant by default: `gh auth refresh -s project`. Without it every call here
# fails with GitHub's scope error, which the hooks swallow — so a board that
# never moves is the symptom to check this against first.
#
# Exit 0 when there was nothing to set: an issue on no board, a board with no
# such column, an issue already closed, or a guard below that declined. Non-zero
# is reserved for a call that should have worked and didn't. A board with no such
# column still exits 0, but warns on stdout, because the column names are fixed
# and a board that names its columns differently would otherwise see a card that
# never moves. Stdout, since `wfctl issue` shows a verb's stderr only when it
# fails.
set -uo pipefail

issue=${1:-}
status=${2:-}

# `--only-from <column>` is the teardown direction's extra condition: `stop`
# writes only over the column `start` set, because an issue whose change is in
# review has moved on and dragging it back to a backlog reads as work that never
# began. It is *not* where the closed-issue rule lives — see the write below.
guard_column=""
if [[ "${3:-}" == "--only-from" ]]; then
  guard_column=${4:-}
fi

if [[ -z "$issue" || -z "$status" ]]; then
  echo "usage: github-board.sh <issue> <status> [--only-from <column>]" >&2
  exit 2
fi

if [[ ! "$issue" =~ ^[0-9]+$ ]]; then
  echo "✗ '$issue' is not an issue number" >&2
  exit 2
fi

nwo=$(gh repo view --json owner,name --jq '.owner.login + " " + .name') || exit 1
read -r owner name <<<"$nwo"

# The status name reaches jq through the environment rather than the filter
# text: `gh --jq` takes no `--arg`, and splicing a config value into a jq
# program is the same class of mistake this file avoids with argv.
#
# `first:100` is the connection's own ceiling — 101 is refused with
# EXCESSIVE_PAGINATION — and it is asked for in one page rather than cursored.
# An issue on 101 boards would have its 101st silently missed; cursoring for
# that costs `pageInfo`, an `$endCursor` variable and a `--paginate` loop in a
# file whose whole point is that a board write stays two calls.
#
# `options != null` rather than `field != null`: a `Status` field that is not a
# single select still matches the inline fragment's parent and comes back as
# `{}`, which is not null, and iterating its absent options aborts jq — turning
# an unusual board into the non-zero exit this file promises not to produce.
ids=$(WFCTL_BOARD_STATUS="$status" gh api graphql \
  -f owner="$owner" -f repo="$name" -F num="$issue" \
  -f query='query($owner:String!,$repo:String!,$num:Int!){
    repository(owner:$owner,name:$repo){
      issue(number:$num){
        state
        projectItems(first:100){
          nodes{
            id
            fieldValueByName(name:"Status"){
              ... on ProjectV2ItemFieldSingleSelectValue{ name }
            }
            project{
              id
              title
              field(name:"Status"){
                ... on ProjectV2SingleSelectField{ id options{ id name } }
              }
            }
          }
        }
      }
    }
  }' \
  --jq '.data.repository.issue as $issue
        | [$issue.projectItems.nodes[] | select(.project.field.options != null)]
          as $boards
        | [$boards[] | . as $node
           | $node.project.field.options[]
           | select(.name == env.WFCTL_BOARD_STATUS)
           | [$issue.state, ($node.fieldValueByName.name // ""),
              $node.id, $node.project.id, $node.project.field.id, .id]
           | join("\u001f")] as $hits
        | if ($hits | length) > 0 then $hits[]
          elif ($boards | length) > 0 then
            ["NOCOL", $issue.state, ($boards[0].project.title // ""),
             ($boards[0].fieldValueByName.name // "")] | join("\u001f")
          else empty end'
) || exit 1

# One filter, so the board write stays two calls and needs no `jq` of its own:
# it prints the ids line when some board carries the column, a `NOCOL` line
# naming the first board and the issue's column there when a board has a
# `Status` field but none carries the column, and nothing when no board has a
# `Status` field at all. The `NOCOL` line goes through the same closed-issue and
# `--only-from` checks as a write, in the same order, so `stop` on a closed issue
# or one past its column warns about nothing.
if [[ "$ids" == NOCOL$'\x1f'* ]]; then
  IFS=$'\x1f' read -r _ state title current <<<"$ids"
  if [[ "$state" != "OPEN" ]]; then
    echo "ℹ #$issue is closed — leaving its column alone"
    exit 0
  fi
  if [[ -n "$guard_column" && "$current" != "$guard_column" ]]; then
    exit 0
  fi
  echo "⚠ github board: no column \"$status\" on project '$title' — $issue left in ${current:-no column}."
  exit 0
fi

if [[ -z "$ids" ]]; then
  echo "ℹ #$issue is on no board carrying a '$status' status — nothing set"
  exit 0
fi

# Unit separator, not a tab. An item on the board with no `Status` set yet — the
# state 21 items on this project were in before it was reconciled by hand, and
# the exact population this script exists to move — makes the second field
# empty. Bash treats tab as IFS *whitespace* and folds a run of it into one
# separator, so `read` would drop that empty field and shift every id one place
# left: the mutation then gets an option id where a project id belongs and
# GitHub answers `Could not resolve to a node with the global id`. A
# non-whitespace IFS character separates exactly once and preserves the gap.
#
# First match wins, and `read` takes the first line on its own. An issue on two
# boards is a shape nobody here has, and picking one silently beats writing to
# both by accident.
IFS=$'\x1f' read -r state current item project field option <<<"$ids"

# A closed issue is never written to, by any verb. This was a per-verb flag
# once, and being a flag is what made it wrong: `stop` opted in, `start` did
# not, and a worktree created for a closed issue moved its card out of `Done` —
# which `stop` then declined to undo, because the issue was closed. The board
# was left permanently wrong by two rules that each looked right alone.
#
# So it is a property of the write rather than of a caller. Closing an issue is
# the one transition the board gets right without wfctl's help, and nothing here
# has better information than that.
if [[ "$state" != "OPEN" ]]; then
  echo "ℹ #$issue is closed — leaving its column alone"
  exit 0
fi

if [[ -n "$guard_column" && "$current" != "$guard_column" ]]; then
  exit 0
fi

gh api graphql -f project="$project" -f item="$item" -f field="$field" -f option="$option" \
  -f query='mutation($project:ID!,$item:ID!,$field:ID!,$option:String!){
    updateProjectV2ItemFieldValue(input:{
      projectId:$project, itemId:$item, fieldId:$field,
      value:{ singleSelectOptionId:$option }
    }){ projectV2Item{ id } }
  }' >/dev/null || exit 1

echo "✓ #$issue → $status"
