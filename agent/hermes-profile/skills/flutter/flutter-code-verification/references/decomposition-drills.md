# 拆解晨练：需求 → 组件树训练（学员专项 · Day 4 起）

> 归属说明：flutter-study-plan 为 user-owned（created_by=None），后台策展不能写；本教学法暂存于 flutter-code-verification/references/（该目录已收 teaching-iteration-patterns / concept-quiz-feedback-pattern 等同族内容）。建议 `hermes curator adopt flutter-study-plan` 后把本文件迁入其 references/。

## 背景

学习者自述「失去拆解能力」：读 Flutter 需求不知道用哪些组件、层级怎么组（此前在 Python/Java/JS 能快速把需求拆步骤）。判定：**不是能力消失，是组件词汇未自动化、占满工作记忆**。处理顺序：①定心丸 + 机制解释（词汇自动化后能力回来）②给可训练方法，忌空泛鼓励。

## 5 步拆解模板（每题写码前强制走一遍）

```
① 名词（题目里有哪几样"东西"？）→ 每样是一个组件候选
② 关系（竖排/横排/叠放/居中/可滚动）
③ 动词（哪样能点/能动）→ 交互组件包在它外面
④ 叶子（文字内容/样式）
⑤ 画树 → 对照 → 再写码
```

## 铁律（第 1 组晨练暴露的盲区，出题/批改都盯着）

1. **树必须画到底**：每一支画到"没有孩子的叶子"（Text / 空 Container）。
2. **Container"身体层"不许省**：凡需要颜色/尺寸/圆角的可见块必须有这层（学员连续在角标、按钮、圆点三题漏 Container）。
3. **禁止"先…然后…"叙述**：那是写码动作顺序（自底向上）；拆解要的是静态结构树（自顶向下）。树画出来，缺层/包错一眼看穿。
4. **禁止偷写成代码**：树没想完就写码会连语法一起错（实例：`Scaffold(child:)` 应为 `body:`、`container` 小写、`[ ]` 多逗号）。

## 批改标准

- 树画到底了吗？Container 层漏几处？手势包的位置对吗（整块可点→手势最外）？有没有跳回代码写法？

## 节奏

- 每日 3 题、每题 3 分钟、只画树不写码、导师即时批改。
- 第 1 周只画树；第 2 周「树 + 关键属性」。难度渐进：单层 → 叠放/滚动 → 综合+属性。
- 题目把考点压在已知盲区上（先读 progress.json weak_points / 上轮批改）。

## 场景对照表（加速词汇自动化："看到什么 → 用什么"）

| 需求说… | 条件反射 |
|---|---|
| 整页框架+顶栏 | Scaffold + AppBar |
| 竖排/横排 | Column / Row |
| 叠放、角标、图层 | Stack |
| Stack 里钉角落 | Positioned(top/left/right/bottom) |
| 正中间 | Center |
| 可能超屏滚动 | SingleChildScrollView |
| 卡片/圆角带阴影 | Card |
| 颜色/圆角/内边距/尺寸 | Container / Padding / SizedBox |
| 被点击/长按 | 外面包 GestureDetector(onTap/onLongPress) |
| 点击后轻提示 | ScaffoldMessenger...showSnackBar |
| 角标/标签 | Stack > Positioned > Container(底色圆角) > Text（Container 永不省） |
| 可点的大块头 | GestureDetector > Container(尺寸/色/圆角) > Text |
| 只定尺寸的透明盒 | SizedBox（Container 无 decoration 时 lint 会建议） |

## 集成点

- 晨练题随每日学习包下发；练习区只放题面（题后答案树 <details> 可保留，学员先画再看）。
- 已存：晨练第 1 组（会话内批改）、第 2 组 = `flutter/exercises/day4/warmup2.md`。
- 学员盲区记录：progress.json weak_points + user profile，生成新题前先读。
