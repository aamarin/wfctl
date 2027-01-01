# `spec` does not apply

No behavior change: only test code changes, and what wfctl and the live scenario runner do stays the same. No significant design decision: the shared test repository moves into the folder the suite's other templates already use, which one commit could undo. No ownership change: nothing moves between wfctl's components.
