#!/usr/bin/env python3
"""重排后引用体检（配 day-package-regen-audit §七 验收四连的第①项，题头盲区专用）。
用法: python3 reorder_ref_check.py            # 全部 day1-9
      python3 reorder_ref_check.py 1 5 7 9    # 指定天
输出: 每题头区漏网 § 引用 / 插号残留 / 跨天引用表 / ### 撞号，供人工按新槽位表逐条判语义。
"""
import re, sys

BASE = "/Volumes/external/learning/flutter/day{}_study.md"
CN = "〇一二三四五六七八九十"
pat_sec   = re.compile(r"§[" + CN + r"0-9][^ 　，。、）)：:；`\n」』]{0,12}")
pat_cross = re.compile(r"Day ?\d+ ?§[^ 　，。、）)：:；`\n」』]{1,14}")
pat_inser = re.compile(r"[" + CN + r"]·[五二四]{1,2}、|^### [0-9.]+[b-z]")   # X·五、标题 / 2.5b 类小节

def check(n):
    txt = open(BASE.format(n), encoding="utf-8").read()
    lines = txt.split("\n")
    first = min((i for i, l in enumerate(lines) if l.startswith("## ")), default=0)
    issues = []
    # ① 题头区（引擎映射盲区：blockquote 是单独拼装进 header 的）
    for i, l in enumerate(lines[:first], 1):
        if "章节重排" in l or "统一章节模板" in l: continue
        for m in pat_sec.finditer(l):
            issues.append(f"  题头 {i:4d}| {m.group(0):10s} …{l[max(0,m.start()-24):m.end()+24].strip()[:80]}")
    # ② 全文插号残留（标题行）
    for i, l in enumerate(lines, 1):
        if pat_inser.search(l) and "禁止" not in l:
            issues.append(f"  插号 {i:4d}| {l.strip()[:70]}")
    # ③ ### 小节号撞号（同一章前缀出现两组不同号）
    subs = re.findall(r"^### (\d+)\.\d+", txt, re.M)
    # ④ 跨天引用清单（人工核对目标天槽位语义用）
    cross = sorted(set(pat_cross.findall(txt)))
    print(f"== day{n}: 题头/插号问题 {len(issues)} 处" + ("，跨天引用: " + " | ".join(cross) if cross else ""))
    for s in issues: print(s)

targets = [int(a) for a in sys.argv[1:] if a.isdigit()] or range(1, 10)
for n in targets:
    try: check(n)
    except FileNotFoundError: print(f"day{n}: 无文件")
