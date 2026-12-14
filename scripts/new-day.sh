#!/usr/bin/env bash
# 生成今天的笔记骨架。用法：./scripts/new-day.sh [日期，默认今天]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATE="${1:-$(date +%F)}"
FILE="$ROOT/notes/$DATE.md"

if [ -f "$FILE" ]; then
  echo "已经存在：$FILE"
  exit 0
fi

# 天数 = notes 目录下已有文件数 + 1
DAYS=$(find "$ROOT/notes" -name '*.md' ! -name '.*' | wc -l | tr -d ' ')
DAY=$((DAYS + 1))

mkdir -p "$ROOT/notes"
sed -e "s/YYYY-MM-DD/$DATE/" -e "s/第 N 天/第 $DAY 天/" "$ROOT/TEMPLATE.md" > "$FILE"
echo "已创建：$FILE"