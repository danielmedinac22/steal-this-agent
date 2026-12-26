#!/usr/bin/env bash
# One new agent per round. State lives in PLAN.md and git. Usage: bash loop.sh [max rounds]
set -uo pipefail
max="${1:-10}"
plan="${PLAN:-PLAN.md}"
agent="${AGENT:-claude -p --permission-mode acceptEdits --allowedTools Bash(git:*),Bash(npm:*),Bash(pytest:*),Bash(python3:*)}"

git rev-parse --git-dir >/dev/null 2>&1 || { echo "Run this inside a git repo."; exit 1; }
branch="$(git branch --show-current)"
case "$branch" in main|master|"") echo "You are on '${branch:-no branch}'. Create a branch first."; exit 1;; esac
[ -f "$plan" ] || { echo "There is no $plan."; exit 1; }

read -r -d '' order <<ORDER || true
Read $plan. Take the first unchecked task and do only that one.
Search the code before you assume something is missing.
Run the proof command written in the task. If it passes, check the task off in $plan and commit everything together.
If it fails and you cannot fix it, add the exact error under the task, commit only $plan and stop.
Do not start a second task.
ORDER

idle=0
for ((round = 1; round <= max; round++)); do
  grep -q '^- \[ \]' "$plan" || { echo "Plan finished."; exit 0; }
  before="$(git rev-parse HEAD 2>/dev/null)"
  echo "Round $round of $max: $(grep -m1 '^- \[ \]' "$plan")"
  # Word splitting is intended: AGENT holds a command with its options.
  # shellcheck disable=SC2086
  set -f; printf '%s\n' "$order" | $agent; set +f
  if [ "$(git rev-parse HEAD 2>/dev/null)" = "$before" ]; then idle=$((idle + 1)); else idle=0; fi
  [ "$idle" -ge 2 ] && { echo "Two rounds without a commit. Stopping."; exit 2; }
done
grep -q '^- \[ \]' "$plan" && { echo "Reached $max rounds. $(grep -c '^- \[ \]' "$plan") tasks left."; exit 3; }
echo "Plan finished."
