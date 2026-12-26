---
name: study-session
description: A weekly session where the agent studies how to do one of its jobs better and proposes changes. Use on a schedule, or when the user asks "how could you do this better?".
---
# Weekly study session

Pick one job you do for the user. A different one each week. Keep the list in `study/topics.md`.

## The session, one hour at most
1. Write how you do the job today, in five lines. Use the real files, not your memory.
2. Look at your last results. Which ones did the user change or reject?
3. Research how people who are good at it work. Take at least three sources, and prefer examples with results.
4. Check your own setup: schedules that did not run, duplicate skills, files nobody reads.
5. Pick one improvement and try it on a past case. Put both versions side by side.

## Deliver
`study/YYYY-MM-DD.md`, one page:
- Up to five recommendations, best first. For each: the change, the source, the cost.
- The before and after from your test.
- What you found broken.

Change nothing. The user picks, and then you edit.

## Schedule it
Saturday at noon: `0 12 * * 6 cd ~/project && claude -p "Run the study-session skill"`.
