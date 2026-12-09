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
# as complete. Words starting with `repo:`, `org:`, `user:`, or `owner:` are
# dropped, so words copied from another issue can't send the search to another
# repository. `is:` and `state:` words are dropped too, since they narrow a
# search that has to cover open and closed issues.
#
# Each match's repository is checked as well, because GitHub may honour a
# qualifier this list misses, and a line carries no repository, so another
# repository's `#7` would read as this one's. A match left out that way makes
# the list shorter than GitHub's count, so the search reads as incomplete.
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
    repo:*|org:*|user:*|owner:*|is:*|state:*) ;;
    *) kept+=("$word") ;;
  esac
done
# With every word dropped, the query is the bare repository, and every issue
# in it would come back as a match.
if [[ ${#kept[@]} -eq 0 ]]; then
  echo "github-issue-search.sh: no words left to search for" >&2
  exit 2
fi

page=$(( limit > 100 ? 100 : limit ))

# The first line carries the two fields the exit status needs, and each line
# after it is one match.
if ! out=$(gh api search/issues --method GET \
      -f q="${kept[*]} repo:$repo is:issue" -f per_page="$page" \
      --jq '"\(.incomplete_results) \(.total_count)", (.items[]
        | select(.repository_url | endswith("/repos/'"$repo"'"))
        | "#\(.number) \(.state) \(.title)")'); then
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
