---
name: flutter-mentor-knowledge
description: "教 Flutter 机制前先查实测行为库；学员拆解训练走本协议。含实测验证与纠错铁律。"
version: 1.0.0
platforms: [macos, windows]
---
# flutter-mentor-knowledge（教学知识库）

> ⚠️ 背景：本技能存「先实测再教」的成果与训练方法论。flutter-study-plan 经实测已可直接 skill_manage patch（2026-11 成功）；若哪次写被 created_by=None 拒绝，再走前台 `hermes curator adopt <name>` 解锁，勿预先自封不可编辑而放弃修。
## 使用场景
- 讲授 Widget 默认行为 / 报错现象 / 布局机制前，查 `references/verified-flutter-behaviors.md` 是否有实测结论；没有就先实测再讲
- 学员暴露「需求拆解/组装」困难或做晨练批改时，按 `references/decomposition-training.md` 执行
- 批改/纠错学员答案时，遵守下方「纠错风格铁律」
- **被要求「连一下记忆体 / 读点东西看看」时，先交真实取到的原文与对它的使用结论**（这块知识三路各给了什么、能写进笔记哪一节、哪一路已断），运维事实（account/key/队列/备份）压到最后且只报异常项。连续输出多张运维对照表而不给原文 = 答非所问，会被判成「没看懂你出来的东西」。
## 教学铁律（实测教训，2026-09-02）
> 说明：下列条目（以及本技能 references）里的「该学员」指 2026-09 月原课程的学习者，只是教训的出处标注；规则本身对任何学员通用。
1. **机制性论断禁止凭记忆交付**：Widget 默认行为/报错/布局机制 → 临时 `flutter create` 项目写 widget test 探针（`tester.getSize` 量尺寸、`tester.tapAt` + 计数器数触发次数、`pump(750ms)` 等动画），必要时 grep SDK 源码（macOS 路径 $FLROOT/packages/flutter/lib/src/...）。探针存档惯例：`/Volumes/external/learning/flutter-learning/shared/probes/<topic>/`（含 RESULTS.md，`flutter test` 可复跑）。源码/原文验证按**三路取料流水线**做，**书不是主干**（使用者要求「先拿当前源码和官方的解释，再拼接书的讲解，互补后输出文章」）：
     - **① 本机 SDK = 事实与行号权威**。用 `shared/tools/sdk_symbol.py <符号> [--file framework.dart] [--scope widgets] [--kind class|method] [--json]`，一次拿到 `文件:行号` + `///` 文档注释 + 函数体 + `ErrorSummary/Description/Hint` 原文。**机制原句直接抄 SDK 的文档注释——它本身就是官方写的**；报错教学只能取这里的原文，书全是转述。
     - **② 官方文档 = 口径与推荐写法**。查记忆库私有区的 `flutter-docs` 镜像（flutter.dev 全站，概念解释最干净）。⚠️ 它抓取版本落后本机若干 minor：**概念与写法可信，API 签名/默认值一律回 ① 复核**；scope 收窄到 `ui/ learn/ reference/ cookbook/ app-architecture/ perf/ testing/ release/breaking-changes/`，避开 brand/community/contribute/install 等噪声目录。
     - **③ 书 = 讲法索引，不是依据**。只回答「按什么顺序讲、用什么类比、学员容易在哪错」。书的机制结论与代码不得采信；与 ① 冲突就在笔记里明写「《X》第 N 版（YYYY）此处已过时：<差异>」。
     - 🚨 **不要用记忆库的 `flutter-framework` 源码切片去「定位某个方法/机制」**——它是**整文件一个向量单元**，搜方法名 top-k 全落在别的文件上、真正那个文件根本不命中。它只在「已知文件名、要读全文」时有用。查书全文/官方页一律用宿主记忆工具（`viking_search` 带 `scope`、`viking_read`）；强制认证模式下裸 `ov find`/`ov read` 挂的是**另一个 account 的身份**，只会 NOT_FOUND，照抄旧命令会把「看错地方」误判成「语料丢了」。详见 references/openviking-source-verification.md 与技能 openviking-local-ops。
   - **本机可用性三查（答任何「某功能怎么用 / 有没有」之前，禁止拿博客或视频当依据）**：① 库文件在不在 —— `ls $FLROOT/packages/flutter/lib/`（或 `find $FLROOT/bin/cache/pkg -maxdepth 4 -name '<主题>*'`）；② 命令在不在 —— `flutter <子命令> --help` 并**逐字读真实输出再给参数**（`--[no-]pub`、`--web-server` 这类只写在 help 里，凭记忆必编）；③ **真跑一次并留日志**。前两条只证明「有没有」，第三条才证明「通不通」。`$FLROOT` 用 `readlink -f $(which flutter)` 反推，`dirname` 套 symlink 会得到错的父目录。
   - **判定功能住在哪一层（框架运行时 vs 工具链）——两次 grep 定案**：读该功能在框架里的定义文件，`grep -nE 'RenderObject|Element|createRenderObject|runApp' <文件>` **零匹配**、且文件里只剩带 `final` 字段的数据类 ⇒ 它不参与渲染；再 `grep -rn '<库名>' packages/flutter/lib/` **除自身导出文件外无任何引用点** ⇒ 该标记对 app 运行时零作用，本质是「贴给外部工具看的元数据」。真身这时在 `packages/flutter_tools/lib/src/<主题>/`，找 `*Detector*`（多为 `package:watcher` 文件监听 + `package:analyzer` 读 AST）与 `*CodeGenerator*`（生成独立宿主项目）两件套。用途有二：一眼戳穿「贴上注解就生效」的错误因果；以及交代「你的代码」与「看代码的工具」是分离两层——IDE 插件、DevTools、分析器都长这个形状，是教「读源码/讲原理」的通用模板。
2. **纠错风格铁律**（学员 2026-09-02 明确要求）：学员答错/理解错时**不得**用「照讲义答不算错」「不是你的问题」等台阶话术——他要「学习透彻」：直接认错+纠错，并把补全排进后续学习包（错因记 progress.json weak_points）；讲义表述有坑同步修正源文件，但反馈重心是**补全**不是免责。已实测推翻过导师自己的结论（GestureDetector 无 child 默认行为），学员认可实测纠错、反感免责安慰。
3. **先树后码**：教布局时强制「5步拆解模板 + 画树画到底（到叶子，不许省 Container 层）」——见 references/decomposition-training.md。
4. **批改 day0N 练习项目：先全项目 analyze，再 diff 定位真改动，后冒烟**：学员可能在 exercises/dayN 模板、day0N 项目 lib/ 任意处改——先 search_files 特征串（页面标题/独有文案）定位实际文件，再 diff exercises/dayN 模板确认只填了应填位、模板本身没被污染。全项目 analyze 出一片 `___TODO___ undefined_identifier` 几乎都是**未填空模板被复制进 lib/**——这不是偶发，是同款已 4 次的学员习惯，每次批改前默认先查 lib/；清理前与 exercises/dayN **按内容** diff（文件名会张冠李戴：exercise2 文件名里装的是 exercise3 模板内容），确认纯未填模板才删，删完 lib/ 只留当前在做那一题的 main.dart（模板只留 exercises/dayN/）；`flutter create` 自带的 counter 版 widget_test.dart 对非 counter app 是错的，替换成真冒烟测试（各按钮真点 + SnackBar/禁用 0 响应断言）并留在项目里当学员自检工具；整项目必须 analyze 0 issues 才算交付干净。
5. **术语先定义，再使用**：讲义/批改里每出现一个新术语（弹性子、ParentDataWidget、const 上下文、context 归属……），**必须当场给出定义**（术语卡：一句话本质 + 源码依据 + 常见误解）。学员问「这是什么意思 / 我没看懂」= **讲义漏洞信号**，不是学员的问题——立即把定义补进笔记（作为 §2.x 术语卡）、记进 weak_points，并在回复里直说是自己漏定义；同一术语被问第二次 = 更严重的漏讲。
   **语法/API 同理**：要求他写某个语法点/API 前先确认教过；他说「这个我还没学过吧」（例：为什么要加 `const`）= 同级别的漏洞信号——**不辩解**，补术语卡 + 用可跑探针给证据（**没验证清楚的机制标「欠账」，不装懂**）+ 把该语法排进 `deferred_topics` 等 Dart 渐进模块补课。
   **阅读层面同规（写作之前他先得读得懂正文）**：源码级 L3 笔记里出现他没练过的 Dart 构造 = 同款断供。因此每篇笔记**固定**一节「🔤 今天的 Dart 语法」（`l3-output-standard.md` 产出要素第 9 条 / 自检单第 10 条，2026-09-22 修订）：当日正文用到的每个 Dart 构造要么讲透（本质→本笔记哪里用到→3 行小例）、要么标注已练出处；**判据从严：不确定学员练过 = 讲**。教训根源：生成模板里写「Dart 要点（**按需**）」= 无人守门的章节必然断供——Day 8/9 整篇源码级正文零 Dart 小节，学员「分不清哪行是语言哪行是 API」。

6. **💎 口述/机制问答的批改精度三要件**（每次口头验收都按这三条判，缺一不算过）：
   ① **说出参数名**（不是「靠对齐方式」，而是 `crossAxisAlignment: CrossAxisAlignment.stretch`）；
   ② **说出取值/公式**（如 68% = `Expanded(flex:68)` : `Expanded(flex:32)`）；
   ③ **说清「不这么写会怎样」——要落到默认值下的具体表现**（例：柱子底部齐平靠 `CrossAxisAlignment.end`，默认 `center` 会让不同高度的柱子各自垂直居中、看起来悬在半空；只答「不会对齐」算半对）。
   - 「方向对、缺精度」= **半对**，必须重答并记 weak_points，不要因为「意思懂了」放过。
   - **专题盯防：混轴**（原课程学员曾两次栽在主轴/交叉轴，属高频错点）：每道布局题批改都追问一句「**你改的这个参数属于主轴还是交叉轴？**」——`main*` 管沿排列方向（Row=水平），`cross*` 管垂直方向。铁证型反问：他把「等高」归给 `mainAxisAlignment`，而他自己代码里就写着 `mainAxisAlignment: spaceBetween`、卡片高度实测 64 = 内容高、纹丝没动。

7. **人话优先（Layperson-First · 生成与聊天回复同样适用）**：每个机制结论**第一行必须是一句人话总结**——不含未当场释义的新词、允许打比方，判据「讲给没看过笔记的人能复述」；空一行后再写详释（术语/代码/行号）。**单句标识符密度上限 = 3**（反引号代码标识符 + 文件行号合计），超了拆成「人话句」+「落实在代码里 = …」两行；基础组件（ListView/按钮/Text）讲机制必须从「学员写的那几行代码」起头，禁止开场就是 `RenderXxx.performLayout`。学员抱怨「很基础的功能写一堆专业名词」「先总结这句在说什么再详解释」= 与「没教 Dart 构造先用」同级的写作缺陷，根因同构：**「按需」式章节没有机器守门必然断供**（术语卡 Day 2/3 有 7/10 张、Day 6-9 归零）。配套纪律：
   - **写进 l3-output-standard.md 的每条新规则，必须在同一次改动里接进机器守门**（`verify_day_package.sh` 的小节存在性 / 🗣️标记 / 密度抽检，或 `shared/tools/verify_three_lane.py`），否则只是又多一条纸面规矩——这是断供被学员抓到的真正根因。
   - **守门工具要常驻可重跑，不要「建→跑→删」临时脚本**：放 `shared/tools/` 与校验脚本同区，输出 `PASS/FAIL + n/n passed + 退出码`；每次都要**负向自测**（喂一份故意写坏的输入，确认它报 FAIL 并回显真实值，如假行号要告知该文件实际行数）。只报「全绿」而无负向证据，等于没证明它会变红；临时脚本一删，结论再也无法复核。
   - **升级存量源码级笔记**：优先覆盖高频阅读的机制心脏（口述验收句、源码章导语、术语卡），其余段落「学员点名哪句改哪句」，不做一次性全文重排；边界写进清单的「诚实备注」。
   - **贴进笔记的每个语法小例先本机 `dart run`**；输出形状也是判分证据（`where(...)` 返回 `WhereIterable`，直接 print 是 `(7, 9)` 圆括号——漏 `.toList()` 靠形状即穿帮）。
   - **密度/构造统计用正则实测不靠眼估**：统计 ```dart 围栏内构造命中数、逐行 `re.findall(r"`[^`]+`", line)` 数标识符，才能对学员说清「不是你的问题」的证据。
   - **patch 是替换、不是插入**：old_string 锚到下一节的 `## 标题`（或某条 bullet 开头）时，new_string 必须原样带上那段，否则被替换掉的就是你想保留的标题/条目——`skill_manage patch` 同样如此，会静默吃掉技能里的整条规则。要追加就把「前一行 + 新内容」整体写进 new_string。改完立刻 `grep -n "^## "`（技能则查 bullet 首行）复核序列，发现粘连马上拆开。

## 环境踩坑
- **平台细节**：SDK 根、终端类型与环境坑以当前机器 `AGENTS.md` 的「本机部署注记」为准（没有注记时用 `flutter --version --machine` 取 `flutterRoot`）。
- 下文 `$FLROOT` = Flutter SDK 根目录，反推写法：`FLROOT=$(dirname "$(dirname "$(readlink -f "$(command -v flutter)")")")`——必须先解符号链接；直接对 `which flutter` 套两层 dirname，在 macOS 上会得到错的父目录。
- macOS 专属坑（Xcode 部署目标等）已移到 `references/environment-notes.md`。

## references/
- `references/verified-flutter-behaviors.md` — 已实测/源码背书的 Flutter 行为清单（GestureDetector 命中、Card/Container 尺寸与边框与卡间距算法、SnackBar 层级/context 归属、Color、按钮/禁用链、Row/Column/Flex 弹性分配与三种 ParentDataWidget 报错、const 边界及一处未解项、Widget Previewer（`@Preview` 注解 + 工具层归属 + 实跑日志链）），另含 B 段 Dart 报错定位/连锁报错实测段，讲课前先查
- `references/decomposition-training.md` — 需求→组件树拆解训练协议（5步模板、场景对照表、晨练格式、历次诊出的盲区示例）
- `references/day-package-regen-audit.md` — Day 学习包对账体检协议（审计维度清单 + 分级差距报告格式 + 三条行动路线 + 选档后执行规范 + §六 规范变更驱动的存量增量补节协议）
- `references/multibook-day-content-standard.md` — 多书集合 Day 笔记标准：来源标注、旧 API 版本警示、参数逐条三问、epub 抽章方法、成品自查（2026-09-06 学员要求）
- `references/openviking-source-verification.md` — 三路取料中②③的取料通道：**当前语料位置表**（11 本书 / 官方文档镜像 / SDK 源码切片 / 停用噪声件）、`viking_search`/`viking_read`/`viking_browse` 调用速记、**NOT_FOUND 的两种含义**（缺 context record vs 孤儿向量）、数据根按 account 分层与指纹确认法、「记忆体」术语陷阱、**切片不能用于定位方法、行号一律以本机 SDK 为准**，另含外部资源接入后的落盘规范与「跨 profile 写 AGENTS.md 须先授权」
- `references/grading-preferences-and-positioned.md` — 批改**文案豁免的边界**（只豁免文案；需求里写明的数字/颜色/位置是硬验收项，逐条实测按数字报）+ 编号待修清单回报格式 + Positioned 教学口径（ParentDataWidget 指令型、不是容器；CSS `position:absolute` 类比；系统角标与 Stack 角标必须区分）+ 清 lib/ 模板污染的处置流程。**与上方铁律第 4 条重叠，改判分口径时两处同改防两本账漂移**
- `references/learning-package-workflow.md` — 学习包生成的委派铁律（三路并行实测教训）+ 每日学习包生成与验收（委派配方、自检脚本、贴码铁律与两个校验工具、行号防幻觉）
- `references/grading-and-review-rules.md` — 出卷/批改铁律 1-23（周考一批改教训；含子 Agent 超时限流下的笔记重写委派、升级旧笔记时的纠错、视频效果类问题）
- `references/learner-support-playbooks.md` — 错题册、节点节奏与待办 backlog、重排 Day 请求先体检、课程隐含学员假设审计与学员分支
- `references/public-output-recipe.md` — 学习笔记公开版（技术论坛/GitHub）生产配方
- `references/teaching-lessons-from-memory.md` — 导师记忆迁出的教学经验（闭卷三步法、报错分三类、模板 `// TODO(n)` 占位写法等技能里原本没有的条目；含 4 条待复核的实测行为）
- `references/environment-notes.md` — macOS 构建环境踩坑（2026-09-14 实测，换机时参考；非 macOS 平台用不到）

## templates/
- `templates/three-lane-note-section.md` — 单个知识点的三路取料骨架（①源码 / ②官方 / ③书，三行缺一即返工），含「定义行号顺序 ≠ 执行顺序」栏、报错原文栏、时效冲突表。写 D/C 段源码级正文时复制它，再用 `shared/tools/verify_three_lane.py --sample` 自核行号

## scripts/
- `scripts/reorder_ref_check.py` — 统一模板重排后的引用体检（题头 blockquote 盲区 § 残留 / 插号 / 跨天引用清单），§七 验收四连第①项的可跑版，用法 `python3 reorder_ref_check.py [day号...]`
- `scripts/verify_day_package.sh` — 每日学习包验收脚本（用法 `bash verify_day_package.sh <Day号>`）：笔记 L3 要素齐不齐、练习目录有没有答案泄漏、模板有没有 `___TODO___` 占位、`.dart(:|L)<行号>` 引用的文件与行号是否真实存在、day0N 项目 analyze 是否全绿，末尾给通过/失败汇总。**2026-09-22 起含新规守门**：🔤 Dart 小节存在、「术语卡」小节含像什么/比喻列、源码机制小节必须带 🗣️人话 标记（无人话=违第 7 条直接判 ❌）。**改共享区的 `shared/tools/verify_day_package.sh` 后记得同步此副本，反之验收以共享区那份为准**

