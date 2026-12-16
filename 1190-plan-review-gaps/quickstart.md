# Quickstart: check the change by hand

1. In a feature folder with two recorded plan review rounds, run `uv run wfctl corrections --plan PR-001`. It lists each correction and exits 0.
2. Move one file out of `findings/plan-review/` and run it again. It prints the count as unknown, names what's missing, and exits 1. Every other finding's count is unknown too, whichever round is missing. Put the file back.
3. Run `uv run wfctl check security-findings` on a feature branch of this repository. It exits 0, since the trunk sets `file_security_findings` to `true`.
4. In a scratch clone, run `git remote set-head origin <feature branch>` and repeat step 3. It exits 1.
5. Run `uv run wfctl install-skills --agent claude`, then run `/plan-review` in a live session for cases C33 to C39, C47, and C48 in `test-plan.md`.
