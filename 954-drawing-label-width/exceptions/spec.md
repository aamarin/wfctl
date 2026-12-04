# `spec` does not apply

No behavior change: docs/reference.md already says doctor warns about a drawing label that runs past the drawing's edge, and the width estimate flags labels that fit, so the fix makes the check match that. The warning gains a clause saying to open the drawing and check it, which is a copy edit to an existing warning. No significant design decision: one constant and one message string change, both cheap to undo. No ownership change: nothing moves between components.
