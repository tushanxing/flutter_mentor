#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sdk_symbol.py — 在本机 Flutter SDK 源码里按符号定位「定义点 + 文档注释 + 函数体 + 报错原文」。

为什么需要它：课程铁律是「机制性论断 = 源码行号或探针实测」。OpenViking 的 flutter-framework
切片是**整文件一个向量单元**，搜方法名定位不到函数（2026-12-17 实测：搜 setState 标记词，
top6 未命中 framework.dart）。所以机制取料一律直接打本机 SDK，本工具把「定位 → 读上下文 →
抄报错原文」三步合成一次输出，产出可直接进学习包。

用法：
  python sdk_symbol.py setState                        # 自动判定定义点
  python sdk_symbol.py markNeedsBuild --scope widgets  # 只扫 lib/src/widgets
  python sdk_symbol.py InkWell --kind class --body 20
  python sdk_symbol.py "called after dispose" --kind error
  python sdk_symbol.py setState --json                 # 机器可读，供子 Agent / 校验脚本消费

SDK 根定位顺序：--sdk > 环境变量 FLUTTER_ROOT > `flutter --version --machine` > 常见安装位置
退出码：0 有命中；3 无命中；4 SDK 定位失败
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

# 修饰词/注解可以出现在返回类型之前，但不能替代返回类型
MODIFIERS = {
    "static", "external", "abstract", "sealed", "base", "interface", "final",
    "const", "late", "required", "factory", "covariant", "in", "out",
}
CALLERS = {"return", "await", "if", "while", "for", "switch", "case", "assert",
           "throw", "yield", "new", "var", "else", "do", "try", "catch"}

TYPE_DEF_RE = {
    "class": r'^(?:\s*(?:abstract|sealed|base|final|interface)\s+)*class\s+{n}\b',
    "mixin": r'^(?:\s*(?:abstract|base)\s+)*mixin\s+{n}\b',
    "enum": r'^(?:\s*(?:abstract|base|interface)\s+)*enum\s+{n}\b',
    "extension": r'^\s*extension\s+(?:{n}\b|[\w$]*\s*\(\s*{n}\s*\))',
    "typedef": r'^\s*typedef\s+{n}\b',
}
TYPE_DEF_KEYS = ["class", "mixin", "enum", "extension", "typedef"]


def find_sdk_root(cli_value: str = "") -> Path:
    """定位 Flutter SDK 根：命令行 > FLUTTER_ROOT > flutter --version --machine > 常见位置。

    ⚠️ 显式传 `--sdk` 时**只认它**，校验不过就返回 None（exit 4）。
    第一版写成「不匹配就继续试下一个候选」，结果 `--sdk C:/不存在` 会静默回退到
    `C:/app/flutter` 并返回 0 —— 等于「你以为查的是 A 版 SDK，拿到的却是 B 版行号」。
    对要求行号可回查的教学工具，这种静默回退比直接报错危险得多。
    """
    if cli_value:
        c = Path(cli_value)
        return c if (c / "packages" / "flutter" / "lib" / "src").is_dir() else None
    cands = []
    if os.environ.get("FLUTTER_ROOT"):
        cands.append(Path(os.environ["FLUTTER_ROOT"]))
    exe = shutil.which("flutter")
    if exe:
        try:
            r = subprocess.run([exe, "--version", "--machine"], capture_output=True,
                               text=True, timeout=60)
            m = re.search(r'"flutterRoot"\s*:\s*"([^"]+)"', r.stdout or "")
            if m:
                cands.append(Path(m.group(1).replace("\\\\", "\\")))
        except Exception:
            pass
    cands += [Path("C:/app/flutter"), Path.home() / "flutter", Path("/opt/flutter")]
    for c in cands:
        try:
            if c and (c / "packages" / "flutter" / "lib" / "src").is_dir():
                return c
        except OSError:
            continue
    return None


def collect_lines(root: Path, scope: str):
    """返回 (lib 目录, [(相对 lib 的路径, 绝对路径)])。

    rel 一律相对 `packages/flutter/lib`，且 rg 也以该目录为 cwd 跑相对路径 ——
    这样 rg 输出的文件名与 pathmap 的 key 天然一致（第一版用绝对路径导致 KeyError）。
    """
    lib = root / "packages" / "flutter" / "lib"
    base = lib / "src"
    if scope:
        base = base / scope
    if not base.is_dir():
        return lib, []
    return lib, [(p.relative_to(lib).as_posix(), p) for p in sorted(base.rglob("*.dart"))]


def grep_hits(files, pattern: str, regex: bool, cwd: Path):
    """优先用 ripgrep 快速筛候选行；rg 不在 PATH 时纯 Python 扫（682 文件亦可接受）。"""
    rg = shutil.which("rg")
    if rg:
        args = [rg, "-n", "--no-heading", "--color", "never"]
        args += ["-e", pattern] if regex else [F, pattern]
        paths = [rel for rel, _ in files]
        out = []
        # 分批传参，避免命令行过长被守卫拦下
        for i in range(0, len(paths), 200):
            r = subprocess.run(args + paths[i:i + 200], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=180, cwd=str(cwd))
            for ln in (r.stdout or "").splitlines():
                m = re.match(r"^(.*?):(\d+):(.*)$", ln)
                if m:
                    out.append((m.group(1).replace("\\", "/"), int(m.group(2)), m.group(3)))
        return out
    out = []
    rx = re.compile(pattern) if regex else None
    for rel, path in files:
        try:
            text = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for n, line in enumerate(text, 1):
            if (rx.search(line) if rx else pattern in line):
                out.append((rel, n, line))
    return out


F = "-F"  # rg 固定字符串开关


def is_definition(line: str, name: str, kind: str):
    """判定该行是「定义」而不是「调用/引用」。核心规则：name( 之前必须有返回类型。"""
    s = line.rstrip()
    stripped = s.strip()
    if not stripped or stripped.startswith("//"):
        return False
    if kind in TYPE_DEF_KEYS:
        return bool(re.match(TYPE_DEF_RE[kind].format(n=re.escape(name)), s))
    if kind == "error":
        return True  # 报错口径命中即算，不做定义判定
    if kind != "method":
        return False
    compact = s.replace(" ", "")
    if ("." + name + "(") in compact:          # obj.method( -> 调用
        return False
    m = re.search(rf'\b{re.escape(name)}\s*(?:<[^<>]*>)?\s*\(', s)
    if not m:
        # 抽象方法 / getter 无括号的情形：`T get name;`
        m2 = re.search(rf'\bget\s+{re.escape(name)}\b', s)
        if not m2:
            return False
        before = s[:m2.start()].strip()
        return bool(before) and not before.split()[0] in CALLERS
    before = s[:m.start()].strip()
    if not before:
        return False                            # `setState(() {` 裸调用
    # 关键：命中若落在字符串字面量里，就不是定义。
    # `ErrorSummary('setState() called after dispose…'` 这类行曾 100% 被误判为定义。
    if before.count("'") % 2 == 1 or before.count('"') % 2 == 1:
        return False
    last = before.split()[-1]
    if not re.fullmatch(r'[\w$.<>?,]+', last):
        return False                            # 前一个 token 不是类型/修饰词
    toks = re.findall(r'[A-Za-z_][\w$.<>,?\s]*|@[A-Za-z_.]+', before)
    first = (before.split()[0] if before.split() else "").lstrip("@")
    if first in CALLERS:
        return False
    # 去掉注解与修饰词后，必须还剩东西（那就是返回类型）
    rest = [t for t in before.split()
            if not t.startswith("@") and t not in MODIFIERS and t != "override"]
    if not rest:
        return False
    return bool(toks)


def doc_comment(lines, idx):
    """从定义行往上收集连续的 /// 文档注释块（允许被空行隔开的注释延续）。"""
    out = []
    i = idx - 1
    while i >= 0:
        ln = lines[i].rstrip()
        st = ln.strip()
        if st.startswith("///"):
            out.append(st[3:].strip())
            i -= 1
        elif st == "" and out:
            # 注释块内部的空行（写成 `///`）已在上一分支吃掉；真空行则停止
            break
        elif st.startswith("@") or st in ("@protected", "@visibleForTesting"):
            i -= 1                                  # 跳过注解行继续往上
        else:
            break
    return list(reversed(out))


def balanced_body(lines, idx, limit):
    """从定义行起做花括号配平，返回函数体（至多 limit 行，0 = 不限）。"""
    depth, out = 0, []
    for j in range(idx, min(len(lines), idx + 400)):
        ln = lines[j].rstrip()
        out.append(ln)
        depth += ln.count("{") - ln.count("}")
        if depth <= 0 and j > idx:
            break
        if limit and len(out) >= limit:
            break
    return out


ERR_KIND_RE = re.compile(r'(Error(?:Summary|Description|Hint))\(')
DART_STR_RE = re.compile(r'''(r?)(['"])((?:\\.|(?!\2)[^\\])*)\2''')


def _balanced_block(text, start):
    """从 '(' 之后扫到配平的 ')'，跳过字符串内部。"""
    i, depth, in_str = start, 1, None
    while i < len(text) and depth:
        ch = text[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
        elif ch in "'\"":
            in_str = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        i += 1
    return text[start:i - 1]


def extract_errors(body):
    """抽 FlutterError 的完整原文。Dart 的 ErrorDescription 常写成多个相邻字符串拼接，
    必须先配平再按顺序合并，否则只拿到头一句（第一版就截断在这里）。"""
    text = "\n".join(body)
    found = []
    for m in ERR_KIND_RE.finditer(text):
        joined = re.sub(r"\s+", " ",
                        " ".join(p[2] for p in DART_STR_RE.findall(_balanced_block(text, m.end())))).strip()
        if joined and all(joined != f for _, f in found):
            found.append((m.group(1), joined))
    for m in re.finditer(r'\bassert\(', text):
        joined = re.sub(r"\s+", " ",
                        " ".join(p[2] for p in DART_STR_RE.findall(_balanced_block(text, m.end())))).strip()
        if joined and len(joined) <= 400 and all(joined != f for _, f in found):
            found.append(("assert", joined))
    return found


ENCLOSED_RE = re.compile(
    r'^\s*(?:abstract\s+|sealed\s+|base\s+|final\s+|interface\s+)*'
    r'(class|mixin|enum|extension)\s+([A-Za-z_$][\w$]*)')


def enclosing_type(lines, idx, name=""):
    """往上找最近的**外层**类型声明。setState/build/dispose 这类同名方法命中几百处时，
    光看文件名判断不出是哪个类的，这里给出 `class State` 这样的归属。

    必须比缩进：只按「往上第一个 class」会撞上前面的兄弟类——`class InkWell` 是顶层类，
    却曾被误标成 `in class _InkResponseState`，引用一旦写进笔记就是错的。
    """
    if idx >= len(lines):
        return ""
    child = len(lines[idx]) - len(lines[idx].lstrip())
    for j in range(idx - 1, -1, -1):
        raw = lines[j].rstrip()
        if not raw.strip():
            continue
        m = ENCLOSED_RE.match(raw)
        if m:
            ind = len(raw) - len(raw.lstrip())
            if ind < child:                     # 缩进更小才是父级
                return f"{m.group(1)} {m.group(2)}"
            return ""                           # 同级/更深 = 兄弟类，不是归属
    return ""


def main() -> int:
    ap = argparse.ArgumentParser(description="本机 Flutter SDK 源码符号定位器")
    ap.add_argument("symbol", help="类名 / 方法名 / 报错关键字")
    ap.add_argument("--kind", default="auto",
                    choices=["auto"] + TYPE_DEF_KEYS + ["method", "error"])
    ap.add_argument("--scope", default="", help="只扫 lib/src 下某子目录，如 widgets、material")
    ap.add_argument("--body", type=int, default=40, help="函数体最多输出多少行（0=不限）")
    ap.add_argument("--comments", type=int, default=0, help="文档注释最多输出多少行（0=全部）")
    ap.add_argument("--limit", type=int, default=3, help="最多输出几处定义")
    ap.add_argument("--file", default="", help="只保留路径含该子串的结果（如 framework.dart）")
    ap.add_argument("--all", action="store_true", help="连引用/调用点一起列出（只给行号）")
    ap.add_argument("--regex", action="store_true", help="把 symbol 当正则")
    ap.add_argument("--sdk", default="", help="Flutter SDK 根，留空自动定位")
    ap.add_argument("--json", action="store_true", dest="as_json")
    a = ap.parse_args()

    root = find_sdk_root(a.sdk)
    if not root:
        print("SDK 定位失败：请传 --sdk <flutter 根> 或设 FLUTTER_ROOT", file=sys.stderr)
        return 4

    lib_dir, files = collect_lines(root, a.scope)
    if not files:
        print(f"扫描目录不存在：{lib_dir / 'src' / a.scope}", file=sys.stderr)
        return 4

    hits = grep_hits(files, a.symbol, a.regex, lib_dir)
    pathmap = {rel: p for rel, p in files}
    cache = {}

    def lines_of(rel):
        if rel not in cache:
            cache[rel] = Path(pathmap[rel]).read_text(encoding="utf-8", errors="replace").splitlines()
        return cache[rel]

    kinds = TYPE_DEF_KEYS + ["method"] if a.kind == "auto" else [a.kind]
    defs, refs = [], []
    for rel, lineno, content in hits:
        if a.file and a.file not in rel:
            continue
        matched = False
        for k in kinds:
            if is_definition(content, a.symbol, k):
                defs.append({"file": rel, "line": lineno, "kind": k,
                             "signature": content.strip(),
                             "enclosing": enclosing_type(lines_of(rel), lineno - 1)})
                matched = True
                break
        if not matched:
            refs.append({"file": rel, "line": lineno, "text": content.strip()[:120]})

    if a.as_json:
        for d in defs:
            ls = lines_of(d["file"])
            d["doc_comment"] = doc_comment(ls, d["line"] - 1)
            d["body"] = balanced_body(ls, d["line"] - 1, a.body)
            d["errors"] = [{"kind": k, "text": t} for k, t in extract_errors(d["body"])]
        print(json.dumps({"sdk_root": str(root), "symbol": a.symbol, "definitions": defs,
                          "reference_count": len(refs), "references": refs if a.all else []},
                         ensure_ascii=False, indent=2))
        return 0 if defs or refs else 3

    print(f"════ {a.symbol}  @ {root / 'packages/flutter/lib/src'}")
    if not defs and not refs:
        print("无命中")
        return 3
    print(f"命中定义 {len(defs)} 处；引用/调用 {len(refs)} 处"
          + ("" if a.all else "（加 --all 列出引用行号）"))
    if len(defs) > a.limit:
        print(f"只显示前 {a.limit} 处；同名方法散在多个类里，"
              f"用 --file framework.dart 或 --scope widgets 收窄")
    for i, d in enumerate(defs[:a.limit], 1):
        ls = lines_of(d["file"])
        enc = f" in {d['enclosing']}" if d.get("enclosing") else ""
        print(f"\n── [{i}] {d['file']}:{d['line']}  ({d['kind']}{enc}) ──")
        print(f"签名   {d['signature']}")
        cmt = doc_comment(ls, d["line"] - 1)
        if cmt:
            # 取头部而不是尾部：Dart 文档注释第一段就是摘要，机制原句（如 setState 的
            # "implementation is trivial: ... then calls [Element.markNeedsBuild]"）在中部，
            # 截尾会把它挤掉——第一版就是这样丢了关键句。
            shown = cmt if not a.comments else cmt[:a.comments]
            print(f"文档注释 {len(cmt)} 行"
                  + ("" if not a.comments or len(cmt) <= a.comments else f"（节选头 {a.comments} 行）") + "：")
            for c in shown:
                print(f"  | {c}")
        body = balanced_body(ls, d["line"] - 1, a.body)
        print(f"函数体 {len(body)} 行：")
        for b in body:
            print(f"  | {b}")
        errs = extract_errors(body)
        if errs:
            print(f"本段报错原文 {len(errs)} 条：")
            for kind, txt in errs:
                print(f"  · [{kind}] {txt}")
    if a.all and refs:
        print(f"\n── 引用/调用点（前 {min(len(refs), 40)}）──")
        for r in refs[:40]:
            print(f"  {r['file']}:{r['line']}  {r['text']}")
    return 0 if defs else 3


if __name__ == "__main__":
    sys.exit(main())
