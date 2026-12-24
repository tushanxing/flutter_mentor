#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 用法: python3 flutter_skills_map_stats.py <flutter_skills_map.md>
# 从各域表格逐行统计状态符号，输出总览表数字。更新全景图后重跑，勿手改总数。
import re, sys

path = sys.argv[1] if len(sys.argv) > 1 else "/Volumes/external/learning/flutter-learning/shared/study-plans/flutter_skills_map.md"
text = open(path, encoding="utf-8").read()
sections = re.split(r'^## ', text, flags=re.M)
domain_stats = {}
for sec in sections:
    title_line = sec.split('\n', 1)[0].strip()
    m = re.match(r'^([A-Q])\.\s', title_line)
    if not m:
        continue
    dom = m.group(1)
    rows, cnt = 0, {"✅": 0, "🟡": 0, "🔵": 0, "⬜": 0, "📖": 0}
    for line in sec.split('\n'):
        line = line.strip()
        if not line.startswith('|') or re.match(r'^\|[-: ]+\|', line):
            continue
        cells = line.split('|')
        if len(cells) < 4 or '状态' in cells[1] or '知识块' in cells[1]:
            continue
        rows += 1
        for sym in cnt:
            if sym in cells[2]:
                cnt[sym] += 1
    if rows:
        domain_stats[dom] = (rows, cnt)

tr = 0; tc = {k: 0 for k in ["✅","🟡","🔵","⬜","📖"]}
print(f"{'域':<5}{'行':<6}{'✅':<5}{'🟡':<5}{'🔵':<6}{'⬜':<7}{'📖':<5}")
for d in sorted(domain_stats):
    r, c = domain_stats[d]; tr += r
    for k in tc: tc[k] += c[k]
    print(f"{d:<6}{r:<6}{c['✅']:<5}{c['🟡']:<5}{c['🔵']:<6}{c['⬜']:<7}{c['📖']:<5}")
print("-" * 40)
print(f"合计 {tr} 行  ✅{tc['✅']}  🟡{tc['🟡']}  🔵{tc['🔵']}  ⬜{tc['⬜']}  📖{tc['📖']}")
print(f"占比  ✅{tc['✅']/tr*100:.0f}%  🟡{tc['🟡']/tr*100:.0f}%  🔵{tc['🔵']/tr*100:.0f}%  ⬜{tc['⬜']/tr*100:.0f}%  📖{tc['📖']/tr*100:.0f}%")
