# `spec` does not apply

No behavior change: the light run picks the same tests and gives the same verdict, and only the number of pytest workers changes, in a script this repository runs on itself. No significant design decision: it changes how this repository's tests are run, but one commit undoes it. No ownership change: changed_tests.py still picks the tests and still decides the worker count, and nothing is saved between runs.
