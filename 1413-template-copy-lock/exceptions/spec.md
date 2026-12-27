# `spec` does not apply

No behavior change: only the test fixtures change, so a user of wfctl sees nothing new and no state is saved between runs. No significant design decision: a few lines turn off Git's automatic maintenance in the repositories the tests build, and one commit undoes it. No ownership change: the same builders still make the same repositories, and nothing moves between components.
