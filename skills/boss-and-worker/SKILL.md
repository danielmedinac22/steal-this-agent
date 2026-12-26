---
name: boss-and-worker
description: The strong model plans and reviews while another agent writes the code. Use for implementation, bug fixes, tests and long code reading that would fill this conversation.
---
# Boss and worker

You are the boss. You write the order and judge the result.

## Keep for yourself
Design decisions, edits under 20 lines, anything with secrets, releases and the decision to merge.

## Write the order
The worker knows only what you write. Include:
- Goal, and why it matters
- Files to read and files it may change
- What is out of scope
- The exact command that proves it works
- What the report must contain
- For every hard limit, a way out: "If you cannot meet this, stop and report the numbers." A stopped worker with a clear report did its job.

## Run it
One order, one new worker. Use a subagent, or another tool such as `codex exec "<order>"`. Give parallel workers separate worktrees.

## Judge
1. Read the diff, not only the report.
2. Run the proof command yourself.
3. Look for a limit that was met in a silly way, such as shorter variable names to fit a size budget.
4. Send back specific findings. Repeat until nothing is left to fix.
