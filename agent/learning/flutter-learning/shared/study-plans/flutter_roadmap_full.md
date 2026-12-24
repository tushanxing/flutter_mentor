# 🛣️ Flutter 全课程路线（三段式 · 基础营 → 主线 → 贡献者段）

> 这份是「走路顺序」：全景图（flutter_skills_map.md）告诉你全图，这份告诉你每天走哪。
> **全课程 = `B0-B12 基础营` → `D1-D38 主线` → `C1-C10 贡献者段`**，三段各一套整数编号，笔记文件依次 `dayB{N}_study.md` / `day{N}_study.md` / `dayC{N}_study.md`。
> 每段学完按 progress.json 更新状态；学员实时进度以 `shared/progress/progress.json` 为唯一权威（本文件只定路线，不记状态）。
> 定档：2026-09-27（学习者拍板：从零基础起步，终点 = 能读懂源码、能跟人讲、能提 PR、能讲原理）。

---

## 🎯 毕业标准（贡献者段 · 强制）

> **L3 资深（主线深度标准）不再是终点，是主线的地板。** 毕业 = `contribution_standard.md` §二 四条件 + §四 PR 硬验收（真实 PR + review 往返 + 本地全量验证留痕，未提过 PR 不算毕业）。
> 目标仓库：flutter/packages（首 PR 练手场）+ flutter/flutter（主战场），两仓都要。
> 💎 核心块未达 L3 不得带入 C 段；B 段（基础营）不设 L3 要求，但结业考核硬过（见 zerobasis_track_plan.md §五）。

| 段 | 天数 | 规格文件 | 一句话 |
|----|------|---------|--------|
| B | B0-B12 | `zerobasis_track_plan.md` | 零编程基础：终端、Dart 全部地基构造、命令行项目 |
| D | D1-D38 | 本文件下方模块表 + `curriculum.md` | Flutter 全知识体系，深度 = L3 资深 |
| C | C1-C10 | `contribution_standard.md` | 真实仓库定位根因、按工程标准改码、提 PR 走完 review 往返 |

---

# 第一段 · B0-B12 基础营（详见 zerobasis_track_plan.md）

| 日 | 主题 | 日 | 主题 |
|----|------|----|------|
| B0 | 工具与环境（终端/SDK/`dart run`） | B7 | 函数（参数/命名/默认值） |
| B1 | 程序=指令序列（故意报错三例） | B8 | 函数是值（**回调**·最大坎） |
| B2 | 变量与类型（var/final/const/插值） | B9 | 类与对象（构造/`this.`） |
| B3 | 表达式与运算（优先级/`??`） | B10 | 继承与多态（`extends`/`@override`） |
| B4 | 分支（if/switch/边界值） | B11 | 空安全（`?`/`!`/`??`/late·亲手炸一次） |
| B5 | 循环（for/while/嵌套） | B12 | 综合：命令行待办清单 + 结业卷 |
| B6 | 集合（List/Map/`map`/`where`） | — | — |

教材换正典：Dart 主线用 ⑦ch3（中文从零讲），① 本段不用（复习式讲法），② 顺延到主线伴读。

---

# 第二段 · D1-D38 主线（教材 ① 36 章骨架 · 深度 = L3）

> 学习包（生成侧）：**不预生成**——导师 Agent 按 `l3-output-standard.md` 于每日学习会话现场生成并通过验收工具后发放；**学员学习状态一律以 progress.json 为准**。
> 完成标准全程 = 学员**本人**做完三档练习 + 自查题 + 本人跑通验证动作（导师演示不计数）。

## 模块 A：基础组件收尾（书 ch15-16 剩余）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D7 | Buttons 全家桶 | TextButton/ElevatedButton/OutlinedButton/IconButton/FilledButton/禁用态/样式 | ⑧ch3 ①ch15 | 三梯度练习实测通过 |
| D8 | Column/Row/Flex 主轴交叉轴 | mainAxisAlignment/crossAxisAlignment/MainAxisSize/Flex 比例 | ①ch16 ⑨ch6 | 能预测 3 种排列结果 |
| D9 | 滚动：ListView/ListTile/GridView | builder 懒加载/ListTile 三行结构/GridView 网格 | ①ch16/19 ⑨ch7 | 长列表不卡（理解懒加载） |

（D1-D6 见 curriculum.md 模块1-2：Hello World → 容器布局 → 手势定位 → Text/Image → Buttons 前奏。）

## 模块 B：Stateful & 脚手架（书 ch14/18）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D10 | StatefulWidget 两 Class + setState | State 类/生命周期/为什么两 Class | ①ch14 ⑨ch8 ③ | 口述生命周期；**前置闸门：dart-checkup 复测过** |
| D11 | Scaffold/AppBar 进阶 + 底部导航 | AppBar 动作/NavigationBar 切页 | ①ch18 | 多页 App 壳 |
| D12 | Drawer + TabBar | 抽屉/标签页 + 控制器联动 | ①ch18 | 双导航结构 |
| D13 | **阶段小考 1**（D1-D12 范围） | 综合卷 + 口述 | — | 错题进 weak_points |

## 模块 C：导航与表单（书 ch21-22 · Navigator/Form 属 L2+，路由机制到项目段补 L3）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D14 | Navigator push/pop + 传值 | 路由栈/返回结果 | ①ch21 ③ch3 | 页面间传参闭环 |
| D15 | 命名路由/路由生成器 + PageView | onGenerateRoute/滑动页 | ①ch21 ⑥ch5 ⑪ | 路由集中管理 |
| D16 | Forms 表单 + 校验 | Form/TextFormField/validator | ①ch22 ⑪联系人 | 登录表单完整校验 |

## 模块 D：异步 / 网络 / 数据（书 ch23-24/30 · 💎 D17 事件循环为 L3）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D17 | **💎 Future/async-await 系统化 + 事件循环** | 事件循环/microtask vs event/Future API | ①ch6 ②ch2 | L3：口述事件循环顺序 + 为什么 UI 不卡 |
| D18 | **💎 HTTP + JSON** | http 包/REST/fromJson-toJson | ①ch23-24 ⑩ | L3：请求在哪执行 + 大 JSON 为何卡 UI |
| D19 | FutureBuilder + 加载三态 | loading/error/data | ①ch20 | 网络 UI 完整 |
| D20 | 本地持久化（SharedPreferences/文件/sqflite） | 三存储各自适用 | ①ch30 ⑩ | 三存储选型口述 |
| D21 | **Repository 模式入门** | 数据源分层/缓存概念 | ⑥ch6 | 把自有项目数据层画成分层图 |

## 模块 E：状态管理（书 ch25-29 —— 全库最深主线 · 💎 全模块 L3）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D22 | **💎 状态决策 + InheritedWidget** | 临时 vs App 状态/.of 依赖机制 | ①ch25/27 ⑥ch3 ⑪Todo | L3：口述 .of 建立依赖 + 为什么只重建依赖子树 |
| D23 | **💎 Provider（生态标准）** | ChangeNotifier/Provider.of/Consumer | ⑥ch3-4 ⑪Todo ⭐官方 | L3：讲清 Provider=InheritedWidget+Listenable 底层 |
| D24 | **💎 Stream/BLoC 入门** | StreamController/StreamBuilder | ①ch29 ⑥ch4 ⑩ | L3：口述 Stream 事件循环调度 |
| D25 | 状态方案对照复盘 | 5 方案何时用 | ①ch25-29 ⑥ch4 | 口述选型（含取舍） |
| D26 | **阶段小考 2**（D14-D25 范围） | 综合卷（含状态口述） | — | 错题进 weak_points |

## 模块 F：动画（主教材弱 → 书外补 · 💎 驱动机制 L3）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D27 | **💎 隐式动画** | AnimatedContainer 内部=ImplicitlyAnimatedWidget | ⑧ch7 ③ch6 | L3：讲清隐式动画 rebuild 机制 |
| D28 | **💎 显式动画 AnimationController** | Controller/Tween/Curves + Ticker/vsync | ⑩ ③ch6 | L3：口述 Ticker→SchedulerBinding 驱动链 |
| D29 | Hero + 页面转场 + 综合动画练习 | 共享元素/转场 | ⑩ ①ch20 | 交互动画成品 |

## 模块 G：杂项 / 渲染原理（书 ch19/31-34 · 💎💎 「渲染讲通透」主战场，全 L3）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D30 | 杂项 Widget 大全 + mixin | Dialog/ExpansionPanel/PopupMenu/Switch/Table + mixin | ①ch19/31 ②ch4 | 查字典能力 |
| D31 | **💎 调试与性能工具链** | 性能 Overlay/DevTools/const 优化 | ①ch32/34 ⑥ch12 | L3：会看 DevTools 帧率 + 说出掉帧根因链 |
| D32 | **💎 Keys/Element/变更检测** | 无 Key 为何错位/GlobalKey/updateChild | ①ch33 ⑤ch2 | L3：读 Element.updateChild 源码讲清复用规则 |
| D33 | **💎 三棵树系统化**（⑪计数器项目对照） | Widget/Element/RenderObject 深一层 + 首帧建立 | ⑪计数器 ②ch1 ⑤ch2 ⑨ch5 | L3：口述三棵树各存什么/为何三层 + runApp 首帧链路 |

## 模块 H：测试 / 工程化 / 发布（主线收尾 · 直接为 C 段供弹药）

| Day | 主题 | 知识点 | 补充书 | 毕业条件 |
|-----|------|--------|--------|---------|
| D34 | **💎 测试系统化（unit/widget）** | testWidgets/mockito + 测试为何能证渲染 | ⑤ch16 ⑥ch11 | L3：给练习写 3 个测试 + 讲测试如何驱动渲染验证（**C4-C6 仓库测试的预备役**） |
| D35 | **💎 主题/颜色系统** | Color/ColorScheme/Theme + fromSeed 色板生成 | ⑤ch25 ⑧ch11 | L3：讲清 Theme 靠 InheritedWidget 下传 + fromSeed 出色板 |
| D36 | 工程化入门（分层/DI 认知） | 架构为什么分层 | ⑥ch7-8 ⑤ch6 | 画自有项目架构图 |
| D37 | **上架闭环日**（Release/签名/混淆 → 真实提交一个商店/渠道） | 打 APK + 商店合规/隐私政策 + flavors 多环境 + 崩溃监控与灰度入门 | ①ch35 ⑩Distributing 群 ⑦ch13-14 ⑤ch17/18-20 + ⭐官方（监控类书库无专章，笔记按规矩进「明确欠账」） | 打出 APK **且**完成一次真实提交（受理回执/链接留档）。 |
| D38 | **🎓 主线毕业考核**（综合项目 + 答辩） | 综合 38 天全部技能 | — | 独立从零交付 + 任抽 3 个 💎 块现场讲渲染机制 → **解锁 C 段**；**二段（交付后 2 周）**：加 1 个新需求 + 修 2 个自己挖出的真 bug——「维护比新建难」必须亲过一次（七维·实战量补位）；**二段·上架闭环两条硬验收（2026-10-28 补，GAP-12，细则见卷面 §11）**：① 真实提交至少一个商店/渠道（受理回执可点链接）② ≥1 次真实崩溃/异常上报后发一个修复版本——载体 = 毕业题 App 或学员手里已有真实项目，只认本人留档 `student-evidence/publish/` |

## 主线之后按需（📖 · 工作/项目驱动）

| 主题 | 何时拉 | 来源 |
|------|--------|------|
| Navigator 2.0/GoRouter | 路由需要声明式重构时 | ⑥ch5 ⑪HackerNews |
| CustomPaint/Canvas | 要画自定义图形时 | ⑧ch14 ⑤ch26 ⑩ |
| 原生集成/Platform Channel | 需要原生能力时 | ⑥ch10 ⑨ch9 |
| Firebase / 地图 / 设备能力 | 具体功能需求 | ⑩ 对应群 |
| 响应式/多端、国际化、Riverpod | 对应需求出现时 | ⑥⑤⑪ / ⭐官方 |

> 注：Day 编号是「学习日」不是自然日；主线学习包已全部生成落盘，学员逐日推进时只更新 progress.json，不重生成材料（发现内容错误当场勘误修订）。

---

# 第三段 · C1-C10 贡献者段（详见 contribution_standard.md）

| 日 | 主题 | 日 | 主题 |
|----|------|----|------|
| C1 | 贡献者工具链与仓库地图 | C6 | 贡献者测试体系（含 golden） |
| C2 | 版本与发布机制（分支模型/engine 锁版） | C7 | 改动与提交规范（CLA/PR 模板）· **packages 首 PR** |
| C3 | issue 侦察（双仓 label 筛 + 侦察笔记） | C8 | review 往返实战 |
| C4 | 复现与最小化（先让测试变红） | C9 | 框架仓主 PR 全流程 |
| C5 | 根因定位方法论（断点/dump/bisect） | C10 | 复盘 + 贡献答辩 = **全课程毕业** |

过程留痕全部归档 `shared/contribution/`；PR 硬验收标准见 contribution_standard.md §四（真实 PR + review 往返 + 本地全量验证，merged 是争取目标非硬判据）。

---

# 并行训练轨（Q 轨 · 贯穿三段 · 七维补位）

> 2026-09-27 七维诊断后设立：主线（B/D/C 三段）把语法、领域、工程化、原理四维推满，但**实战量、生态生存、元能力**三轴在主线里排不下——它们靠「每天/每周一点、全程不断」的并行轨补。对账表见 `flutter_skills_map.md`「七维能力对账」+ Q 域。

| 轨 | 动作 | 频率 | 起始 | 硬判据（不做 = 欠账，进节点考） |
|----|------|------|------|--------------------------------|
| 🏋️ 算法晨练 | 1 道小题，**用 Dart 写、本人跑**（数组/字符串/哈希/树/排序起步） | 每日 15-20min | **B4 起**（学完分支循环即可开，早期题用纯 Dart） | 节点考当场写 1 道没见过的题；季度限时 3 题 |
| 📦 节点小产品 | 每个 7 日节点做 1 个**课程外自拟需求**的小东西（倒计时/记账页/天气卡…） | 每节点 1 个 | **D 段起**（B 段有 B 段自己的命令行小项目） | 从 0 到 1 跑通 + 一句话讲清用了哪些已学块；不许抄模板；**至少 1 个小产品做三版维护**（V1.0→1.1→1.2，中途自改一次需求，版本记录留 `student-evidence/publish/`，2026-10-28 补） |
| 🔭 生态巡检 | flutter.dev release notes + 自己主用包的 changelog 扫一遍 | 每周 15min | **D10 起**（有项目概念后才有「影响我」的判断力） | 能说出「上个版本哪个变更影响我的代码」；每学期 1 次真实升级演练 |
| ✍️ 公开输出 | public-blog 线：学习笔记 → 公开版发布 | 每周 1 篇 | **D 段起** | 脱敏检查 0 问题后发布；被提问答不出 = 该知识回炉 |
| 👀 模拟评审 | 给真实 open PR 写书面评审意见，对照 maintainer 结论自评 | C8 前 1 次 + 每季度 1 次 | **C 段** | 评审命中率自评 + 漏掉的点归因 |

> **纪律**：①并行轨占额外时间（每日 ≤30min、每周 ≤40min），**不挤占主线学时**，主线节奏不因它放缓；②progress.json 的 `training_track` 字段逐周记录，节点考核时和七维对账表一起过；③B 段学员（零基础）唯一豁免 = 公开输出与生态巡检（还没有可公开/可巡检的东西），算法晨练从 B4 照常。

---

# 执行纪律（学员侧强制 · 2026-09-27 缺口补档设立）

> 来源：2026-09-27 七维 + 双轴诊断——**材料侧满配、学员产出侧为零**。本节与 `gap_ledger.md` 配套：那边是缺口台账，这边是把缺口堵上的执行规则。凡与本节冲突的旧表述，以本节为准。

## 一、每次学习日的最低交付物（缺一即当日未完成，progress.json 不翻 completed）

1. **当日练习全交**：B 段代码落 `exercises/dayB{N}/solve/`，**从零敲、禁止复制模板整段**；D 段 = 本人新建 day0N 项目，练习代码**手敲**进 `lib/main.dart`（练习 README 里 `cp 模板` 一行仅作降级选项——凡走 cp 档，该题视同未做 §一.1，须在 solve/ 另交手敲版），证据 = 项目目录 + 本人 run 输出。
2. **预测栏**：B 段笔记每道「改造实验」、D 段练习每档「可复跑验证动作（探针）」，先写「我预测：＿＿，因为＿＿」再跑，跑后写「实际：＿＿，为什么」——预测栏空着 = 实验没做。
3. **报错三分类错题卡 ≥1 条**（编译错/运行错/行为错，抄原文，见 zerobasis §三 铁律2）；
4. **口述卡 3 句**：当日机制结论本人复述（对着导师或写进 `shared/student-evidence/oral/`）；
5. **当日自查题作答提交**（答案不偷看，批改通过才解锁对照）。

## 二、红线机制（违反 = 该证据作废重做）

1. **零基础解决卷（补「只会跟做」口）**：B 段每日加发一张「解决卷」（`exercises/dayB{N}/solve/README.md`）——**只给需求文字，不给任何模板骨架**，从零写到 `dart analyze` 0 issue。这是「能写」与「能填」的分界，GAP-01 主判据。
2. **亲手跑探针（补「工具链空白」口）**：进 D 段后每 7 日节点至少 **1 次学员本人**跑通 `flutter test` 带 `--print` 输出的探针，输出原样留档 `shared/student-evidence/probes/`（文件名含学员名）。导师演示一律不计（09-17 校准铁律的可执行化）。
3. **独立排错（补「诊断能力零记录」口）**：遇报错**先本人写三行假设**（「我猜是＿＿，因为＿＿，我先看＿＿」），导师只追问不代答；排通后落 `shared/student-evidence/error-logs/bug-{NNN}_{MMDD}.md`（现象/假设序列/根因/证据四必填）。每节点 ≥1 篇——这是 GAP-07（最值钱缺口）的存证通道。
4. **拆解晨练留痕（补「树画不到底」口）**：每日 3 题组件树写 `exercises/decomposition/d{N}_{MMDD}.md`，批改铁律照 `skill:flutter-study-plan` references/decomposition-training.md（每支画到叶子、不省盒子层）。
5. **dart-checkup 闸门不松动**：D10 前必须 Part0 亲手跑 + Q1-4 读码 + W1-3 从零写码，产出落 `exercises/dart-checkup/` 本目录。
6. **存稿不过夜（补「0 发布」口）**：`public-blog/posts/` 每有一篇新存稿，**48 小时内**要么发布（GitHub commit 链接记入 `training_track.publish_weekly`）、要么写明具体阻塞；只攒不发 = 视同 GAP-08 未动。

## 三、导师侧义务（与本节配套的执行约束，写入 SOUL）

1. **批改必验产物**：验收 = 跑学员代码（analyze/test/render 实测），不验「读过笔记」；
2. **动手率红线**：每次新学习包生成前先查 `gap_ledger_check.py`——上一日 solve/ 无产出，**只催交、不生成新包**；
3. **改计划暂停键（防「材料完善替代动手」复犯）**：学员再次提出换轨/重生成/新增规范类请求时，导师第一句必须是「先交最近 7 天产出」，产出为零则拒绝执行新方案，本文件与 gap_ledger 拒绝扩大；
4. **报错不代读**：报错原文的读法教学回给学员本人复述（SOUL 批改流程既有条款的延伸）；
5. **对账义务**：每节点考核 = 七维表 + gap_ledger 两张表一起过，结果回写 gap_ledger 状态列。
6. **产物侧机器验收（2026-11-04 增）**：B 段学习包「完没完工」以 `shared/study-plans/tools/b_track_check.py` 六项判据裁决（问题册+册首对账表 / 自查四带≥25 题 / 答案册对账+实测痕 / 🌀混合档 / 三区无答案泄漏 / 代码块内不超纲），exit 0 是唯一绿灯；状态与修复队列以 `b_track_check.py` 的实时输出为准（原设计的总账 `zerobasis_package_ledger.md` 未随课程迁移）。「我觉得做完了」不算完工，脚本绿才算——子代理完工回执同样不算（429 两次实测：failed≠丢失、success 也须亲验）。

---

## 进度对照（生成侧回填，学员状态看 progress.json）

| 里程碑 | 内容 | 学习包状态 |
|--------|------|-----------|
| B0-B12 | 基础营 | ⬜ 按日生成：导师按 zerobasis_track_plan.md + l3-output-standard.md 生成并亲验后发放。**发放锁动手率红线：学员未交上一日五件套，后一日包只入库不发** |
| D1-D38 | 主线 | ⬜ 按日生成（过验收工具后发放） |
| C1-C10 | 贡献者段 | ⬜ 实操型，材料随日产出（仓库实况无法预生成） |
