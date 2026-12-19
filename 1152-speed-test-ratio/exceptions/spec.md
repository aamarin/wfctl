# `spec` does not apply

No behavior change: only tests in tests/test_sections.py change; wfctl's code and output are untouched. No significant design decision: the five fixed-time speed tests switch to the _growth ratio helper the file already has, which one commit could revert. No ownership change: nothing moves between components.
