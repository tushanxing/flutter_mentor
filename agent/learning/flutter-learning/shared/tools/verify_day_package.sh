#!/usr/bin/env bash
# L3 学习包验收脚本（任意 Day 通用版）
# 用法：bash verify_day_package.sh <N>      例：bash verify_day_package.sh 9
# 检查：① 笔记要素 ② 引用源码行号抽检 ③ 练习/答案/项目/探针齐全 ④ 无答案泄漏 ⑤ analyze/test 状态
set -uo pipefail
N="${1:-9}"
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
NOTE="$L/day${N}_study.md"
EX="$L/exercises/day${N}"
PROJ="$L/exercises/day0${N}"
SOL="$S/solutions/day${N}"
pass=0; fail=0
ok(){ echo "  ✅ $1"; pass=$((pass+1)); }
no(){ echo "  ❌ $1"; fail=$((fail+1)); }
chk(){ if eval "$2" >/dev/null 2>&1; then ok "$1"; else no "$1"; fi; }

echo "==================== Day ${N} 学习包验收 ===================="
echo "--- ① 笔记要素（L3 自检单）---"
chk "笔记存在：$NOTE" "[ -f '$NOTE' ]"
chk "知识来源清单" "grep -q '知识来源' '$NOTE'"
chk "口述验收句" "grep -qE '口述验收|要能口述' '$NOTE'"
chk "一句话本质" "grep -q '一句话本质' '$NOTE'"
chk "边界对比" "grep -qE '边界对比|vs' '$NOTE'"
chk "常见坑" "grep -qE '常见坑|坑 ' '$NOTE'"
chk "诊断视角" "grep -qE '诊断' '$NOTE'"
chk "明确欠账" "grep -qE '欠账' '$NOTE'"
chk "源码行号引用" "grep -qE '\.dart.*L?[0-9]+|文件:行号' '$NOTE'"
chk "学后自查题（问答关卡）" "grep -qE '自查题|问答关卡' '$NOTE'"
chk "自查清单 7 项" "grep -qE '自查清单|自检单' '$NOTE'"
echo "  ── 笔记行数：$(wc -l < "$NOTE" 2>/dev/null || echo 0)"

echo "  ──【新规守门 · 2026-09-22 人话优先 + Dart 伴读（学习者两次反馈后加）】──"
# 自检单第 10 项：Dart 伴读小节（每篇强制，不再「按需」）
chk "有「🔤 今天的 Dart 语法 / Dart 渐进」小节" "grep -qiE '今天的 Dart 语法|Dart 渐进模块|Dart 语法要点' '$NOTE'"
# 自检单第 11 项：术语卡小节（叫什么/是什么/像什么）
chk "有「术语卡」小节" "grep -q '术语卡' '$NOTE'"
chk "  └ 术语卡含「像什么/比喻」" "grep -qE '像什么|比喻' '$NOTE'"
# 自检单第 11 项：机制结论要有人话句（🗣️/人话/大白话 标记）
if grep -qE '源码机制|💎 核心块' "$NOTE"; then
  if grep -qE '🗣️|人话|大白话' "$NOTE"; then ok "有源码机制小节 且 带「🗣️ 人话」两段式标记"; else no "含源码机制小节但【无人话标记】= 违第 11 项人话优先"; fi
else
  ok "（无源码机制小节，人话检查 N/A）"
fi

echo "--- ①b 贴码铁律（2026-09-16 新增 · 学习者反馈「只写行号看不懂」）---"
# 每处「文件:行号」引用必须配代码块：内联 或 对照册落点
chk "源码对照册存在 day${N}_source_appendix.md" "[ -f '$L/day${N}_source_appendix.md' ]"
chk "笔记里有指向对照册的导航" "grep -qE 'source_appendix|对照册' '$NOTE'"
# extract_refs.py：行号真实性校验（0 处假行号 / 越界）
_refs="$(python3 "$S/tools/extract_refs.py" "$NOTE" 2>/dev/null)"
chk "extract_refs：0 处假行号/越界" "printf '%s' \"$_refs\" | grep -q '校验问题 0 处'"
printf '%s\n' "$_refs" | grep '引用总数' | sed 's/^/  /' || true
# verify_inline_code.py：内联源码块与磁盘逐字一致（防导师/子Agent凭记忆手写）
_ivc="$(python3 "$S/tools/verify_inline_code.py" "$NOTE" 2>&1 || true)"
chk "verify_inline_code：内联源码与磁盘逐字一致" "printf '%s' \"$_ivc\" | grep -qE '逐字核对通过|0 处不一致'"
printf '%s\n' "$_ivc" | grep -E 'dart 代码块|不一致' | head -2 | sed 's/^/  /' || true

echo "--- ② 练习 / 答案 / 项目 / 探针 ---"
chk "练习 README" "[ -f '$EX/README.md' ]"
chk "模板 ≥3" "[ \$(ls '$EX'/exercise*.dart 2>/dev/null | wc -l) -ge 3 ]"
chk "无 <details> 答案折叠" "! grep -rq '<details>' '$EX'"
chk "无 solution 文件混入练习" "[ \$(ls '$EX'/solution* 2>/dev/null | wc -l) -eq 0 ]"
chk "模板无 ___TODO___ 占位" "! grep -rq '___TODO___' '$EX'"
chk "答案 ≥3 份" "[ \$(ls '$SOL'/*.dart 2>/dev/null | wc -l) -ge 3 ]"
if [ -d "$PROJ" ]; then
  chk "项目存在：$PROJ" "true"
  chk "macOS 部署目标 ≥12.0（Xcode 27 要求）" "! grep -q 'MACOSX_DEPLOYMENT_TARGET = 10\\.' '$PROJ/macos/Runner.xcodeproj/project.pbxproj'"
  chk "冒烟测试非 counter 模板" "! grep -qiE 'MyHomePage|_counter|incrementCounter|Counter increments smoke|byIcon\\(Icons.add\\)' '$PROJ/test/widget_test.dart'"
else
  echo "  ⏭ 项目 $PROJ 不存在（重学期=学员尚未新建，属正常）——项目内 3 项检查跳过，不判 ✅ 也不记 ❌"
fi
# 探针口径（2026-09-22 放宽）：day{N}_* 命名的工程，或笔记里引用的任意 probes/子目录（如 gd_hittest、buttons_disabled）
_PDIRS="$(ls -d "$S"/probes/day${N}_* 2>/dev/null; grep -oE 'probes/[a-zA-Z0-9_]+' "$NOTE" 2>/dev/null | sed "s|probes/|$S/probes/|" | sort -u)"
chk "探针工程存在（day{N}_* 或笔记引用）" "[ -n \"\$_PDIRS\" ]"
_PRES="no"; while IFS= read -r _pd; do [ -n "$_pd" ] && [ -e "$_pd/RESULTS.md" ] && _PRES="yes"; done <<< "$_PDIRS"
chk "探针 RESULTS.md" "[ \"\$_PRES\" = yes ]"

echo "--- ③ analyze / test ---"
if [ -d "$PROJ" ]; then
  ( cd "$PROJ" && flutter analyze 2>&1 | grep -E 'No issues|issues found' | tail -1 | sed 's/^/  [analyze] /' )
  ( cd "$PROJ" && flutter test 2>&1 | grep -E 'All tests passed|Some tests failed' | tail -1 | sed 's/^/  [test]    /' )
fi
if [ -d "$SOL" ] && [ -d "$PROJ" ]; then
  TMPD="$(mktemp -d)"; mkdir -p "$PROJ/lib/_verify"
  cp "$SOL"/*.dart "$PROJ/lib/_verify/" 2>/dev/null
  ( cd "$PROJ" && flutter analyze lib/_verify 2>&1 | grep -E 'No issues|issues found' | tail -1 | sed 's/^/  [答案 analyze（项目内）] /' )
  rm -rf "$PROJ/lib/_verify" "$TMPD"
fi

echo "--- ④ 汇总 ---"
echo "  通过 $pass 项，失败 $fail 项"
[ "$fail" -eq 0 ] && echo "  🎉 自检单全过" || echo "  ⚠️ 有未过项（含"生成中"的合理缺失），需核对"
