#!/usr/bin/env python3
"""
blog_sanitize_check.py — 学习笔记 → 公开博客的「脱敏自查」工具

用途：把私人学习材料发到技术论坛/GitHub 前，先跑一遍，
     它会列出所有「不该公开」的行（个人隐私、导师批改痕迹、本机路径、版权引文）。

为什么需要：私人笔记里有大量「你周考只拿 1.5/7」「第 4 次同款盲区」这类
批改痕迹 —— 对本人是复习地图，对面试官是「这人反复犯同样的错」的负资产。

用法：
    python3 blog_sanitize_check.py <file.md>          # 扫描单个文件
    python3 blog_sanitize_check.py <dir>              # 扫描目录下所有 .md
    python3 blog_sanitize_check.py <file.md> --json   # 输出 JSON（给 CI 用）
退出码：0 = 干净可发；1 = 有需处理项
"""
import os
import re, os, sys, json, glob, argparse

RULES = [
    # (级别, 名称, 正则, 为什么不能发 / 怎么改)
    ("🔴", "真实姓名", r'学习者|学习者|涂同学',
     "可被搜到 → 改成网名/英文名，或全删"),
    ("🔴", "学校·背景项目", os.environ.get('BLOG_SANITIZE_SCHOOL', r'XX大学|毕业设计|<配置你的学校与项目敏感词>'),
     "结合姓名可定位到人 → 全删"),
    # 收紧：只抓真分数（分母≥2位如38/88、带「分」字、Q\d+ 评分、mastery、百分制）
    # 避免把「坑 1/3」「Day 2/3」这类序号误判成分数
    ("🔴", "分数·评级", r'\d+(?:\.\d+)?\s*/\s*\d{2,}\s*分?|\d+(?:\.\d+)?\s*/\s*\d+\s*分|mastery[:：]?\s*\d|百分制|Q\d+\s*(?:仅|只拿|得)?\s*\d+(?:\.\d+)?/\d+',
     "直接暴露弱项 → 删，或改写成「这块我一开始理解错了」"),
    ("🔴", "导师批改口吻", r'导师(说|批|判定|要求)|批改(报告|意见)|weak_points|未达 L3|记入 weak',
     "第三人称教学痕迹 → 改成第一人称「我发现/我踩了」"),
    ("🔴", "对读者的指责式表述", r'你(周考|当时|又|曾|栽|答错|把.*说成)|第 \d 次同款盲区|同款盲区|反复犯',
     "⚠️ 最致命：显得你反复犯同一错 → 翻转为「这个坑很容易踩，我踩了 N 次」"),
    ("🟡", "本机绝对路径", r'/Volumes/external[^\s`)]*|/Users/<username>[^\s`)]*|/opt/homebrew/share/flutter|(?<![A-Za-z])[A-Za-z]:[\\/][^\s`)]*',
     "泄露用户名 + 别人跑不了 → 换成 <flutter-sdk> 或 flutter --version --machine 取路径"),
    ("🟡", "私人工具路径", r'shared/(tools|probes|solutions)/[^\s`)]*',
     "指向你私有目录 → 换成「文末附测试代码，可自行验证」"),
    # 注意：只匹配「圈号 + 书名号」或「圈号紧跟书名」的真书目引用；
    # 代码注释里的 `// ① 第一步` 是普通序号，不算（靠 SCAN_SKIP_IN_CODE 排除）
    ("🟡", "私人书目编号", r'[①②③④⑤⑥⑦⑧⑨⑩⑪]\s*(?:《|书|ch\d|第.{0,3}章|主教材)',
     "外人不知道①是哪本 → 换成真实书名（《Flutter 内核源码剖析》）"),
    ("🟡", "欠账·未验证标记", r'明确欠账|未实测|不下结论|没验证到',
     "⚠️ 双刃剑：留着显得诚实可信，但别在「教程口吻」的文章里出现 → 学习笔记定位可保留"),
    # 只抓「中文书原文」；SDK 文档注释的中译不算（Flutter SDK = BSD 3-Clause，翻译引用合法）
    # 靠 CONTEXT_OK_SDK 白名单排除：同行/邻近出现 .dart: / SDK / 磁盘逐字 ⇒ 判定为 SDK 文档
    ("🟢", "书原文长引文", r'(原话|原文)[^\n]{0,6}[：:]\s*[「“][^」”]{25,}',
     "版权：中文书原文 ≤50字+注明出处=合理引用；更长就改写或分段引"),
    ("🟢", "progress.json 引用", r'progress\.json|pending_backlog|deferred_topics',
     "你的私人进度文件 → 删"),
]

# 这些规则在 ``` 代码块内【不】触发（代码里的 ①②、/Users/xxx 示例等是合法的）
SKIP_IN_CODE = {"私人书目编号"}

def _code_mask(lines):
    """标记每行是否在 ``` 代码块内"""
    mask, fence = [], False
    for ln in lines:
        if ln.strip().startswith("```"):
            fence = not fence
            mask.append(True)
            continue
        mask.append(fence)
    return mask

def scan(path):
    txt = open(path, encoding="utf-8").read()
    lines = txt.split("\n")
    in_code = _code_mask(lines)
    hits = []
    for i, ln in enumerate(lines, 1):
        for level, name, pat, fix in RULES:
            if in_code[i - 1] and name in SKIP_IN_CODE:
                continue
            for m in re.finditer(pat, ln):
                # SDK 文档中译豁免：邻近 6 行内出现 .dart 行号 / 磁盘逐字 / SDK ⇒ 不是书籍版权风险
                if name == "书原文长引文":
                    # 窗口取「所属代码块的起始行」——注释头可能在 10+ 行之前
                    start = max(0, i - 40)
                    for j in range(i - 1, start, -1):
                        if lines[j - 1].strip().startswith("```"):
                            start = j - 1
                            break
                    near = "\n".join(lines[start: i + 3])
                    if re.search(r'\.dart[:：]|磁盘逐字|SDK|BSD', near):
                        continue
                hits.append(dict(line=i, level=level, rule=name,
                                 match=m.group(0)[:60], fix=fix,
                                 ctx=ln.strip()[:110]))
    return hits, len(lines)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    files = ([a.target] if os.path.isfile(a.target)
             else sorted(glob.glob(os.path.join(a.target, "*.md"))))
    all_hits = {}
    for f in files:
        h, nlines = scan(f)
        all_hits[f] = (h, nlines)

    if a.json:
        print(json.dumps({f: h for f, (h, _) in all_hits.items()},
                         ensure_ascii=False, indent=1))
    else:
        grand = 0
        for f, (h, nlines) in all_hits.items():
            grand += len(h)
            red = sum(1 for x in h if x["level"] == "🔴")
            yel = sum(1 for x in h if x["level"] == "🟡")
            grn = sum(1 for x in h if x["level"] == "🟢")
            flag = "❌ 不可发" if red else ("⚠️ 需处理" if yel else "✅ 可发")
            print(f"\n{'='*72}\n{flag}  {os.path.basename(f)}  ({nlines} 行)")
            print(f"  🔴 必删 {red} ｜ 🟡 建议改 {yel} ｜ 🟢 注意 {grn}")
            if not h:
                continue
            # 按规则聚合展示（避免刷屏）
            by_rule = {}
            for x in h:
                by_rule.setdefault((x["level"], x["rule"], x["fix"]), []).append(x)
            for (lv, rule, fix), items in sorted(by_rule.items(),
                                                key=lambda kv: kv[0][0]):
                ex = items[0]
                print(f"  {lv} {rule} × {len(items)}")
                print(f"      例 L{ex['line']}: {ex['ctx'][:88]}")
                print(f"      → {fix}")
        print(f"\n{'='*72}")
        print(f"合计 {grand} 处待处理项，跨 {len(files)} 个文件")
        reds = sum(1 for f,(h,_) in all_hits.items() for x in h if x['level']=='🔴')
        if reds:
            print(f"🔴 其中 {reds} 处是【必删】（隐私/批改痕迹）—— 不处理不要公开发布")
    sys.exit(1 if any(x["level"] == "🔴" for h, _ in all_hits.values() for x in h) else 0)

if __name__ == "__main__":
    main()
