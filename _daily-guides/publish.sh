#!/bin/bash
# Commit everything in the automation worktree as the site owner and push it to origin/main.
#   _daily-guides/publish.sh "Daily guides 2026-12-05: <short list>"
# - Author/committer = the repo's own git identity (the owner's GitHub account pushes via the keychain).
# - The message is used as given, minus any AI attribution lines (owner's rule: no Claude/AI trailers).
# - Refuses to run outside the worktree or with a conflicted tree; retries the push after a rebase.
set -euo pipefail
WT="$(git rev-parse --show-toplevel)"
case "$WT" in */.daily-guides-worktree) ;; *) echo "publish.sh must run inside .daily-guides-worktree (now: $WT)"; exit 2;; esac
[ $# -ge 1 ] || { echo "usage: publish.sh \"commit message\""; exit 2; }

MSG="$(printf '%s\n' "$1" | grep -viE '^[[:space:]]*(co-authored-by:|generated (with|by)|🤖|signed-off-by: claude)' || true)"
[ -n "$(printf '%s' "$MSG" | tr -d '[:space:]')" ] || { echo "empty commit message"; exit 2; }

git add -A
if git diff --cached --quiet; then
  echo "nothing new to commit"
else
  # never publish scratch files or OS junk
  git diff --cached --name-only | grep -E '(^|/)\.DS_Store$|\.tmp$|~$|__pycache__/|\.pyc$' && { echo "junk files staged"; exit 3; }
  git commit --quiet -m "$MSG"
  git log -1 --format='committed %h as %an <%ae>: %s'
fi
# push whatever is not on origin yet (also re-runnable after a failed push)
git fetch --quiet origin main
[ "$(git rev-list --count origin/main..HEAD)" -gt 0 ] || { echo "origin/main already has everything"; exit 0; }

for attempt in 1 2 3; do
  OUT="$(GIT_TERMINAL_PROMPT=0 git push --quiet origin HEAD:main 2>&1)" && PUSHED=1 || PUSHED=0
  if [ "$PUSHED" = 1 ]; then
    echo "pushed $(git rev-parse --short HEAD) to origin/main"
    MAIN="$(git worktree list --porcelain | awk 'NR==1{print substr($0,10)}')"
    # keep the owner's checkout current, but only if it is clean and on main
    if [ -z "$(git -C "$MAIN" status --porcelain)" ] && [ "$(git -C "$MAIN" branch --show-current)" = "main" ]; then
      git -C "$MAIN" merge --quiet --ff-only origin/main 2>/dev/null && echo "owner's checkout fast-forwarded" || true
    fi
    exit 0
  fi
  if printf '%s' "$OUT" | grep -qiE 'could not read Username|terminal prompts disabled|Authentication failed|Device not configured|403'; then
    echo "push failed: no usable GitHub login for the command line ($OUT)"
    echo "The commit is kept in the worktree. Fix the login (see _daily-guides/README.md), then rerun publish.sh."
    exit 6
  fi
  echo "push rejected (attempt $attempt): $OUT; rebasing on origin/main"
  git fetch --quiet origin main
  git rebase --quiet origin/main || { git rebase --abort; echo "rebase conflict: not pushed"; exit 4; }
done
echo "push failed 3 times"; exit 5
