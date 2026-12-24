# 批改偏好与 Positioned 教学口径（2026-09-02 晚 · 会话后段新增）

> 本文件记录 Day 4 会话后段产生的两项内容，归属 flutter-mentor-knowledge。
> 注意：decomposition-training.md 的「关联」曾写"批改时重点核对文案与题目一致性"——已被学员明确豁免，以后者为准。

## 1. 文案豁免（批改偏好 · 学员 2026-09-02 明确）
- 练习批改**不逐字核对**标题 / SnackBar 提示文案：只要有文案即可。
- 评分重点 = 结构正确性、机制理解、可运行性（analyze + 冒烟实测）。
- 仅当文案**影响渲染或明显贴错**（如「你点了我！」三连句、把 A 卡文案贴到 B 卡）才报。
- 先分类：渲染 bug（报）vs 文案自由发挥（不报）；与「复制粘贴忘改」弱点的处理一致：看是否造成可见错误。
- 已同步：user profile（批改偏好）、progress.json weak_points。
- ⚠️ **豁免的边界（别把豁免用过头）**：**文案才是豁免项；需求里写明的数字 / 颜色 / 结构位置是硬验收项**，必须逐条实测后按数字汇报——例：「图标 32」写成 30 要报、「卡间 8」实测 16 要报、「柱高各不相同」有重复要报、「最高那根换高亮色」却同一色要报。原课程学员在「需求里的数字」上反复失手（同类问题已复发：Day7 是漏写 size、Day8 是写成 30），且**需求里写了数字 = 验收标准**这句话要每次讲。
- 批改回报格式：**编号待修清单**（①…⑧）每条一句 + 位置 + 可复制修法，让他抄到代码顶部逐条打勾；下一轮先按清单逐条验收（已修 ✅ / 未改 ❌），再谈新问题。

## 2. Positioned 本质（教学口径 · 源码可证，学习者"学了 Stack 还是不懂"后讲透）
- **Positioned 不是容器/不是可见组件，是"放置指令"**：ParentDataWidget 家族（与 Expanded 同类：指令型、不画任何东西、只往父布局注入数据）。
  - Expanded 只能进 Row/Column 说"分我多少空间"；Positioned 只能进 Stack 说"把我钉在哪个坐标"。
  - 放错容器 → `Incorrect use of ParentDataWidget`（与概念问答 Q2 "Positioned 是 Stack 专属"同一原理）。
- **child 可以是任何组件**：Text / Container / Card / 图片 / 甚至整个 Stack。Positioned 只管"钉哪"，不管内容长啥样。
- 四把尺子：`top/left/right/bottom` = 距 Stack 对应边的距离；`top+right` = 右上角；可写负数（配 `clipBehavior: Clip.none` 伸出边界）。
- 类比（学员有 JS 基础）：≈ CSS `position: absolute`；Stack = relative 容器；普通孩子 = 文档流（按 alignment 对齐）。
- 生活化读法：「Positioned = 捏着贴纸的手 + 尺子；child = 贴纸本体」；手不是贴纸。
- 角标推导：界面内角标（聊天未读数/购物车数字）＝ Stack + Positioned + Container(红底圆角) + Text；**手机桌面 App 图标角标是操作系统画的**（推送/系统 API/Platform Channel），与 Flutter Stack 无关——讲课时必须区分两种"角标"。
- 关联盲区：学员在 🟡 做对三件套后，🔴 又退化写成 `Positioned(right:5, child: Text("1"))`（漏 Container 层）——Container"身体层"盲区会反复，晨练与批改要持续盯。

## 3. 批改前先定位 + 清 lib/ 模板污染（2026-09-06 起铁律）
- **批改第一步是定位学员实际改的文件**：学员习惯把当天练习直接写进运行项目（曾写进旧 day 项目覆盖已通过的 main），且**反复把未填空模板整份复制进运行项目 lib/**（Day3、Day7🟢、Day7🟡 已三次）——`___TODO___` / 未定义的 HomePage 会让整项目 analyze 报错、同名类互相污染，掩盖学员真正代码的状态。
- 处置流程：①`ls lib/` 看有没有 exercise*.dart 混入 main.dart；②对每份混入文件 `diff` 它和 exercises/dayN/ 同名模板——**相同=纯模板可删；不同=可能是学员半成品，先移出 lib 再继续，绝不删**；③文件名会错位（lib/exercise2 里装的是 🔴 内容），判断一律以内容 diff 为准，不认文件名；④清理后 `flutter analyze` 全绿才轮到读代码/跑测试。
- 交付话术要点：运行项目 `lib/` 同一时刻只该有 main.dart 一个文件，模板永远只待在 exercises/dayN/——Day3+Day7 三连后这已是习惯问题不是记忆问题，批改反馈里要明说「第 N 次」并把它当工程习惯持续盯（可放周考手写代码环节考察干净项目结构）。
- **第 5 次（2026-09-14 周考交卷）**：学员把周考手写 2 的代码写进 `exercises/day07/lib/main.dart`，覆盖了已通过批改的「工具墙」实现 → 4 项待改无源可改、该项目 `flutter test` 实测 2 项失败（只剩 `test/widget_test.dart` 里的验收标准作参照）。对策已落地：周考/新练习一律给**新建空项目**（本次已建 `exercises/exam1/`，pubspec 已声明 `lib/iamge/` 且图片已拷入），交付说明写明「新练习写新项目 + 交卷前必须 `flutter run -d macos` 真跑目检」。
