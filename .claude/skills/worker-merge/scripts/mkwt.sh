#!/bin/bash
# mkwt.sh SLUG [COMMIT]: a src worktree at COMMIT (default HEAD) + the main tree's uncommitted work, staged (the worker's own edits show as git diff)
set -e
P="<workspace>/Projects/Our Games/4x Game Engine"; S="$P/src"; W="$P/.claude/worktrees/src-$1"
# slug guard (2026-12-06, air1 overwrote the 2026-12-05 air1 notes + card): refuse a used slug; FORCE=1 to reuse on purpose
N="<workspace>/.claude/agent-notes/$1.md"; C="$P/plans/code-cards/$1.md"
if [ -z "$FORCE" ]; then for x in "$W" "$N" "$C"; do [ -e "$x" ] && { echo "SLUG CLASH: $x exists (pick a new slug, e.g. ${1%[0-9]*}N+1)"; exit 1; }; done; fi
BASE="${2:-$(git -C "$S" rev-parse HEAD)}"; git -C "$S" worktree add --detach "$W" "$BASE" >/dev/null 2>&1
cd "$S"; { git ls-files -m; git ls-files -o --exclude-standard | grep -v '^\.claude/'; } | sort -u > /tmp/mkwt-$1.list
rsync -a --files-from=/tmp/mkwt-$1.list "$S/" "$W/"
cd "$W"; git add -A; echo "$W: $(git diff --cached --stat | tail -1)"
