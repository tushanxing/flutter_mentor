#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_three_lane.py — 三路取料流水线的常驻回归校验

为什么常驻：`l3-output-standard.md` 自检单第 0 项「三路取料预检」原本只能人肉打勾。
本脚本把三件事变成可重跑的机器判据：
  A. `sdk_symbol.py` 的行为契约 —— 定位准、字符串内命中不算定义、--sdk 指错必须失败
  B. 产出文件里每个 SDK 行号引用 —— 该行必须真实存在；默认样张再逐条核对内容
  C. 规则层（AGENTS / l3 / SOUL / knowledge_map）三路流水线仍在位、旧口径未回流
退出码：0 全过；1 有失败项。

用法：
  python verify_three_lane.py                      # 校验默认样张
  python verify_three_lane.py --sample <笔记.md>    # 校验任意学习包（行号越界检查）
  python verify_three_lane.py --no-env             # 跳过 preflight/gap_ledger（快）
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]                       # <root>/flutter-learning/shared/tools
SDK_SYMBOL = HERE / "sdk_symbol.py"
SP = ROOT / "flutter-learning" / "shared" / "study-plans"
AGENTS = ROOT / "flutter" / "AGENTS.md"
DEFAULT_SAMPLE = ROOT / "flutter" / "samples" / "three_lane_setState.md"
# SOUL.md 在 profile 目录下：HERMES_HOME 正是该目录（勿当 hermes 根用，见技能 openviking-local-ops）
SOUL = Path(os.environ.get("HERMES_HOME") or "") / "SOUL.md"

# SDK 根定位复用 sdk_symbol.py，不重复实现（DRY）
sys.path.insert(0, str(HERE))
try:
    from sdk_symbol import find_sdk_root
    SDK_ROOT = find_sdk_root("") or Path(os.environ.get("FLUTTER_ROOT") or "C:/app/flutter")
except Exception:
    SDK_ROOT = Path(os.environ.get("FLUTTER_ROOT") or "C:/app/flutter")
SDK_LIB = SDK_ROOT / "packages" / "flutter" / "lib"

# 默认样张逐条核对内容：行号 -> 该行必须含的关键字
FRAMEWORK_CLAIMS = {
    1162: "setState", 1166: "called after dispose", 1192: "called in constructor",
    1010: "initState", 1486: "didChangeDependencies", 1038: "didUpdateWidget",
    1465: "build", 574: "build", 1053: "reassemble", 1254: "deactivate",
    1338: "dispose", 918: "abstract class State", 6093: "dependOnInheritedWidgetOfExactType",
}

results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), str(detail)))


def tool(args, timeout=240):
    r = subprocess.run([sys.executable, str(SDK_SYMBOL)] + args, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def py_run(script, timeout=300):
    r = subprocess.run([sys.executable, str(script)], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def contract():
    """A. 主干①取料工具的行为契约"""
    try:
        compile(SDK_SYMBOL.read_text(encoding="utf-8"), str(SDK_SYMBOL), "exec")
        check("sdk_symbol.py 语法 OK", True)
    except SyntaxError as e:
        check("sdk_symbol.py 语法 OK", False, f"line {e.lineno}: {e.msg}")
        return

    rc, out = tool(["setState", "--file", "framework.dart", "--body", "40", "--comments", "6"])
    check("setState 定位 framework.dart:1162", "src/widgets/framework.dart:1162" in out)
    check("标注父级类 class State", "(method in class State)" in out)
    check("假阳性清零（字符串内命中不算定义）", out.count("── [") == 1, f"{out.count('── [')} 处")
    check("文档注释取头部摘要句", "Notify the framework that the internal state" in out)
    check("多段字符串报错拼成整句",
          "for a widget that no longer appears in the widget tree" in out)

    rc, out = tool(["InkWell", "--kind", "class", "--limit", "1", "--body", "1", "--comments", "0"])
    check("顶层类不误标归属", "(class)" in out and "_InkResponseState" not in out)

    rc, _ = tool(["zzzNoSuchSymbol123"])
    check("无命中 exit 3", rc == 3, f"rc={rc}")
    rc, _ = tool(["setState", "--sdk", "C:/no-such-sdk-here"])
    check("--sdk 指错 exit 4（不静默回退到别的 SDK）", rc == 4, f"rc={rc}")

    rc, out = tool(["setState", "--file", "framework.dart", "--json", "--body", "20"])
    try:
        d = json.loads(out)
        one = d["definitions"][0]
        check("--json 定位与 enclosing 一致",
              one["line"] == 1162 and one["enclosing"] == "class State")
        check("--json 定义与引用分离", len(d["definitions"]) == 1 and d["reference_count"] > 0)
    except Exception as e:
        check("--json 定位与 enclosing 一致", False, e)


def refs_of(text):
    """抓产出文件里的 SDK 行号引用：`xxx.dart:1234`（含 `framework.dart:1162`、`ink_well.dart:1508`）"""
    return [(m.group(1), int(m.group(2))) for m in
            re.finditer(r'([A-Za-z0-9_./-]+\.dart):(\d{2,6})', text)]


def line_audit(sample):
    """B. 产出文件的行号引用必须真实存在（越界=假行号）；默认样张再逐条核内容。
    B 段（dayB*.md）规则禁止引 SDK 源码行号：0 处才合规，出现即 FAIL"""
    text = sample.read_text(encoding="utf-8", errors="replace")
    refs = refs_of(text)
    if sample.name.startswith("dayB"):
        detail = f"{len(refs)} 处" + ("" if not refs else "：" + ", ".join(f"{f}:{n}" for f, n in refs[:4]))
        check(f"{sample.name} 行号引用（B 段不引 SDK 源码，应为 0 处）", not refs, detail)
        return
    check(f"{sample.name} 含行号引用", bool(refs), f"{len(refs)} 处")
    bad, cache = [], {}
    for stem, lineno in ((Path(f).name, n) for f, n in refs):
        if stem not in cache:
            # 只在 packages/flutter/lib 下找：对整个 SDK 根 rglob 会扫进 .git/bin-cache，慢到超时
            cache[stem] = next((p for p in SDK_LIB.rglob(stem) if p.is_file()), None)
        path = cache[stem]
        if not path:
            bad.append(f"{stem}:{lineno}（SDK 里找不到该文件）")
            continue
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError as e:
            bad.append(f"{stem}:{lineno}（读文件失败 {e}）")
            continue
        if not 1 <= lineno <= len(lines):
            bad.append(f"{stem}:{lineno} 越界（该文件仅 {len(lines)} 行）")
    check(f"全部 {len(refs)} 处行号引用在 SDK 内真实存在", not bad, "; ".join(bad[:4]))

    if sample.resolve() == DEFAULT_SAMPLE.resolve():
        fw = SDK_LIB / "src" / "widgets" / "framework.dart"
        if not fw.is_file():
            check("framework.dart 可读", False, str(fw))
            return
        lines = fw.read_text(encoding="utf-8", errors="replace").splitlines()
        for n, needle in sorted(FRAMEWORK_CLAIMS.items()):
            got = lines[n - 1].strip() if n <= len(lines) else "<越界>"
            check(f"framework.dart:{n} 实含「{needle}」", needle in got, got[:70])
        cited = {n for f, n in refs if f.endswith("framework.dart")}
        check("样张未出现未经核对的 framework 行号", cited <= set(FRAMEWORK_CLAIMS),
              f"未核对: {sorted(cited - set(FRAMEWORK_CLAIMS))}")
        check("样张保留 B 段不引行号的告警", "B 段学习包禁止引用任何 SDK 源码" in text)


def rules():
    """C. 规则层流水线在位、旧口径未回流"""
    a = AGENTS.read_text(encoding="utf-8")
    check("AGENTS 取料流水线标题在位", "取料流水线（三课程共同铁律）——书不是主干" in a)
    check("AGENTS ①②③ 三级齐全", all(t in a for t in (
        "① 本机 SDK 源码 = 事实与行号权威", "② 官方文档 = 口径与推荐实践权威",
        "③ 白名单教材 = 讲法索引，不是依据")))
    check("AGENTS 命令表登记取料工具", "**取料① 源码符号定位**" in a)
    check("AGENTS 旧 L1/L2/L3 已退场",
          "**L1 = 本机 SDK / 官方文档" not in a and "**L3 = 网络检索**" not in a)

    l3 = (SP / "l3-output-standard.md").read_text(encoding="utf-8")
    check("l3 来源清单为三路记录", "三路取料记录（每块知识三条痕迹，缺任一条 = 返工）" in l3)
    check("l3 书不得充当机制或代码依据", "书不得充当机制或代码依据" in l3)
    check("l3 自检单第 0 项为三路预检",
          "**三路取料预检**" in l3 and "均已 `ov read` 读过原文" not in l3)

    k = (SP / "books_knowledge_map.md").read_text(encoding="utf-8")
    check("knowledge_map 定位为第 ③ 路讲法索引",
          "第 ③ 路（讲法索引）" in k and "**不作为机制或代码依据**" in k)

    if SOUL.is_file():
        s = SOUL.read_text(encoding="utf-8")
        check("SOUL 第 2 步为三路取料", "三路取料（顺序即优先级，书不是主干）" in s)
        check("SOUL 旧第 2 步已退场",
              "2. 查 `books_knowledge_map.md` 定位当日主题的多书章节" not in s)
    else:
        check("SOUL.md 存在（HERMES_HOME 未指向 profile 目录，本项跳过）", True, str(SOUL))


def env():
    """D. 环境自检未被本次改动破坏"""
    rc, out = py_run(HERE / "preflight_check.py")
    check("preflight A 档 exit 0", rc == 0, f"rc={rc}")
    check("preflight 书索引 11/11", "书索引 11/11" in out)
    rc, _ = py_run(SP / "tools/gap_ledger_check.py")
    check("gap_ledger_check exit 0", rc == 0, f"rc={rc}")


def main() -> int:
    ap = argparse.ArgumentParser(description="三路取料流水线回归校验")
    ap.add_argument("--sample", default=str(DEFAULT_SAMPLE), help="要核对行号的产出文件")
    ap.add_argument("--no-env", action="store_true", help="跳过 preflight/gap_ledger")
    a = ap.parse_args()

    sample = Path(a.sample)
    if not sample.is_file():
        print(f"样张不存在：{sample}", file=sys.stderr)
        return 1
    contract()
    line_audit(sample)
    rules()
    if not a.no_env:
        env()

    fails = [x for x in results if not x[1]]
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail and not ok else ""))
    print(f"\n{len(results) - len(fails)}/{len(results)} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
