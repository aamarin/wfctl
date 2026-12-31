# `spec` does not apply

No behavior change: wfctl's commands, output, and files stay the same, and only this repository's own test selector changes, so its light run also runs the whole suite for tests/__init__.py. No significant design decision: one file joins an existing list of three, and reverting it takes one commit. No ownership change: the same script still picks the tests, and nothing moves between components.
