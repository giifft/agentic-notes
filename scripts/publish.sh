#!/usr/bin/env bash
# 重建索引 -> 提交 -> 推送。用法：./scripts/publish.sh "提交说明"
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MSG="${1:-更新笔记}"

cd "$ROOT"
python3 scripts/build_index.py

if git diff --quiet && git diff --cached --quiet; then
  echo "没有改动，跳过提交"
  exit 0
fi

git add -A
git commit -q -m "$MSG"
git push -q
echo "已推送：$MSG"