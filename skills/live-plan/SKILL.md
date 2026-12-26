---
name: live-plan
description: Keeps long tasks on track by rewriting the plan after every step. Use for any task with more than five steps, or when the user says the agent lost the thread.
---
# Plan that stays in view

## Start
Write `todo.md`:
```
Goal: <the user's request, in their words>
Done when: <what they will be able to see or run>
- [ ] step
## Failed attempts
## Where things are
```

## After every step
1. Rewrite `todo.md`: check off what is finished, fix the next steps with what you just learned.
2. Read the Goal line again. If the next step does not serve it, change the step.
3. If something failed, add it under Failed attempts with the exact error. Do not try the same thing twice.
4. Save large results to a file and keep only the path or the link under Where things are.

## Finish
Compare the result with "Done when". If something is missing, it goes back on the list. Tell the user what is done, what is not, and where the files are.
