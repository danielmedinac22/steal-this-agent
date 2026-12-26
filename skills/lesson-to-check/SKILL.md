---
name: lesson-to-check
description: After a bug is fixed and confirmed, turns the lesson into something that prevents it from coming back. Use when a fix is verified, when the user says "that was the problem", or when the same mistake appears twice.
---
# Turn the lesson into a check

Run this once per solved problem, only after the fix is confirmed.

## Is it worth keeping?
Ask: without a record, would someone make this mistake again? If the answer is no, write nothing and say why in one sentence.

## Pick the first form that fits
1. **One way to do it.** If the mistake exists because there are two ways to do the same thing, propose removing one. Report it. Do not do it in this run.
2. **An automatic check.** A test, a type or a lint rule that fails when the mistake returns. Show it failing on the old code and passing on the new code.
3. **One line in `AGENTS.md` or `CLAUDE.md`.** Only if a machine cannot check it. State the rule and the reason in one sentence.
4. **A note in `docs/solutions/<slug>.md`.** For things that are hard to find: symptom, cause, fix and how to confirm it.

## If the lesson comes back
The note did not work. Move it up the list, from note to line or from line to check, and delete the old version.

Finish with the form you chose, the file you changed and why the forms above it did not fit.
