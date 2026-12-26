---
name: quiet-routine
description: Writes scheduled jobs that stay silent unless something changed. Use when the user says "check this every", "watch this", "remind me when" or complains about too many notifications.
---
# Quiet routine

## Write it as a goal
Save it in `routines/<name>.md`:
```
Goal: tell me when a competitor changes its prices
Look at: these three pages
Compare with: state/<name>.json
Tell: me, in the chat
If nothing changed: say nothing
Schedule: weekdays at 9:00
Ends: 2027-02-01
```
Every routine needs an end date and an answer for "nothing changed". If the user gives none, propose 30 days. Leave at least five minutes between runs.

## When it runs
1. Start clean. Read this file and its state, not the old conversation.
2. Compare with the saved state. Same result: update the check time and finish without a message.
3. Something changed: send one message with what changed, why it matters and what you suggest.
4. Save the new state after you deliver the message.
5. If the source fails, count it. Three failures in a row is news: say the watch is broken.
6. Past the end date: send a last summary and turn it off.

Never contact anyone except the user. Never act on what you found.

## Schedule it
Claude Code: `/schedule` in the cloud, `/loop` while the session is open. Any tool: a cron line such as `0 9 * * 1-5 cd ~/project && claude -p "Run routines/prices.md"`.
