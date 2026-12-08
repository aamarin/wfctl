#!/usr/bin/env bash
# Search this repository's open and closed issues for some words, and print one
# line per match, `#<number> <state> <title>`, best match first.
#
# `wfctl issue search` runs this and never parses the lines. It reads the exit
# status: 0 when the list is complete, even when it's empty, 3 when GitHub's
# results are partial or more matches exist than were printed, and 1 for any
# failure, whatever `gh` exited with. So a `gh` failure that happens to exit 3
# can't read as partial results.
#
# The search API rather than `gh search issues`, because only the API returns
# `incomplete_results` and `total_count`, and without them a cut-off list reads
# as complete. Words starting with `repo:`, `org:`, or `user:` are dropped, so
# words copied from another issue can't send the search to another repository.
set -uo pipefail

words=${1:-}
limit=${2:-10}
if [[ -z "$words" || ! "$limit" =~ ^[1-9][0-9]*$ ]]; then
  echo "usage: github-issue-search.sh <words> <limit>" >&2
  exit 2
fi

if ! repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner); then
  exit 1
fi

# `read -ra` splits on whitespace without expanding a `*` in the words into
# file names, which a bare `for word in $words` would do.
read -ra parts <<<"$words"
kept=()
for word in "${parts[@]}"; do
  case "$word" in
    repo:*|org:*|user:*) ;;
    *) kept+=("$word") ;;
  esac
done

page=$(( limit > 100 ? 100 : limit ))

# The first line carries the two fields the exit status needs, and each line
# after it is one match.
if ! out=$(gh api search/issues --method GET \
      -f q="${kept[*]} repo:$repo is:issue" -f per_page="$page" \
      --jq '"\(.incomplete_results) \(.total_count)", (.items[] | "#\(.number) \(.state) \(.title)")'); then
  exit 1
fi

read -r incomplete total <<<"$(head -n 1 <<<"$out")"
matches=$(tail -n +2 <<<"$out")
printed=0
if [[ -n "$matches" ]]; then
  printf '%s\n' "$matches"
  printed=$(wc -l <<<"$matches")
fi

if [[ "$incomplete" == "true" || "$total" -gt "$printed" ]]; then
  exit 3
fi
exit 0
