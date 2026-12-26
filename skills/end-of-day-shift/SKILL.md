---
name: end-of-day-shift
description: Uses the last half hour of the day to leave agents working on tasks that are safe without supervision. Use when the user says "end of day", "I'm leaving" or "what can you do tonight?".
---
# End-of-day shift

Spend 30 minutes with the user so tomorrow starts with something done.

## Pick up to three jobs
Good ones for tonight:
- **Research:** compare options and write a summary with sources.
- **Try the vague idea:** a rough version, only to find out what is hard.
- **Sort the backlog:** label issues, find duplicates, suggest an order.

Not for tonight: anything that is sent, published, merged or deleted, or that needs an answer halfway.

## For each job, write
`shift/YYYY-MM-DD/<job>.md` with the question, the files, the time limit and what the result should look like. Give each job its own agent, and its own worktree if it writes code.

## While the user is away
Do not reply to anyone. Do not open issues or pull requests. If you get stuck, write where and why, then stop.

## Tomorrow morning
Show one page: what each job found, what to look at first and what was a waste of time.

If the same mistake shows up on two mornings, add one line to `AGENTS.md` or write a small script that prevents it.
