---
name: docs-worth-keeping
description: Writes down only what the code cannot say, and keeps one current version of it. Use when the user asks to document something, when a decision is made, or when a doc no longer matches the code.
---
# Docs worth keeping

## The test
Before each paragraph, ask: what would someone get wrong without this? If reading the code answers it, leave it out.

**Write down:** why a decision was made, limits that cross several files, traps that are hard to see, words the team uses in a special way.

**Leave out:** lists of files, functions, fields or settings, step-by-step tours of the code, version numbers, summaries of what you just changed. All of that goes stale.

## Where it goes
- A reason about one line: a short comment next to that line.
- A reason about several files: `docs/decisions.md`, under the topic it belongs to.
- A trap that could break something: the rules file the agent reads at the start (CLAUDE.md or AGENTS.md), in one or two lines.

## Keep one version
When a decision changes, rewrite the old text or delete it. Never add a second account below the first.

If you do not know the reason behind something odd, ask. Do not make one up.

## Report
Say what you wrote, what you removed and what you left out on purpose. "Nothing needs writing" is a good answer.
