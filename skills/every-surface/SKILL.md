---
name: every-surface
description: Finds every place a change has to reach before calling it done. Use before finishing any feature, fix or rename, and whenever the user says "it works here but not there".
---
# Hit every surface

The usual mistake is a change that works in the place you tested and is missing everywhere else.

## Before you finish
Search the project. Do not answer from memory. Go through this list and mark each line **changed**, **not needed** (say why) or **missing**:

1. **Ways in.** Every screen, button, command, shortcut and API route that reaches this.
2. **Copies.** Other code that does the same thing its own way. Fix every copy or make them share one.
3. **Clients.** Web, desktop, mobile, command line, scheduled jobs.
4. **The way back.** If you can turn it on, can you turn it off, and see which one it is? A one-way door is a bug.
5. **Shape of the data.** Types, saved files, database, and anyone who reads them.
6. **Words.** Labels, translations, help text, docs that are now wrong.
7. **States.** Empty, loading, error, offline, no permission.

## Then
Fix the lines marked missing. If one is outside what the user asked for, do not touch it. List it and ask.

The first time you use this in a project, save its real list of surfaces in `docs/surfaces.md` and start from there next time.

## Report
Show the list with its marks. Leave out the lines that do not exist in this project.
