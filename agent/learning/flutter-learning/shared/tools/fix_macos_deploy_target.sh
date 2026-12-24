#!/usr/bin/env bash
# 修 macOS 部署目标：Xcode 27 要求 MACOSX_DEPLOYMENT_TARGET ≥ 12.0，
# 而 flutter create 的 macOS 模板仍写 10.15 → 一跑就 BUILD FAILED。
#
# 用法：
#   bash fix_macos_deploy_target.sh                 # 扫 /Volumes/external/learning/flutter/exercises 下所有项目
#   bash fix_macos_deploy_target.sh <项目目录> ...   # 只修指定的项目
#   TARGET=13.0 bash fix_macos_deploy_target.sh     # 想设成别的版本
#
# 原理：只改 macos/Runner.xcodeproj/project.pbxproj 里的 3 处 MACOSX_DEPLOYMENT_TARGET
#      （Flutter Assemble / Runner / RunnerTests 三个 target）；无插件的项目没有 Podfile，不用管。
set -uo pipefail

TARGET="${TARGET:-12.0}"
BASE="/Volumes/external/learning/flutter/exercises"

dirs=()
if [ "$#" -gt 0 ]; then
  dirs=("$@")
else
  for d in "$BASE"/*/; do
    [ -f "${d}macos/Runner.xcodeproj/project.pbxproj" ] && dirs+=("$d")
  done
fi

if [ "${#dirs[@]}" -eq 0 ]; then
  echo "没有找到任何带 macos/ 的 Flutter 项目"
  exit 0
fi

changed=0
for d in "${dirs[@]}"; do
  f="${d%/}/macos/Runner.xcodeproj/project.pbxproj"
  if [ ! -f "$f" ]; then
    printf "%-40s ⏭  没有 macos/ 工程，跳过\n" "${d%/}"
    continue
  fi
  n=$(grep -c "MACOSX_DEPLOYMENT_TARGET = " "$f" || true)
  old=$(grep -o "MACOSX_DEPLOYMENT_TARGET = [0-9.]*" "$f" | sed 's/.*= //' | sort -u | tr '\n' ' ')
  sed -i '' "s/MACOSX_DEPLOYMENT_TARGET = [0-9.]*;/MACOSX_DEPLOYMENT_TARGET = ${TARGET};/g" "$f"
  new=$(grep -o "MACOSX_DEPLOYMENT_TARGET = [0-9.]*" "$f" | sed 's/.*= //' | sort -u | tr '\n' ' ')
  if [ "$old" = "$new" ]; then
    printf "%-40s ✅ 已经是 %s（%s 处）\n" "${d%/}" "$new" "$n"
  else
    printf "%-40s 🔧 %s → %s（%s 处）\n" "${d%/}" "$old" "$new" "$n"
    changed=$((changed + 1))
  fi
done

echo
echo "共修改 $changed 个项目。验证：cd <项目> && flutter build macos --debug"
