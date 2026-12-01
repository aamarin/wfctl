"""Tests for wfctl pipeline inference and status/next commands (migrated from pfms test_storyctl.py)."""
from __future__ import annotations

import types
from datetime import date

from typer.testing import CliRunner

from tests.conftest import ACCEPTABLE_RECORD, CLEAN_SPEC, structured, write_design_record, write_plan_review
from wfctl import _completion
from wfctl._pipeline import _current_step_name, infer_pipeline
from wfctl._pipeline import _infer_steps as _infer_pipeline
from wfctl.cli import app

runner = CliRunner()
NS = types.SimpleNamespace


# ─── _infer_pipeline helpers ─────────────────────────────────────────────────

def _names(steps) -> list[str]:
    return [s.name for s in steps]


STEP_NAMES = [
    "brainstorm", "specify", "clarify", "plan",
    "tasks", "analyze", "decompose", "implement", "review", "pre-open",
]

class TestInferPipeline:
    def test_step_names_always_present(self, storyctl_dir: NS) -> None:
        steps = _infer_pipeline(None, storyctl_dir.repo_root)
        assert _names(steps) == STEP_NAMES

    # brainstorm
    def test_a_design_document_alone_does_not_finish_brainstorm(
        self, storyctl_dir: NS
    ) -> None:
        """The artifact is `design.md`; the step is the boundary question.

        This asserted `done` on the file alone, which is what let a design that
        drew a boundary and recorded nothing read as finished. The same shape
        `implement` already refuses: every box ticked is not a passing
        definition of done.
        """
        storyctl_dir.make_spec_artifact("brainstorm")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[0].state == "in_progress"
        assert steps[0].annotation is not None
        assert "no architecture record" in steps[0].annotation

    def test_a_record_written_for_this_change_finishes_brainstorm(
        self, storyctl_dir: NS
    ) -> None:
        """The other side of the gate, asserted where the state is computed
        rather than only through the CLI — a record in the working tree answers,
        whatever its status."""
        storyctl_dir.make_spec_artifact("brainstorm")
        arch = storyctl_dir.repo_root / "docs" / "architecture"
        arch.mkdir(parents=True, exist_ok=True)
        (arch / "a-boundary.md").write_text(ACCEPTABLE_RECORD)
        write_design_record(arch)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[0].state == "done"

    def test_brainstorm_pending_when_nothing_has_happened_yet(self, storyctl_dir: NS) -> None:
        """An empty feature dir is not a pipeline that skipped its first step.

        It read `skipped` before #74, so a brand-new feature was drawn as having
        passed brainstorm by and was routed to the middle of the pipeline.
        """
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[0].state == "pending"

    def test_brainstorm_skipped_once_a_later_step_has_run(self, storyctl_dir: NS) -> None:
        """`skipped` needs evidence that the pipeline moved on without a design."""
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[0].state == "skipped"

    # specify
    def test_specify_done_when_spec_md_has_no_markers(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\nNo markers here.\n"))
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "done"

    def test_specify_in_progress_when_markers_present(self, storyctl_dir: NS) -> None:
        # the form the templates actually emit — bracketed literal never matches it.
        # everything after the colon is synthetic: the check reads the prefix only.
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify",
            content=structured("# Spec\n\ntest text [NEEDS CLARIFICATION: this question text is ignored]\n"),
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "in_progress"

    def test_specify_in_progress_when_bare_marker_present(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify", content=structured("# Spec\n\n[NEEDS CLARIFICATION] something\n")
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "in_progress"

    # clarify — gated on the `## Clarifications` section, not on specify's markers
    def test_clarify_done_when_clarifications_section_present(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "done"

    def test_clarify_in_progress_when_marker_free_spec_has_no_section(
        self, storyctl_dir: NS
    ) -> None:
        # the regression: a confidently written spec used to skip clarify entirely
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\nClean.\n"))
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "done"
        assert steps[2].state == "in_progress"

    def test_clarify_in_progress_when_markers_present(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content="[NEEDS CLARIFICATION] fix me\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"

    def test_clarify_in_progress_when_markers_survive_the_section(
        self, storyctl_dir: NS
    ) -> None:
        # clarify caps at 5 questions and may leave categories Deferred, so a spec can
        # carry both the section and unresolved markers. Marking clarify done there
        # routes back to /speckit.specify with auto: true, which rewrites spec.md.
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify",
            content=structured("# Spec\n\n[NEEDS CLARIFICATION: still open]\n\n## Clarifications\n\n- Q: a\n"),
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"
        assert _current_step_name(steps) == "clarify"

    def test_clarify_in_progress_when_heading_word_is_on_the_next_line(
        self, storyctl_dir: NS
    ) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\n##\nClarifications\n"))
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"

    def test_clarify_skipped_when_spec_predates_the_gate(self, storyctl_dir: NS) -> None:
        # plan.md means planning already passed where clarify now sits, so an
        # in-flight story keeps moving instead of being sent back to clarify a spec
        # its implementation is already built on
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\nNo section.\n"))
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n- [ ] t2\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "skipped"
        assert _current_step_name(steps) != "clarify"
        assert dict(infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root))["clarify"]

    def test_clarify_not_bypassed_when_markers_survive(self, storyctl_dir: NS) -> None:
        # plan.md must not bypass markers: they are clarify's actual job, and ▶ is
        # what keeps _current_step_name routing here instead of back to specify
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify", content=structured("# Spec\n\n[NEEDS CLARIFICATION: open]\n\n## Clarifications\n")
        )
        storyctl_dir.make_spec_artifact("plan")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"
        assert _current_step_name(steps) == "clarify"

    def test_clarify_in_progress_when_no_plan_yet(self, storyctl_dir: NS) -> None:
        # same spec without plan.md is a new story, not an in-flight one — it stops
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\nNo section.\n"))
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"

    def test_clarify_not_started_when_spec_absent(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "pending"

    def test_clarify_ignores_section_heading_in_fenced_block(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify", content=structured("# Spec\n\n```\n## Clarifications\n```\n")
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[2].state == "in_progress"

    # plan
    def test_plan_done_when_plan_md_exists(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        write_plan_review(storyctl_dir.spec_dir)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[3].state == "done"

    def test_plan_not_started_when_absent(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[3].state == "pending"

    # tasks
    def test_tasks_done_when_tasks_md_exists_no_open_checkboxes(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] task 1\n- [x] task 2\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[4].state == "done"

    def test_tasks_is_unfinished_when_the_file_holds_no_checkbox(
        self, storyctl_dir: NS
    ) -> None:
        """Inverted by #308; it pinned `done` here, which is the defect itself.

        A file of prose satisfied this step and then `implement`, because
        "no open checkbox" was how both spelled finished. `test_tasks_hold_a_task`
        carries the reproduction and the rest of the consequence.
        """
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="# Tasks\n\nno checkboxes here\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[4].state == "in_progress"

    def test_tasks_done_when_open_checkboxes(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] done\n- [ ] not done\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[4].state == "done"

    def test_tasks_not_started_when_absent(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[4].state == "pending"

    # analyze
    def test_analyze_done_when_requirements_exists(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        storyctl_dir.make_spec_artifact("analyze")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[5].state == "done"

    def test_analyze_not_started_when_absent(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[5].state == "pending"

    # decompose
    def test_decompose_done_when_delivery_exists(self, storyctl_dir: NS) -> None:
        for step in ["brainstorm", "analyze"]:
            storyctl_dir.make_spec_artifact(step)
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        storyctl_dir.make_spec_artifact("decompose")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[6].state == "done"

    def test_decompose_skipped_when_absent_and_all_tasks_done(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n- [x] t2\n")
        storyctl_dir.make_spec_artifact("analyze")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[6].state == "skipped"

    def test_decompose_not_started_when_absent_and_tasks_incomplete(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [ ] t1\n")
        storyctl_dir.make_spec_artifact("analyze")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[6].state == "pending"

    # implement
    def test_implement_done_when_all_tasks_checked(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n- [x] t2\n")
        storyctl_dir.make_spec_artifact("analyze")
        storyctl_dir.make_spec_artifact("decompose")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[7].state == "done"

    def test_implement_in_progress_when_open_tasks(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n- [ ] t2\n")
        storyctl_dir.make_spec_artifact("analyze")
        storyctl_dir.make_spec_artifact("decompose")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[7].state == "in_progress"

    def test_implement_done_when_sentinel_present(self, storyctl_dir: NS) -> None:
        """Work done outside the skill leaves `t2` unticked. The record's copy
        holds `t2` incomplete too, which is what says the record accepted it
        as finished; a record with no copy no longer can (#264)."""
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n- [ ] t2\n")
        storyctl_dir.make_spec_artifact("analyze")
        storyctl_dir.make_spec_artifact("decompose")
        sentinel = storyctl_dir.spec_dir / _completion.RECORD
        sentinel.parent.mkdir(parents=True, exist_ok=True)
        sentinel.write_text(_completion.render("- [x] t1\n- [ ] t2\n", date(2026, 7, 8)))
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[7].state == "done"

    # cascading ○
    def test_cascade_after_first_non_done_step(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content="[NEEDS CLARIFICATION] fix\n")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "in_progress"
        assert steps[2].state == "in_progress"
        assert steps[3].state == "pending"
        assert steps[4].state == "pending"
        assert steps[5].state == "pending"
        assert steps[6].state == "pending"
        assert steps[7].state == "pending"

    def test_no_spec_dir_all_steps_not_started(self, storyctl_dir: NS) -> None:
        steps = _infer_pipeline(None, storyctl_dir.repo_root)
        assert all(s.state == "pending" for s in steps)

    def test_zero_byte_file_treated_as_absent(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        (storyctl_dir.spec_dir / "plan.md").write_text("")
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[3].state == "pending"

    def test_specify_done_when_marker_in_inline_code(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify", content=structured("Use `[NEEDS CLARIFICATION]` as the marker pattern.\n")
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "done"

    def test_specify_done_when_marker_in_fenced_block(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify",
            content=structured("```\nExample: [NEEDS CLARIFICATION] goes here\n```\n"),
        )
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "done"

    def test_no_cascade_from_in_progress_step(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content="[NEEDS CLARIFICATION] fix\n")
        storyctl_dir.make_spec_artifact("plan")
        write_plan_review(storyctl_dir.spec_dir)
        steps = _infer_pipeline(storyctl_dir.spec_dir, storyctl_dir.repo_root)
        assert steps[1].state == "in_progress"
        assert steps[3].state == "done"


# ─── wfctl status ────────────────────────────────────────────────────────────

class TestStatus:
    def test_status_output_fully_done(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        storyctl_dir.make_spec_artifact("analyze")
        storyctl_dir.make_spec_artifact("decompose")
        result = runner.invoke(app, ["status"])
        assert result.exit_code == 0
        for name in STEP_NAMES:
            assert name in result.output
        assert "●" in result.output

    def test_status_missing_spec_dir_exits_zero(self, storyctl_dir: NS) -> None:
        import shutil
        shutil.rmtree(str(storyctl_dir.spec_dir))
        result = runner.invoke(app, ["status"])
        assert result.exit_code == 0
        assert "○" in result.output
        assert "no spec dir found" in result.output

    def test_next_writes_next_step_for_in_progress(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        runner.invoke(app, ["next"])
        next_step_md = storyctl_dir.agent_dir / "next-step.md"
        assert next_step_md.exists()
        content = next_step_md.read_text()
        assert "/speckit.plan" in content

    def test_next_auto_true_for_plan(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "auto: true" in content

    def test_next_auto_true_for_a_marked_spec(self, storyctl_dir: NS) -> None:
        """A standing marker routes to clarify and lets the run enter it (#325).

        Named for `false` until #325, when the table stopped saying so. The state
        is the same one and the routing half is unchanged; what moved is whether
        an unattended run may act on it. Re-entering clarify is what resolves a
        marker, so pausing here asked a human to do the step's own job.
        """
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact(
            "specify", content="test text [NEEDS CLARIFICATION: this question text is ignored]\n"
        )
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "/speckit.clarify" in content
        assert "auto: true" in content

    def test_next_routes_to_clarify_on_marker_free_spec(self, storyctl_dir: NS) -> None:
        # used to route straight to /speckit.plan, skipping the clarify gate
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=structured("# Spec\n\nNo markers.\n"))
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "/speckit.clarify" in content
        # The routing is what this test is named for and is unchanged. The flag
        # beside it moved in #325 and is asserted here only so a silent flip back
        # cannot hide behind a test that reads the same file.
        assert "auto: true" in content

    def test_next_auto_true_for_analyze(self, storyctl_dir: NS) -> None:
        """#325. Named for `false` until the evidence caught up with the step.

        `analyze` reads three artifacts and writes a report; what it could not do
        before #307 was leave a reviewer anything to check, so passing it without
        a human meant passing it on its own word.
        """
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        write_plan_review(storyctl_dir.spec_dir)
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "/speckit.analyze" in content
        assert "auto: true" in content

    def test_next_auto_false_for_tasks(self, storyctl_dir: NS) -> None:
        """#501. Named for `true` until the plan review put a stop before `tasks`.

        The state is the same one, a plan ready to become tasks, and it now
        carries a clean review, since without one the plan review is what is
        current. What moved is whether an unattended run may act on it: an
        attended run stops here so a person reads the plan first (FR-003).
        """
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        write_plan_review(storyctl_dir.spec_dir)
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "/speckit.tasks" in content
        assert "auto: false" in content

    def test_next_writes_completion_when_all_done(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        storyctl_dir.make_spec_artifact("plan")
        storyctl_dir.make_spec_artifact("tasks", content="- [x] t1\n")
        write_plan_review(storyctl_dir.spec_dir)
        storyctl_dir.make_spec_artifact("analyze")
        storyctl_dir.make_spec_artifact("decompose")
        storyctl_dir.pre_opened()
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "complete" in content.lower() or "PR" in content or "end-session" in content

    def test_next_no_spec_dir_suggests_the_first_step(self, storyctl_dir: NS) -> None:
        """It named specify, from when an absent design read as "skipped".

        A feature nothing has happened to now reads `brainstorm ○ ← current`
        whether or not the directory exists, and `status` prints that. A
        `next-step.md` naming a different step is the drift `next` is the single
        writer of.
        """
        import shutil
        shutil.rmtree(str(storyctl_dir.spec_dir))

        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()

        assert "/speckit.brainstorm" in content
        assert "next: /speckit.brainstorm" in runner.invoke(app, ["status"]).output

    def test_next_creates_agent_dir_if_missing(self, storyctl_dir: NS) -> None:
        import shutil
        shutil.rmtree(str(storyctl_dir.agent_dir))
        assert not storyctl_dir.agent_dir.exists()
        runner.invoke(app, ["next"])
        assert (storyctl_dir.agent_dir / "next-step.md").exists()

    def test_next_includes_continuation_line(self, storyctl_dir: NS) -> None:
        storyctl_dir.make_spec_artifact("brainstorm")
        storyctl_dir.make_spec_artifact("specify", content=CLEAN_SPEC)
        runner.invoke(app, ["next"])
        content = (storyctl_dir.agent_dir / "next-step.md").read_text()
        assert "Run this command to continue." in content
