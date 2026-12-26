---
name: keep-every-word
description: Finds what was said in past sessions by searching the saved transcripts word for word. Use when the user says "as we discussed", "what did we decide", "last time", or when a summary seems to have lost a detail.
---
# Keep every word

A hook saves the full conversation to `.agent/transcripts/` before it is compacted and when the session ends. Summaries lose details. These files do not.

## Look something up
1. Search before you answer: `grep -rin "<two or three likely words>" .agent/transcripts/*.md`
2. No match? Try synonyms, then names and file names from the same topic.
3. Open the match and read around it. The decision is often several messages later, and it may have been reversed.
4. Answer with the date and a short quote. If two sessions disagree, the newer one wins and you mention the older one.
5. Nothing found? Say you found nothing. Do not reconstruct it.

## Turn it on in Claude Code
Merge this into `.claude/settings.json` without removing existing hooks:
```json
{"hooks":{
  "PreCompact":[{"hooks":[{"type":"command","command":"python3 \"$CLAUDE_PROJECT_DIR/.claude/skills/keep-every-word/archive.py\""}]}],
  "SessionEnd":[{"hooks":[{"type":"command","command":"python3 \"$CLAUDE_PROJECT_DIR/.claude/skills/keep-every-word/archive.py\""}]}]
}}
```
This part reads Claude Code transcripts. It does not read the Codex format.

Add `.agent/transcripts/` to `.gitignore`. Transcripts can contain passwords and private data.
