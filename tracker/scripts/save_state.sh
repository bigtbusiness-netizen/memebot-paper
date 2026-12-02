#!/usr/bin/env bash
# Copy tracker data (coins.jsonl + SUMMARY.md) into the tracker-data worktree and push.
set -u
cd "${GITHUB_WORKSPACE:-.}"
W=tracker-wt
[ -d "$W" ] || { echo "save_tracker: no worktree"; exit 0; }
[ -f tracker/data/coins.jsonl ] && python3 tracker/report.py tracker/data/coins.jsonl tracker/data/SUMMARY.md || true
cp -f tracker/data/coins.jsonl "$W/coins.jsonl" 2>/dev/null || true
cp -f tracker/data/SUMMARY.md "$W/SUMMARY.md" 2>/dev/null || true
cd "$W"
git add -A
if git diff --cached --quiet; then echo "save_tracker: nothing new"; exit 0; fi
git commit -q -m "tracker: ${RUN_TAG:-local} $(date '+%Y-%m-%d %H:%M %Z')"
for i in 1 2 3; do
  if git push -q origin HEAD:tracker-data; then echo "save_tracker: pushed"; exit 0; fi
  git pull -q --rebase origin tracker-data || true
  sleep 5
done
echo "save_tracker: push failed"
