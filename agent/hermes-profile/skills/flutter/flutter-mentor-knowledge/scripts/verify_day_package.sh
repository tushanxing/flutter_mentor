#!/usr/bin/env bash
# 每日学习包验收脚本（L3 自检单的可执行版）
# 用法：bash verify_day_package.sh <Day号>    例：bash verify_day_package.sh 9
# 建议先拷到共享区再用：cp <skill>/scripts/verify_day_package.sh /Volumes/external/learning/flutter-learning/shared/tools/
# 检查：① 笔记 L3 要素 ② 引用的源码「文件:行号」是否真实存在（防幻觉）③ 练习无答案泄漏 ④ 模板/答案/项目
#      ⑤ macOS 部署目标（Xcode 27 要求 ≥12.0）⑥ analyze/test 精炼结果 ⑦ 汇总
set -u
DAY=${1:?用法: bash verify_day_package.sh <Day号>}
L=/Volumes/external/learning/flutter
S=/Volumes/external/learning/flutter-learning/shared
# SDK 定位：环境变量 FLUTTER_ROOT → PATH 上的 flutter 反推（先解符号链接）→ 旧硬编码回退
_flutter_root() {
  if [ -n "${FLUTTER_ROOT:-}" ] && [ -d "$FLUTTER_ROOT/packages/flutter" ]; then echo "$FLUTTER_ROOT"; return; fi
  local exe real root
  exe="$(command -v flutter 2>/dev/null)"
  if [ -n "$exe" ]; then
    real="$exe"
    if readlink -f "$exe" >/dev/null 2>&1; then real="$(readlink -f "$exe")"; fi
    root="$(dirname "$(dirname "$real")")"
    if [ -d "$root/packages/flutter" ]; then echo "$root"; return; fi
  fi
  echo "/opt/homebrew/share/flutter"
}
SDK="$(_flutter_root)/packages/flutter/lib/src"
NOTE="$L/day${DAY}_study.md"
EX="$L/exercises/day${DAY}"
PROJ="$L/exercises/day0${DAY}"
SOL="$S/solutions/day${DAY}"
pass=0; fail=0; warn=0
ok(){ echo "  OK   $1"; pass=$((pass+1)); }
no(){ echo "  FAIL $1"; fail=$((fail+1)); }
wn(){ echo "  WARN $1"; warn=$((warn+1)); }
chk(){ if eval "$2" >/dev/null 2>&1; then ok "$1"; else no "$1"; fi }

[ -f "$NOTE" ] || { echo "笔记不存在：$NOTE"; exit 1; }

# 参数化：按天调整这几条关键词（默认按布局/组件类 Day 的通用要素）
ROUTES_KW=${ROUTES_KW:-'知识来源|来源清单'}
MECH_KW=${MECH_KW:-'flex\.dart|basic\.dart|container\.dart|framework\.dart|gesture_detector\.dart|viewport\.dart|sliver\.dart|render'}
PROBE_DIR=${PROBE_DIR:-}

# 探针目录自动探测（probes/dayN_*）
if [ -z "$PROBE_DIR" ]; then
  found=$(ls -d "$S"/probes/day${DAY}_* 2>/dev/null | head -1)
  [ -n "$found" ] && PROBE_DIR="$found"
fi

echo "==================== ① 笔记 L3 要素 ===================="
chk "笔记存在" "[ -f '$NOTE' ]"
chk "有知识来源清单（多书章节）" "grep -qE '$ROUTES_KW' '$NOTE'"
chk "有口述验收句" "grep -qE '口述验收|要能口述' '$NOTE'"
chk "有一句话本质" "grep -qE '一句话本质|本质是' '$NOTE'"
chk "有边界对比" "grep -qE '边界对比|vs |对比' '$NOTE'"
chk "有常见坑" "grep -qE '常见坑|坑点|错在哪' '$NOTE'"
chk "有诊断视角" "grep -qE '诊断' '$NOTE'"
chk "有明确欠账" "grep -qE '欠账|未验证|没讲透' '$NOTE'"
chk "有源码行号引用" "grep -qE '$MECH_KW' '$NOTE'"
chk "有书章节痕迹（ov 原文引用）" "grep -qE '第[0-9一二三四五六七八九十]+章|ch[0-9]+' '$NOTE'"
chk "有学后自查题（问答关卡）" "grep -qE '自查题|问答关卡' '$NOTE'"
chk "有自查/自检清单" "grep -qE '自查清单|自检单' '$NOTE'"
chk "无 ___TODO___ 占位残留在笔记" "! grep -q '___TODO___' '$NOTE'"
echo "  ── 笔记行数：$(wc -l < "$NOTE")（基准 day7_study.md = $(wc -l < "$L/day7_study.md" 2>/dev/null)）"

# 自查题答案必须在 solutions 侧、不内嵌笔记（防答案泄漏的第二处）
if grep -qE '^\s*(答案[:：]|【答案】|参考答案[:：])' "$NOTE"; then
  no "笔记里疑似内嵌了自查题答案（应另存 shared/solutions/day${DAY}/）"
else
  ok "笔记未内嵌答案（答案应在 shared/solutions/day${DAY}/）"
fi

echo "==================== ② 源码「文件:行号」抽检（防幻觉）===================="
CITES=$(grep -oE '[a-z_]+\.[a-z]+\.dart ?(:| L|l)[0-9]+' "$NOTE" | tr ' ' '\n' | sed 's/^L//;s/^l//;s/^://' | sort -u)
if [ -z "$CITES" ]; then
  wn "笔记里抽不到任何 文件:行号 引用（若确实无机制节才算正常）"
else
  while IFS= read -r cite; do
    [ -n "$cite" ] || continue
    f=${cite%%:*}; n=${cite##*:}
    p=$(find "$SDK" -name "$f" 2>/dev/null | head -1)
    if [ -z "$p" ]; then no "引用源码文件不存在：$f（$cite）"; continue; fi
    total=$(wc -l < "$p" | tr -d ' ')
    if [ "$n" -gt "$total" ]; then no "行号超界：$f:$n（该文件共 $total 行）"; continue; fi
    echo "  ── $f:$n → $(sed -n "${n}p" "$p" | tr -s ' ' | cut -c1-90)"
  done <<< "$CITES"
  echo "  ↑ 逐条人工确认：打出的行是否就是笔记声称的东西（脚本只能查存在性，符号对不对要眼看）"
fi

echo "==================== ③ 练习 / 答案 / 项目 / 探针 ===================="
chk "README 存在" "[ -f '$EX/README.md' ]"
chk "模板 >=3 个" "[ \$(ls '$EX'/exercise*.dart 2>/dev/null | wc -l) -ge 3 ]"
chk "练习目录无 <details> 折叠答案" "! grep -rq '<details>' '$EX'"
chk "练习目录无 solution 文件" "[ \$(ls '$EX'/solution* 2>/dev/null | wc -l) -eq 0 ]"
chk "答案目录 >=3 个文件" "[ \$(ls '$SOL'/*.dart 2>/dev/null | wc -l) -ge 3 ]"
chk "day0N 项目存在" "[ -d '$PROJ' ]"
chk "冒烟测试已覆盖 counter 模板测试" "! grep -qE 'MyHomePage|_counter|incrementCounter' '$PROJ/test/widget_test.dart'"
if [ -d "$PROJ/macos" ]; then chk "macOS 部署目标 ≥12.0（仅 macOS；Xcode 27 要求，跑 fix_macos_deploy_target.sh）" "! grep -q 'MACOSX_DEPLOYMENT_TARGET = 10\.' '$PROJ/macos/Runner.xcodeproj/project.pbxproj'"; fi
if [ -n "$PROBE_DIR" ]; then
  chk "探针目录存在（$PROBE_DIR）" "[ -d '$PROBE_DIR' ]"
  chk "探针 RESULTS.md 存在" "[ -f '$PROBE_DIR/RESULTS.md' ]"
else
  wn "未找到探针目录（应为 shared/probes/day${DAY}_*）"
fi

for f in "$EX"/exercise*.dart; do
  [ -f "$f" ] || continue
  grep -q '___TODO___' "$f" && no "模板含 ___TODO___ 占位（会让 analyze 报错）：$(basename "$f")"
done

echo "==================== ④ analyze / test ===================="
run_analyze(){ # $1=路径 $2=标签
  ( cd "$PROJ" && flutter analyze "$1" 2>&1 | grep -E 'No issues found|issues? found' | tail -1 | sed "s/^/  [$2] /" )
}
if [ -d "$PROJ" ]; then
  echo "  [day0$DAY] analyze 项目:"
  ( cd "$PROJ" && flutter analyze 2>&1 | grep -E 'No issues found|issues? found' | tail -1 | sed 's/^/    /' )
  echo "  [day0$DAY] flutter test:"
  ( cd "$PROJ" && flutter test 2>&1 | grep -E 'All tests passed|Some tests failed|tests? passed' | tail -1 | sed 's/^/    /' )
  # 模板 / 答案必须在 Flutter 项目内 analyze（直接对 exercises 或 solutions 目录跑会报一片假 error）
  for pair in "$EX:模板" "$SOL:答案"; do
    d=${pair%%:*}; tag=${pair##*:}
    if ls "$d"/*.dart >/dev/null 2>&1; then
      mkdir -p "$PROJ/lib/_verify_${tag}"
      cp "$d"/*.dart "$PROJ/lib/_verify_${tag}/" 2>/dev/null
      run_analyze "lib/_verify_${tag}" "${tag} analyze"
      rm -rf "$PROJ/lib/_verify_${tag}"
    fi
  done
  chk "临时验证目录已清理（lib/ 只剩当前在做的那份）" "[ -z \"$(ls '$PROJ'/lib/_verify_* 2>/dev/null)\" ]"
else
  no "项目目录缺失，跳过 analyze/test"
fi

echo "==================== ⑤ 汇总 ===================="
echo "  OK=$pass  FAIL=$fail  WARN=$warn"
[ "$fail" -eq 0 ] && echo "  🎉 自检单全过（行号符号仍须人工确认第②段输出）" || echo "  ⚠️ 有 FAIL 项，返工后再交付"
