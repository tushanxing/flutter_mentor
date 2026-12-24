# OpenViking 记忆库：书全文/SDK 源码的语义检索通道

> Flutter 11 本书全文 + SDK 框架源码切片已向量化入库。Day 讲义引用 SDK 行号、或要「书全文/源码级验证」时，先查这里，不必只靠本机 grep。
> 🚨 **2026-12-16 起服务端是 `auth_mode: api_key`，语料已从 account 级 `resources/` 迁入本课 agent 的私有资源区**。**agent 侧一律用宿主的记忆工具（`viking_search` / `viking_read` / `viking_browse`），不要用裸 `ov find` / `ov read` / `ov ls`**——裸 `ov` 的身份来自 `~/.openviking/ovcli.conf`（本机是 account `team` / user `admin`），看不到本课私有资源，且 `ov` 不支持 `--config` 换身份；照抄旧命令只会得到 NOT_FOUND，并容易误判成「书丢了」。
> 完整地图与 URI 清单：`/Volumes/external/learning/flutter-learning/shared/study-plans/viking-memory-map.md`（AGENTS.md 也有速查节）。本文只留位置、验证工作流与踩坑。

## 当前位置（2026-12-17 实测）

| 内容 | URI |
|---|---|
| 11 本书（按章/节拆） | `viking://user/flutter_mentor/resources/flutter/` |
| 《Flutter实战》第2版正文 | `viking://user/flutter_mentor/resources/flutter-in-action-cn/`（chapter1-15 + preface/reference/summary） |
| SDK 框架源码切片 | `viking://user/flutter_mentor/resources/flutter-framework/lib/` |
| 官方文档镜像 / 博客 / GSY | 同层 `flutter-docs/`、`flutter-blog/`、`gsy-flutter/` |
| ⛔ 停用噪声件（不引用） | 同层 `books-flutter/`（`fiac-*` 七个 gitbook 脚手架目录 + `zerobasis_chapter-level-coarse` 章级粗分版） |

## 何时用
- 讲义/批改引用了 SDK 源码行号（如 button_style_button.dart L556）→ **行号一律以本机 SDK `<flutter-sdk>/packages/flutter/lib/src/` 为准**；`viking_read` 切片只作语义定位。旧记录写的「切片与本机 SDK 3.44.0 同一套、指纹比对无漂移」**已过期**：本机现为 3.50.2 / Dart 3.14.2，切片版本未重新比对。
- 需要某本书某章的原文佐证 / 查「哪本书讲过某知识点」→ `viking_search` 语义检索（不是 grep，用自然语言问），**必须带 `scope`** 限定到私有书库。
- 机制论断要源码背书 → 本机 SDK 优先；跨书对照用 `viking_search` + `viking_read`。

## 调用速记

| 用途 | 调用 |
|---|---|
| 浏览 11 本 | `viking_browse(action="list", path="viking://user/flutter_mentor/resources/flutter/")` |
| 浏览源码树 | `viking_browse(action="list", path="viking://user/flutter_mentor/resources/flutter-framework/lib/src/material/")` |
| 语义检索 | `viking_search(query="自然语言问题", scope="viking://user/flutter_mentor/resources/")` |
| 精确读原文 | `viking_read(uri="viking://user/flutter_mentor/resources/flutter-framework/lib/src/material/ink_well.dart", level="full")` |

- 服务健康与队列仍可用 CLI：`ov status`（待处理/处理中/错误）、`ov observer queue`（分队列 Processed 与 Total）、`curl http://127.0.0.1:1933/health`（返回含 `auth_mode`）。日志 `~/.openviking/server.log`。

## 踩坑
- **`browse`/`stat`/`tree` 报 NOT_FOUND ≠ 数据不存在**：节点缺 context record（语义摘要未生成）时目录级元数据查询会失败，而 `read` 具体文件、`search` 走向量都照常可用。2026-12-17 实测本机大量目录仍是 `[Directory abstract is not ready]`。
- **`search` 命中但 `read` 报 NOT_FOUND = 孤儿向量**：迁移前 account 级旧语料（如 `viking://resources/books/flutter-in-action-cn/img_des/*`）文件已不在、embedding 残留，会白占 top-k 名额（top-k 是零和的）。命中这类 URI 一律丢弃，改用私有区同书。
- **不限 scope 的整库检索会混进他课的书**：account 级 `resources/books/` 下现有 rust/python 的 5 本（cargo-book、pytest-docs、rust-blog、rust-reference、rustc-dev-guide）。
- **磁盘数据根按 account 分层**：`~/.openviking/data/viking/<account>/user/<user>/resources/...`；同一 account 下多个 user 目录**磁盘上共存**，隔离在 API 层生效——「磁盘上看得见别人的目录」不代表「能读到」。`preflight_check.py` 按此布局扫书索引，可用 `OV_USER` 指定分区名。
- **确认真实数据根的指纹法**（通用）：① 看服务器进程 cwd（数据在 cwd 下）；② 用 `read` 取已知 URI 的内容与候选物理文件比对（允许末尾换行差）；③ 勿用「哪个目录更大/更像」猜。

## 术语陷阱
- 学习者说「记忆体/新的记忆」指 OpenViking，不是 Hermes 自己的 memory——先 `curl .../health` / `viking_browse` 确认上下文，再行动。

## 落盘规范：外部资源接入后写进「新会话必读处」
> 学习者要求「不要让我新开的会话不知道放在了哪、用的记忆是什么」——资源接入后把**位置+内容+用法**落盘到新会话不查历史也能自动发现的地方，禁止靠人肉传导。

1. **共享区地图文件**：`flutter-learning/shared/study-plans/viking-memory-map.md`——导师按 SOUL 每次会话先读 study-plans/，一定会看到。
2. **记忆体内副本**：让 OpenViking 侧 agent 也能检索到地图本身（写完必须读回验证）。⚠️ 记忆体内现存那份是迁移前旧版（URI 全为 account 级旧路径），与本地冲突时**以本地为准**。
3. **本 profile 的 AGENTS.md 加「记忆体速查」节**——Hermes 新会话自动注入项目上下文。
4. **Hermes memory 加一条精简事实**（位置/身份/工具口径），每会话注入。
5. **旗舰规划文档顶部加 🧠 引用行**（books_resource_map.md）——读书目的人都会看到入口。

> 他课（rust / python）的语料位置与数量以其各自课程文件为准，别照抄本课数字与路径。

## 踩坑：跨 profile 写 AGENTS.md 会触发审批门
- 从 flutter_mentor 会话写 **rust_mentor / english_mentor 等其它 profile 的 AGENTS.md** 属受保护指令文件——patch 会弹审批且可能超时 BLOCKED；**先 `clarify` 征得显式授权再写**，不要静默重试或绕道（terminal 等）。本 profile 自己的 AGENTS.md 不受限。
- 授权后同一条 patch 重发即可成功（审批通过即写入，无需改内容）。
