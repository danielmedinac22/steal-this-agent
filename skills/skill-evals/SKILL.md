---
name: skill-evals
description: Tests one skill against real cases and improves it one small change at a time. Use when the user says a skill "sometimes works", asks to test a skill, or wants it improved overnight.
---
# Test a skill, then improve it

## Prepare, with the user
1. Read recent results of the skill. Find the four or five failures that repeat.
2. Build `evals/<skill>/cases/<n>/` from real work: `input.md`, `great.md` (an answer the user approves) and `notes.md`. Aim for 20 cases, at least a third of them hard. Move five to `holdout/`.
3. Write three to six yes or no questions in `evals/<skill>/grader.md`. "Unsure" counts as no.
4. The user grades ten results by hand. If the grader disagrees with them, fix the questions before going on.

## Loop
1. Run every case three times and record the pass rate. That is the baseline.
2. Make one small change to `SKILL.md`. Never touch the cases, the grader or the holdout.
3. Run again. Better: keep it. Same or worse: undo it.
4. Add a line to `evals/<skill>/log.md`: the change, the rate before, the rate after.
5. Stop at 20 rounds or 95%.
6. Run the holdout once. If it scores much lower than the rest, the skill memorized the cases. Say so.

Use a different model for grading when you can. Leave the new version in a branch. The user decides if it goes live.
