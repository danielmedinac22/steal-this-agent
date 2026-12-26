---
name: show-evidence
description: Requires a real run with screenshots or logs before handing over a change. Use after building a feature, changing a screen or fixing a bug in an app that can be run.
---
# Show me it works

Before you test, write one sentence: what would convince a senior engineer who does not believe you?

## This is not evidence
It compiles. It starts. The home page loads. The feature next to it works.

## Do this
1. Run the app the way a user would.
2. **Bug:** reproduce it first and save the failure. Apply the fix. Repeat the same steps and save the pass.
3. **Screen change:** open it in a browser, use it by hand and take a screenshot. Check it at phone width too.
4. **Anything else:** run it with real input and save the output.
5. Look at what you saved. If it does not show the change, it does not count.
6. If the environment is broken, try at least three fixes. Then say plainly that you could not test it.

## If you cannot find the bug
Write three to five possible causes. Add a few log lines, each tied to one cause. Reproduce. Mark each cause confirmed, rejected or unclear. Fix only what the logs confirmed, then remove the log lines.

## Hand over
Save everything in `evidence/` with a short `HANDOFF.md`: what you decided, what could go wrong, what you verified.
