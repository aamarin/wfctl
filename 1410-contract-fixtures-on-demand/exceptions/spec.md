# `spec` does not apply

No behavior change: only the test suite's setup changes, so no wfctl user sees anything different and nothing new persists between runs. No significant design decision: a fixture in tests/conftest.py builds the sample repositories instead of the file's import, which one commit can undo. No ownership change: wfctl._contract.fixture_states still builds the repositories for both the tests and wfctl contract regenerate.
