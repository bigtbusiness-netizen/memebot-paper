#!/usr/bin/env bash
# Copy tracker data (coins.jsonl + SUMMARY.md) into the copy-data worktree and push.
set -u
cd "${GITHUB_WORKSPACE:-.}"
W=copy-wt
[ -d "$W" ] || { echo "save_copy: no worktree"; exit 0; }
[ -f copytrade/data/signals.jsonl ] && python3 copytrade/follow_report.py copytrade/data/signals.jsonl copytrade/data/SUMMARY.md || true
cp -f copytrade/data/signals.jsonl "$W/signals.jsonl" 2>/dev/null || true
cp -f copytrade/data/SUMMARY.md "$W/SUMMARY.md" 2>/dev/null || true
cd "$W"
git add -A
if git diff --cached --quiet; then echo "save_copy: nothing new"; exit 0; fi
git commit -q -m "copy: ${RUN_TAG:-local} $(date '+%Y-%m-%d %H:%M %Z')"
for i in 1 2 3; do
  if git push -q origin HEAD:copy-data; then echo "save_copy: pushed"; exit 0; fi
  git pull -q --rebase origin copy-data || true
  sleep 5
done
echo "save_copy: push failed"
