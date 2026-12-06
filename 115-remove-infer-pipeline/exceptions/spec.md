# `spec` does not apply

No behavior change: no command or hook calls infer_pipeline, so removing it changes nothing a user runs or sees, and it adds no state. No significant design decision: it deletes one unused function from the underscore module _pipeline, which is not a published interface and is restored in one commit if ever needed; the imports between modules stay as they are. No ownership change: _infer_steps and _current_step_name already compute the pipeline state, and nothing moves between components.
