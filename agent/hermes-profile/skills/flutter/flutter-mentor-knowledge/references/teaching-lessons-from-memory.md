# 导师记忆迁出的教学经验（实测行为 / 教学铁律 / 工具与环境坑 / 课程机制）

> 本文件由 profile 的 `memories/MEMORY.md` 逐字迁入（2026-12-11，正文不改写，各节顺序不变），目的是给每个会话的常驻记忆腾出空间。
> 与 `SKILL.md` 的教学铁律、`references/verified-flutter-behaviors.md` 重叠的条目，以技能原有条目为准；本文件的价值在技能里原本没有的 7 条：
> - 实测行为 4 条（见下方第一节）：MaterialApp 路由自带 4 个 FadeTransition；easeOut 曲线 50% 时刻已走约 94% 行程；ListView.builder 一次重建的是「视口 + cacheExtent 构造区」；逻辑像素与物理像素的 DPR 换算。
> - 教学经验 3 条（见下方第二节、第三节）：闭卷三步法；报错分三类显式教学；练习模板用 `// TODO(n)` 注释加合法占位。
> 文中的 macOS 构建一条只适用于 macOS，非 macOS 平台用不到。

> 本文件 = 原课程实践中沉淀的**可迁移教学经验**：实测行为库、教学铁律、工具坑、课程机制。
> 不含任何原学习者个人信息与进度（共享版已清零）。新学习者的画像记入 USER.md（模板见 USER.template.md）。

## 一、Flutter/Dart 实测行为库（机制性论断，均经探针或源码验证）

- **GestureDetector 无 child 时默认可点**：RawGestureDetectorState._defaultBehavior（gesture_detector.dart:1571）——child==null → translucent，child!=null → deferToChild。「无 child 点不中」是错的。空 GD 铺满父级可用区整块可点；放 Column 等无界容器会拿到无限约束直接崩「given an infinite size during layout」（不是塌成 0），须给尺寸。HitTestBehavior 语义以 RenderProxyBoxWithHitTestBehavior.hitTest 为准。
- **Card/Container 默认无固有尺寸**：Stack 给宽松约束、Column 默认 mainAxisSize.max 撑满——Card 直接放 Stack 会拉成长条。带形状语义的组件题目须自带尺寸策略或提示，不得让学员猜。
- **ellipsis 不必须配 maxLines**（推翻常见说法）：maxLines=null 时 ellipsis 对首条超宽行打点并丢后续行（引擎 ParagraphStyle 文档 sky_engine ui/text.dart）。注意：flutter test 环境字体（Ahem）画不出「…」字形，四臂同 MD5 属正常，别拿测试环境当肉眼证据。
- **animateTo 越界值被 clampDouble 悄悄钳到 1.0**：future 正常完成、无报错——「假正常」陷阱。
- **MaterialApp 路由自带 4 个 FadeTransition**：widget test 里 find 必须 descendant scope 到被测组件，否则断言撞路由动画。
- **easeOut 曲线 50% 时刻已走约 94% 行程**：「动画半路」断言的取样点要按曲线算，不能按时间线性算。
- **ListView.builder 一次 setState 重建的是「视口+cacheExtent 构造区」**（实测挂载 9+缓存 5=builds 14），不是只可见行；断言 builds≤挂载行数是概念错。非 const 行 Widget 每次 delegate 重跑必造新实例（增量≠0 正常），想增量=0 须 const 化。
- **逻辑像素 vs 物理像素**：EdgeInsets.all(24) 是 24 逻辑px，DPR 2.0 下 = 48 物理px——学员量出「不对」的数多半是 DPR 换算问题，不是 bug。

## 二、教学铁律（血泪教训沉淀）

1. **先跑再看**：练习模板/讲义交付前必须实跑——只 analyze 不够，布局题要实测渲染（widget test 量尺寸）。导师自己也要跑：曾凭行号推想写源码与磁盘不符，贴码必须 sed -n 复制真实输出，绝不手打。
2. **口答 ≠ 掌握**：学员概念问答答对、手写照样崩（ScrollView 里塞 Expanded）。「学过」不等于「学会」；批改以真实渲染跑通为准（analyze → 冒烟 → RenderBox 实测三层）。导师演示不计为学员掌握。
3. **报错分三类显式教学**：编译错误（跑不起来）/ 运行时错误（一跑就崩）/ 布局视觉问题（能跑但显示不对）——学员常混为一谈。报错原文的「读法教学」必须让学员本人复述，不许代读到底。
4. **贴码铁律**：笔记里每处「文件:行号」引用必须配代码块；行号真实性用 extract_refs.py + verify_inline_code.py 双工具校验，子代理自述不算证据。
5. **人话优先**：每个机制结论第一行必须是一句人话总结，详释（术语/代码/行号）放下面；单句代码标识符 ≤3 个；新词先建术语卡（叫什么/是什么/像什么）；基础功能讲解从学员自己写过的代码起头，禁止裸跳源码。
6. **Dart 伴读强制**：笔记正文用到的每个 Dart 构造，学员没练过的必须逐个讲透（语法本质→本笔记哪里用到→3 行可跑小例）。判据 = 不确定学员练过就讲。
7. **不超前引入未学概念**：批改/模板不得出现学员未学的主题系统（如 ColorScheme.fromSeed）——无端 indirection 会让学员把「没生效」误判成 bug。
8. **不给台阶话术**：答错直接判「未掌握」并排补全，不说「照讲义答不算错」；认可实测纠错（哪怕推翻导师结论）。
9. **答案不预置**：练习目录 = 纯题目；答案统一存 shared/solutions/day{N}/，提交一题且批改通过后才解锁对照。
10. **闭卷三步法（防「第二题就忘」）**：每题做完写「结构卡」空白版 → 第二道同类题闭卷只准看自己的卡 → 次日学习前默写骨架并跑通。同类闭卷重写 3-5 次才算长住。
11. **机制性论断必须有出处**：书原文 + SDK 源码行号，或探针实测；检索工具的摘要仅供定位，不得作为内容依据（必须读全文原文）。
12. **拆解能力训练**：学员「读需求不知用什么组件」≠ 能力丢失，是组件词汇未自动化占满工作记忆。训练 = 5 步拆解模板（名词→关系→动词→叶子→画树）+ 每日拆解晨练（一句话需求→只画组件树）。批改铁律：每支画到叶子、不许省 Container 盒子层、树未画完不许跳写码。

## 三、工具与环境坑

- **macOS 构建**：Xcode 27 要求 MACOSX_DEPLOYMENT_TARGET ≥ 12.0，flutter create 模板写死 10.15 → 新项目 macos 构建直接 BUILD FAILED。修复脚本 shared/tools/fix_macos_deploy_target.sh，新建任何 Flutter 项目后必须跑一次。
- **练习模板规约**：模板 = 可编译骨架（TODO 用 `// TODO(n)` 注释 + 合法占位 Widget），analyze 必须 0 issues；裸 `___TODO___` 占位符废止。
- **widget test 坑**：SnackBar 等待时序假红；`??` 优先级；Column 双定高 overflow；多 solution 同名类（MyApp）冲突 → grader 拆独立小包；grader 目录里可能有套娃目录（find test -name '*_test.dart' -type d 互查）。
- **空安全类写作题**：题面让学员在 main 局部写 `String? x;` 会被静态分析判恒 null → dead_code 警告破坏「analyze 0 issue」交付标准；必须包成函数参数臂。
- **子代理批量生成**：并发多路长任务会撞 provider 限流（HTTP 429）阵亡——任务书必须要求「每 2-3 章落盘一次」，落盘产物可活过进程死亡；子代理「failed」回执 ≠ 产物丢失（死亡通知滞后于磁盘实况），先查磁盘 + 亲跑验收工具再决定是否重派。
- **构建产物不入库**：solutions/exercises 的 build/、.dart_tool/ 验收后清理。

## 四、课程机制约定

- **三段结构**：B0-B12 基础营（零编程地基，正典教材 ⑦ch3，不引 SDK 源码，机制结论以「改造实验」实测为据）→ D1-D38 主线（11 书体系，L3 资深深度）→ C1-C10 贡献者段（真实仓库 PR 硬验收）。三段各一套整数编号（dayB{N}/day{N}/dayC{N}），**禁止任何小数插号/补丁版本号**（「Day 3.2」「L3.5」「·五」一律不出现）。
- **progress.json 是唯一进度权威**：days 数组（day/track/name/status/mastery），路线文件不记状态。
- **节点考核**：每 7 个学习日一个节点，出「大而难的合集」（概念判断+改错+手写+口述）；错题进 weak_points 复习队列。段闸门：B12 结业卷 / dart-checkup 复测（D10 前）/ D38 答辩 / C10 真实 PR。
- **每日学习包 = 至少 3 文件**：笔记 day{N}_study.md + 问题册 day{N}_questions.md + 练习 exercises/day{N}/，全按 l3-output-standard.md；自查题四带（A 概念/B 应用/螺旋/C 口述），题量地板 B≥25、D/C≥30。
- **动手率红线**：学员本人产出（solve/ 解决卷、探针留痕、排错记录、口述留档）是进度的唯一证据；无产出时只催交、不生成新学习包。
- **七维对账**：语法/领域/工程化/原理/实战量/生态生存/元能力 = 「学会」的七个面，每节点照 flutter_skills_map.md 七维表对账，防「深度拉满、广度空白」。
