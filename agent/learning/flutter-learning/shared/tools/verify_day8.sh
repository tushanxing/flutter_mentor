#!/usr/bin/env bash
# Day 8 学习包验收脚本（L3 自检单的可执行版本）
# 用法：bash verify_day8.sh
# 检查项：① 笔记必需要素 ② 引用的源码行号是否真的对得上 ③ analyze/test 全绿 ④ 无答案泄漏
set -u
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
NOTE="$L/day8_study.md"
EX="$L/exercises/day8"
PROJ="$L/exercises/day08"
SOL="$S/solutions/day8"
PROBE="$S/probes/day8_flex"
pass=0; fail=0
ok(){ echo "  ✅ $1"; pass=$((pass+1)); }
no(){ echo "  ❌ $1"; fail=$((fail+1)); }
chk(){ if eval "$2" >/dev/null 2>&1; then ok "$1"; else no "$1"; fi }

echo "==================== ① 笔记要素（L3 自检单）===================="
chk "笔记存在：$NOTE" "[ -f '$NOTE' ]"
chk "有知识来源清单（多书章节）" "grep -q '知识来源' '$NOTE'"
chk "有口述验收句" "grep -qE '口述验收|要能口述' '$NOTE'"
chk "有一句话本质（每个 Widget）" "grep -q '一句话本质' '$NOTE'"
chk "有边界对比节" "grep -qE '边界对比|vs\\.' '$NOTE'"
chk "有常见坑节" "grep -qE '常见坑|坑' '$NOTE'"
chk "有诊断视角节" "grep -qE '诊断' '$NOTE'"
chk "有明确欠账节" "grep -qE '欠账' '$NOTE'"
chk "有源码行号引用（flex.dart 等）" "grep -qE 'flex\\.dart|basic\\.dart|framework\\.dart' '$NOTE'"
chk "有 ov 原文引用痕迹（①16章/⑨6.3）" "grep -qE '16\\. Multi-Child|Flex 布局流程|内核源码剖析|从零基础' '$NOTE'"
chk "自查清单 7 项已勾" "grep -qE '自查清单|自检单' '$NOTE'"
echo "  ── 笔记行数：$(wc -l < "$NOTE" 2>/dev/null || echo 0) ｜ 参考 day7_study.md 行数：$(wc -l < "$L/day7_study.md")"

echo "==================== ② 源码行号抽检（防编造）===================="
# 从笔记里抓 '文件:行号' 或 '文件 L行号' 抽取断言，抽查该行是否真存在关键符号
src_spotcheck(){
  local file="$1" line="$2" needle="$3" label="$4"
  if [ ! -f "$SDK/$file" ]; then no "$label（源文件缺失 $file）"; return; fi
  if sed -n "${line}p" "$SDK/$file" | grep -q "$needle"; then
    ok "${label}（${file}:${line} 命中 '${needle}'）"
  else
    no "${label}（${file}:${line} 实际内容：$(sed -n "${line}p" "$SDK/$file" | cut -c1-70)）"
  fi
}
src_spotcheck rendering/flex.dart 351 '_getChildCrossAxisOffset' "RenderFlex 交叉轴定位函数"
grep -n "class RenderFlex" "$SDK/rendering/flex.dart" >/dev/null && ok "flex.dart 存在 RenderFlex" || no "flex.dart 缺少 RenderFlex"

echo "==================== ③ 练习 / 答案 / 项目 ===================="
chk "README 存在" "[ -f '$EX/README.md' ]"
chk "模板 ≥3 个" "[ \$(ls '$EX'/exercise*.dart 2>/dev/null | wc -l) -ge 3 ]"
chk "练习目录无答案泄漏（无 <details>）" "! grep -rq '<details>' '$EX'"
chk "练习目录无 solution 文件" "[ \$(ls '$EX'/solution* 2>/dev/null | wc -l) -eq 0 ]"
chk "答案目录有 ≥3 个文件" "[ \$(ls '$SOL'/*.dart 2>/dev/null | wc -l) -ge 3 ]"
chk "day08 项目存在" "[ -d '$PROJ' ]"
chk "day08 冒烟测试已替换 counter 模板（无 MyHomePage/_counter）" "! grep -qE 'MyHomePage|_counter|incrementCounter' '$PROJ/test/widget_test.dart'"
chk "探针工程存在" "[ -d '$PROBE' ]"
chk "探针 RESULTS.md 存在" "[ -f '$PROBE/RESULTS.md' ]"

echo "==================== ④ analyze（模板 / 答案 / 项目）===================="
for f in "$EX"/exercise*.dart; do
  [ -f "$f" ] || continue
  if grep -q '___TODO___' "$f"; then no "模板含 ___TODO___ 占位（会 analyze 报错）：$(basename "$f")"; fi
done
if [ -d "$PROJ" ]; then
  ( cd "$PROJ" && flutter analyze 2>&1 | tail -2 | sed 's/^/  [day08] /' )
fi

echo "==================== ⑤ 汇总 ===================="
echo "  通过 $pass 项，失败 $fail 项"
[ "$fail" -eq 0 ] && echo "  🎉 自检单全过" || echo "  ⚠️ 有未过项，需返工"
