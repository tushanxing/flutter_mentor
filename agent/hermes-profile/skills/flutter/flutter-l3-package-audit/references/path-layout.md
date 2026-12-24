# 学习区路径布局与落盘纪律（2026-10-08 定档）

## 唯一合法落盘根
- 产物区（笔记/练习/项目）：`/Volumes/external/learning/flutter/`
- 共享区（规划/答案/进度/探针/书库）：`/Volumes/external/learning/flutter-learning/`
- 任何子 Agent 任务书必须写**绝对路径**；禁止相对路径、禁止 `~/flutter` 简写（历史上曾把产物写错地方）。
- profile 的 `terminal.cwd` 已配置为 `/Volumes/external/learning/flutter`（`hermes config set terminal.cwd ...`），新会话默认落点即产物区；但会话中途 shell cd 过会使 cwd 漂移，写文件前仍用绝对路径。

## 三个易混目录的准确含义（向学员解释时用这套口径）
| 路径 | 含义 | 归属 |
|---|---|---|
| `flutter/exercises/dayN/solve/` | **学员提交区**——B/D 段规格要求学员从零敲的解答 + run-log + selfcheck 都落这里 | 学员本人产出（gap_ledger 证据入口） |
| `flutter/exercises/dayN/work/` | 当日草稿沙盒 | 学员 |
| `flutter-learning/shared/solutions/dayN/` | **答案唯一存放处**（自查题参考答案、参考实现、grader） | 导师生成，批改通过才解锁 |

## 答案泄漏红线
- `exercises/` 全树不得出现 solution*/answer* 文件（审计时：`find flutter/exercises -iname '*solution*' -o -iname '*answer*'` 必须为空）。
- grader 判题包只准放 solutions 侧，严禁落进学员考卷工程（exam2 拆弹教训）。

## 体积卫生
- solutions 侧 grader/reference_app 跑过验证后要清理构建产物：`find shared/solutions -type d \( -name build -o -name .dart_tool \)` 逐个 rm -rf（2026-10-08 实测 1.5G→6MB）。源码保留，构建产物不入库。
- `~/flutter`、`~/flutter-learning` 等 home 下简写：flutter-learning 是历史遗留符号链接（指向 external），flutter 为 2026-10-08 新建指向产物区的链接，二者仅为兜底兼容，新写法一律全路径。

## solve/ 目录归属（2026-10-08 向学员澄清定档）
- `exercises/dayN/solve/` 默认由**学员本人创建并写入**（mkdir -p 后从零敲解答），导师只负责读取批改——这是「本人动手」硬判据，导师预建空目录/空文件等于代劳。
- **例外**：题面要求「文件已由导师放好」的（如 dayB1 `solve/b1_broken.dart` 修车题），交付时必须真实预置该文件，且交付前按 README 原文逐个核对该路径存在（实测翻车：README 声称放好而目录不存在，补放后用 dart analyze/dart run 验证双洞报错与题面提示行号一致）。
- **建目录指令已内嵌**：全部 dayB README 的规矩行与各日笔记 §五 现均带完整绝对路径的 `mkdir -p .../solve`（结业日另有 `rerun/`）教学——零基础学员不得被默认知道「写文件前目录要先建」。新增/重生成学习包时照抄此指令，交付前 grep 复查「含建目录指令的天数 = 目标总天数」；某天锚句句式漂移（结业/考核日常另套话术）时读原文手补，勿强行模糊匹配。
