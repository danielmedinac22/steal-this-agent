---
name: fading-memory
description: Long-term memory about people, companies and projects. Use at the start of a session, when the user mentions someone or something by name, when a fact changes, and for the weekly memory rewrite.
---
# Fading memory

Facts are never deleted. The ones nobody uses drop out of the summary and stay searchable.

## Where things go
- `memory/YYYY-MM-DD.md`: raw notes of the day. Append while you work.
- `life/{projects,areas,resources,archives}/<name>/summary.md`: read this first.
- `life/.../<name>/items.json`: every fact. Open it only when the summary is not enough.
- `life/user.md`: how the user likes to work. One preference per line.

Create a folder for a name only if it came up three or more times, has a direct relationship with the user, or is a major project. Otherwise leave it in the daily note.

## Fact format
```json
{"id":"acme-003","fact":"Renewal moved to March 2027","status":"active","supersededBy":null,"source":"memory/2026-12-26.md","lastAccessed":"2026-12-26","accessCount":1}
```

## Rules
1. Before you answer about a name, read its summary. Update `lastAccessed` and `accessCount` on the facts you used.
2. When a fact changes, add the new one. Set the old one to `"status":"superseded"` and point `supersededBy` at the new id.
3. If you cannot find a fact, say so. Never fill the gap from the conversation's tone.

## Weekly rewrite
Rebuild each `summary.md` from the active facts:
- Used in the last 7 days: at the top.
- Used 8 to 30 days ago: below.
- Not used for over 30 days: leave it out of the summary and keep it in `items.json`. Facts with a high `accessCount` stay longer.

Report how many facts were added, superseded and left out.
