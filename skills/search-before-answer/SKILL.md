---
name: search-before-answer
description: Searches the user's own notes, docs and transcripts before answering. Use for any question about past work, decisions, clients or anything the user may have written down.
---
# Search before you answer

A snippet is a lead. It is not evidence.

## Search
1. Write down what you are looking for, and what would be a false match.
2. Run two searches:
   - exact words: names, codes, phrases the user would have typed
   - meaning: the same idea in other words
3. With qmd installed: `qmd search "<exact words>"` and `qmd query "<the question>"`. Without it: `rg -il "<word>|<synonym>"` over the notes folder.
4. Take the best three to five results and open the full documents with `qmd get <path>` or by reading the file.

## Answer
- Cite the file and the line for every claim.
- If two documents disagree, show both with their dates.
- If the search finds nothing, list the searches you ran and ask where else it could be.

## First-time setup
`npm install -g @tobilu/qmd`, then `qmd collection add ~/notes --name notes`, then `qmd embed`. It runs on the user's machine. Ask before installing it.
