#!/usr/bin/env python3
"""b_track_check.py — B 段学习包机器验收（2026-11-04 全库重构日工具化）

口径 = l3-output-standard.md §一 11（问题册+四带全覆盖+练习对账）。
每天查 5 项，任何一项 FAIL 即该日未完工；退出码 = 全过 0 / 有洞 1。

用法:
  python3 b_track_check.py            # 全部 B0-B12
  python3 b_track_check.py --day 3    # 单天
"""
import os, re, sys, json

FL = "/Volumes/external/learning/flutter"
SH = "/Volumes/external/learning/flutter-learning/shared"
DAYS = list(range(13))
# 超纲白名单：这些词在对应日之前不得出现在任何学习包文件里
OVERLINE = [("class", 9), ("Future", 9), ("async", 9), ("Widget", 4), ("Scaffold", 1), ("Flutter 项目", 3)]

def sec_body(txt, pat, stop_next=True):
    out, grab = [], False
    for l in txt.splitlines():
        if re.match(r'^##\s+', l):
            if grab and stop_next:
                break
            grab = bool(re.search(pat, l))
            continue
        if grab:
            out.append(l)
    return out

def check_day(n):
    res = {}
    qf, sf = f"{FL}/dayB{n}_questions.md", f"{FL}/dayB{n}_study.md"
    af = f"{SH}/solutions/dayB{n}/selfcheck_answers.md"
    ef = f"{FL}/exercises/dayB{n}/README.md"
    notes = open(sf).read() if os.path.exists(sf) else ""

    # Q) 问题册：存在、每节 ≥2 问（总数 ≥30）、册首含对账表
    if os.path.exists(qf):
        q = open(qf).read()
        head = q[:1500]  # 取前1500字符判册首对账表——不能按"---"切分（markdown 表格分隔行 |---| 会误切，2026-12-06 试运行实案）
        nq = len(re.findall(r'^\d+\.', q, re.M))
        res["问题册"] = ("PASS" if (nq >= 30 and "对账" in head) else "FAIL"), f"{nq}问 表头{'✓' if '对账' in head else '✗'}"
    else:
        res["问题册"] = ("FAIL", "文件不存在")
        q = ""

    # S) 自查题：≥25 题 且 四带标记 ≥4
    sc = sec_body(notes, r'学后自查题')
    ns = len([l for l in sc if re.match(r'^\d+\.', l)])
    bands = sum(1 for b in ("A 带", "B 带", "螺旋", "C 带") if b in "".join(sc))
    res["自查四带"] = (("PASS" if (ns >= 25 and bands >= 4) else "FAIL"), f"{ns}题 带{bands}/4")

    # A) 答案：selfcheck_answers.md 存在、表头对账、实测痕迹 ≥3
    if os.path.exists(af):
        a = open(af).read()
        runs = len(re.findall(r'No issues found|实测|档案输出', a))
        res["答案册"] = (("PASS" if ("对账" in a[:1500] and runs >= 3) else "FAIL"), f"对账{'✓' if '对账' in a[:1500] else '✗'} 实测痕{runs}")
    else:
        res["答案册"] = ("FAIL", "selfcheck_answers.md 不存在")
        a = ""

    # E) 练习 🌀：混合复习档存在且 ≥2 题
    if os.path.exists(ef):
        ex = open(ef).read()
        mix_titles = re.findall(r'^#{2,4}\s*🌀?\s*混合[一二三四五六1-6]', ex, re.M)
        mix = len(mix_titles) if mix_titles else len(set(re.findall(r'混合[一二三四五六1-6]', ex)))  # 标题级计数优先；回退字面去重（防正文多次提及虚高）
        res["练习混合档"] = (("PASS" if ("混合复习" in ex and mix >= 2) else "FAIL"), f"{mix}题")
    else:
        res["练习混合档"] = ("FAIL", "README 不存在")
        ex = ""

    # L) 泄漏：三区文件不得含答案册专属结构词（「档案输出」豁免——B 段题面允许引用笔记档案作判分基准，脚本外人工抽看）
    leak_zone = "".join(sc) + q + ex
    leaks = [w for w in ("一题一答", "参考实现", "合格样例", "判分：") if w in leak_zone]
    res["无泄漏"] = (("PASS" if not leaks else "FAIL"), f"泄漏词{leaks}" if leaks else "0")

    # X) 超纲：只看 ```dart 代码块内的真实使用（题面「禁止出现=打回」式警告与「欠到 B9/D 段」式欠账豁免）
    code_zone = "\n".join(re.findall(r'```dart\n(.*?)```', leak_zone, re.S))
    ov = []
    for word, free_day in OVERLINE:
        if n < free_day and re.search(r'\b' + re.escape(word) + r'\b', code_zone):
            ov.append(f"{word}@B{n}(B{free_day}才解禁)")
    res["不超纲"] = (("PASS" if not ov else "FAIL"), ov if ov else "0")
    return res

def main():
    days = DAYS
    if "--day" in sys.argv:
        days = [int(sys.argv[sys.argv.index("--day") + 1])]
    all_ok = True
    matrix = {}
    for n in days:
        res = check_day(n)
        matrix[f"B{n}"] = res
        ok = all(v[0] == "PASS" for v in res.values())
        all_ok = all_ok and ok
        flag = "✅" if ok else "❌"
        print(f"{flag} B{n}")
        for k, (st, detail) in res.items():
            mark = "  ✓" if st == "PASS" else "  ✗"
            print(f"{mark} {k}: {detail}")
    print("\n结论:", "全绿，B 段学习包达新规口径" if all_ok else "有洞——按上表逐天补，验收脚本=b_track_check.py 重跑至全绿")
    jf = os.environ.get("HERMES_JSON_OUT")
    if jf:
        json.dump(matrix, open(jf, "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if all_ok else 1)

if __name__ == "__main__":
    main()
