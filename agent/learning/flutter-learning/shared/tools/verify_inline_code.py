#!/usr/bin/env python3
"""
verify_inline_code.py — 校验笔记里「内联的源码块」是否与磁盘逐字一致（防导师/子Agent幻觉）

为什么需要（2026-09-16 真实事故）：
    导师自己按贴码铁律给 day9_study.md 补 delegate 源码时，**凭行号「推想」了代码**：
      写成 SliverChildBuilderDelegate((context, index) { return itemBuilder(...); }, ...)
      实际磁盘是 SliverChildBuilderDelegate(itemBuilder, ...)
      还给 children 版多加了一行 findChildIndexCallback（磁盘上没有）
    ⇒ 「贴码铁律」光写在规范里不够，必须机器校验。本脚本干这件事。

判定方式：
    找 ```dart 块，若块内首行注释形如 `// path/to/file.dart:123-456`，
    则把块内每行的 `NNN| ` 前缀剥掉，与磁盘 file.dart 的 123..456 行逐字比对。
    允许的差异（不算错）：
      - 行尾追加的中文注释（`// ← …` / `// ↑ …`）
      - 纯注释行（整行以 // 开头，且在原行位置上是注释或是导师插入的讲解）
      - 前导空白差异
    不允许：代码 token 层面的增删改。

用法：
    python3 verify_inline_code.py <study.md> [--strict]
    --strict 时，行尾注释也要求「注释以外的部分完全一致」（默认就是这个行为）
"""
import os, re, sys, json, argparse, shutil
from collections import OrderedDict


def find_flutter_root():
    """定位 Flutter SDK 根目录：环境变量 FLUTTER_ROOT → PATH 上的 flutter 反推（先解符号链接）→ 旧硬编码回退。"""
    env = os.environ.get("FLUTTER_ROOT")
    if env and os.path.isdir(os.path.join(env, "packages", "flutter")):
        return os.path.abspath(env)
    exe = shutil.which("flutter")
    if exe:
        root = os.path.dirname(os.path.dirname(os.path.realpath(exe)))
        if os.path.isdir(os.path.join(root, "packages", "flutter")):
            return root
    for cand in ("/opt/homebrew/share/flutter", "C:/app/flutter"):
        if os.path.isdir(os.path.join(cand, "packages", "flutter")):
            return cand
    raise SystemExit("找不到 Flutter SDK：请设置环境变量 FLUTTER_ROOT 指向 SDK 根目录（含 packages/flutter）")


FLROOT = find_flutter_root()
PKG = os.path.join(FLROOT, "packages").replace(os.sep, "/")
ROOTS = [(f"{PKG}/flutter/lib/src", PKG),
         (f"{PKG}/flutter_tools/lib/src", PKG),
         (f"{PKG}/flutter_test/lib/src", PKG),  # 2026-09-24 Day24：flutter_test 层贴码受校验
         (f"{FLROOT}/bin/cache/pkg/sky_engine/lib", FLROOT)]   # 引擎 dart:ui（sky_engine）

def build_index():
    idx = {}
    for root, anchor in ROOTS:
        for dp, _, fns in os.walk(root):
            for fn in fns:
                if fn.endswith(".dart"):
                    idx.setdefault(fn, []).append(os.path.relpath(os.path.join(dp, fn), anchor))
    return idx

INDEX = build_index()

def resolve(name, ctx=""):
    """name 可能是 rendering/sliver.dart 或 sliver.dart；ctx 给就近目录提示"""
    base = name.rsplit("/", 1)[-1]
    cands = INDEX.get(base, [])
    if not cands:
        return None
    if "/" in name:
        for c in cands:
            if c.endswith("/" + name) or c.endswith(name):
                return c
    if len(cands) == 1:
        return cands[0]
    for d in re.findall(r'\b(rendering|widgets|material|gestures|painting|foundation|'
                        r'scheduler|semantics|services|animation|cupertino|flutter_tools)\b', ctx):
        for c in cands:
            if f"/{d}/" in c:
                return c
    return cands[0]

LINE_PREFIX = re.compile(r'^\s*(\d+)\|\s?(.*)$')
# 块首的来源声明： // path/file.dart:123-456  或  // file.dart L123-456
# 或显式完整路径（含 DART/ 前缀写法）： // DART/bin/cache/dart-sdk/lib/async/future_impl.dart 第 416-424 行
# （2026-09-24 为 Day17 dart-sdk 层贴码扩展：「第 N-M 行」记法 + bin/cache/ 直连路径不再走索引消歧）
HEADER = re.compile(
    r'//\s*(?:DART/)?((?:[A-Za-z0-9_\-.]+/)*[A-Za-z0-9_\-]+\.dart)'
    r'\s*(?:[:：]\s*(\d+)\s*(?:[-–~]\s*(\d+))?'
    r'|第\s*(\d+)\s*(?:[-–~]\s*(\d+))?\s*行)'
)

def strip_trailing_comment(line):
    """去掉行尾的中文讲解注释（导师补的），保留代码本体。
    只在 `//` 之后含有 CJK 或 ← ↑ ⭐ 标记时才认为是「导师注释」，避免误删代码里的正常注释。
    ⚠️ 2026-09-24 修：从行尾往前找**最后一个**候选 //（笔记约定=追加注永远在行尾）——
    否则 doc 注释行（/// ...）内部含 `//` 时会被首个匹配劫持，剥错位置（day17 future_impl:418 实案）。"""
    idx = [m.start() for m in re.finditer(r'\s*//', line)]
    if not idx:
        return line.rstrip()
    for start in reversed(idx):
        tail = line[start:]
        if re.search(r'[\u4e00-\u9fff←↑⭐⚠️🔑]', tail):
            return line[:start].rstrip()
    return line.rstrip()

def normalize(s):
    """比对用归一化：去前导空白、去行尾导师注释、压缩空白"""
    s = strip_trailing_comment(s)
    return re.sub(r'\s+', ' ', s.strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("note")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()

    txt = open(a.note, encoding="utf-8").read()
    lines = txt.split("\n")

    # 切出所有 ```dart 块
    blocks, i = [], 0
    while i < len(lines):
        if lines[i].strip().startswith("```dart"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            blocks.append((i + 1, lines[i + 1:j]))
            i = j + 1
        else:
            i += 1

    total, checked, problems = 0, 0, []
    for start_ln, body in blocks:
        total += 1
        # 找块内前 3 行里的来源声明
        hdr = None
        for b in body[:3]:
            m = HEADER.search(b)
            if m:
                hdr = m
                break
        if not hdr:
            continue
        fname, s, e = hdr.group(1), hdr.group(2) or hdr.group(4), hdr.group(3) or hdr.group(5)
        s = int(s); e = int(e) if e else None
        ctx = "\n".join(lines[max(0, start_ln - 8): start_ln + 3])
        if fname.startswith("bin/cache/") or fname.startswith("DART/bin"):
            rel = fname.split("DART/")[-1]        # 直连路径（dart-sdk/sky_engine 层），不过索引
        else:
            rel = resolve(fname, ctx)
        if rel is None:
            problems.append((start_ln, fname, s, e, "FILE_NOT_FOUND", "", ""))
            continue
        disk = open(os.path.join(FLROOT if rel.startswith("bin/cache/") else PKG, rel), encoding="utf-8").read().split("\n")
        if s > len(disk):
            problems.append((start_ln, rel, s, e, f"START_LINE>{len(disk)}", "", ""))
            continue

        # 块内声称的行（有 NNN| 前缀的）
        claimed = []
        for b in body:
            m = LINE_PREFIX.match(b)
            if m:
                claimed.append((int(m.group(1)), m.group(2)))
        if not claimed:
            continue           # 没有行号前缀 = 导师写的示例代码，不校验
        checked += 1

        # 逐行比对
        for ln, code in claimed:
            if ln > len(disk):
                problems.append((start_ln, rel, ln, ln, f"LINE>{len(disk)}", code, ""))
                continue
            real = disk[ln - 1]
            if normalize(real) != normalize(code):
                # 允许：导师把磁盘上的注释行翻译/合并（整行以 // 开头且磁盘该行也是注释）
                if code.strip().startswith("//") and real.strip().startswith("//"):
                    continue
                problems.append((start_ln, rel, ln, ln, "CONTENT_MISMATCH", code, real))

        # 范围完整性：如果声明了 s-e，检查块内是否覆盖了该区间的每一行
        if e is not None:
            have = {ln for ln, _ in claimed}
            missing = [n for n in range(s, min(e, len(disk)) + 1)
                       if n not in have and disk[n - 1].strip()]
            # 允许省略：块里写了 ... 或 （节选）
            joined = "\n".join(body)
            if missing and "..." not in joined and "节选" not in joined and "略" not in joined:
                problems.append((start_ln, rel, s, e,
                                 f"RANGE_INCOMPLETE(缺 {len(missing)} 行: {missing[:6]})", "", ""))

    print(f"=== {os.path.basename(a.note)} ===")
    print(f"dart 代码块 {total} 个 ｜ 声称源自 SDK 且带行号前缀的 {checked} 个")
    if not problems:
        print(f"✅ 全部逐字核对通过（0 处不一致）")
    else:
        print(f"❌ 发现 {len(problems)} 处问题：")
        for ln, f, s, e, why, got, real in problems:
            print(f"\n  笔记第 {ln} 行附近 · {f}:{s}" + (f"-{e}" if e and e != s else ""))
            print(f"    问题: {why}")
            if got:  print(f"    笔记写: {got.strip()[:150]}")
            if real: print(f"    磁盘是: {real.strip()[:150]}")
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
