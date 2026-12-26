---
name: proof-audit
description: Blocks "done" until every requirement has evidence. Use before saying a task is finished, fixed, working or ready, and whenever the user asks "is it done?".
---
# Not done until proven

Treat the task as unfinished until this audit says otherwise.

## Audit
1. Go back to the user's request and list every requirement, including the small ones. Do not shrink the request to match what you built.
2. For each one, name the evidence that would prove it: a command and its output, a file, a screenshot.
3. Get that evidence now. Results from before your last change do not count.
4. Grade it:

| Grade | Meaning |
|---|---|
| proves | The evidence covers the whole requirement |
| weak | It covers part of it, or something close to it |
| missing | You did not check |
| contradicts | The evidence says it fails |

5. Anything below "proves" means you keep working.

## Blocked
Say "blocked" only after the same obstacle stops you three times with different approaches. Report what you tried and the one thing you need.

## Report
Show the table: requirement, evidence, grade. Then one line with what the user should check themselves.
