# 🧠 OpenViking 记忆体地图（viking-memory-map）

> 建档：2026-09-06 ｜ 用途：**给任何新开的 AI 会话看的「记忆体速查」**——书/源码/记忆放在了哪、是什么系统、怎么检索。
> 谁需要读：所有 Flutter 学习相关 agent（Hermes flutter_mentor、OpenViking 各学习 profile 等）。新会话第一件事先看本文件，就不会「不知道记忆放在哪、用的记忆是什么」。
> 关联：本文件 = 学习共享区《books_resource_map.md / books_knowledge_map.md》的**数据存储层补充**（它们讲「哪本书讲什么」，本文件讲「书与源码在记忆体里的具体位置」）。

---

## 一、一句话总览

学习者部署了一套本机 **OpenViking**（AI 上下文记忆库），把 **11 本 Flutter 书 + 本机 Flutter SDK 3.44.0 框架源码 + CPython/Rust 源码**注入其中做**向量化长期记忆**。任何 agent 会话都可以用 `ov find`（语义检索）/ `ov read`（精确读取）/ `ov ls`（浏览目录）随时查原文。

- **系统**：OpenViking v0.4.17（服务器 + CLI），本机部署
- **CLI**：`ov`（`~/.local/bin/ov`）
- **服务器**：`http://127.0.0.1:1933`（后台 `openviking-server` 常驻）
- **服务器日志**：`~/.openviking/server.log`

## 二、数据根目录（磁盘真实位置 · 定案 2026-09-06）

| 项 | 路径 | 说明 |
|----|------|------|
| **生效数据根** | `~/.openviking/data/viking/` | **334MB，当前唯一生效**。books/source/memories 全在这 |
| 资源库 | `~/.openviking/data/viking/default/resources/` | 含 `books/`（11 本 Flutter 书 + Rust 书）与 `source/`（源码） |
| 用户记忆区 | `~/.openviking/data/viking/default/user/default/memories/` | 长期记忆（preferences/entities/profile 等） |
| 导师用户分区 | `viking://user/flutter_mentor/memories/`（磁盘 `.../default/user/flutter_mentor/`） | 2026-12-10 起 flutter_mentor profile 专属分区：课程环境部署类记忆（OV/Ollama/bge-m3/导师实体，13 entities + 9 events）已从 user/default 迁入，新记忆经 `%LOCALAPPDATA%\hermes\openviking\ovcli-flutter_mentor.conf`（user=flutter_mentor）直接写这里；default/ui-tester 仍共用 ovcli-merged.conf。同 account 检索互见，CLI 加 `--user flutter_mentor` 可显式点名 |
| 向量库/队列 | `~/.openviking/data/vectordb`、`~/.openviking/data/_system/queue` | 索引与任务队列 |
| ⚠️ 勿混淆 | `~/data/viking/` | **空壳旧痕（132K，无注入内容）**，已被 `~/.openviking/data/viking/` 取代，勿写、勿读 |

> 校验方法（防再走错）：用 `viking_read` 取某书 URI 的内容，与 `~/.openviking/data/viking/<account>/user/<user>/resources/...` 下的物理文件比对；一致即后端读的就是该根（实测 2026-09-06 仅差末尾换行，当时用 `ov read`；2026-12-16 起裸 `ov` 身份已非本课分区，改用 `viking_read`）。

## 三、记忆体内容清单（已注入什么）

### 3.1 书籍层：`viking://user/flutter_mentor/resources/`

**Flutter 11 本全在**（`viking://user/flutter_mentor/resources/flutter/` 下，2026-12-17 实测 11/11 齐，与白名单一一对应）：

| ov 目录（截断显示） | 对应书 | 注 |
|---------------------|--------|-----|
| `Learn_Google_Flutter_Fast_65_Example_Apps_-_Clow_M` | ①主教材 36 章 | 学习路径主干 |
| `Flutter_for_Beginners_-_4_Edition_...` | ②原理书 | |
| `Flutter_Essence_A_crash_course_...` | ③速查 | |
| `Mastering_Flutter_Dart_A_Guide_to_...` | ④广度 | |
| `Flutter_Engineering_...` | ⑤工程化 | |
| `Flutter_Design_Patterns_...` | ⑥架构 | |
| `从零基础到精通Flutter开发_...` | ⑦中文纵贯 | 2026-09-13 已修复为 OCR 文本（见下注） |
| `Flutter组件详解与实战_..._王浩然_...` | ⑧Widget 字典 | |
| `Flutter内核源码剖析` | ⑨源码原理 | |
| `Flutter_Cookbook_100_step-by-step_recipes_...` | ⑩菜谱 | |
| `Cross-Platform_UIs_with_Flutter_...` | ⑪项目 | |

每本书下按**章节/主题拆成多个 Level-2 文档**（如 Cross-Platform 下按 "Building_an_iOS-specific_UI_with_CupertinoApp" 分目录），可被 `ov find` 命中原文。

> **⑦ 修复记录（2026-09-13）**：该书原 epub 为扫描版（无文字层），首次入库时正文为空壳（搜不到内容）。已用 PP-OCRv6 对 177 页做 OCR + 双引擎交叉校对后重新导入（15 个章节文件，含第4章 4.6.1 Padding 等完整正文）。OCR 工作目录（含 OCR 文本与处理流程说明）未随课程迁移；自备的该书若同为扫描版，需先 OCR 出文字层再入库，否则正文为空壳、搜不到内容。
>
> **同日追加「节级版」（试）**：按小节拆分为 157 个节级文件并试导入 `viking://user/flutter_mentor/resources/flutter/从零基础到精通Flutter开发_节级版/`（vectors_only 模式，零 DeepSeek 调用），检索可精确定位到节（如 4.6.1 Padding 0.76 分 vs 章级 0.47-0.51）。**去留已定：用节级版**，章级粗分副本停用，现挪在 `resources/books-flutter/zerobasis_chapter-level-coarse`。拆分/导入脚本见 OCR 目录 `工具与中间数据/`。

### 3.2 源码层：`viking://user/flutter_mentor/resources/flutter-framework/`

| URI | 内容 | 版本 |
|-----|------|------|
| `viking://user/flutter_mentor/resources/flutter-framework/lib/` | **Flutter 框架源码**（`lib/src/material`、`widgets`、`animation`… 在；2026-12-17 实测 `read` 可取 `lib/src/widgets/framework.dart` 全文） | ⚠️ 原记录「与本机 SDK 3.44.0 同一套」，本机现为 **3.50.2 / Dart 3.14.2**，切片版本未重新比对——**行号举证一律以本机 SDK `<flutter-sdk>/packages/flutter/lib/src/` 为准**，切片只作语义定位 |
| `viking://resources/source/cpython/`、`rust-std/` | 他课（python / rust）资产 | 2026-12-17 在 flutter_mentor 身份下 account 级 `resources/source/` 已空，两者现位置未核实，本课不使用 |

> **用途示例**：day7 讲义引用的 `button_style_button.dart L556`、`ink_well.dart L1409` 等行号，可用 `viking_read` 取对应 URI 复验语义位置；**行号本身以本机 SDK 为准**（切片版本可能滞后）。

## 四、怎么用（3 条命令全覆盖）

**2026-12-16 起服务端是 `auth_mode: api_key`，裸 `ov` CLI 挂的是 account `team` / user `admin` 的 key，看不到 `user/flutter_mentor` 的私有资源与记忆，且 `ov` 不支持 `--config` 换身份。所以查书、查记忆、读原文一律走 Hermes 的 viking 工具（插件身份 = account `default` / user `flutter_mentor`）：**

| 用途 | 工具调用 |
|---|---|
| 浏览：11 本 Flutter 书 | `viking_browse(action="list", path="viking://user/flutter_mentor/resources/flutter/")` |
| 语义检索：跨书+源码 | `viking_search(query="InkWell onTap widget.onPressed", scope="viking://user/flutter_mentor/resources/")` |
| 精确读原文 | `viking_read(uri="viking://user/flutter_mentor/resources/flutter-framework/lib/src/material/ink_well.dart", level="full")` |

- `viking_search` 是**语义搜索**（embedding bge-m3），不是关键词 grep——用自然语言描述要查的问题即可；**务必带 `scope`**，否则整库检索会混进 account 级 `resources/books/` 里 rust/python 的 5 本书，以及迁移前 Flutter 语料的孤儿向量（search 命中但 read 报 NOT_FOUND，命中即丢弃）。
- 服务健康与队列仍可用 CLI：`ov status`（待处理/处理中/错误）、`ov observer queue`（分队列的 Processed 与 Total）、`curl http://127.0.0.1:1933/health`（含 `auth_mode`）。
- ⚠️ `viking_browse` 的 `stat`/`tree` 对缺 context record 的节点会报 NOT_FOUND，**不代表数据不存在**——`read` 具体文件仍可用。

## 五、与 Hermes flutter_mentor 的关系

- Hermes 侧权威规划仍在 `/Volumes/external/learning/flutter-learning/shared/study-plans/`（books_knowledge_map / curriculum / books_resource_map / flutter_skills_map / flutter_roadmap_full / 本文件）。
- **分工**：Hermes 共享区 = 学习执行（Day 路线、进度、练习、批改、探针）；OpenViking = 知识原文库（书全文本、SDK 源码，供语义检索与源码级验证）。
- 讲机制前需「源码验证」时 → 本机 SDK `<flutter-sdk>/packages/flutter/lib/src/` 优先（行号权威），`viking_read` / `viking_search` 作语义定位与跨书检索。

## 六、扩展与维护

- 新增资料：`ov add-resource <文件或目录>`（服务器会自动解析+向量化；大批量可用 `~/.openviking/watch_import.py` 监控）。⚠️ 该命令以 `~/.openviking/ovcli.conf` 的身份（account `team` / user `admin`）执行，**导入的资源不会落进 `user/flutter_mentor` 私有区**；要给本课加书，需先确认导入身份与目标 URI。
- 定期校验：书籍目录树与 `flutter-learning/*.epub` 一一对应；源码版本应等于本机 `flutter --version`。
- 本文件自身也同步了一份到记忆体内（`viking://resources/viking-memory-map.md`，2026-12-17 实测存在），但**那份是 2026-12-16 迁移前的旧版**（URI 全为 account 级旧路径）；两者冲突时**以本地这份为准**。
