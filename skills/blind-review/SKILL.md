---
name: blind-review
description: Gets a second opinion from a fresh agent that is not told what you concluded. Use before an architecture choice, a migration, a security change or any decision that is expensive to undo.
---
# Blind review

A reviewer that knows your answer tends to agree with it.

## Steps
1. Write your claim and why it matters. Keep it to yourself.
2. Prepare the smallest package that can be judged:
   - the artifact: the diff, the query or the plan
   - the contract: what it must do, and its limits
   - any evidence against it that you already have
3. Remove your reasoning and your conclusion.
4. Start a subagent with a clean context. Send only the package and this order: "Find what is wrong with this. List each problem with the input that triggers it. If you find none, say what you checked."
5. Sort each finding:
   - **real:** fix it
   - **contract unclear:** the package was ambiguous, rewrite it and ask again
   - **accepted:** a known cost, write it down
   - **noise:** say why
6. Repeat after fixing. Stop when only trivial findings remain, or after three rounds.

Report the findings you rejected too. The user may disagree with you.
