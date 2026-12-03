# `spec` does not apply

No behavior change: nothing a wfctl user runs or reads changes, and no state persists between runs; CI gains a coverage summary that the accepted testing-policy record already describes. No significant design decision: a pinned dev dependency and one CI step fall under construction technique but revert in one commit, and the policy already decided report-without-threshold. No ownership change: nothing moves between components.
