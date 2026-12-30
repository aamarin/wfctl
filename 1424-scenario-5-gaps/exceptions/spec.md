# `spec` does not apply

No behavior change: the accepted spec for #1424 already says what the list of plan edits has to do (FR-003 and FR-007), and the code doesn't match it when a shell command and another agent's edit overlap, or when a heading sits in a block of code after a list item's. No significant design decision: live_scenarios/ starts using markdown-it-py, which wfctl already installs, and one commit could undo that. The maintainer approved it. No ownership change: nothing moves between components.
