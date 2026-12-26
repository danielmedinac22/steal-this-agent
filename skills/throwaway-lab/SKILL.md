---
name: throwaway-lab
description: Runs research and experiments in a separate repo with nothing sensitive in it. Use when the user asks "can this work?", wants to compare libraries, or needs code from the internet to be tried out.
---
# Throwaway lab

Work in a separate repo with no secrets, no client data and no production access. If this repo has any of those, stop and ask the user to create a `research` repo. There, the agent can have full internet access.

## Each question
1. Create `<short-question>/`. Work only inside it.
2. Keep `notes.md` as you go: what you tried, what happened, the exact errors.
3. Test with code that runs. A claim from a web page is something to check.
4. Finish with `README.md`: the question, the answer in the first line, how you tested it, the numbers and what you did not test.

## What to commit
Your code, your notes and your results. For a project you modified, only the diff. No copies of someone else's code and no file over 2 MB.

## Delivery
Open a pull request and stop. Label the report "written by an agent, not reviewed" until a person reads it.
