---
name: past-mistakes
description: Searches the project's notes on past bugs before touching code, and saves a new note after each confirmed fix. Use before fixing a bug, looking into a failure or building a feature, and again when a fix is confirmed.
---
# Past mistakes

Look at what already went wrong here before you change anything.

## Before you touch code
1. Pick the words to search: the symptom as the user said it, the file or function names, and the error text. Try another word for the same thing too.
2. Search all the notes, not only their titles: `grep -ril -e "empty" -e "cart.py" docs/mistakes`. If the project keeps its notes elsewhere, such as `postmortem/`, use that folder.
3. Open every note that looks related and read it to the end. "Still open" often names the next bug.
4. Check the note against the code of today. A note is a lead. The code may have changed.
5. Say what you found in one line: the note and what it changes in your plan. If there is nothing, say so and go on. Never invent a past case.

## While you work
If your fix repeats something a note says did not work, stop and choose another way.

## After the fix is confirmed
Save one note in `docs/mistakes/YYYY-MM-DD-short-name.md`. Skip typos and anything nobody would get wrong again.

```
# What the user saw, in their words
Files: every file involved
Cause: why it happened, not only where
Fix: what changed, and what you tried that did not work
Checked: how you know it works
Lesson: one sentence that would have prevented it
Still open: places with the same problem, or "nothing"
```

- If the same bug came back, update the old note and say why the first fix was not enough.
- If your fix closes something listed under "Still open", update that note too.
- Leave out passwords, keys and names of customers.

## Make it a habit
Offer to add this line to CLAUDE.md or AGENTS.md. Add it only after a yes:

`Before fixing a bug or building a feature, search docs/mistakes for related notes. After a confirmed fix, add one.`
