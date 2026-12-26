---
name: llm-wiki
description: Turns articles, PDFs, transcripts and notes into a linked wiki the agent maintains. Use when the user says "add this to the wiki", asks a question the wiki may answer, or asks to clean the wiki.
---
# Wiki the agent keeps

`raw/` holds the sources. Never edit it. `wiki/` is yours to write and reorganize.

## Add a source
1. Save it in `raw/` and read all of it.
2. Tell the user the three to five points that matter. Ask what to emphasize.
3. Write `wiki/<source>.md` with a summary and a link to the raw file.
4. Update every page the source affects: people, concepts, open questions. Link both ways.
5. If it contradicts an existing page, keep both claims, name the source of each and mark the conflict.
6. Add one line to `wiki/index.md` and one to `wiki/log.md`: `## [YYYY-MM-DD] ingest | title`.

## Answer a question
1. Read `wiki/index.md` first, then only the pages you need.
2. Cite the page behind every claim.
3. If the answer took real work, save it as a new page and index it.
4. If the wiki does not cover it, say what source is missing.

## Clean it
Look for contradictions, claims a newer source replaced, pages nobody links to and links to pages that do not exist. List them and wait for a yes before you rewrite.
