#!/bin/bash
# Prepare the automation's own checkout: a git worktree at <repo>/.daily-guides-worktree, reset to origin/main.
# The daily task works ONLY there, so the owner's own checkout (and any unfinished edits in it) is never touched.
# Prints the worktree path on the last line.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
# if this script runs from inside the worktree, use the main repo instead
MAIN="$(git -C "$REPO" worktree list --porcelain | awk 'NR==1 && /^worktree /{print substr($0,10)}')"
WT="$MAIN/.daily-guides-worktree"

grep -qxF '.daily-guides-worktree/' "$MAIN/.git/info/exclude" 2>/dev/null || echo '.daily-guides-worktree/' >> "$MAIN/.git/info/exclude"

git -C "$MAIN" fetch --quiet origin main
if [ ! -e "$WT/.git" ]; then
  git -C "$MAIN" worktree prune
  git -C "$MAIN" worktree add --quiet --detach "$WT" origin/main
else
  git -C "$WT" rebase --abort >/dev/null 2>&1 || true
  git -C "$WT" checkout --quiet --detach
  git -C "$WT" reset --quiet --hard origin/main
  git -C "$WT" clean -fdq          # removes leftovers of a failed run; keeps ignored caches
fi
echo "worktree at origin/main $(git -C "$WT" rev-parse --short HEAD), free disk: $(df -h "$MAIN" | awk 'NR==2{print $4}')"
echo "$WT"
