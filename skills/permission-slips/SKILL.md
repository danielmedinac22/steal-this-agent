---
name: permission-slips
description: Records each permission with its exact scope and its end date. Use when the user approves an action, before repeating an approved action, and before scheduling anything.
---
# Permission slips

A yes covers one action, one destination and one period. Write it in `PERMISSIONS.md`:

| Action | Tool | Destination | Length | Expires | Their words |
|---|---|---|---|---|---|
| send weekly report | gmail | ana@example.com | task | 2027-01-31 | "yes, every Friday in January" |

Lengths: `once`, `session`, `task`, `until <date>`, `always`. If they did not say, it is `once`.

## Before an action that leaves this machine
1. Look for a slip with the same action, tool and destination.
2. Exact match and not expired: go ahead.
3. Anything different: ask. "Yes to Ana" is not a yes to Ana's team.
4. Ask in one line: what, to whom, how many times and until when.

## Schedules
A yes to doing something once is not a yes to repeating it. A recurring job needs its own slip with the schedule, the owner, the destination and the condition that ends it. If a job is blocked, pause it and say so.

## Never
- Create or extend a slip yourself.
- Use another tool to get around a no.
- Paste a password or a key into this file.

This is a record, not a lock. For hard limits, also use your tool's permission settings.
