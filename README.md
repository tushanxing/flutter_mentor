# flutter_mentor

一套可直接部署到 Hermes（或其他 Agent 平台）的 **Flutter 学习总导师 Agent 发行包**——0基础跟随 AI 学习 Flutter，从什么都不知道，到能讲能改项目。

## 📦 仓库内容

全部在 [`agent/`](agent/) 下（✅ 共享版承诺：进度全新空白、无原学习者个人信息、无任何 API 凭据）：

| 目录/文件 | 作用 |
|---|---|
| [agent/hermes-profile/](agent/hermes-profile/) | **Agent 本体**：SOUL.md（核心系统提示词）、AGENTS.md（行为规范）、memories/（工作记忆 + 学习者画像空模板）、skills/（4 个导师技能：代码验证 / L3 学习包审计 / 教学知识库 / 课程路线） |
| [agent/learning/](agent/learning/) | **课程数据区**：三段路线（B0-B12 基础营 → D1-D38 主线·L3 资深 → C1-C10 贡献者段）、124 知识块全景打勾图（状态已归零）、11 本书章节级索引、验收工具脚本、空白学习工作区 |
| [agent/README-shared.md](agent/README-shared.md) | ★ **组装文档**：目录结构、在新 Agent 平台上的组装步骤、路径配置（必做） |
| [agent/NO-BOOKS-FALLBACK.md](agent/NO-BOOKS-FALLBACK.md) | 无书降级规范：三档能力对照（有全书 / 无主教材 / 只有 SDK+文档）、自建 OpenViking 知识库步骤 |
| [agent/SPEC-CLARIFICATIONS.md](agent/SPEC-CLARIFICATIONS.md) | 规范澄清：干净环境端到端试运行产出的 5 条裁决 |

## 🚀 快速启动（新 Hermes）

1. 克隆本仓库，把 `agent/hermes-profile/` 下的内容拷入目标 profile 目录（AGENTS.md、SOUL.md、memories/、skills/）。
2. 把 `agent/learning/` 放到可读写位置作为学习区；按 [README-shared.md](agent/README-shared.md) 第三节全局替换两个占位：`/Volumes/external/learning` → 你的学习区根目录，`<flutter-sdk>` → Flutter SDK 根目录。
3. 安装 Flutter SDK（≥3.38）后开新会话——导师首次对话会初始化 progress.json（61 天全 not_started）、按 USER.template.md 建学习者画像，并判定入口段（零基础从 B0 起步）。

**没有 11 本教材也能开学**：见 [NO-BOOKS-FALLBACK.md](agent/NO-BOOKS-FALLBACK.md)——B 档（只有 SDK+官方文档）即可支撑 B0-B12 与 D 段前半，开源《Flutter 实战·第二版》可顶主教材。

## 📚 书籍与源代码（不随库分发）

书籍内容与框架源码因版权不随仓库分发（详见 NO-BOOKS-FALLBACK.md 顶部版权说明），请走官方渠道：

- Flutter 框架源码：<https://github.com/flutter/flutter> ｜ 官方文档：<https://docs.flutter.dev> ｜ Dart：<https://dart.dev>
- 《Flutter 实战·第二版》开源中文书：<https://book.flutterchina.club/>
- 11 本主教材完整书单与章节索引：`agent/learning/flutter-learning/shared/study-plans/books_knowledge_map.md`
