#!/usr/bin/env python3
"""newrules_check.py — 2026-11-04 新规六项机器验收（D/C 段通用）。

B 段用 shared/study-plans/tools/b_track_check.py（勿混用）；本脚本补 D 段（day{N}）
与 C 段（dayC{N}）的同款裁决。判据口径 = l3-output-standard.md §一 11。

用法:  python3 newrules_check.py <N|C3>     # 1 = Day 1, C3 = Day C3
六判据: ①问题册(存在/题号连续/册首对账表/回看钩子) ②自查四带(题量地板30/四带标记/
        螺旋来源≥5/C带≥4) ③答案册(对账表/实测痕≥3) ④练习🌀档≥2 ⑤泄漏三区 ⑥〔回看〕死引用
铁律: 首用前/改判据后，先拿人工核过的样张日（D1 全绿基准）自测，样张不过=脚本有洞。
"""
import re
import sys
import os

FL = "/Volumes/external/learning/flutter"
SOL = "/Volumes/external/learning/flutter-learning/shared/solutions"
FLOOR = 30          # D/C 段自查题量地板；B 段=25（走 b_track_check.py）
Q_FLOOR = 20        # 问题册问数保守下限（规范只要求每节 2-4 问）


def sec14_of(study: str) -> str:
    m = re.search(r"## 十四、.*?(?=\n## 十五、|\Z)", study, re.S)
    return m.group(0) if m else ""


def dead_refs(study: str, *texts) -> list:
    """〔回看 §X〕逐个对笔记真实标题；返回死引用列表。"""
    dead = []
    refs = set()
    for t in texts:
        refs |= set(re.findall(r"〔回看 (§[^〕]+)〕", t))
    for r in sorted(refs):
        for part in re.split(r"[、/]", r):
            part = part.strip()
            m = re.match(r"§(\d+\.\d+|十[一二三四五六七八九]?|[一二三四五六七八九十]+)(?:\.\d+)?", part)
            if not m:
                continue
            tok = m.group(1)
            if tok[0].isdigit():
                if not re.search(rf"^###\s*{re.escape(tok)}", study, re.M):
                    dead.append(part)
            else:
                if f"## {tok}、" not in study:
                    dead.append(part)
    return sorted(set(dead)), len(refs)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    tag = sys.argv[1]
    day = f"day{tag}"
    p_study = f"{FL}/{day}_study.md"
    p_q = f"{FL}/{day}_questions.md"
    p_rd = f"{FL}/exercises/{day}/README.md"
    p_sa = f"{SOL}/{day}/selfcheck_answers.md"
    p_ma = f"{SOL}/{day}/mixed_answers.md"

    res = []
    def add(name, ok, detail):
        res.append((name, bool(ok), detail))

    if not os.path.exists(p_study):
        print(f"❌ {day}: 笔记不存在 {p_study}（考试日/毕业日不适用本脚本）")
        return 1
    study = open(p_study).read()
    sec14 = sec14_of(study)

    # ① 问题册
    if os.path.exists(p_q):
        q = open(p_q).read()
        nums = [int(x) for x in re.findall(r"^(\d+)\. ", q, re.M)]
        hooks = q.count("〔回看")
        ok = (len(nums) >= Q_FLOOR and nums == list(range(1, len(nums) + 1))
              and "对账表" in q and ("先看问题" in q or "三步" in q)
              and (not nums or hooks >= 0.8 * len(nums)))
        add("问题册", ok, f"{len(nums)}问 连续={nums == list(range(1, len(nums)+1))} 对账表={'对账表' in q} 钩子={hooks}")
    else:
        q = ""
        add("问题册", False, "文件不存在")

    # ② 自查四带
    nums14 = [int(x) for x in re.findall(r"^(\d+)\. ", sec14, re.M)]
    bands = sum(1 for b in ("A 带", "B 带", "螺旋", "C 带") if b in sec14)
    spiral = len(re.findall(r"〔[BD]\d+", sec14))
    c_seg = sec14.split("C 带")[-1] if "C 带" in sec14 else ""
    c_cnt = len(re.findall(r"^\d+\. ", c_seg, re.M))
    ok = len(nums14) >= FLOOR and nums14 == list(range(1, len(nums14) + 1)) \
        and bands == 4 and spiral >= 5 and c_cnt >= 4
    add("自查四带", ok, f"{len(nums14)}题(地板{FLOOR}) 带{bands}/4 螺旋源{spiral}/5 C带{c_cnt}/4")

    # ③ 答案册
    if os.path.exists(p_sa):
        sa = open(p_sa).read()
        ma = open(p_ma).read() if os.path.exists(p_ma) else ""
        traces = sa.count("实测") + ma.count("实测")
        ok = "对账表" in sa and traces >= 3 and ma != ""
        add("答案册", ok, f"对账表={'对账表' in sa} 实测痕{traces}/3 mixed={'有' if ma else '缺'}")
    else:
        sa = ma = ""
        add("答案册", False, "selfcheck_answers.md 不存在")

    # ④ 练习 🌀 混合档
    if os.path.exists(p_rd):
        rd = open(p_rd).read()
        n = rd.count("🌀")
        add("练习混合档", n >= 3 and "混合" in rd, f"🌀×{n}")
    else:
        rd = ""
        add("练习混合档", False, "README 不存在")

    # ⑤ 泄漏三区（README 指向 solutions/ 的路径句合法，不算泄漏）
    leaks = []
    exdir = f"{FL}/exercises/{day}"
    if os.path.isdir(exdir):
        for root, _dirs, fs in os.walk(exdir):
            if os.path.basename(root) == "solve":
                continue  # 学员提交区不查
            for fn in fs:
                if re.match(r"(?i)solution|answer", fn):
                    leaks.append(f"答案文件混入练习区: {fn}")
    for w in ("答案：", "答案:", "判分：", "<details>"):
        if q and w in q:
            leaks.append(f"问题册含[{w}]")
    if sec14 and (re.search(r"^\d+\..*答案[:：]", sec14, re.M) or "<details>" in sec14):
        leaks.append("笔记§十四内嵌答案")
    add("无泄漏", not leaks, ";".join(leaks) if leaks else "0")

    # ⑥ 〔回看〕死引用
    dead, nref = dead_refs(study, q, sec14)
    add("死引用", not dead, f"{nref}处引用 死链{len(dead)}" + (f": {dead[:5]}" if dead else ""))

    print(f"{'✅' if all(r[1] for r in res) else '❌'} {day}")
    for name, ok, detail in res:
        print(f"  {'✓' if ok else '✗'} {name}: {detail}")
    return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
