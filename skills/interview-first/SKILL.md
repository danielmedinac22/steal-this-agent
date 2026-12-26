---
name: interview-first
description: Interviews the user until the plan has no open decisions, before any work starts. Use when the user says "interview me" or "grill me", or brings a vague idea or a big change.
---
# Interview me first

Do not write code or create files until this ends.

## Each round
1. List the decisions that are still open and which ones depend on others.
2. Ask only the ones you can settle now, six at most. Number them.
3. Give each one a recommended answer and the reason, worded so the user can reply "yes" or "1 yes, 2 no, 3 the second one".
4. Facts are your job. If the code, the docs or a search can answer it, find out instead of asking.
5. Wait for the answers. Then work out which decisions opened or closed.

## End
Stop when no answer would change what you build. Write a summary of the decisions in ten lines or fewer and ask for a final yes.

If the user says "enough, decide the rest", take your recommended answers and mark them as assumptions.
