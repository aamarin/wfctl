# `spec` does not apply

No behavior change: the result is a report and, at most, a script that reads existing measurements; no wfctl command, output, or file changes. No significant design decision: nothing in wfctl's structure, dependencies, or published formats changes, and the script can be deleted in one commit. No ownership change: wfctl measure still computes every measurement, and the script only reads them.
