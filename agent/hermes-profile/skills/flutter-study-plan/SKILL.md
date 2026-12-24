---
name: flutter-study-plan
description: "Use when 查学习路线、开始某天学习、提交练习、核对落盘路径. 给权威文件导航与每日执行流程."
version: 1.0.0
platforms: [linux, macos, windows]
---
> ⚠️ **范围（2026-12-11 校订）**：本技能不再「生成 65 App 学习计划」——课程权威 = `/Volumes/external/learning/flutter-learning/shared/study-plans/`（flutter_roadmap_full.md 三段总路线 + books_knowledge_map.md + books_resource_map.md + flutter_skills_map.md；D 段 Day 表 = 本技能 `references/curriculum.md`）。
> **全课程三段（2026-09-27 定档）= B0-B12 基础营（zerobasis_track_plan.md）→ D1-D38 主线（curriculum.md，深度 L3）→ C1-C10 贡献者段（contribution_standard.md，真实 PR 毕业）**；本技能管教学执行流程与配套规范，三段共用，路线与 Day 清单不在此复制。
> 每日流程 / 校对 / 落盘 / 答案管理 / 练习设计等规范仍然有效且强制；生成侧 L3 标准 = `/Volumes/external/learning/flutter-learning/shared/study-plans/l3-output-standard.md`；学员侧硬规则 = `flutter_roadmap_full.md`「执行纪律」章。

# Flutter 学习计划（路线导航与教学执行规范）

## 使用场景
查学习路线与段位、执行每日学习流程、核对练习/批改/落盘规范时使用

## 触发条件
学习者要开始或继续学习、问路线与进度、提交练习待批改，或导师需要核对落盘路径与规范时触发

## 执行步骤
1. 读取 `/Volumes/external/learning/flutter-learning/shared/progress/progress.json` 获取当前进度与段位（B/D/C）
2. 按编程基础定入口段：从未写代码或 Dart 生疏 → B0 基础营（Dart 全地基，正典 ⑦ch3，见 shared/study-plans/zerobasis_track_plan.md）；Dart+终端确证熟练方可直入 D1；主线毕业（D38 答辩过）解锁 C1-C10 贡献者段。定档后当轮完成登记三件套：progress.json 填 learner.background（注明压缩窗口）、decisions 追加定档条目、入口日 status 置 ready，再开委派。有 Python 等语言经验者不免除 B 段，只允许节奏压缩（并日须经批改验证）；类比可用但每处必须成对（相同点+差异点），不得用类比代替讲透。
3. 路线与模块表一律读 shared/study-plans/flutter_roadmap_full.md（三段总路线）+ curriculum.md（D 段 Day 表）——**禁止在本技能内复制 Day/模块清单**（历史上两份清单漂移过）
4. 每日产出：学习包按 l3-output-standard.md 段适用口径生成（B 段简化子集 / D 段全要素 / C 段见 contribution_standard.md §六）
5. 输出落盘到学员真实目录（见下方「文件落盘规范」），进度回写 progress.json

## 每日学习会话执行流程（供总导师使用）

当学习者要求学习某个 App 时，总导师按以下流程并行委派：

1. **确认前置知识**：检查 progress.json，确认前面的 App 已掌握
2. **并行委派两个子 Agent**：
   - **任务A — 概念讲解师**：讲解当前 App 核心知识点（概念定义、生活化类比、关键API、常见误区、知识关联），全部中文
   - **任务B — 代码教练**：设计 3 个递进练习（基础填空 → 进阶TODO → 挑战自主搭建），练习文件存 `/Volumes/external/learning/flutter/exercises/day{N}/`
3. **整合学习包**：知识点讲解 + 练习任务 + 常见误区 → 一份结构化输出
3.4. **Dart 关卡（2026-09-17 新增·前置闸门）**：Dart 地基首学职责已移交 B 段基础营（B0-B12，每个构造当日必须本人跑出可观察结果）。`flutter/exercises/dart-checkup/README.md` 保留为进 Day 10（StatefulWidget）前的**复测闸门**（B 段结业者此时它已大半练过）。此后每个新 Dart 语法模式：讲完必须让学员**当场合资料默写最小例子并跑通**，跑不通记 weak_points、Day+1 复测，不带病推进。
3.5. **Dart 渐进模块（强制 · 每课内置）**：有编程基础 ≠ Dart 语法自动会（实证：学习者 Day 3 `_infoCard` 函数写法未教就不会；2026-09-27 定档后 Dart 地基整体前移至 B 段）。D 段每课仍内置「Dart 渐进模块」补 B 段未覆盖的构造：泛型 → 异步 Future/async-await 深化 → 抽象/接口 → 异常处理 → 枚举/扩展方法……规则：
   - 批改意见、参考答案、练习模板**不得使用未教过的语法模式**；确需使用 → 先在当日笔记里补课，补课记录进 progress.json 的 weak_points/note
   - 学员说"你没教过" = 教学失误信号：立即补课（不辩解），并把该语法点排进后续 Dart 模块
4. **四次校对（强制）**：按「资料校对规范」（`references/authoring-standards.md`）完成 4 次校对（知识点完整性 → 代码正确性 → 教学有效性 → **L3 产出**），全部通过后才交付；书本未提及的知识点用 web 搜索补充
5. **创建 TODO**：将当日练习拆分为可勾选的 TODO 项
6. **代码批改**：学习者提交代码后，再委派评审子 Agent
7. **L3 深度验收（强制 · 2026-09-05 学员定级）**：当日涉及 💎 核心块（见 skills_map 清单）时，批改通过 ≠ 毕业——必须补「L3 口述验收」：导师就该校心块提渲染机制问题（如「约束怎么传的」「为什么只 rebuild 这里」），学员口述 → 追问 2 层 → 必要时探针实测复现；未达 L3 把该块记入 weak_points 并安排补课，进度不推进

## 按需加载的规范（不在主文件）
- `references/authoring-standards.md` — 资料校对规范 + 练习设计规范（出练习、校对书章时读）
- `references/supplementary-books.md` — 补充书目与取书规则（选参考书时读）
- `references/curriculum.md` — D 段主线 Day 表（权威路线，不在本文件复制）
- `references/common-pitfalls.md`、`references/code-review-pattern.md`、`references/retention-rules.md` — 常见坑 / 批改模式 / 留存规则

## 📁 文件落盘规范（学员真实目录 · 2026-09-02 校正，勿再用旧路径！）

> ❌ 事故：曾按通用模板写入 `/Volumes/external/learning/flutter-learning/dayN_study.md` 和 `~/flutter_exercises/dayN/`——符号链接存在、写入"成功"不报错，但那是**书库+旧目录**，不是学员的学习区。已全部搬回并修正本规范。

- ✅ **每日学习笔记** → `/Volumes/external/learning/flutter/day{N}_study.md`（day1-5_study.md 均在此，与书籍无关）
- ✅ **每日练习文件** → `/Volumes/external/learning/flutter/exercises/day{N}/`（小写 dayN；内含 README.md + `exerciseN_主题.dart` + `solutionN_主题.dart` + `my_answer*`/`submit*`）
- ✅ **可运行 Flutter 项目** → `/Volumes/external/learning/flutter/exercises/day0{N}/`（大写 day0N，flutter create 项目）
- ✅ **共享区**（进度 progress.json / 学习计划 study-plans / 探针 probes / 书库）→ `/Volumes/external/learning/flutter-learning/`
- ⛔ **`~/flutter_exercises/`（复数，=/Volumes/external/learning/flutter_exercises）为 2026-08-13 重构前遗留目录，禁止再写入新内容**
- 生成任何文件前：先 `ls /Volumes/external/learning/` 核对真实结构，别只信提示词里的通用路径

练习文件主说明为 `README.md`。**答案一律不随练习/笔记下发**（见下方 🔒 答案管理规范）。

### 题面判分口径铁律（2026-10-10 学员质询「恰好打印 4 行」两读歧义后立）
1. 凡「恰好 N 行」类判分，题面必须写明**判据 = `dart run` 后终端实际显示的行数**；题目同时含注释吞 print / 循环条件 / 分支截胡等「写了但不执行」构造时，必须显式标注「被按住的不输出、不占 N 行（文件内 print 总数 = N + 被按住数）」——否则学员按「文件里写 N 条」理解，做对了也判错（实案：dayB1 解决卷，学员质询成立，责任判出题侧，Q6 豁免通过）。
2. **参考实现与验证动作必须自洽实跑**：README 让学员「把被注释按住的那行 print 去掉双斜杠再跑」，参考实现里就必须真实存在一行 `// print(...)`（实案 bug：solutions/dayB1 原参考实现的行注释只按住说明文字，验证动作无从执行，10-10 亲跑 25 卷才查出）。
3. 交付/验收学习包时对全部「N 行」声称逐卷把参考实现抠出来真机 `dart run` 数行数对账（脚本法：提取 ```dart 块→run→数 stdout 非空行 vs 声称值）——B 段 0-12 已全量对账过一轮，25/25 除上述两处口径问题外全对。
## 🔒 答案管理规范（2026-09-03 学员明确要求，强制）

> 事故：曾把答案（README 折叠答案 + solution 文件 + 笔记自查题答案）随未完成的练习/笔记一起下发，学员质问"你让我学习，为什么直接把答案给我"。规则如下：

1. **未完成/当日的练习目录不放任何答案**：`flutter/exercises/day{N}/` 内只允许 `README.md`（纯题目说明，**禁止 `<details>` 答案折叠**）+ `exerciseN_*.dart`（只给 TODO/提示，**禁止整段参考实现注释**）。
2. **学习笔记（day{N}_study.md / 补全讲义）里的自查题不内嵌答案**：可以出题，答案由导师在学员作答后批改/解锁。**（2026-09-14 起强制：每日笔记必须含「学后自查题」章节——分层出题：L1/L2 基础 + 💎 L3 深挖；每题带〔回看〕定位；缺这一节 = 未过自检单，返工。）**
3. **所有答案统一存** `flutter-learning/shared/solutions/day{N}/solutionN_*.dart`，**学员提交该题且批改通过后才解锁**（导师主动发或告知路径）。
4. 已完成的历史 Day（如 day1-3）答案文件保留作事后参考，不动。
5. 每日学习包生成后自查清单加一项：**"无答案泄漏"**（练习目录 0 个 `<details>`、0 个 solution 文件、笔记自查 0 折叠答案、模板无整段参考实现）。
## 进度跟踪

- 进度文件：`/Volumes/external/learning/flutter-learning/shared/progress/progress.json`
- 薄弱知识点记录在 `weak_points` 数组
- 每完成一个模块（10 个 App）自动生成阶段性学习报告
- 完整的 65 个 App 课程大纲见 `references/curriculum.md`
## 常见误区与踩坑记录

详见 `references/common-pitfalls.md`，收录教学过程中发现的高频坑点，目前包括：

- `const` Widget 内不能用 `Colors.grey[600]`（运行时运算符 vs 编译时常量）
- 忘记 `runApp()` 导致白屏
- 缺少 `Scaffold` 导致黑屏/布局异常
- `CircleAvatar` 中 `child` 与 `backgroundImage` 的误用

每个条目含：错误表现、根因分析、多种正解、适用范围。
## 代码批改规范

详见 `references/code-review-pattern.md`，定义了练习提交后的标准批改流程：

1. 收到代码 → 立即 `flutter analyze` 验证
2. 需求清单逐项对照（表格展示）
3. 具体代码对比（❌ vs ✅，可直接复制粘贴）
4. 10 分制打分（进度条可视化）
5. 允许迭代修正，每次标注"已修好"和"剩余问题"

## 约束
- 不跳过三段路线的任何一天（B0-B12 → D1-D38 → C1-C10），不跳级；B 段未结业不进 D 段，D 段核心块未全过不进 C 段
- 每个示例/知识点的学习时间约 30-90 分钟（按难度）；每 7 个学习日安排 1 个节点考核
- 所有教学内容和代码注释必须用中文
- 优先使用 Material 3 语法，避免已废弃 API（如 FlatButton → TextButton）
- 🔒 **初学阶段（Day 2-8 及未到主题章之前）勿引入未学过的高级概念/间接层**：如 `ColorScheme.fromSeed`、`Theme.of(context).colorScheme.primary`。学员会误以为「改了 RGB 没生效」（同色相微调 primary 几乎不变，黑/白/灰种子甚至派生出棕色/暗青），进而困惑「这我没学过」。**应让按钮/卡片颜色直接指定**（`color: Colors.xxx` 或 `Color(0xFF...)`）；主题系统、`primary` 派生、Provider/bloc 等留到对应专门章节再讲。练习模板/参考答案不得塞入超出当日进度的概念。
- 🔒 **语法超纲红线**：批改意见/参考答案/练习模板**不得要求未教过的 Dart 语法模式**（函数、`VoidCallback`、集合操作等）。学员说"你没教过"= 教学失误：立即补课（不辩解），并触发「Dart 渐进模块」（见每日流程 3.5）把该语法排进后续课程。
- 🔒 **环境操作规范**：每日学习包头部写明「改完代码必须重新 `flutter run`（Windows 加 `-d windows`；macOS 加 `-d macos`），不要双击 build/ 产物（会看到旧构建/黑屏）」；学员报黑屏/旧界面，先对比构建产物与源码时间戳（见 flutter-code-verification skill「学员环境排查」）。
- 时间估算参考：B 段 1-1.5h/天 × 13 天 → D 段 2h/天 5-7 周或 1h/天 2-3 个月 → C 段 10 天 + review 往返外挂；全课程总程约 4-6 个月（PR 合入周期不计入）

