---
name: measure-and-keep
description: Improves one number through many small experiments, keeping only what helps. Use when the user wants something faster, smaller, cheaper or more accurate and there is a command that measures it.
---
# Measure, then keep or undo

## Agree on this first
- The number, and whether lower or higher is better.
- The command that measures it.
- The files you may edit. You never edit the measurement or the tests.
- The limit: time per experiment, and a total number of experiments.

## Set up
1. Create the branch `experiment/<name>`.
2. Create `results.tsv` with the columns `commit  score  status  change`. Do not commit it.
3. Run the measurement without changes, three times. That is the baseline, and the difference between runs is the noise.

## Loop
1. Pick one idea and write it in one sentence. Change one thing.
2. Commit. Run the measurement and the tests. Send the output to `run.log` and read only the score.
3. Better by more than the noise, and tests pass: status `keep`.
4. Same or worse: status `discard`, then `git revert --no-edit HEAD`.
5. Crash: read the last 50 lines and try to fix it twice. Then status `crash` and revert.
6. Same score with simpler code counts as better.
7. After five discards in a row, read `results.tsv` and try a different kind of idea.

## Finish
Report the baseline, the final score, how many experiments were kept and the three changes that helped most. Run the measurement once more on data you did not use, if there is any.
