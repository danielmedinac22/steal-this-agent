---
name: fresh-loop
description: Prepares the plan for loop.sh, which starts a new agent for each task until the plan is finished. Use when the user wants the agent to work through a long list alone.
---
# New agent, same plan

Long chats get worse as they fill up. This loop starts from zero each time and keeps the state in files and git.

## Prepare, with the user
1. Create a branch. The script will not run on main.
2. Write `PLAN.md`: one line per task, `- [ ] task | proof: command`. Each task must fit in one session. Most important first.
3. Write the build and test commands in `AGENTS.md` or `CLAUDE.md`. No progress notes there.
4. Do one task by hand to confirm the test command works.

## Run
`bash .claude/skills/fresh-loop/loop.sh 10`

The number is the maximum of rounds. It stops earlier when the plan is finished, or when two rounds in a row produce no commit.

The agent may only run `git`, `npm`, `pytest` and `python3`. If your tests need another command, add it to the `agent=` line of the script.

To use another agent: `AGENT='codex exec --sandbox workspace-write' bash .agents/skills/fresh-loop/loop.sh 10`

## In the morning
Read `git log`, run the tests and try the result by hand. Expect some work to be left. The computer has to stay on.
