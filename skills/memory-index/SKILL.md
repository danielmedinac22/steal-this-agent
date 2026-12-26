---
name: memory-index
description: Project memory with a one-page index and one fact per file. Use when the user corrects you, states a preference or a decision, says "remember this", or asks to tidy the memory.
---
# One-page memory

`memory/MEMORY.md`, in the root of this project, is the index and the only file you read every time. Each line says where a fact lives, not the fact itself. If your tool has its own memory folder, do not use it for this: these files travel with the project.

## Save a fact
1. Skip it if the code, the git history or the docs already say it.
2. Look for a file that covers it. Update that one before you create another.
3. One fact per file, `memory/<slug>.md`:
```
---
type: user | feedback | project | reference
date: YYYY-MM-DD
---
The fact.
Why: the reason.
Apply: when it matters.
```
4. Add a line to the index, under 150 characters: `- [Title](slug.md): when to open it`.
5. Write real dates. "Next Thursday" means nothing in a month.

## Use a fact
Memory is a hint. If it names a file, a command or a setting, check that it still exists before you rely on it. If the project says otherwise, the project wins and you fix the memory.

## Tidy up, when asked or when the index passes 200 lines
1. Start with the facts the code contradicts. Delete those.
2. Merge duplicates into the older file.
3. Move any detail sitting in the index to its own file.
4. Report what you deleted and the evidence for it.
