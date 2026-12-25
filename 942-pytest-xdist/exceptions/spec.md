# `spec` does not apply

No behavior change: only this repository's test fixtures, dev dependencies, and the commands that run its tests change, and no wfctl command, output, or file does. No significant design decision: running the tests with four workers is a construction technique, but one commit undoes it. No ownership change: no value or abstraction moves between components.
