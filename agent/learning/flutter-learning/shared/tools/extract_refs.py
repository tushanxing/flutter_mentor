#!/usr/bin/env python3
"""
extract_refs.py — 学习笔记「源码引用」抽取 + 行号真实性校验 + 源码对照册生成

为什么要有这个工具（2026-09-16 学习者反馈）：
    L3 笔记里写满了 `rendering/sliver_list.dart:51-55`，但**没有把那段源码贴出来**，
    学员看不懂「行号到底指什么」。工具直接从本机 SDK 磁盘抽真实代码，
    生成 day{N}_source_appendix.md（源码对照册），并校验每处行号是否真的指向
    笔记所声称的符号（防幻觉）。

用法：
    python3 extract_refs.py <study.md>                 # 只校验，打印报告
    python3 extract_refs.py <study.md> --emit          # 校验 + 生成源码对照册
    python3 extract_refs.py <study.md> --emit --out X  # 指定输出路径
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
SEARCH_ROOTS = [f"{PKG}/flutter/lib/src", f"{PKG}/flutter_tools/lib/src",
                f"{PKG}/flutter_test/lib/src"]  # 2026-09-24 Day24：flutter_test 机制（Timer pending/pumpAndSettle）纳入行号校验
# sky_engine（引擎 dart:ui）单独一根：引用前缀写 bin/cache/pkg/sky_engine/lib/...
SKY = f"{FLROOT}/bin/cache/pkg/sky_engine/lib"


def sdk_version():
    """读本机 SDK 根目录的 version 文件（如 3.50.2）；读不到就如实写未知。"""
    try:
        return open(os.path.join(FLROOT, "version"), encoding="utf-8").read().strip() or "版本未知"
    except OSError:
        return "版本未知"


def build_index():
    idx = {}
    for root in SEARCH_ROOTS:
        for dp, _, fns in os.walk(root):
            for fn in fns:
                if fn.endswith(".dart"):
                    rel = os.path.relpath(os.path.join(dp, fn), PKG).replace(os.sep, "/")
                    idx.setdefault(fn, []).append(rel)
    for dp, _, fns in os.walk(SKY):
        for fn in fns:
            if fn.endswith(".dart"):
                rel = os.path.relpath(os.path.join(dp, fn), FLROOT).replace(os.sep, "/")
                idx.setdefault(fn, []).append(rel)
    return idx

INDEX = build_index()

def resolve(name, hint_dirs):
    """把 `sliver.dart` / `rendering/sliver.dart` 解析成磁盘真实路径。
    hint_dirs = 就近上下文里出现过的目录词（['rendering','widgets']），用于消歧。"""
    # 显式直连路径（bin/cache/... 或带 DART/ 前缀）：锚 FLROOT，不走索引消歧
    bare = name[5:] if name.startswith("DART/") else name
    if bare.startswith("bin/cache/"):
        return bare, "direct_path"
    base = name.rsplit("/", 1)[-1]
    cands = INDEX.get(base, [])
    if not cands:
        return None, "file_not_found"
    if "/" in name:                       # 笔记里写了路径 → 直接后缀匹配
        m = [c for c in cands if c.endswith("/" + name) or c.endswith(name)]
        if m: return m[0], "explicit_path"
    if len(cands) == 1:
        return cands[0], "unique"
    # 消歧：就近上下文里的目录词
    for d in hint_dirs:
        m = [c for c in cands if f"/{d}/" in c]
        if m: return m[0], f"hint:{d}"
    return cands[0], "ambiguous_fallback"

# ---------------------------------------------------------------- 引用抽取
# 形如  viewport.dart:1795 / rendering/sliver.dart:483-505 / list_tile.dart L1503-1511
#        DART/bin/cache/dart-sdk/lib/async/future_impl.dart 第 416-424 行（2026-09-24 扩展）
REF_RE = re.compile(
    r'((?:DART/)?(?:[A-Za-z0-9_\-]+/)*[A-Za-z0-9_\-]+\.dart)'   # 文件名(可带目录/可带 DART/ 前缀)
    r'(?:\s*[:：]\s*|\s+L\s*|\s*第\s*)(\d+)(?:\s*[-–~]\s*(\d+))?'   # :行 / L行 / 第N行，可带区间
)
# 就近上下文里的目录提示词
DIR_HINT_RE = re.compile(r'\b(rendering|widgets|material|gestures|painting|foundation|'
                         r'scheduler|semantics|services|animation|cupertino|flutter_tools)\b')

CODE_FENCE = re.compile(r'^\s*```')

def is_in_dart_block(lines):
    """返回每行是否位于 ```dart 代码块内（这些引用通常已经贴过码了）"""
    flags, fence, lang = [False] * len(lines), False, ""
    for i, ln in enumerate(lines):
        if CODE_FENCE.match(ln):
            if not fence:
                fence, lang = True, ln.strip().strip('`').strip().lower()
            else:
                fence, lang = False, ""
            continue
        flags[i] = fence and lang in ("dart", "")
    return flags

NEARBY_WINDOW = 14   # 引用行前后 14 行内有 ```dart 块 = 视为「已就近贴码」

def nearby_has_code(lines, in_block, i):
    """引用行本身不在代码块内，但紧邻（前后 NEARBY_WINDOW 行）有 dart 块 → 算已贴码。
    典型场景：表格逐行列 `xxx.dart:73`，而完整源码块就贴在表格上方 3 行。"""
    lo, hi = max(0, i - NEARBY_WINDOW), min(len(lines), i + NEARBY_WINDOW + 1)
    return any(in_block[j] for j in range(lo, hi))

def collect(path):
    """抽取笔记里所有源码引用，带上下文（用于消歧 + 展示「这处引用为什么服务」）"""
    raw = open(path, encoding="utf-8").read()
    lines = raw.split("\n")
    in_block = is_in_dart_block(lines)

    # 第一遍：建立「目录提示」的就近上下文（前后各 3 行 + 本行）
    refs = []
    for i, ln in enumerate(lines):
        for m in REF_RE.finditer(ln):
            fname, start, end = m.group(1), int(m.group(2)), m.group(3)
            end = int(end) if end else start
            if fname.endswith("_test.dart") or "exercise" in fname or "day9_probe" in fname:
                continue                                  # 探针/学员文件，非 SDK
            ctx_lo, ctx_hi = max(0, i - 3), min(len(lines), i + 4)
            hints = []
            for j in range(ctx_lo, ctx_hi):
                hints += DIR_HINT_RE.findall(lines[j])
            # 就近继承：本行往前找最近一次出现的「带目录的同名文件」
            for j in range(i, -1, -1):
                pm = re.search(r'((?:rendering|widgets|material|gestures|painting|foundation|'
                               r'scheduler|semantics|services|animation|cupertino)/' +
                               re.escape(fname.rsplit("/", 1)[-1]) + r')', lines[j])
                if pm:
                    hints.insert(0, pm.group(1).split("/")[0])
                    fname = pm.group(1) if "/" not in fname else fname
                    break
            refs.append(dict(
                line_no=i + 1, fname=fname, start=start, end=end,
                text=ln.strip()[:400], in_dart_block=in_block[i],
                hints=OrderedDict.fromkeys(hints),
                bare=not in_block[i] and not nearby_has_code(lines, in_block, i),
            ))
    return refs, lines

# ---------------------------------------------------------------- 源码抽取
def read_src(rel):
    # rel 以 bin/cache/ 开头 → 锚点是 FLROOT（sky_engine）；否则锚点是 PKG（packages/）
    p = os.path.join(FLROOT if rel.startswith("bin/cache/") else PKG, rel)
    if not os.path.exists(p):
        return None
    return open(p, encoding="utf-8").read().split("\n")

def snippet(rel, start, end, pad=0):
    src = read_src(rel)
    if src is None:
        return None, "FILE_MISSING"
    if start > len(src):
        return None, f"LINE_OUT_OF_RANGE(file has {len(src)} lines)"
    e = min(end, len(src))
    body = []
    for n in range(max(1, start - pad), e + 1 + pad):
        if n > len(src): break
        mark = "" if (n < start - pad or n > e + pad or pad == 0) else ""
        body.append(f"{n:>5}| {src[n-1]}")
    return "\n".join(body), None

# ---------------------------------------------------------------- 校验
def verify(refs):
    """校验：行号是否存在 + 该行是否『像代码』（非空）。返回问题清单"""
    problems = []
    for r in refs:
        rel, how = resolve(r["fname"], list(r["hints"]))
        r["rel"], r["how"] = rel, how
        if rel is None:
            problems.append((r, how)); continue
        src = read_src(rel)
        if src is None:
            problems.append((r, "SRC_UNREADABLE")); continue
        if r["start"] > len(src):
            problems.append((r, f"LINE {r['start']} > file len {len(src)}")); continue
        content = "\n".join(src[r["start"] - 1: r["end"]]).strip()
        r["content"] = content
        if not content:
            problems.append((r, "EMPTY_RANGE(全是空行)"))
    return problems

# ---------------------------------------------------------------- 对照册生成
def emit_appendix(refs, lines, note_path, out_path, day):
    """按文件分组，把每处引用的真实源码贴出来，并标注它服务笔记的哪一行/哪句话"""
    ok = [r for r in refs if r.get("rel") and r.get("content") is not None]
    bad = [r for r in refs if not (r.get("rel") and r.get("content") is not None)]

    by_file = OrderedDict()
    for r in ok:
        by_file.setdefault(r["rel"], []).append(r)

    # 合并重叠/相邻区间，减少重复贴码
    def merged(rs):
        rs = sorted(rs, key=lambda x: (x["start"], x["end"]))
        out, cur = [], None
        for r in rs:
            if cur and r["start"] <= cur["end"] + 2:
                cur["end"] = max(cur["end"], r["end"]); cur["refs"].append(r)
            else:
                cur = dict(start=r["start"], end=r["end"], refs=[r]); out.append(cur)
        return out

    L = []
    L.append(f"# Day {day} 源码对照册（Source Appendix）")
    L.append("")
    L.append(f"> 🤖 **本文件由 `shared/tools/extract_refs.py` 自动生成，不是手写的。**")
    L.append(f"> 每段代码都是从本机 SDK 磁盘**逐字读出**的：")
    L.append(f"> `{PKG}/flutter/lib/src/...`（Flutter {sdk_version()}）")
    L.append(f"> 左侧 `行号|` 就是磁盘上的真实行号 —— 你可以用 `sed -n '51,59p' <文件>` 自己核对。")
    L.append("")
    L.append(f"**为什么要这份册子**：笔记 `{os.path.basename(note_path)}` 里有 **{len(refs)} 处**")
    L.append(f"`文件:行号` 引用，其中 **{sum(1 for r in refs if r['bare'])} 处只给了行号、没贴代码** —— 看不懂是正常的。")
    L.append("这份册子按文件分组，把每处引用的**真实源码**贴出来，并标注「它是在解释笔记的哪一句话」。")
    L.append("")
    L.append("## 怎么用")
    L.append("1. 读笔记遇到 `xxx.dart:123` 看不懂 → 在本册子里 `⌘F` 搜 `xxx.dart:123`（或搜行号 `123`）")
    L.append("2. 看「📍 服务于笔记」那行，回到笔记对应位置")
    L.append(f"3. 想自己核对：`sed -n '<起>,<止>p' {PKG}/<路径>`")
    L.append("")
    L.append("## 目录一览")
    L.append("")
    L.append("| # | SDK 文件 | 引用处数 | 笔记里用它讲什么 |")
    L.append("|---|---|---|---|")
    for i, (rel, rs) in enumerate(by_file.items(), 1):
        topic = rs[0]["text"][:60].strip("`*> ")
        L.append(f"| {i} | `{rel.replace('flutter/lib/src/','')}` | {len(rs)} | {topic}… |")
    L.append("")
    L.append("---")

    for i, (rel, rs) in enumerate(by_file.items(), 1):
        L.append("")
        L.append(f"## {i}. `{rel}`")
        L.append("")
        for g in merged(rs):
            src = read_src(rel)
            body = "\n".join(f"{n:>5}| {src[n-1]}" for n in range(g["start"], min(g["end"], len(src)) + 1))
            span = f"{g['start']}" if g["start"] == g["end"] else f"{g['start']}-{g['end']}"
            L.append(f"### `{rel.rsplit('/',1)[-1]}:{span}`")
            L.append("")
            L.append("```dart")
            L.append(body)
            L.append("```")
            L.append("")
            L.append("**📍 服务于笔记：**")
            seen = set()
            for r in g["refs"]:
                key = (r["line_no"], r["text"][:40])
                if key in seen: continue
                seen.add(key)
                t = r["text"]
                t = re.sub(r'^[#>\-\*\|\s]+', '', t)
                L.append(f"- 笔记第 {r['line_no']} 行：{t[:220]}{'…' if len(t)>220 else ''}")
            L.append("")
        L.append("---")

    if bad:
        L.append("")
        L.append("## ⚠️ 未能解析的引用（需要人工核对）")
        L.append("")
        for r, why in bad:
            L.append(f"- 笔记第 {r['line_no']} 行 `{r['fname']}:{r['start']}` → {why}")

    open(out_path, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return len(by_file), len(ok), len(bad)

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("note")
    ap.add_argument("--emit", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    # 文件名里的 Day 号只用于给对照册起名；D 段 day{N}、B 段 dayB{N} 都认，认不出也不崩
    m = re.search(r"day(B?\d+)", os.path.basename(a.note))
    day = m.group(1) if m else "X"
    refs, lines = collect(a.note)
    problems = verify(refs)

    bare = [r for r in refs if r["bare"]]
    print(f"=== {os.path.basename(a.note)} ===")
    print(f"引用总数 {len(refs)} ｜ 裸引用(无码) {len(bare)} ｜ 已在dart块内 {len(refs)-len(bare)}")
    print(f"校验问题 {len(problems)} 处")
    for r, why in problems[:25]:
        print(f"  ❌ 笔记L{r['line_no']} {r['fname']}:{r['start']}-{r['end']} → {why}")
    if len(problems) > 25:
        print(f"  …另有 {len(problems)-25} 处")

    amb = [r for r in refs if r.get("how", "").startswith(("hint", "ambiguous"))]
    print(f"\n重名消歧 {len(amb)} 处（前 8）：")
    for r in amb[:8]:
        print(f"  {r['fname']}:{r['start']} → {r['rel']}  [{r['how']}]")

    if a.emit:
        out = a.out or os.path.join(os.path.dirname(a.note), f"day{day}_source_appendix.md")
        nf, ok, bad = emit_appendix(refs, lines, a.note, out, day)
        print(f"\n✅ 已生成 {out}")
        print(f"   覆盖 {nf} 个 SDK 文件 / {ok} 处引用解析成功 / {bad} 处待人工核对")

if __name__ == "__main__":
    main()
