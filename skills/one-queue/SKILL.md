---
name: one-queue
description: Collects every decision the agents need from the user in one ranked list. Use when an agent needs an approval or a choice, and when the user says "what do you need from me?".
---
# One queue for decisions

Do not interrupt the user in the chat. Add the decision to `DECISIONS.md` and continue with work that does not depend on it.

## Format
```
## 1. Launch the new pricing page | from: web | blocks: launch | by: Tuesday
Recommendation: launch with the annual plan first.
Why: 7 of 9 test users picked it.
See: evidence/pricing.png, evidence/pricing.mp4
Options: yes | no | change: ____
```

## Rules
1. Order by what it blocks, then by date.
2. Always bring a recommendation. "What do you want to do?" is not a decision.
3. If it is about something visible, attach a screenshot or a short video.
4. Join duplicates. Remove what is no longer needed.
5. No more than seven at a time. The rest wait under `## Later`.

## When the user answers
1. Do it and move the entry to `decisions/YYYY-MM.md` with their exact words.
2. If the same preference shows up three times, write it in `JUDGMENT.md` and use it for the next recommendation.
3. If `JUDGMENT.md` contradicts itself, ask which line wins and delete the other.

Track how often the user changes your recommendation. That number should go down.
