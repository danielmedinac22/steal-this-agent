---
name: fresh-worker
description: Builds a plan task by task, with a new agent for each one and a separate reviewer. Use when there is a written plan with several tasks.
---
# A new worker for every task

Keep the state in `.work/<plan>/progress.md`. If the conversation is cut, that file says where to continue.

## For each task, one at a time
1. Note the current commit.
2. Write `brief-<n>.md`: goal, files, limits and the command that proves it. Do not paste the conversation.
3. Start a new subagent with the brief. It writes `report-<n>.md` and returns three lines: status, commits, test result.
4. Start a different subagent as reviewer. It gets the brief, the report and the diff as files. It must answer two questions separately:
   - Does it do what the brief says, no more and no less?
   - Is the code good?
5. Never tell the reviewer what to ignore.
6. Problems? Rounds 1 to 3 go to the same worker. Rounds 4 and 5 go to a new worker on a stronger model. After that, write a decision for each open problem.
7. Update `progress.md`.

## At the end
Review the whole branch once, with the strongest model.

## Stop and ask only if
An action cannot be undone, it affects security or something outside this folder, or the plan itself is wrong.
