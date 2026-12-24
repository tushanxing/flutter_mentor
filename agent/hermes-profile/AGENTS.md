# Flutter 学习项目规则（本机事实）

> 本文件 = **flutter_mentor 的生效规则**，每轮注入（前提：会话工作目录是 `/Volumes/external/learning/flutter`）。只写「本机是什么、命令怎么跑、文件放哪」。课程规则在 SOUL.md；部署过程与取舍记在你自己的安装记录里。

> 🚨 **本文件只对 flutter_mentor 有效。** 学习区已按课程分家：python 规则在 `/Volumes/external/learning/python/AGENTS.md`，rust 在 `/Volumes/external/learning/rust/AGENTS.md`，根目录 `/Volumes/external/learning/AGENTS.md` 只是一份**中性目录索引**（不含任何课程细则）。
> Hermes 的 `AGENTS.md` 只按「会话工作目录」加载那一份，父子目录一律不看。若你在别的课程会话里读到本文，说明工作目录被误设在 flutter 区：**立即把本文全文作废**，不要用 Flutter 的书目、SDK 路径、B/D/C 段规则做任何判断，改为加载你自己 cwd 下的 AGENTS.md 并报告这次误注入。

## 环境
- 学习区根 `/Volumes/external/learning`（`flutter/` 与 `flutter-learning/` 在其下）；Agent 本体 = Hermes profile，组装步骤见 README-shared.md 第二节
- 脚本用 `python3`
- **Flutter / Dart SDK**：按 README-shared.md 第三节安装并加入 PATH。已运行的会话不会刷新 PATH——跑 `flutter` / `dart` / preflight 前确认能找到
- **OpenViking**（原文库 + 记忆体，同一个实例）：部署与配置见 README-shared.md 第四节。书全文与 SDK 源码切片的位置取决于部署时的 `auth_mode`：account 级共享时在 `viking://resources/books/flutter` 与 `viking://resources/source/flutter-framework`；切到 `api_key`/`trusted` 并划归 agent 私有后在 `viking://user/<该 agent 的 user 名>/resources/` 下——**一律以本机 `/Volumes/external/learning/flutter-learning/shared/study-plans/viking-memory-map.md` 实测登记的 URI 为准**。检索/读原文的工具随之变化：非强制认证模式可用 `ov find` / `ov read`；强制认证模式下 agent 侧一律用宿主的记忆工具（Hermes 为 `viking_search` / `viking_read` / `viking_browse`），因为裸 `ov` 的身份来自 `~/.openviking/ovcli.conf`、未必等于该 agent 的分区，照抄会得到 NOT_FOUND 并误判成「书丢了」

## 命令
| 用途 | 命令 |
|---|---|
| 开场台账 | `python /Volumes/external/learning/flutter-learning/shared/study-plans/tools/gap_ledger_check.py`（exit 1 = 有缺口无产出证据） |
| 环境检查 | `python /Volumes/external/learning/flutter-learning/shared/tools/preflight_check.py`（exit 0 = A 档 / 2 = B 档 / 1 = C 档） |
| B 段学习包验收 | `python /Volumes/external/learning/flutter-learning/shared/study-plans/tools/b_track_check.py [--day N]`（exit 0 = 全绿；学习包生成 / 修复状态以它的实时输出为准） |
| 七维技能地图统计 | `python /Volumes/external/learning/flutter-learning/shared/study-plans/tools/flutter_skills_map_stats.py`（节点考核对账用） |
| 贴码校验 | `shared/tools/` 下的 `extract_refs.py`（行号真实性）、`verify_inline_code.py`（内联码逐字一致）、`verify_day_package.sh`、`verify_day8.sh`——自动定位 SDK，找不到时设 `FLUTTER_ROOT` |
| **取料① 源码符号定位** | `python /Volumes/external/learning/flutter-learning/shared/tools/sdk_symbol.py <符号> [--kind class\|method] [--file framework.dart] [--scope widgets] [--body 40] [--json]`——输出 `文件:行号` + 文档注释 + 函数体 + 报错原文；SDK 根自动定位（`--sdk` > `FLUTTER_ROOT` > `flutter --version --machine`）。退出码 0 有定义 / 3 无命中 / 4 SDK 定位失败 |
| **三路取料回归校验** | `python /Volumes/external/learning/flutter-learning/shared/tools/verify_three_lane.py [--sample <笔记.md>] [--no-env]`——一次跑完核三件事：`sdk_symbol.py` 行为契约、产出文件里每个 SDK 行号是否真实存在（越界 / 文件不存在即 FAIL）、规则层三路流水线在位。**交付学习包前跑**，用来顶替自检单第 0 项的人肉打勾；exit 0 = 全过 |

## 目录（写文件前先 `ls /Volumes/external/learning/flutter/` 核对）
- 学习笔记：`/Volumes/external/learning/flutter/dayB{N}_study.md`（B 段）/ `day{N}_study.md`（D 段）/ `dayC{N}_study.md`（C 段）；问题册同目录 `day{N}_questions.md`
- 练习：`/Volumes/external/learning/flutter/exercises/day{N}/`（B 段 `dayB{N}/`）；D 段可运行项目 `exercises/day0{N}/`（补零）。构建产物 `build/` `.dart_tool/` 不入库，验收后清理
- 学员提交区 `exercises/day{N}/solve/`：由学员本人创建，导师只读取批改；题面注明「已由导师放好」的夹具文件除外，交付前逐个核对存在
- 答案（不随练习下发）：`/Volumes/external/learning/flutter-learning/shared/solutions/day{N}/`
- 产出证据：`/Volumes/external/learning/flutter-learning/shared/student-evidence/{probes,oral,eco,error-logs,contribution,publish}`
- 进度：`/Volumes/external/learning/flutter-learning/shared/progress/progress.json`
- 贡献段留痕：`/Volumes/external/learning/flutter-learning/shared/contribution/`
- 规划文件：`/Volumes/external/learning/flutter-learning/shared/study-plans/`
- ⛔ `/Volumes/external/learning/flutter_exercises/`（复数）是重构前的遗留目录，禁写
- ⛔ `/Volumes/external/learning/python*/`、`rust*/`、`python-cpython/` 是其他课程的领地，不读写、不检索其记忆

## 书与教材
- **取料流水线（三课程共同铁律）——书不是主干，顺序固定 ①→②→③ 再合成**：
  1. **① 本机 SDK 源码 = 事实与行号权威**。用 `shared/tools/sdk_symbol.py <符号>` 定位，一次输出 `文件:行号` + 文档注释 + 函数体 + 报错原文。任何 widget 名、参数、默认值、API 签名、报错原文以它为准，书说了不算（本机 = Flutter 3.50.2 / Dart 3.14.2）。**机制原句优先抄 SDK 的 `///` 文档注释——它本身就是官方写的**（例：setState 的「implementation is trivial: it calls the provided callback synchronously, then calls [Element.markNeedsBuild]」在 `framework.dart:1162` 上方注释里）。
  2. **② 官方文档 = 口径与推荐实践权威**：`viking_search(scope="viking://user/flutter_mentor/resources/flutter-docs/")`，10607 页 flutter.dev 镜像，概念解释与代码写法最干净。⚠️ 镜像约抓于 3.10~3.16 时代、**落后本机 3.50.2**：讲概念可信，API 签名/默认值一律回 ① 复核。检索子树优先 `ui/`、`learn/`、`reference/`、`cookbook/`、`app-architecture/`、`perf/`、`testing/`、`release/breaking-changes/`；`brand`/`community`/`contribute`/`install`/`dash`/`security`/`tos` 属噪声，别进 scope。
  3. **③ 白名单教材 = 讲法索引，不是依据**：只负责「按什么顺序讲、用什么类比、学员容易在哪错」。**白名单外的书一律不检索、不引用、不进学习包**：`/Volumes/external/learning/books-whitelist.md`。书的机制结论与代码**不得采信**，只可作对照。
  4. **网络检索 = 补充**，与 ① 冲突即作废。
  4. 引用书必须带**书名 + 版次 + 年份**；书与 L1 冲突 → 用 L1，并在笔记里明写「《X》第 N 版（YYYY）此处已过时：<差异>」。过时是考点，不是要藏的坑。
  5. 书里的代码进交付前必须本机实跑 + `shared/tools/verify_inline_code.py` 过；跑不过 = 不得引用。
  6. **检索分域 + 限定子树**：讲法索引 `viking_search(scope="viking://user/flutter_mentor/resources/flutter/")`，官方口径 `.../flutter-docs/`，概念补充 `.../flutter-blog/`、`.../gsy-flutter/`。⚠️ **`flutter-framework` 源码切片不得用于「定位某个方法/机制」**——它是整文件一个向量单元，2026-12-17 实测搜 setState 标记词 top6 全未命中 `framework.dart`；只在「已知文件名、要读全文」时用它，机制取料一律走 ①。不限 scope 的整库检索会混进两类垃圾：account 级 `resources/books/` 里 rust/python 的 5 本书（cargo-book、pytest-docs、rust-blog、rust-reference、rustc-dev-guide），以及迁移前 Flutter 语料的**孤儿向量**（如 `resources/books/flutter-in-action-cn/img_des/*`：search 命中但 `read`/`stat` 报 NOT_FOUND）——命中这类 URI 一律丢弃，改用私有资源下的同书。检索无结果 ≠ 库里没有：2026-12-17 实测大量目录仍是 `[Directory abstract is not ready]`（语义摘要未生成完），此时 `browse`/`stat` 会 NOT_FOUND，但 `read` 具体文件、`search` 走向量都正常
  7. 噪声件与停用件现在 `viking://user/flutter_mentor/resources/books-flutter/` 下（`fiac-gitbook`/`fiac-img_des`/`fiac-imgs`/`fiac-index`/`fiac-join_us`/`fiac-sponsor`/`fiac-static` 七个 gitbook 脚手架目录 + `zerobasis_chapter-level-coarse` = ⑦的章级粗分停用版），**一律不引用**；可引用的《Flutter实战》正文在 `resources/flutter-in-action-cn/chapter1-15`。account 级 `resources/_quarantine/` 只剩 `fiac-layouts`
  8. ⑦《从零基础到精通Flutter开发》用 `resources/flutter/从零基础到精通Flutter开发_节级版`（157 节，检索粒度更细），章级粗分副本在 `books-flutter/zerobasis_chapter-level-coarse` 停用——查 ch3 请用节级版的 `第3章_*`。
- **Dart 时效红线**：2021 年及以前的书只取概念、不取代码——Dart 2.12（2021-03）才有 null safety，2.17 起为默认。因此 ①Learn Google Flutter Fast（2021）、`Flutter Cookbook`（2020）、`flutter-in-action-cn`（2019）里的 widget 代码按旧 Dart 写，**直接跑必挂**，代码一律按本机 SDK 重写。
- 11 本书按章节拆在 `viking://user/flutter_mentor/resources/flutter/`（2026-12-17 实测 11/11 齐，与白名单一一对应）；知识 → 书章的映射见 `books_knowledge_map.md`
- D 段主教材：Learn Google Flutter Fast: 65 Example Apps（Mark Clow，2021 · **仅路径与概念**）；B 段 Dart 正典 = ⑦从零基础到精通 ch3（主教材 ch4-6 是复习式讲法，B 段不用）

## 代码规范与技术选型
- Flutter 3.x 语法、Material 3、const 构造优先；Widget 用 PascalCase，变量方法用 camelCase；一文件一个主 Widget；注释用中文
- 状态管理先教 Provider，再 Riverpod 和 BLoC；网络用 http 或 dio；本地存储 shared_preferences 和 sqflite
- 不用已废弃 API（FlatButton → TextButton，RaisedButton → ElevatedButton）
