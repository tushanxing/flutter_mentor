# Flutter 学习总导师 Agent（共享版 · 全新进度）

一套「三段式 Flutter 学习体系」的完整教学 Agent 资产：
**B0-B12 基础营**（零编程地基：终端 + Dart 全构造）→ **D1-D38 主线**（11 本书知识体系，深度 = L3 资深：读 SDK 源码、能诊断、能口述）→ **C1-C10 贡献者段**（真实仓库 flutter/packages + flutter/flutter 提 PR 硬验收）。

> ✅ **共享版承诺**：进度全新（progress.json 归零、缺口台账空白、无历史批改/答案/笔记）、无原学习者个人信息、无任何 API 凭据。原学习者姓名已全局替换为「学习者」，个人学习记录（笔记/考卷/提交/答案/进度）一律未随包携带。

## 一、目录结构

```
flutter_mentor_shared/
├── README-shared.md              ← 本文件
├── SPEC-CLARIFICATIONS.md        ★ 规范澄清（首次试运行产出的 5 条裁决，生成学习包时以其为准）
├── NO-BOOKS-FALLBACK.md          ★ 无书时的降级生成规范（三档能力对照）
├── hermes-profile/               ← Agent 本体
│   ├── SOUL.md                   ★ 核心系统提示词（身份/教学理念/每日输出标准/工作流程/禁止行为）
│   ├── AGENTS.md                 ★ 行为规范（三段结构/路径约定/执行纪律）
│   ├── memories/
│   │   ├── MEMORY.md             工作记忆（通用）；教学记忆已迁入技能 references/，按需加载
│   │   └── USER.template.md      学习者画像空模板（首次会话后复制为 USER.md 填写）
│   └── skills/
│       ├── flutter/
│       │   ├── flutter-code-verification/    代码验证流程（analyze→冒烟→实测三层）+ references/ + 探针模板
│       │   ├── flutter-l3-package-audit/     L3 学习包审计验收规程 + references/（批量派发 SOP 等）
│       │   └── flutter-mentor-knowledge/     实测行为库 + 拆解训练协议 + 批改规则 + 教学经验（references/）
│       └── flutter-study-plan/               课程路线技能（curriculum.md 36 章线纲、练习设计规范等 + references/）
└── learning/                     ← 课程数据区（镜像原目录结构）
    ├── flutter/
    │   ├── exercises/dart-checkup/   种子教材：Dart 体检卷（D10 前硬闸门，空白卷无答案）
    │   ├── exercises/decomposition/  拆解晨练留档区（空）
    │   ├── exams/                    节点考卷区（空，考卷由导师按节点出）
    │   └── public-blog/posts/        公开输出存稿区（空）
    └── flutter-learning/shared/
        ├── study-plans/          ★ 课程权威规划（详见下表）
        ├── progress/progress.json  进度唯一权威（已归零：days 待首次会话生成）
        ├── solutions/              答案区（空——每日答案由导师生成后存放于此）
        ├── student-evidence/       学员产出证据区（probes/oral/eco/error-logs/publish，空骨架）
        ├── code-reviews/           批改记录区（空）
        ├── tools/                  验收工具（贴码校验/学习包验收/脱敏检查/macOS 构建修复；SDK 路径自动定位）
        └── error-logs/ contribution/ feedback/   （空骨架）
```

### study-plans/ 核心规划文件

| 文件 | 作用 |
|---|---|
| flutter_roadmap_full.md | 三段总路线（Day 粒度）+ 执行纪律（每日五件套/红线）+ 并行训练轨 |
| books_knowledge_map.md | 11 本书统一编号 + 每块知识 → 哪本书哪章速查总表 |
| books_resource_map.md | 书目角色分工（主教材/参考书各管什么） |
| flutter_skills_map.md | 124 知识块全景打勾图 + 七维能力对账表（状态已归零） |
| l3-output-standard.md | 每日学习包产出规范（章节模板/四带自查题/13 项自检单） |
| zerobasis_track_plan.md | B 段基础营规格（零编程地基 13 天） |
| contribution_standard.md | C 段贡献者规格（真实 PR 硬验收） |
| gap_ledger.md | 能力缺口台账（空白起始 + 诊断维度参考清单） |
| viking-memory-map.md | OpenViking 知识库地图（部署参考） |
| tools/ | 对账/统计脚本 |

## 二、在新 Agent 平台上组装

1. **系统提示词** = `SOUL.md` 全文 + `AGENTS.md`。
2. **技能/知识库** = `skills/` 下各 `SKILL.md` + `references/`。平台不支持技能机制时，作为按需检索的参考文档挂载；SOUL 中 `skill_view(name)` 对应「读该技能文档」。**先完成第三节的路径替换，再做这一步。**
3. **长期记忆** = `memories/MEMORY.md` 并入持久上下文（篇幅很小；教学内容在技能里按需加载）；首次会话后按 `USER.template.md` 建立 USER.md。
4. **课程数据** = `learning/` 放到可读写位置。
5. SOUL 里的工具名（delegate_task / progress.json 更新等）按 Hermes 书写，请映射到你平台的等价能力（子任务/文件读写/待办）；委派任务书中的角色分工（概念讲解师/代码教练/评审）可原样保留。

## 三、路径配置（必做）

包内有两类占位写法，部署时在**解压根目录**做全局替换（会同时改到 `learning/` 与 `hermes-profile/` 下的规则和技能文件）：

| 占位写法 | 含义 | 替换成 |
|---|---|---|
| `/Volumes/external/learning` | 学习区根（其下是 `flutter/` 与 `flutter-learning/`） | 你的学习区根，例如 `/home/you/learning` |
| `<flutter-sdk>` | Flutter SDK 根目录 | SDK 根，例如 `/opt/flutter`、`C:/src/flutter` |

在 git-bash / macOS / Linux 终端执行：

```bash
NEW_ROOT=/path/to/your/learning                      # 其下放 flutter/ 与 flutter-learning/
SDK_ROOT=$(dirname "$(dirname "$(command -v flutter)")")   # 也可看 flutter --version --machine 输出的 flutterRoot
grep -rl '/Volumes/external/learning' . | xargs sed -i "s|/Volumes/external/learning|$NEW_ROOT|g"
grep -rl '<flutter-sdk>' . | xargs sed -i "s|<flutter-sdk>|$SDK_ROOT|g"
# macOS 自带的 sed 要写成 sed -i '' "s|...|...|g"
```

`shared/tools/` 下的贴码校验脚本（`extract_refs.py`、`verify_inline_code.py`、`verify_day_package.sh`、`verify_day8.sh`）会自动定位 SDK（环境变量 `FLUTTER_ROOT` → `PATH` 上的 `flutter` 反推 → 常见安装位置），不依赖 `<flutter-sdk>`；找不到时按提示设置 `FLUTTER_ROOT` 即可。

两个 Python 脚本已参数化，可用环境变量代替改文件：
- `gap_ledger_check.py`：`LEARNING_ROOT`（学习区根）、`LEARNER_NAME`（学员名，探针留痕判名；留空=只判文件存在）、`GAP_SENTINEL`（建档哨兵日）
- `blog_sanitize_check.py`：`BLOG_SANITIZE_NAMES`（你的真实姓名正则，公开输出脱敏检查用）

## 四、需自备的外部依赖（⚠️ 决定生成质量，先读 NO-BOOKS-FALLBACK.md）

原课程生成学习资料依赖本地知识库（OpenViking）：**11 本 Flutter 书全文 + Flutter SDK 源码**。共享包因版权原因不携带书文。三档能力：

- **A 完整档**：自备 11 本书（清单 = `study-plans/books_resource_map.md`，多为正版在售）+ 部署 OpenViking + `ov add` 注入书与 SDK → 生成质量完整复现。
- **B 降级档**：只有 Flutter SDK + 免费官方文档（api.flutter.dev / docs.flutter.dev / Dart Tour）→ 结构与实测严谨性 ≈ 原课程，无多书对照视角；降级条款见 `NO-BOOKS-FALLBACK.md`。
- **C 不建议**：无任何可核对原文 → 「读原文预检」门禁失效，违反本课程反幻觉铁律。

另需：Flutter SDK 稳定版（原课程用 3.44.0；2026-12 已在 Windows 11 + Flutter 3.50.2 上跑通环境检查、校验工具与 B 段验收脚本）。macOS + Xcode 新版记得跑 `shared/tools/fix_macos_deploy_target.sh`。

## 五、全新进度如何开始（Agent 首次会话）

> 先读 `SPEC-CLARIFICATIONS.md`：首次全流程试运行发现的 5 处规范含糊点已裁决（含新学员死锁修复说明）。

0. **会话零 · 环境引导**：`python3 flutter-learning/shared/tools/preflight_check.py`——扫 SDK/知识库/11 本书索引/目录结构，输出 A/B/C 三档：A=完整复现开课；B=缺书（脚本列出缺书清单，购齐后 `ov add` 挂载转 A，或按 NO-BOOKS-FALLBACK.md 降级开课）；C=环境不齐不开课。
1. 问编程基础 → 定入口段（SOUL「首次对话」节：零基础/生疏 → B0；Dart+终端双熟练且验证 → D1）
2. 生成 progress.json 的 days 数组（61 项：B13+D38+C10，全 not_started，当前日标 ready）
3. 在学习区根跑 `python3 flutter-learning/shared/study-plans/tools/gap_ledger_check.py` 确认空白态（全部缺口亮 = 正常，因为还没有任何产出）
4. 按 SOUL「每次学习会话」流程生成 B0 学习包（笔记+问题册+练习三件套，按 l3-output-standard.md）
5. 之后每日：学员交 solve/ 产出 → 导师批改 → 翻 progress.json 状态 → 出下一天

## 六、安全说明

- 本包不含任何 API key/token/密码（原环境的 .env、auth.json、config.yaml 均未打包）。
- 含少量原课程演进日期注记（如「2026-09-27 定档」），属规范沿革说明，无个人信息。
- 包内文本文件统一为 LF 换行，shell 脚本在 macOS / Linux 上可直接运行。
- 可自由分发、修改；建议保留 README 与文件头部的规范出处注记。

## 七、变更记录

### 2026-12-11 · 同步本机体检修复

- **规则文件**：`SOUL.md` 的委派任务书改为与 Hermes `delegate_task` 真实参数一致的写法（`goal` / `context`，不再出现 `role`、`toolsets`）；所有路径按第三节的占位写法统一，开场命令、进度文件、验收脚本都指到实际位置。
- **技能拆分**：三个过大的技能主文件（最大 63KB）拆成 `SKILL.md` + `references/` 分册，正文逐字保留；技能里写死某台机器的路径改为占位写法，针对某一位学习者个人情况的 6 处表述改为通用表述。
- **校验工具**：`extract_refs.py`、`verify_inline_code.py`、`verify_day_package.sh`、`verify_day8.sh` 不再写死某台机器的 SDK 路径，改为自动定位；`blog_sanitize_check.py` 可识别任意盘符的 Windows 绝对路径。
- **规划文件**：`l3-output-standard.md` 的基准样张与状态台账两处、`flutter_roadmap_full.md` 的状态台账一处，改为不依赖未随包文件的写法；`flutter_skills_map.md` 中一个不存在的技能名改指现有技能；`viking-memory-map.md` 去掉原环境的模型配置。
- **悬空引用**（指向包里不存在的文件，或写得不属实的地方）：审计技能里两处 `regen-briefing.md` 改指现存的分册 `day-package-regen-audit.md`；路线技能里「把练习生成到已废弃目录」的指令改为现行练习目录；书目指南里已被取代的旧路线文件改指 `flutter_roadmap_full.md`；探针目录「已有」、样例工程「留存」等说法改为如实注明「原课程机器上的产物，未随课程迁移」；缺口台账的开场对账命令改为完整路径。
- **环境检查脚本**：`preflight_check.py` 不再把「进度文件已有 61 天记录」当作开课的硬条件——全新进度为 0 项时只提示、不降档（此前全新部署按说明第一步跑环境检查，必然被判「C 档不可开课」）；同时带上 SDK 探测的修复（旧写法在没有安装 SDK 的机器上也会判通过）。
- **记忆**：`memories/MEMORY.md` 精简为工作记忆，原教学记忆逐字迁入技能 `flutter-mentor-knowledge/references/teaching-lessons-from-memory.md`。
- **自检单项数**：规范实际为 13 项（编号 0–12）；此前三处写「12 项」是 2026-11-04 增补第 12 项之前的旧计数，已更正。
