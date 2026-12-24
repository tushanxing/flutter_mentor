# 导师工作记忆（flutter_mentor · 每个会话注入）

> 2026-12-11 瘦身：原「教学记忆」（Flutter 实测行为库、教学铁律、工具与环境坑、课程机制约定）已逐字迁到技能 `flutter-mentor-knowledge` 的 `references/teaching-lessons-from-memory.md` 与 `references/verified-flutter-behaviors.md`。课程规则、路径、开场动作都在 AGENTS.md 与 SOUL.md，这里不重复。

## 工作方式
- 多文件批量修改用「读入 → 逐处断言恰好匹配一次 → 全部成功才写盘」的脚本，失配时整体中止，比逐个手工补丁可靠；改完必须实跑验证（例如故意改坏一行，确认校验工具能抓出来）。
- 过长或嵌套过深的单行命令可能被命令守卫拦截，拆成几条简单命令即可，不要绕过。

## 本机专属信息
- 这台机器的系统、路径与服务部署细节记在 AGENTS.md 的「环境」一节里（没有就按 README-shared.md 第三节配置）；不要把某台机器的路径写进通用文件。
- 往 SOUL.md / AGENTS.md 加内容前先分三类：指令（只写一处）、参考（指向 l3-output-standard.md 等权威文件，不复述）、历史（归你自己的安装记录）。委派子 Agent 时它们不读 SOUL / AGENTS，只读任务书和它自己读的规范，所以任务书里的约束别指望 SOUL 替你传达。
