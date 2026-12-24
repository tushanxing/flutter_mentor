#!/usr/bin/env bash
# 验证 Flutter 练习答案 .dart 文件能否编译通过（flutter analyze）
#
# 用法:
#   verify_flutter_solutions.sh <练习目录> [文件glob，默认 "solution*.dart"]
#
# 示例:
#   verify_flutter_solutions.sh /Volumes/external/learning/flutter/exercises/day1
#   verify_flutter_solutions.sh ./day1 "exercise*.dart"
#
# 设计要点（来自 Day 1 实战，务必遵守）:
#   - 用 mktemp -d 建临时项目，避免 rm -rf 触发审批（这是子 Agent 超时的元凶）
#   - flutter create --platforms=web --empty 最快，不拉 Android/iOS 工具链
#   - flutter analyze 比 flutter run 快得多，且能查出 const/类型错误
#   - 临时目录留在 /tmp 下，macOS 会定期清理，无需手动删除（不要 rm -rf）
set -euo pipefail

DIR="${1:?用法: $0 <练习目录> [文件glob]}"
GLOB="${2:-solution*.dart}"

TMP=$(mktemp -d /tmp/flv_XXXXXX)
echo "临时项目目录: $TMP"

cd "$TMP"
flutter create app --platforms=web --empty >/dev/null 2>&1
cd app

count=0
for f in "$DIR"/$GLOB; do
  [ -e "$f" ] || { echo "⚠️ 未找到匹配 $GLOB 的文件，跳过"; continue; }
  echo "===== 验证 $(basename "$f") ====="
  cp "$f" lib/main.dart
  flutter analyze --no-pub 2>&1 | tail -8
  count=$((count+1))
done

echo "===== 完成：共验证 $count 个文件（临时目录 $TMP 可忽略）====="
