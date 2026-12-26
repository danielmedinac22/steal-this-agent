---
name: numbered-spec
description: Turns a request into numbered requirements, then checks the result against each number. Use before building a feature ("spec this") and when reviewing one ("check it against the spec").
---
# Numbered spec

## Write the spec
1. Read the relevant code first. Never ask what the code already answers.
2. Ask one to four questions per round. Stop when two engineers reading the answers would build the same behavior.
3. Write `specs/<slug>.md`:
   - `AC-1`, `AC-2`...: behavior someone can observe.
   - `NG-1`, `NG-2`...: what this change must not touch.
   - Manual test: steps for a person.
4. If it is more than one day of work, split it.
5. The user marks it `Status: ready`. You never do.

## Build it
Start only from a spec marked ready. When you finish, write one line of evidence for each AC and one line showing each NG stayed as it was.

## Check it
Best done in a new session, or by a different agent.
1. Review one exact commit and name it.
2. Go through each AC and NG. Tag each problem: `AC`, `DEFECT` or `SECURITY`.
3. Tests that did not run are not passing tests.
4. After two failed fix rounds, mark it stuck and hand it to a person.
5. The reviewer never merges.
