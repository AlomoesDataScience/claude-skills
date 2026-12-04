#!/bin/bash
# mkwt.sh SLUG [COMMIT]: a src worktree at COMMIT (default HEAD) + the main tree's uncommitted work, staged (the worker's own edits show as git diff)
set -e
P="<workspace>/Projects/Our Games/4x Game Engine"; S="$P/src"; W="$P/.claude/worktrees/src-$1"
BASE="${2:-$(git -C "$S" rev-parse HEAD)}"; git -C "$S" worktree add --detach "$W" "$BASE" >/dev/null 2>&1
cd "$S"; { git ls-files -m; git ls-files -o --exclude-standard | grep -v '^\.claude/'; } | sort -u > /tmp/mkwt-$1.list
rsync -a --files-from=/tmp/mkwt-$1.list "$S/" "$W/"
cd "$W"; git add -A; echo "$W: $(git diff --cached --stat | tail -1)"
