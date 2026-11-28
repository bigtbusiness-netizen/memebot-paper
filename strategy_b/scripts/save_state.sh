#!/usr/bin/env bash
# Copy strategy B state (SQLite DB + SUMMARY.md + trades.csv + log) into the state-b worktree and push.
set -u
cd "${GITHUB_WORKSPACE:-.}"
W=state-b-wt
[ -d "$W" ] || { echo "save_state_b: no worktree"; exit 0; }
cp -f strategy_b/data/bot.db "$W/bot.db" 2>/dev/null || true
cp -f strategy_b/out/SUMMARY.md "$W/SUMMARY.md" 2>/dev/null || true
cp -f strategy_b/out/trades.csv "$W/trades.csv" 2>/dev/null || true
mkdir -p "$W/runs"; cp -f strategy_b/bot.log "$W/runs/${RUN_TAG:-local}.log" 2>/dev/null || true
cd "$W"
git add -A
if git diff --cached --quiet; then echo "save_state_b: nothing new"; exit 0; fi
if [ -n "${GMGN_API_KEY:-}" ] && git diff --cached -a | grep -qF -- "$GMGN_API_KEY"; then
  echo "save_state_b: LEAK DETECTED, refusing to commit"; git reset -q; exit 1
fi
git commit -q -m "state-b: ${RUN_TAG:-local} $(date '+%Y-%m-%d %H:%M %Z')"
for i in 1 2 3; do
  if git push -q origin HEAD:state-b; then echo "save_state_b: pushed"; exit 0; fi
  git pull -q --rebase origin state-b || true
  sleep 5
done
echo "save_state_b: push failed"
