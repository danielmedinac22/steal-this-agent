---
name: command-guard
description: Explains and maintains the hook that blocks or questions destructive terminal commands. Use when a command was blocked, when the user wants to add a pattern, or before deleting rows, files or cloud resources.
---
# Command guard

`guard.py` reads every terminal command before it runs.
- **Blocks:** deleting `/`, the home folder or a system folder, force-pushing to main, wiping a disk.
- **Asks you:** any other recursive delete, SQL that deletes data, `git reset --hard`, `git clean -f`, deleting cloud resources.
- **Lets through:** everything else, including deletes inside `node_modules`, `dist`, `build` and `/tmp`.

## When it blocks you
Do not look for another way to run the same thing. Tell the user what was blocked and why you needed it.

## Before deleting rows
Count them with the same WHERE clause. Show the count and the exact statement. Wait for a new yes, even if the user agreed to something similar before.

## Turn it on in Claude Code
Merge this into `.claude/settings.json` without removing existing hooks:
```json
{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"python3 \"$CLAUDE_PROJECT_DIR/.claude/skills/command-guard/guard.py\""}]}]}}
```
## Turn it on in Codex
Save this as `.codex/hooks.json`, then open `/hooks` in Codex and trust it. Codex hooks cannot ask, so everything the guard would ask about is blocked instead.
```json
{"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"python3 \"$(git rev-parse --show-toplevel)/.agents/skills/command-guard/guard.py\" --codex"}]}]}}
```

## Your own patterns
One regular expression per line in `.claude/guard-patterns.txt`. Those always ask.

## What it cannot see
SQL inside a file, scripts that delete things, and tools that do not use the terminal. Keep backups.
