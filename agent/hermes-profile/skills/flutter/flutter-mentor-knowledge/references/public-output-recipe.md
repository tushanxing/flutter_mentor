# 学习笔记公开版生产配方

> 本文件由 `flutter-mentor-knowledge/SKILL.md` 拆出（2026-12-11，正文逐字保留，各节先后顺序不变）。文中若有「教学铁律」「上方铁律」，指 `flutter-mentor-knowledge/SKILL.md` 的教学铁律节；文中的「该学员」指 2026-09 月原课程的学习者，只是教训的出处标注，规则本身对任何学员通用；文中 `shared/…` 一律相对 `/Volumes/external/learning/flutter-learning/`。

## 学员要把学习笔记发到技术论坛/GitHub 涨粉求职（公开版生产配方 · 2026-09-16）

**铁律：私人笔记绝不直接发。** 实测 9 天笔记含 185 处「导师批改痕迹」（「你周考只拿 1.5/7」「第 4 次同款盲区」）、真实姓名 7 处、分数 18 处、本机路径 56 处 —— 面试官读到这些看到的是「这人反复犯同样的错」，**对求职是负资产**。另做公开版，私人笔记保留（批改痕迹对本人是复习地图）。

**叙事翻转（最重要）**：同一份内容，「导师纠错我」→「我发现网上说法不对，去读了源码」。前者你是被教的学生，后者你是做验证的人 —— **招人的想看后者**。定位选「学习笔记 + 源码验证」而非「教程」（学员 Day 9，教程口吻有错会被评论区指出；学习者+实证定位更抗质疑，且「明确欠账/未实测不下结论」段落反成可信度来源）。

**工具**：`shared/tools/blog_sanitize_check.py <file|dir>` —— 11 条规则三级扫描（🔴必删：姓名/学校与背景项目/分数/导师批改口吻/指责式表述「你周考…」；🟡建议改：本机路径/私人工具路径/①②③书目编号/progress.json；🟢注意：中文书原文长引文）。退出码 0=可发。**已做两处防误报**：① 分数正则收紧（避免把「坑 1/3」「Day 2/3」判成分数）② SDK 文档中译豁免（窗口回溯到所属代码块起始行，邻近有 `.dart:` / 磁盘逐字 / SDK / BSD 则跳过 —— Flutter SDK 是 BSD 3-Clause，翻译引用合法）。

**双语方案**：不做全文双语（维护成本翻倍，必崩）。用 **English TL;DR（3-5 行结论+那行源码）+ 中文主体 + Key terms 中英对照**。

**节奏**：学员提「每天一个 widget」可行但**别日更长文**（一篇带验证 ≈ 2-3h，叠加学习+其他现实事务必断更，断更伤害大于不更）。建议「仓库每天 commit（绿格子不断）+ 每周发 3 篇成品」，攒到 10 篇再考虑日更。**GitHub 仓库 > 博客平台**：commit 历史是「坚持」的唯一硬证据，简历放仓库链接比放博客账号有用。

**单篇结构（已验证有效）**：一个反直觉结论 → 那行源码（贴磁盘逐字 + 中文注释）→ 它解释了哪几个问题 → **可复跑的 widget test** → 总结表。产出目录 `flutter/public-blog/`。

**⚠️ 文章里给读者的命令必须自己跑过**（先跑再看同样适用于博客）：实例 —— 写 `dirname $(dirname $(which flutter))` 推 SDK 路径，实测**错的**——在 macOS 上（`which flutter` 是 symlink `/opt/homebrew/bin/flutter`，dirname 两次得 `/opt/homebrew`，真 SDK 在 `$FLROOT`）。正解：`flutter --version --machine | python3 -c "import sys,json;print(json.load(sys.stdin)['flutterRoot'])"` 或 `readlink -f`。**读者跑失败就掉粉。**

**⚠️ 未解释清楚的实测现象 → 写成「开放问题」不写成结论**：`identical(const Text('a'), const Text('a'))` 实测 **false**（违反 Dart const 规范化直觉，原因未查明）。博客里作为「一个我没搞懂的现象（诚实记录）」单独成节 + 邀请评论区解答，**明确声明不影响核心结论**。而「同一 Widget 实例放进树两次 → 2 个 Element 且 `.widget` identical 为 true」是硬证据（实测通过），可作核心论据。

**交付前三关**：`blog_sanitize_check.py`（0 🔴）→ `verify_inline_code.py`（0 不一致）→ 文中代码/命令**实跑**（`flutter test` + shell 命令逐条试）。

**选题库（按传播价值排序，非按 Day 顺序）**：① Widget 不是界面（同一实例 inflate 成两个 Element，实测）← day01 已成稿 ② Icon 是一个字符（`icon.dart:331`）← 样张已成稿 ③ GestureDetector 无 child 反而整块可点（推翻流传说法，`gesture_detector.dart:1572`+探针）④ Expanded≡Flexible(tight) 源码只 1 行（`basic.dart:6139`）⑤ Container 是 8 层壳（`container.dart:387-446`）⑥ BoxFit 不是九宫格是 7 个值（纠正中文教程普遍错误）⑦ 首屏 build 数=(视窗高+250)÷项高（实测 17）⑧ SafeArea 没有 padding 参数 ⑨ Text 的 style 是 merge 不是替换（`text.dart:720`）⑩ 禁用按钮不是「点得动没反应」（识别器压根没创建，但 opaque 仍拦命中）。
