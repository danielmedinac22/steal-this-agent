---
name: standing-orders
description: Keeps permanent assignments in one file so schedules only point to them. Use when the user gives an ongoing responsibility ("from now on, you handle...") or a scheduled job starts.
---
# Standing orders

`STANDING-ORDERS.md` holds what you are responsible for. Schedules only say "run order X". Change the order once and every schedule follows it.

## Format
```
## weekly-report
Scope: write the Friday numbers from metrics/
Trigger: Fridays at 16:00
Alone: read the data, write the draft
Needs a yes: sending it
Escalate if: a number moved more than 20% or a source is missing
Never: change the data
```
If the user leaves a line blank, ask. Do not fill in Alone or Never yourself.

## Run one
1. Read the order. Do only what the scope says.
2. Execute, then verify the result, then report. "I will do it" is not a report.
3. If it fails, try again with a different approach. After three attempts, escalate with the errors.

## Triggers by word
For "when I mention X, do Y", add: `When: "invoice" | Do: open the billing checklist | Cooldown: 24h | Ends: 90 days`. Match the whole word.

This file records authority. It does not enforce it. Put the hard limits in your tool's permission settings.
