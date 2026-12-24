# 《Learn Google Flutter Fast: 65 Example Apps》主线路纲（D 段 · 已校对对齐书真实结构）

> 作者：Mark Clow | 进度追踪：`/Volumes/external/learning/flutter-learning/shared/progress/progress.json`
> **全课程三段**：`B0-B12 基础营`（零编程地基，见 zerobasis_track_plan.md）→ `D1-D38 主线`（本文件，深度 = L3 资深）→ `C1-C10 贡献者段`（真实仓库提 PR，见 contribution_standard.md）。本文件只管 D 段。

---

## ⚠️ 重要：书的真实结构（校对发现 · 2026-09-05 再校修正）

本书是**主题式 36 章**结构，65 个 Example/Exercise App 分布在各章内，**并非按 App 1-65 线性编号**。学习必须严格对齐章节，否则会漏知识点。

> 2026-09-27 定档说明：课程从零基础起步——Dart 地基由前置的 **B 段基础营** 承担（正典教材 ⑦ch3），本教材 ch4-6 在 D 段仅作语法渐进查缺补漏依据；主线教学从 ch9 起。完整目录见 books_knowledge_map.md 第二节。

### 书的完整章节表

| 章 | 标题 | 包含的 Widget / 主题 |
|----|------|---------------------|
| 1-3 | 前言 / 大图景 | 跨平台开发史、RN/Flutter 对比 |
| 4-6 | Dart（基础/进阶） | 类型、OOP、集合、异常、Future/async、mixin |
| 7-8 | Flutter 介绍 / 安装 | 架构、SDK 安装 |
| 9 | Your First App | Hello World（Day 1） |
| 10 | Dependencies & Packages | pubspec.yaml、第三方包 |
| 11 | Default Flutter Application Project | 项目结构 |
| 12 | Introduction to Widgets | Widget 概念、组合 |
| 13 | Stateless Widgets | 无状态组件 |
| 14 | Stateful Widgets | 有状态组件、setState |
| 15 | Basic Material Widgets | Text、Image、Icon、Buttons |
| 16 | Multi-Child Layout Widgets | Column、Row、Flex、ListView、ListTile、Stack |
| 17 | Single-Child Layout Widgets | Padding、Container、Card、Expanded、Flexible、Center、GestureDetector、Positioned、SafeArea、SingleChildScrollView |
| 18 | App Scaffolding Widgets | AppBar、BottomNavigationBar、Drawer、TabBar |
| 19 | Other Widgets | （SizedBox、Spacer 等杂项） |
| 20 | Builders | Builder 模式、ListView.builder |
| 21 | Routing & Navigation | Navigator、路由 |
| 22 | Forms | TextFormField、校验 |
| 23-24 | HTTP/API/REST/JSON | http 包、序列化 |
| 25-29 | State | setState、InheritedWidget、ScopedModel、BLoC |
| 30 | Local Persistence | SharedPreferences、sqflite |
| 31 | Mixins | mixin 语法 |
| 32-34 | Debugging & Performance | 调试、性能、Keys |
| 35 | Publishing | 发布 App |
| 36 | Flutter Resources | 资源汇总 |

---

## 学习路径规划（严格对齐书 · 不漏知识点）

### 模块1：Flutter 基础（书第 9-14 章）
| Day | 内容 | 书对应 | 参考书 | 状态 |
|-----|------|--------|--------|------|
| Day 1 | Hello World（main/runApp/MaterialApp/Scaffold/AppBar/Center/Text） | 第 9 章 | ⑦ 从零基础第1-2章 | 见 progress.json |
| Day 2 | 容器与单子布局基础（Container/Padding/SizedBox/Center） | 第 17 章(部分) | ⑧ 组件详解第1章 / ⑦ 从零基础第4章 / ③ Essence Layout Cheat Sheet | 见 progress.json |
| Day 3 | 单子布局补充（Card/Expanded/Flexible/SafeArea/SingleChildScrollView） | 第 17 章(剩余) | ⑧ 第6章进阶布局 / ⑨ 内核源码剖析第6章 / ③ Layout Cheat Sheet | 见 progress.json |
| Day 4 | 手势与定位（GestureDetector/Positioned/Stack）+ Dart 函数补课（函数/匿名/箭头/var-final-const） | 第 17 章(剩余) | ⑦ 从零基础第5章 / ⑧ 第8章人机交互 / ⑨ 第8章 Gesture | 见 progress.json |

### 模块2：基础组件（书第 15-16 章）
| Day | 内容 | 书对应 | 参考书 | 状态 |
|-----|------|--------|--------|------|
| Day 5 | Text 样式深化 + TextSpan 富文本 | 第 15 章 | ⑧ 组件详解第2章 | 见 progress.json |
| Day 6 | Image + Icon（含 FadeInImage 占位图） | 第 15 章 | ⑧ 组件详解第2章 | 见 progress.json |
| Day 7 | Buttons（全部按钮类型 + 禁用态） | 第 15 章 | ⑧ 组件详解第3章 用户输入 | 见 progress.json |
| Day 8 | Column + Row + Flex 多子布局 | 第 16 章 | ⑨ 内核源码剖析第6章 / ⑧ 第6章进阶布局 | 见 progress.json |
| Day 9 | ListView + ListTile + Stack 多子布局 | 第 16 章 | ⑨ 第7章 Sliver / ⑧ 第13章滚动布局 | 见 progress.json |

#### 模块2 配套在线资源（锦上添花 · 可选 · 生成学习包时必须写入）

> 来源：awesome-flutter 精选（2026-08-30 评估：不增加资料，仅接入 4 个高质量资源）

| Day | 资源 | 怎么用 |
|-----|------|--------|
| Day 5-7 | **官方 Gallery**（Material 组件演示 App） | 学习当天，打开 Gallery 找到对应组件（Text/Image/Icon/Button），看 5 分钟真实效果，笔记里记"官方用法 vs 我的写法" |
| Day 5-9 | **Flutter Catalog**（组件效果+源码对照） | 组件卡壳时：搜该组件 → 看效果 → 对照源码理解，比翻书快 |
| Day 5-9 | **Flutter Examples**（7112⭐ 单组件最小示例） | 同上，备选 |
| 阶段 0 末 | **Roadmap to Flutter Development**（视觉路线图） | 学完全书后对照它画进度：哪些知识块还没碰到 → 查漏补缺 |

### 模块3：Scaffolding & 状态（书第 14/18 章）
| Day | 内容 | 书对应 | 状态 |
|-----|------|--------|------|
| Day 10 | StatefulWidget 两 Class + setState + 生命周期 | 第 14 章（+⑨ch8） | 见 progress.json |
| Day 11 | Scaffold/AppBar 进阶 + 底部导航 | 第 18 章 | 见 progress.json |
| Day 12 | Drawer + TabBar（+控制器联动） | 第 18 章 | 见 progress.json |
| Day 13 | **阶段小考 1**（Day 1-12 范围） | — | 见 progress.json |

### 模块4：导航与表单（书第 21-22 章）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 14 | Navigator push/pop + 页面间传值 | 第 21 章 |
| Day 15 | 命名路由/路由生成器 + PageView | 第 21 章 |
| Day 16 | Forms 表单 + 校验 | 第 22 章 |

### 模块5：异步/网络/数据（书第 23-24/30 章 + 真实项目对接）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 17 | Future/async-await 系统化 + Dart 异步渐进 | 第 6 章（Dart） |
| Day 18 | HTTP + JSON（http 包/序列化） | 第 23-24 章 |
| Day 19 | FutureBuilder + 加载三态 | 第 20 章 |
| Day 20 | 本地持久化（SharedPreferences/文件/sqflite） | 第 30 章 |
| Day 21 | Repository 模式入门（项目数据层对接） | 补充⑥ch6 |

### 模块6：状态管理（书第 25-29 章 —— 深水主线）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 22 | 状态决策 + InheritedWidget（手写 .of） | 第 25/27 章 |
| Day 23 | Provider（结合在用项目对齐写法） | 补充⑥ch3-4 + ⭐官方 |
| Day 24 | Stream/BLoC 入门 | 第 29 章 + ⑥ch4 |
| Day 25 | 状态 5 方案对照复盘（口述选型） | 第 25-29 章 |
| Day 26 | **阶段小考 2**（Day 14-25） | — |

### 模块7：动画（主教材弱 → 书外补）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 27 | 隐式动画（Animated* 家族） | 补充⑧ch7 ③ch6 |
| Day 28 | 显式动画 AnimationController/Tween/Curves | 补充⑩③ch6 |
| Day 29 | Hero + 页面转场 + 综合动画练习 | 第 20 章 + ⑩ |

### 模块8：杂项 / 渲染原理（书第 19/31-34 章）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 30 | 杂项 Widget 大全 + mixin | 第 19/31 章 |
| Day 31 | 调试与性能工具链 | 第 32/34 章 |
| Day 32 | Keys/Element/变更检测 | 第 33 章 |
| Day 33 | 三棵树系统化（⑪计数器项目对照） | 补充⑪②ch1⑤ch2 |

### 模块9：测试 / 工程化 / 发布（收尾主线）
| Day | 内容 | 书对应 |
|-----|------|--------|
| Day 34 | 测试系统化（unit/widget/mockito） | 补充⑤ch16 ⑥ch11 |
| Day 35 | 主题/颜色系统（**清 Day2 ARGB 欠账**） | 补充⑤ch25 ⑧ch11 |
| Day 36 | 工程化入门（分层/DI 认知） | 补充⑥ch7-8 |
| Day 37 | 发布（Release/签名/APK） | 第 35 章 |
| Day 38 | **毕业综合项目**（独立从零交付） | 综合全部 |

> 主线后 📖 按需：GoRouter（⑥ch5⑪）、CustomPaint（⑧ch14⑤ch26）、原生集成（⑥ch10⑨ch9）、Firebase（⑩）、响应式（⑥ch2⑤ch22-23）、i18n（⑤ch24）、Riverpod（⭐官方）、源码（⑨ch4-5）、设备/地图（⑩）
>
> **学习者可读完整版**：`shared/study-plans/flutter_roadmap_full.md`（含 Day 粒度毕业条件与书目）；**全领域打勾图**：`shared/study-plans/flutter_skills_map.md`；**书章索引**：`shared/study-plans/books_knowledge_map.md`。三者 + 本文件用 Day 编号互相对齐，每推进一 Day 更新 progress.json 时同步回填。

---

## 时间估算总览（D 段主线）

| 节奏 | 每日投入 | 预计完成 |
|------|---------|---------|
| 🏃 密集型 | 2 小时/天 | 5-7 周 |
| 🚶 稳扎稳打 | 1 小时/天 | 2-3 个月 |

> **前置**：零基础者先过 B0-B12 基础营（zerobasis_track_plan.md，Dart 地基与工具链），D 段起点前移——「有编程基础直接开跑」的旧假设已废止（2026-09-27 定档：全课程三段 = 基础营 → 主线 → 贡献者段，课程权威见 flutter_roadmap_full.md）。
> 主线毕业 ≠ 全课程毕业：终点是贡献者段 C1-C10（真实仓库提 PR，标准见 contribution_standard.md）。
