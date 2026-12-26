---
name: ship-it
description: Commits, pushes and opens the pull request in one step.
disable-model-invocation: true
allowed-tools: Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git checkout *) Bash(git switch *) Bash(git add *) Bash(git commit *) Bash(git push *) Bash(gh pr create *)
---
# Ship it

Run `git status`, `git diff HEAD`, `git branch --show-current` and `git log --oneline -5` together. Then:

1. On main or master? Create a branch named after the change.
2. Look for things that must not go up: keys, `.env` files, large files, leftovers from debugging. If you find one, stop and say so.
3. Run the project's test command if there is one. If it fails, stop and show the failure.
4. Add the files that belong to this change by name. One commit, with a message in the style of the recent ones.
5. Push the branch. Never force it.
6. Open the pull request with `gh pr create`: what changed, why and how it was tested.

Reply with the link and nothing else.
