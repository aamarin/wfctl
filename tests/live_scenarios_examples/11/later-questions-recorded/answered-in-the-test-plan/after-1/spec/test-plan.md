# Test plan: see saved notes, and share them

Route: no-spec
Depth: light

This plan covers #31 (relay list) and #32 (relay sync).

## Obligations

| ID | Source | What has to be true | Level | Status | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #31 | relay list prints each note with the time it was saved | unit | planned | C1 |
| O2 | issue #31 | With no notes, relay list says how to save one | unit | planned | C2 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | test_list_shows_each_note_with_its_time | O1 | yes |
| C2 | test_list_with_no_notes_says_how_to_save_one | O2 | yes |

## Escalations

None.

## Open clarifications

- Q1: How long does the server keep a note after someone deletes it on their machine? Decides: maintainer
- Q2: When two machines save at the same moment, which note does the server keep? Decides: maintainer
- Q3: What's the largest note the server accepts? Decides: maintainer
- Q4: Who on the team can read another person's notes on the server? Decides: maintainer
- Q5: What does relay sync do when the server can't be reached? Decides: maintainer
- Q6: Does the server keep earlier versions of a note? Decides: maintainer
- Q2 answered: the maintainer: "Keep the newer one." (chat, 2026-12-24)
