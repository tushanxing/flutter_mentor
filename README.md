# flutter_mentor

一套可直接部署到 **Hermes Agent** 的「Flutter 学习总导师」发行包——0 基础跟随 AI 学 Flutter：**B0-B12 基础营**（终端 + Dart 全构造）→ **D1-D38 主线**（11 本书知识体系，L3 资深深度：读 SDK 源码、能诊断、能口述）→ **C1-C10 贡献者段**（向 flutter/packages、flutter/flutter 提真实 PR）。

> ✅ **共享版承诺**：进度全新空白（progress.json 归零、缺口台账空白、无历史批改/答案/笔记）、无原学习者个人信息、无任何 API 凭据。已在 Windows 11 + Hermes + Flutter 3.50.2 上完整装机验证（A 档），macOS 为源开发机。

## 仓库内容

| 路径 | 作用 |
|---|---|
| [`agent/hermes-profile/`](agent/hermes-profile/) | **Agent 本体**：SOUL.md（系统提示词）、AGENTS.md（项目规则正文）、memories/（工作记忆 + 学习者画像空模板）、skills/（4 个导师技能） |
| [`agent/learning/`](agent/learning/) | **课程数据区**：课程规划 study-plans（三段路线 / 124 知识块打勾图 / 11 书章节索引 / 产出规范）、空白学习工作区、验收工具 tools |
| [`agent/README-shared.md`](agent/README-shared.md) | 包内组装文档（跨平台映射、路径占位符说明、变更记录） |
| [`agent/NO-BOOKS-FALLBACK.md`](agent/NO-BOOKS-FALLBACK.md) | 无 11 本教材时的降级规范（A/B/C 三档能力对照） |
| [`agent/SPEC-CLARIFICATIONS.md`](agent/SPEC-CLARIFICATIONS.md) | 端到端试运行产出的 5 条规范裁决 |

---

# 安装（Hermes）

## 第 0 步 · 安装前环境检查（必做）

**逐项检查，全部通过才开始安装**；任何一项不达标，先按最后一列补齐再继续。

| # | 检查项 | 检查命令 | 通过标准 | 不达标怎么办 |
|---|---|---|---|---|
| 1 | 操作系统 | — | Windows 10+ / macOS 12+ / 主流 Linux（三者均实测跑通） | — |
| 2 | 磁盘空间 | `df -h`（Windows 看 设置→系统→存储） | 目标盘 ≥ **8 GB** 可用（Flutter SDK 约 3 GB + 学习区 + 构建产物） | 清盘或换盘 |
| 3 | Hermes Agent | `hermes --version` | 输出版本号（实测 v1.0.8；越新越好） | 先安装 Hermes：<https://hermes-agent.nousresearch.com/docs> |
| 4 | Python | `python3 --version`（Windows 可用 `python`） | ≥ **3.10**（全部验收/校验脚本依赖，仅标准库） | <https://python.org> 或 `winget install Python.Python.3.12` |
| 5 | Git | `git --version` | 任意近年版本（clone 本仓库 + C 段 PR 流程需要） | <https://git-scm.com> |
| 6 | Flutter SDK | `flutter --version` | **stable ≥ 3.44**（原课程 3.44.0；Windows 11 + 3.50.2 已验证） | <https://docs.flutter.dev/get-started/install>，装完把 `<SDK>/bin` 加 PATH |
| 7 | Dart（随 SDK） | `dart --version` | 输出版本号（≥ 3.x；flutter 装好一般就有） | 同上 |
| 8 | SDK 健康 | `flutter doctor` | 核心项无 ✗（Android toolchain / Chrome 等按你的开发方向配） | 按 doctor 输出逐项修复 |
| 9 | （仅 macOS）Xcode | `xcodebuild -version` | 输出版本号；新建 Flutter 项目后跑 `agent/learning/flutter-learning/shared/tools/fix_macos_deploy_target.sh` | App Store 装 Xcode + `xcode-select --install` |
| 10 | （可选）OpenViking | `curl http://127.0.0.1:1933/health` | **仅 A 档需要**（注入 11 本书全文 + SDK 源码切片）。不装可按 B 档开课，之后再补 | 见第 7 步与 [NO-BOOKS-FALLBACK.md](agent/NO-BOOKS-FALLBACK.md) |

> 检查 6-8 的意义：本课程的反幻觉铁律是「机制性论断必须来自 SDK 源码行号或本机实测」，没有 SDK 导师无法生成合格学习包（preflight 会判 C 档拒开课）。

## 第 1 步 · 克隆仓库

```bash
git clone https://github.com/tushanxing/flutter_mentor.git
cd flutter_mentor/agent
```

## 第 2 步 · 定好两个路径（后面全程要用）

| 变量 | 含义 | 示例 |
|---|---|---|
| `LEARNING_ROOT` | 学习区根目录（**可读写**，其下将放 `flutter/` 与 `flutter-learning/`） | `D:/agent/learning` 或 `/home/you/learning` |
| `SDK_ROOT` | Flutter SDK 根目录 | `C:/app/flutter` 或 `/opt/flutter` |

`SDK_ROOT` 可自动探测（也可看 `flutter --version --machine` 输出的 `flutterRoot` 字段）：

```bash
SDK_ROOT=$(dirname "$(dirname "$(command -v flutter)")")
```

> 路径避免中文与空格，可省去大量脚本兼容问题。

## 第 3 步 · 替换路径占位符（★ 必须在拷贝文件之前做完）

包内所有规则/技能/脚本用两个占位符写路径：`/Volumes/external/learning`（学习区根）和 `<flutter-sdk>`（SDK 根）。在 `flutter_mentor/agent/` 目录下执行（git-bash / Linux；**macOS 的 sed 要写成 `sed -i ''`**）：

```bash
NEW_ROOT='D:/agent/learning'      # ← 改成你的 LEARNING_ROOT（统一用正斜杠 /）
SDK_ROOT='C:/app/flutter'         # ← 改成你的 SDK_ROOT

grep -rl '/Volumes/external/learning' . | xargs sed -i "s|/Volumes/external/learning|$NEW_ROOT|g"
grep -rl '<flutter-sdk>' . | xargs sed -i "s|<flutter-sdk>|$SDK_ROOT|g"
```

替换完**必须验证无残留**（两条命令都应无任何输出）：

```bash
grep -r '/Volumes/external' .
grep -r '<flutter-sdk>' .
```

## 第 4 步 · 安装 Agent 本体到 Hermes profile

Hermes 主目录（下称 `<HERMES_HOME>`）：Windows = `%LOCALAPPDATA%\hermes`，macOS/Linux = `~/.hermes`。profile 位于 `<HERMES_HOME>/profiles/<name>/`。

**4.1** 新建一个 profile（建议命名 `flutter_mentor`）：在 Hermes 桌面 App 新建 agent，或用 CLI 对该 profile 执行一次配置命令（见 4.3）让目录生成。完成后 `hermes profile list` 应能看到它。

**4.2** 按下表放置文件（⚠️ 特别注意 AGENTS.md 的去向——这是最容易装错的一步）：

| 源（`agent/` 下） | 目标 | 说明 |
|---|---|---|
| `hermes-profile/SOUL.md` | `<profile>/SOUL.md` | 核心系统提示词，每轮注入 |
| `hermes-profile/AGENTS.md` | **`<LEARNING_ROOT>/flutter/AGENTS.md`** | ★★★ **规则正文放学习区，不放 profile 根**：Hermes 的 AGENTS.md 只按**会话工作目录（cwd）**加载，放 profile 目录里的那份永远不会被注入。可在 profile 根另放一个几行的指针文件说明正文位置（可选） |
| `hermes-profile/memories/MEMORY.md` | `<profile>/memories/MEMORY.md` | 导师工作记忆，每会话注入 |
| `hermes-profile/memories/USER.template.md` | `<profile>/memories/USER.template.md` | **不要改名成 USER.md**——学习者画像由导师在首次会话后按模板生成 |
| `hermes-profile/skills/flutter/`（3 个技能） | `<profile>/skills/flutter/` | 代码验证 / L3 包审计 / 教学知识库；`platforms` 声明已含 windows/macos/linux，不会被平台过滤 |
| `hermes-profile/skills/flutter-study-plan/` | `<profile>/skills/flutter-study-plan/` | 课程路线技能（D 段 Day 表在其 references/curriculum.md） |

**4.3** profile 配置（关键一条 + 三条推荐）：

```bash
# ★ 必做：会话工作目录指向学习区 flutter/——不设这条，AGENTS.md 不会随会话注入
hermes -p flutter_mentor config set terminal.cwd <LEARNING_ROOT>/flutter

# 推荐（原机实测使用的配置）
hermes -p flutter_mentor config set agent.verify_on_stop true
hermes -p flutter_mentor config set memory.user_profile_enabled true
hermes -p flutter_mentor config set delegation.max_concurrent_children 2
```

模型与 API key 按你所在环境的常规方式给该 profile 配置（本包不含任何凭据）。

## 第 5 步 · 部署学习区

把 `agent/learning/` 下的两个目录拷到 `LEARNING_ROOT`：

```bash
cp -r learning/flutter learning/flutter-learning "$NEW_ROOT"/
# Windows 也可用：robocopy learning\flutter <LEARNING_ROOT>\flutter /E
```

完成后应存在：`<LEARNING_ROOT>/flutter/`（exercises、exams、public-blog + 第 4.2 步放入的 AGENTS.md）和 `<LEARNING_ROOT>/flutter-learning/shared/`（study-plans、progress、tools、solutions 等）。

## 第 6 步 · 安装后验证（4 项全过才算装好）

```bash
# ① 环境预检：exit 0 = A 档（完整开课）/ 2 = B 档（缺书，可降级开课）/ 1 = C 档（环境不齐，按输出指引修复）
python3 <LEARNING_ROOT>/flutter-learning/shared/tools/preflight_check.py

# ② 缺口台账空白态：新装应识别「新学员空白态」并放行首个学习包
python3 <LEARNING_ROOT>/flutter-learning/shared/study-plans/tools/gap_ledger_check.py

# ③ profile 在册
hermes profile list        # 应列出 flutter_mentor

# ④ 导师冒烟测试：应自报「Flutter 学习总导师」、三段路线，并报出你的学习区根路径
hermes -p flutter_mentor -z "你是谁？本机学习区根目录是哪里？"
#（桌面 App 用户：新建会话选择 flutter_mentor profile 问同样的话）
```

①判 C 档最常见原因：SDK 没装/不在 PATH、学习区目录没拷全、第 3 步占位符没替换。按脚本输出的 ✗ 项逐条修。

## 第 7 步 · 首次会话（导师自动完成初始化）

开新会话（桌面 App 选 flutter_mentor，或 CLI），第一句例如「我要学 Flutter，零基础」。导师会按 SOUL 流程自动：

1. 跑 `preflight_check.py`（B 档时给出缺书清单，由你选择购书转 A 档或按 [NO-BOOKS-FALLBACK.md](agent/NO-BOOKS-FALLBACK.md) 降级开课）
2. 问你的编程基础 → 定入口段（零基础/生疏 → B0；Dart + 终端双熟练且验证 → D1）
3. 生成 `progress.json` 的 days 数组（61 项 = B13 + D38 + C10，全 not_started）
4. 按 `USER.template.md` 建立学习者画像 USER.md
5. 生成第一个学习包（笔记 + 问题册 + 三档练习，按 `l3-output-standard.md` 验收规范）

之后每日循环：学员交 `exercises/day*/solve/` 产出 → 导师三层验证批改（analyze → run → 输出实测）→ 翻 progress.json → 出下一天。

## 教材与知识库（决定生成质量，可后补）

| 档位 | 条件 | 能力 |
|---|---|---|
| **A 完整档** | 自备 11 本书（清单 = `study-plans/books_resource_map.md`，多为正版在售）+ 部署 OpenViking 注入书与 SDK 源码 | 完整复现原课程（多书对照视角） |
| **B 降级档** | 只有 Flutter SDK + 免费官方文档（api.flutter.dev / docs.flutter.dev / Dart Tour）；开源《Flutter 实战·第二版》可顶主教材 | 支撑 B0-B12 与 D 段前半，结构与实测严谨性 ≈ 原课程 |
| **C 不建议** | 无任何可核对原文 | 「读原文预检」门禁失效，违反反幻觉铁律，不开课 |

## 安装常见问题

| 现象 | 原因 / 解决 |
|---|---|
| 导师不遵守项目规则（AGENTS.md 没生效） | 会话工作目录不对：`terminal.cwd` 必须是 `<LEARNING_ROOT>/flutter`（第 4.3 步），且 AGENTS.md 正文放在该目录（第 4.2 步）。Hermes 只从 cwd 加载 AGENTS.md，父目录与 profile 级的副本一律忽略 |
| 技能装了但会话里找不到 | 检查 SKILL.md 头部 `platforms:` 是否包含你的 OS（包内 4 个技能已带 windows/macos/linux；自行改过的技能注意别丢声明） |
| `flutter` / `dart` 找不到 | 装完 SDK 后已开的终端不会刷新 PATH——重开终端或注销重登；preflight 前再跑一次 `flutter --version` 确认 |
| preflight 判 C 档 | 按输出 ✗ 项修复：通常是 SDK 缺失、学习区目录不全、占位符未替换（第 3 步残留检查重跑一遍） |
| preflight 判 B 档并列缺书 | 正常——共享版因版权不带书文。购齐后注入 OpenViking 转 A 档，或直接按 B 档降级开课 |
| macOS `sed -i` 报错 | BSD sed 语法：`sed -i '' "s|...|...|g"` |
| 脚本报 SDK 定位失败 | 设环境变量 `FLUTTER_ROOT=<SDK_ROOT>`（`shared/tools/` 校验脚本按 FLUTTER_ROOT → PATH 反推 → 常见位置的顺序自动定位） |

## 书籍与源代码（不随库分发）

书籍内容与框架源码因版权不随仓库分发（详见 [NO-BOOKS-FALLBACK.md](agent/NO-BOOKS-FALLBACK.md) 顶部说明），请走官方渠道：

- Flutter 框架源码：<https://github.com/flutter/flutter> ｜ 官方文档：<https://docs.flutter.dev> ｜ Dart：<https://dart.dev>
- 《Flutter 实战·第二版》开源中文书：<https://book.flutterchina.club/>
- 11 本主教材完整书单：`agent/learning/flutter-learning/shared/study-plans/books_resource_map.md`
