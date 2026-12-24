# 学习包生成与验收（委派 + 自检）

> 本文件由 `flutter-mentor-knowledge/SKILL.md` 拆出（2026-12-11，正文逐字保留，各节先后顺序不变）。文中若有「教学铁律」「上方铁律」，指 `flutter-mentor-knowledge/SKILL.md` 的教学铁律节；文中的「该学员」指 2026-09 月原课程的学习者，只是教训的出处标注，规则本身对任何学员通用；文中 `shared/…` 一律相对 `/Volumes/external/learning/flutter-learning/`。

## 生成学习包的委派铁律（2026-09-14 三路并行生成 Day 8 实测教训）

用 delegate_task 并行生成「笔记 / 练习 / 探针」三份产物时（子 Agent 有 **300s 硬超时**，本次 3 个里 2 个超时在最后一步）：
1. **任务里写明「先落盘、再自测」的分批顺序**，并把「跑验证」当成导师的活：子 Agent 超时前往往文件已写完、只是没来得及跑验证（本次练习线文件全在、自测缺失）。
2. **子 Agent 说「已自测全绿」= 自述，不是事实，必须导师在项目内重跑**。本次实测抓出：3 处 `const_with_non_const` 真 bug（`const SizedBox(child: Row(… Container …))`——**`Container` 构造函数不是 const**）、README 描述与测试实际行为不一致（写了「会检查数据在场」但测试只提示不断言）、`RESULTS.md` 缺失。
3. **模板/答案的 `flutter analyze` 必须在 Flutter 项目内跑**：直接对 `exercises/dayN/` 或 `shared/solutions/dayN/` 跑会因无包解析报一片假 error（“The name 'Text' isn't a class”）。做法：拷进某个项目 `lib/_verify/` 逐份 analyze，完事删掉并复查 `flutter analyze` 干净。
4. **子 Agent 引用的源码行号要抽检**（本次 20+ 处全对，含它自己发现的书本错误：⑦书 4.3.7 写 `Expanded({int flex = 2})`，源码 `basic.dart` L6047 默认是 **1**）。抽检脚本可复用：`shared/tools/verify_dayN.sh`（笔记要素 + 行号抽检 + 无答案泄漏 + analyze 汇总）。
5. **子 Agent 把探针建在 /tmp 时必须抢救归档**到 `shared/probes/<topic>/` 并补写 `RESULTS.md`，否则 /tmp 一清就丢证据。
6. **子 Agent 声称「归档/目录/备份不存在」先实地 `ls` 再采信**——它可能记错路径或看错位置（实例：误报 `_backup_pre_regen_*` 归档不存在、还顺手多搬了个 .bak 去 /tmp；另一实例误在学员项目位建空 `day0N` 目录）。涉及「删/移/覆盖既有文件」的自述必须先磁盘核实，学员项目目录是禁区。
7. **任务书给指针和验收，不复述规范内容**：写明规范文件路径、样张位置、验收命令和「不得动什么」就够了。把规范条目抄进任务书，子 Agent 读了任务书还是去读规范，再调和两处措辞，产出没有更好（同任务两组对照都过机器验收，复述十条要求的那组并未更优）。子 Agent 会自己读验收脚本的源码、前一课的产物和样张、相关技能，这些不用写；但「不得动 progress.json」「不得越权建 solve/」这类边界必须写——子 Agent 不读 SOUL.md / AGENTS.md，只读任务书。原理与实测见技能 `hermes-agent` 的分册 rules-slimming（该技能不随本课程包分发）。
## 每日学习包生成与验收（委派配方 + 自检脚本 + 行号防幻觉）

生成新一天的学习包（笔记 / 练习 / 项目 / 探针）时，**三条并行委派 + 主导师只做整合与验收**，不要自己一气写完：
1. **笔记工作流**：要求子 Agent 先读 `shared/study-plans/l3-output-standard.md` + 基准样张 `flutter/day7_study.md`，再 `ov read` 完整读原文（列明今天的 ①-⑪ 书章节 URI），机制段必须自己 grep SDK 核对行号；笔记末尾的「学后自查题」（基础 N 题 + 💎 L3 挖深 M 题、每题带〔回看〕）**答案另存** `shared/solutions/dayN/dayN_自查题参考答案.md`，学员作答后**逐题批改**——基础题错就回看对应小节重讲，💎 题未达机制层记 weak_points + 安排重考。
2. **练习工作流**：README 纯题目（零答案）+ N 个模板（**analyze 必须 0 issues**——`___TODO___` 之类占位符本身会让 analyze 报错，模板要用「合法初始值 + TODO 注释」）+ 答案锁 `shared/solutions/dayN/` + 新建 `exercises/day0N/` 项目并把冒烟测试写进 `test/widget_test.dart`（覆盖 create 自带的 counter 模板）。
3. **探针工作流**：当日机制的实测事实库 `shared/probes/<topic>/RESULTS.md`（每条 = 实测数字 + 触发条件 + 源码 `文件:行号`），供笔记与批改日后引用。

子 Agent context 必须写死四件事：**超纲红线**（当天未学的概念不许出现）、**学员已知弱点**（取自 progress.json 的 weak_points 与近期批改记录；没有就写「暂无」，不要编造）、**不许动 progress.json**、**必须回报真实 analyze/test 输出**（自述不算证据）。子 Agent 的产出**一律自己实跑验收后再交付**给学员。

**取料先于委派，素材汇成一份「取料包」落盘**：环境类/命令类日子（B 段首日这类没有 SDK 源码可引的内容）由导师先把三路取料做完——本机逐字档案（每块带采集时间，时有时无的项两种结果都留）+ 官方 URI 与可引用原句 + 书章只标「借它什么讲法、哪些已过时」+ 硬约束清单——写成一份文件放 scratch，两个并行子 Agent 共读同一份。好处：档案只有一份，不会两个子 Agent 各自「整理」出两个版本；任务书只需给取料包路径 + 规范指针 + 输出路径 + 边界，不用把素材塞进 context。**重生成已存在的包之前先把旧包整包备份到 scratch**，旧包只作格式与质量基线（题量、章节骨架、旧日期的档案可逐字引用并标日期），不作搬运源。

**改造实验类的字符串替换必须先断言命中**：探针里「改文案后重跑」「改坏一行再跑」这类实验，`replace` 之前先 `assert 旧串 in 原文`——替换词没命中时文件没变，跑出来的「改后结果」其实是原文件，结论作废且当场看不出。

**一次派 N 个任务时逐条检查每个 tasks[i].context 非空**——goal 写得再细，context 为空就没有背景/规范/格式基准可猜。已空跑的子 Agent 不必停掉重派：用 `delegate_task(action='steer', subagent_id=…, message=完整任务上下文)` 补发，它会在下一个工具结果处收到（前提：还没跑完；`action='list'` 可查 running / accepting_steer）。

**交付前跑脚本自检**：`bash shared/tools/verify_day_package.sh <N>`（抽 ./scripts/verify_day_package.sh 到共享区）——检查笔记要素齐不齐、有没有答案泄漏、模板 analyze 是否干净、**引用的源码行号是否真的对得上**；再跑一次 `flutter test`。

**行号防幻觉（硬规矩）**：笔记/批改里每个 `文件:行号` 都要抽检 ——`sed -n "<行号>p" <SDK文件> | grep <期望符号>`；抽检不中就当场改或删，绝不把没核过的行号交给学员（他看到行号就会去翻源码）。

**断供审计（学员问「为什么现在没有 X 了 / 是不是我太差」时先跑这个，把感觉变成事实）**：
1. `grep -n "^## " flutter/day*_study.md` 横看各天章节存在性——区分「课程设计如此」「生成断供」「学员错觉」三种答案，再回答归因；
2. 从目标笔记抽 ```dart 代码块（正则抓围栏内文本），按构造正则表计数：`extends|implements` / `mixin|\bwith\b` / 泛型 `<[A-Z]\w+>` / `super\.key` / 级联 `\.\.` / 空安全 `\?\?|\w+!` / 命名可选参数 `{` / `factory` / spread `\.\.\.` / `=>`；
3. 每个命中构造对照「已教清单」（exercises/dart-checkup/ Part 1-2 + 既往 Day 的 Dart 小节），**未教先用的一律写进该笔记「明确欠账」并带出现次数**——不凭印象说「好像没教过」。

### 🔴 贴码铁律 + 两个校验工具（2026-09-16 学习者「只写行号看不懂」反馈后建立）

**学员诉求**：L3 笔记写满 `file.dart:51-55` 却**不贴那段源码** ⇒ 学员看不懂「行号指什么」。原话「你只写了多少行到多少行…我真的不知道也看不懂」。
**规矩**：每处 `文件:行号` 必须配代码块 —— 口述必考的机制心脏段落**内联**进正文（关键行右侧加中文注释），查阅性引用（表格/依据行/欠账区）可只落**对照册** `day{N}_source_appendix.md`。只写行号不贴码 = 不合格（等同「书里说」）。

**两个机器校验工具（都在 `shared/tools/`，已接进 `verify_day_package.sh` 的「①b 贴码铁律」段，交付前自动跑）**：
1. `extract_refs.py <note> [--emit]` —— 从本机 SDK 磁盘**逐字**抽出每处引用的真实源码、**校验行号真实性**（越界/空区间/文件不存在都报）、按文件分组生成对照册（`--emit`）。报告「裸引用（无码）」数。重名文件（`sliver.dart` 有 rendering/ 与 widgets/ 两份）用「就近路径继承」消歧。
2. `verify_inline_code.py <note>` —— 剥掉 `NNN|` 前缀，把笔记里每个「声称来自 `file.dart:N-M`」的 ```dart 块与磁盘**逐字比对**（允许行尾中文注释、允许标了「节选」的省略），报 `CONTENT_MISMATCH`（内容不符）/ `RANGE_INCOMPLETE`（声称区间没贴全）。

**工具覆盖三层出处（2026-09-24 升级后），引用写法决定受不受机器校验**：① packages 框架层——常规 `widgets/text.dart:507` 式，走索引消歧；② sky_engine 引擎层——写全前缀 `bin/cache/pkg/sky_engine/lib/ui/text.dart:...`（**裸写 `ui/text.dart` 会与 web_ui 同名文件混淆**，工具按 bin/cache/ 前缀锚定直连）；③ dart-sdk 层（dart:async 等）——写 `DART/bin/cache/dart-sdk/lib/async/future_impl.dart 第 416-424 行`（「第 N-M 行」记法 + DART/ 前缀直连不过索引）。子代理报「工具边界覆盖不到某层」= 升级工具的信号，不是可接受缺口；改工具正则先单测正则本身（漏个前导空白 `\s*第` 就静默丢整类引用，--emit 表面成功），改完全量回归已定稿日 + 重出当天对照册。另一实修：行尾导师注剥离必须**从行尾往前找最后一个含 CJK 的 `//`**——doc 注释行（`/// ...`）内嵌 `//` 会被首匹配劫持误判 MISMATCH。

**⚠️ 为什么必须有第 2 个工具（导师自己翻车实录）**：贴码铁律防住了「只写行号」，**却没防住「凭行号推想代码」**——导师给 day9 补 `SliverChildBuilderDelegate` 时手写成 `((context, index) { return itemBuilder(...); }, …)`，实际磁盘是直接传 `itemBuilder`；还多加了一行磁盘上没有的 `findChildIndexCallback`。**教训：贴码一律 `sed -n '起,止p' <SDK文件>` 复制真实输出，绝不手打；子 Agent 的产出同样要过这两个工具**（子 Agent 自述「已逐字核对」不算证据，导师必须重跑）。

**计数类断言当场数**：写「SliverConstraints 12 个字段」必须对着贴出的构造函数数一遍（Day 9 曾把 SliverGeometry 写成 11，实际 12，漏数 `crossAxisExtent`；styleFrom 曾写 28 实际 29）。

**实测档案（终端输出）与贴码同源、禁手打**：笔记里 `flutter doctor` / `--version` / `which` 等环境探针输出必须从工具返回逐字复制——凭记忆组织必产出重复行/畸变行（B0 档案当场两次被抓回修），交付前拿最新一次工具输出逐行重比对一遍。**档案若由 head/截断取得，必须在旁注里写明差异**（如「完整输出另含 Engine 行，逐字比对时忽略此行」），否则学员重跑对不上会被当成环境漂移假事故。**报错档案要连同触发它的那几行代码一起印**：报错里的行号和列号取决于病例代码本身（连字符串长短都会改变列号），只留报错不留病例，日后复核时重建不出同一条件；另写一份「等价」病例会得到不同的列号，从而误判档案有错。给零基础学员的环境类笔记，落笔前先 live 跑一遍探针拿本机真值（版本/路径以当次为准，不沿用旧会话记忆）。

**环境类实测的取证规矩**：
- **导师终端里的结果 ≠ 学员新窗口里的结果**：导师 agent 的 terminal 会话自带 PATH 条目（实测一例：同一个 `python --version`，导师侧报的是它自带的那份 Python，学员新窗口报的是用户自己装的那份）。凡结论取决于「PATH 上谁排第一」（版本号、哪个程序被找到），必须按学员窗口的条件取证：读注册表的机器 PATH 与用户 PATH（`[Environment]::GetEnvironmentVariable('Path','Machine'/'User')`），取第一个命中项再实跑；不要把导师会话里跑出的值写成学员会看到的值。
- **时有时无的输出至少取两次记录**：`flutter --version` 顶部的「A new version of Flutter is available」方框、`flutter doctor` 的 Network resources 一项都随时机变化（实测同一天一次全绿、一次超时警告）。只贴一次的结果并写成定论，学员跑出另一种就会以为自己环境坏了。正文要写明「时有时无」，把两种结果都贴上、各带采集时间。
- **历史活案例可以复现后再引用**：想引用「旧窗口 / 旧配置下才会出现的报错」，就在独立子进程里临时复现该条件，再取当日原文。例如在单独的 PowerShell 进程里把 PATH 中含 `jdk` 的条目划掉并清掉 JAVA_HOME，再跑 `flutter doctor`，即可复现 JDK 警告行（实测可与历史记录逐字对上）。子进程里的 PATH 改动不影响导师会话，也不碰系统设置。
- **题面里出现的每一条命令形式都要按原样实跑**：带子目录前缀的 `dart analyze solve/x.dart`、给不同终端写的旁注（CMD 的 `set PATH=%PATH:…;=%`、Git Bash 的 `export PATH=…`）各有各的语法，默认写法跑通不代表变体跑通。
- **用 PowerShell 采集输出时脚本必须纯 ASCII**：Windows PowerShell 5.1 把不带 BOM 的 UTF-8 脚本按 GBK 读取，脚本里出现中文会直接 ParserError。做法：脚本只写 ASCII，开头加 `[Console]::OutputEncoding = [System.Text.Encoding]::UTF8`，用 `powershell -NoProfile -ExecutionPolicy Bypass -File <脚本>` 运行；**只有 CMD 自身的内置消息**（如 `'xxx' 不是内部或外部命令`）按 GBK 解码——flutter/dart 工具自己的输出是 UTF-8，同一个探针里统一按 GBK 解会把工具输出的中文弄成乱码；工具的中文输出改用 `bash.exe -c '<命令>'` 采集（UTF-8）。要在脚本里实跑 Git Bash 形式的命令同样直接调用 `bash.exe -c`：Python 的 `shell=True` 在 Windows 上固定交给 CMD，会把 `export` 当成不认识的命令。`subprocess.run(..., shell=True)` 必须显式写 `capture_output=True`——漏了不报错，但 `stdout` 是 None、子进程输出直接泄到控制台，档案看着有其实没进文件。
- **交付前用正则查日期笔误**：手写日期容易月日颠倒（把 12 月 14 日写成第 14 个月），对全部改动文件跑一遍「月份大于 12」这类模式（如 `2026-1[3-9]-`）即可拦住。

**产出权威**：`shared/study-plans/l3-output-standard.md`「🔴 源码贴码铁律」节（自检单第 9 项 = 两个工具都过）。

### 导师复验（子 Agent 交付后、发给学员前；2026-12-17 B0 重生成实测教训）

- **「第一次运行会看到什么」必须用真实控制台验证，管道采集会骗人**：管道里跑 `dart run hello.dart` 既看不到首跑的 15 行英文遥测告知，又把正常中文解成乱码（PowerShell 按 GBK 解码原生输出）。真实窗口里：告知只出现一次，中文正常（dart 把代码页切为 65001）。做法：`subprocess.Popen([...], creationflags=CREATE_NEW_CONSOLE)` 开一个真实窗口跑命令 → 另一个脚本先 `FreeConsole()` 再 `AttachConsole(pid)`、打开 `CONOUT$`、`ReadConsoleOutputCharacterW` 读出屏幕缓冲区文字 → `taskkill /PID` 关掉窗口，不留常驻。
- **题面里的每条终端命令按学员所用终端逐条实跑**：PowerShell 里单独敲 `cd` 没有任何输出，题面「敲 `cd` 看自己在哪」会落空——改用 `pwd`（CMD 用 `cd`）。替换命令先核对练习包白名单表，再同步改题面、答案册和白名单行三处。
- **子 Agent 标「预期 / 未运行」的输出，导师逐条实跑回填后才交付**：答案册与自查答案册里不留「预期」「待导师复验」「本次未改」字样；回填处标注「导师复验 + 日期 + 时间」，并在档案纪律里写明日志位置。
- **报错按学员口径采集**：PATH 摘除实验在环境变量层摘除、每条命令单独敲；把「摘 PATH」和「跑命令」拼在同一行采集，会得到「所在位置 行:1 字符: 82」这类拼接产物。同一命令在 CMD / PowerShell / Git Bash 的报错原文不同，题面指定哪个终端，答案册就备哪个版本，并注明屏幕折行随窗口宽度变化。
- **B 段笔记 0 处 SDK 行号是合规**：B 段规则禁止引 SDK 源码，`verify_three_lane.py` 对 `dayB*` 样张判「行号引用 0 处」才通过（D 段仍要求行号真实存在）。B 段学习包交付前照常跑它。
- **收尾顺序**：改完题面与答案册 → 重跑 `b_track_check.py --day N`（唯一绿灯）→ 跑 `verify_three_lane.py` → 日期笔误与禁用词复查 → 更新 `progress.json`（学员未学则 status 不变，只追加决定记录）→ 测试窗口与临时文件清掉。
