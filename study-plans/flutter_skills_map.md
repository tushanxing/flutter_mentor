# 🗺️ Flutter 技能全景图（打勾对账表 · 书内 + 书外全覆盖）

> 目的：**让你能自己对账「学了什么、还剩什么、漏没漏」**，不靠导师口头保证。
> 状态图例：✅ 已学并通过验证 ｜ 🟡 学过但欠账/未复测 ｜ 🔵 学习中 ｜ ⬜ 主线计划 ｜ 📖 补充/进阶（入主线按需或项目用到再拉）
> 来源：①=主教材 Learn Google Flutter Fast（章号）②-⑪=补充书（见 books_knowledge_map.md 编号）＋ ⭐=书外必备（官方文档/实践）
> **学习定级**：主线深度 = L3 资深（2026-09-05 定级）；**全课程终点 = 贡献者段位**（2026-09-27 定档：能读懂源码、能跟人讲、能提 PR、能讲原理——真实仓库 PR 硬验收，见 contribution_standard.md）。深度规范见下节。
> 最后更新：2026-09-27（三段定档：基础营 B → 主线 D → 贡献者段 C）｜ 关联：books_knowledge_map.md（书章索引）、curriculum.md（D 段路线）、l3-output-standard.md（生成侧产出规范）、zerobasis_track_plan.md（B 段）、contribution_standard.md（C 段）

---

## 🎯 掌握深度规范（学透 = L3 资深 · 全课程强制）

> 学习者 2026-09-05 定级：「能独立写代码，能讲原理，**渲染机制我也要能讲通透**，要到资深的那种」。
> 本规范把「资深」拆成可教、可考的三级，防止「学过 ≠ 学会」；**每个学习日/练习按此验收**。

### 三级定义

| 级别 | 名称 | 验收标准（全部满足才算过） |
|------|------|---------------------------|
| L1 | 会用 | 独立写出可运行代码；知道有哪些 Widget/API 可选；练习跑通 |
| L2 | 通透 | L1 + **能讲原理**：为什么这样设计、组件/机制如何运转，能口述、能答追问，不被「背出来了」糊弄 |
| **L3** | **资深** | L2 + **渲染机制讲通透**（约束传递、三棵树协作、rebuild/重绘路径、为什么卡顿）+ **能读 SDK 源码/文档定位实现**（不猜，读 Flutter 框架源码验证）+ **能诊断**（布局溢出/性能掉帧/状态丢失能说出根因与修法）+ **能讲取舍**（何时用 A 不用 B，代价是什么） |

### 分层要求（不是 106 块全 L3）

| 类别 | 覆盖范围 | 目标 | 验收 |
|------|---------|------|------|
| 💎 **资深核心块** | 渲染原理 F 域全部、布局 B 域核心（约束/尺寸）、状态 C 域全部、异步/并发、Keys/Element、动画驱动 | **L3** | 每块按「💎 资深核心块清单」的验证动作考 |
| 🔧 常用功能块 | Dart 语法、UI 组件用法、导航、表单、持久化基础 | **L2** | 独立写 + 口述原理 |
| 📖 按需块 | 原生集成、Firebase、地图、发布上架、ML | 用到时 L2 | 不硬塞 |

> **铁律**：💎 核心块未达 L3 不算「学会」，宁可停住补课也不往下走（防「学过≠学会」）。

### L3 之上的独立段位：贡献者（生产者族 · 2026-09-27 定档）

L1-L3 是同一条「理解深度」轴；**贡献者不是第四个刻度，是另一条轴（生产者轴）**——L3 封顶的是知识「消费者」画像（能验证论断、能诊断、能讲透），提 PR 需要的是「作者」能力，L3 加多少层都长不出来：

| 维度 | L3 资深（消费者轴） | 贡献者（生产者轴） |
|------|--------------------|--------------------|
| 读源码的方向 | 从**结论**找证据（验证导师给的论断） | 从**现象**找根因（独立定位 bug 在哪个文件哪一行） |
| 读的边界 | `packages/flutter/lib/src/` 相关段落 | 整个仓库工程：monorepo 结构、CI、框架自身测试体系、代码规约、CLA |
| 产出 | 口述 + 探针复现 | 真实 PR：改动+测试+描述，接受 maintainer review 裁决并往返迭代 |
| 验收 | 导师（内部标准） | GitHub 社区（外部标准，不可作弊） |

> **段位关系**：主线毕业（D38）= L3 全过 → 解锁贡献者段（C1-C10）；**全课程毕业 = 贡献者段硬验收（真实 PR + review 往返 + 本地全量验证留痕）**，未提过 PR 不算毕业。细则见 `contribution_standard.md`。

> **生成侧配套（2026-09-12 起）**：学习包（笔记/练习）的**产出自检单**见同目录 `l3-output-standard.md`——**验收看本规范，生成看产出规范**，两者互为表里；生成未过自检单 = 不合格返工。

---

## 🧭 七维能力对账（2026-09-27 补挂 · 全课程定期照表自查）

> 「学会一门语言/框架」≠ 深度拉满。完整能力 = 七个面，**缺一个就是瘸腿专家**。本表是课程地图之外的能力地图——每过一个节点考核，照此表对账一次，🔴 项必须排进并行轨或后续 Day。

| # | 维度 | 判据 | 本体系覆盖 | 状态 |
|---|------|------|-----------|------|
| 1 | 语法与 API | 拿到需求直接写，不频繁查 | B 段全给 + D 段加深 | ✅ 满配 |
| 2 | 领域能力 | 用它干这行的正事（Flutter=UI/布局/状态） | D1-D33（11 本书） | ✅ 满配 |
| 3 | 工程化 | 别人敢接手：架构/测试/CI/发布/规约 | D34-37 + C6-C7 | ✅ 满配 |
| 4 | 原理 | 讲清为什么、坏了推到根因 | L3 源码级 + C 段仓库工程 | ✅ 顶配 |
| 5 | 实战量 | **多个**从 0 到 1 再到迭代、被真实需求锤过 | 原仅 D38 一个 | 🔴→已补：**节点小产品**（每节点 1 个，见 roadmap 并行轨）+ D38 迭代二段 |
| 6 | 生态生存 | 版本洪流里活着：升级/breaking change/选包/读英文 issue | 原零覆盖（实测 grep） | 🔴→已补：**生态巡检**（周 changelog）+ C2 迁移实操 + Q 域 2 块 |
| 7 | 元能力 | 跨语言可迁移：算法/数据结构、**评审别人**、教别人 | 原零覆盖（只被评审，无算法） | 🔴→已补：**算法晨练** + C8 模拟评审前置 + public-blog 纳入考核（Q 域） |

> **一句话**：B/D/C 三段把 1-4 维推到顶，5-7 维由「并行训练轨」承担（见 flutter_roadmap_full.md 末章 + 本图 Q 域）。七维全绿 = 真学会。

---

## A. Dart 语言层（贯穿全程，不是一次性学完）

> **三段路径**：B0-B12 基础营首学（零基础正典 ⑦ch3，见 zerobasis_track_plan.md）→ D 段随用随深（①ch4-6 查漏 + 主线伴读）→ C 段读仓库源码时代入工程口径。下表「计划/进度」记 D 段动作。

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 变量/类型/var-final-const | ⬜ | Day 2/4 | ①ch5 ⑦ch3 ②ch2 | 说清 final 与 const 区别 |
| 字符串/插值 | ⬜ | Day 5 | ①ch5 ②ch2 | 能解释插值语法 |
| 函数/方法/匿名函数/箭头 | ⬜ | Day 4（渐进） | ①ch5 ⑦ch3 | 能写返回 Widget 的函数 |
| 集合 List/Map/Set | ⬜ | Dart 渐进待排 | ①ch6 ②ch2 | 遍历/增删查改 |
| 类/OOP/构造器 | ⬜ | 渐进待排（） | ①ch5-6 ②ch4 | 构造器参数三种写法 |
| 集合操作 map/filter/where | ⬜ | Dart 渐进 | ⑩ Dart 群 ②ch4 | 链式操作 |
| 空安全 ?/! /late | ⬜ | 渐进 | ②ch2 ⑩ | 说清 ? 和 ! 语义 |
| Future/async-await | ⬜ | Day 18 前后主线 | ①ch6 ⑦ch8 | 能解释事件循环 |
| Stream/StreamBuilder | ⬜ | Day 状态管理 | ①ch20/29 ⑩ | 能写 stream 收发 |
| 异常处理 try-catch | ⬜ | 渐进 | ①ch6 | 何时抛何时接 |
| mixin | ⬜ | Day 状态后 | ①ch31 ②ch4 | 与继承/接口区别 |
| 泛型 | ⬜ | 渐进 | ②ch4 | 能写泛型类 |
| 枚举/扩展方法/Records/Patterns | ⬜ | 渐进+Modern Dart | ⑩ ⑧ch11 | 认识 modern Dart 特性 |
| isolate/并发 | 📖 | 深水区 | ⑥ch9 ⑤ch9 ②ch4 | 何时用 isolate |
| 运算符重载/级联 | ⬜ | 渐进 | ①ch6 | 认识即可 |

## B. UI 组件与布局（当前主线 · 书 ch15-17）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| runApp/MaterialApp/Scaffold/AppBar | ⬜ | Day 1（mastery 8） | ①ch9 | 三层结构讲清 |
| Container/Padding/SizedBox/Center | ⬜ | Day 2（mastery 9） | ①ch17 | 约束/父子尺寸关系 |
| Card/BoxDecoration/EdgeInsets | ⬜ | Day 2-3 | ①ch17 | 圆角/阴影/内边距 |
| Expanded/Flexible | ⬜ | Day 3（mastery 8） | ①ch17 | flex 分配规则 |
| SafeArea/SingleChildScrollView | ⬜ | Day 3 | ①ch17 | 何时需要 SafeArea |
| GestureDetector 命中机制 | ⬜ | Day 4 | ①ch17 | 无 child/有 child 行为 |
| Stack/Positioned | ⬜ | Day 4（角标三件套） | ①ch17 | Positioned 是坐标指令 |
| Text 样式 + TextSpan 富文本 | ⬜ | Day 5 | ①ch15 ⑧ch2 | 富文本混排 |
| Image（fit/网络图/FadeInImage） | ⬜ | Day 6（mastery 8） | ①ch15 ⑧ch2 | BoxFit 三种实测区别 |
| Icon | ⬜ | Day 6 顺带 | ①ch15 | 大小/颜色控制 |
| Buttons 全家桶 | ⬜ | Day 7 | ①ch15 ⑧ch3 | 各按钮语义 + 禁用态 |
| Column/Row/Flex 主轴交叉轴 | ⬜ | Day 8 | ①ch16 ⑨ch6 | mainAxisAlignment 全参数 |
| ListView/ListTile/GridView | ⬜ | Day 9 | ①ch16/19 ⑨ch7 | builder 懒加载原理 |
| 其他杂项（Checkbox/Switch/Dialog…） | ⬜ | Day 后期 | ①ch19 | 查字典即可 ⑧附录A |
| 主题 Theme/ColorScheme | ⬜ | 主题专题 | ⑤ch25 ⑧ch11 | ARGB/颜色表示法在此讲透 |
| 组件属性深挖 | ⬜ | 随时 | ⑧附录A 字典 | 学新组件查它 |

## C. 状态管理（书 ch14/25-29 · 全库最深的主线）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| StatefulWidget 两 Class 结构 | ⬜ | Day 10 | ①ch14 | 为什么两 Class |
| setState/生命周期 | ⬜ | Day 10 | ①ch14 ⑨ch8 | initState/dispose 时机 |
| 状态提升/状态放哪决策 | ⬜ | Day 10-11 | ①ch25 ⑥ch3 | 临时 vs App 状态 |
| InheritedWidget/.of 模式 | ⬜ | Day 主线 | ①ch27 ⑥ch3 ⑪Todo | 原理 + 写一个 |
| Provider（生态标准） | ⬜ | 主线（） | ⑥ch3-4 ⑪Todo | 主线覆盖 |
| ValueNotifier/ChangeNotifier | ⬜ | 主线 | ⑩ | 通知机制 |
| BLoC/cubit/Stream | ⬜ | 主线 | ①ch29 ⑥ch4 | 事件→状态单向流 |
| Riverpod | 📖 | 进阶可选 | ⭐官方/社区 | Provider 之后对比学 |
| MVVM/MVI/Segmented | 📖 | 架构深水区 | ⑥ch4 | 选型能力 |

## D. 导航 / 脚手架 / 表单（书 ch18/21-22）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| AppBar 进阶/NavigationBar | ⬜ | Day 11 | ①ch18 | 底部导航切换页面 |
| Drawer/EndDrawer | ⬜ | Day 12 | ①ch18 | 抽屉导航 |
| TabBar/TabBarView | ⬜ | Day 12 | ①ch18 | 联动控制器 |
| Navigator push/pop 传值 | ⬜ | Day 13 | ①ch21 ③ch3 | 页面间传值返回 |
| 命名路由/路由生成器 | ⬜ | Day 13 | ①ch21 | 集中管理路由 |
| Navigator 2.0/GoRouter | 📖 | 进阶（按需） | ⑥ch5 ⑪HackerNews | 声明式路由 |
| PageView | ⬜ | Day 13 顺带 | ①ch21 | 滑动页 |
| Form/TextFormField/校验 | ⬜ | Day 14 | ①ch22 ⑪联系人 | 校验+提交流程 |
| BottomSheet/SnackBar/Dialog | ⬜ | 部分 Day 4 用过 | ①ch19 | 提交通知反馈 |

## E. 数据：网络 / JSON / 持久化（书 ch23-24/30 · 项目实战实战区）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| HTTP 概念（方法/状态码） | ⬜ | Day 15 | ①ch23 | GET/POST 语义 |
| http 包请求/错误处理 | ⬜ | Day 15 | ①ch24 ⑩ | 异步请求 + 异常 |
| JSON 序列化/反序列化 | ⬜ | Day 15-16 | ①ch24 ⑩ | fromJson/toJson 手写 |
| FutureBuilder 加载态 | ⬜ | Day 16 | ①ch20 | 三态 UI |
| SharedPreferences | ⬜ | Day 16 | ①ch30 | 轻量 KV |
| 文件存储 + path_provider | ⬜ | Day 17 | ①ch30 ⑩ | 读写文件 |
| sqflite（） | ⬜ | Day 17 系统化 | ①ch30 | 补原理 |
| 其他存储（Hive/Isar/secure） | 📖 | 按需 | ⑥ch6 ⑩ | 选型认知 |
| Repository 模式/缓存/离线 | 📖 | 架构深水区 | ⑥ch6 | 重构可选 |

## F. 渲染原理（「学透」区别于「会用」的分水岭）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 三棵树 Widget/Element/RenderObject | ⬜ | Day 33 书主线+⑪早期 | ①ch33 ⑪计数器 ⑨ch5 | 为什么三层 |
| 约束→尺寸→位置布局流程 | ⬜ | 布局期已感性地用 | ⑥ch2 ⑨ch6 | 父给约束子报尺寸 |
| BoxConstraints 紧/松约束 | ⬜ | Day 2-3 首遇（Stack 宽松） | ⑥ch2 | Day4 首遇宽松约束 |
| 变更检测/Element 复用 | ⬜ | 渲染专题 | ①ch33 | 为什么改一处只 rebuild 局部 |
| Keys/GlobalKey | ⬜ | 渲染专题 | ①ch33 ⑤ch2 | 丢状态问题 |
| 生命周期（Widget/App/Render） | ⬜ | Day 10 + 专题 | ①ch14 ⑤ch2 ⑨ch4 | 全生命周期讲清 |
| 启动流程/帧渲染管线 | 📖 | 源码深水区 | ⑨ch4-5 | 选读 |

## G. 动画（主教材最弱 · 必须书外补）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 隐式动画 AnimatedContainer 等 | ⬜ | Day 19 | ⑧ch7 ③ch6 | 声明式动画直觉 |
| AnimationController/Animation | ⬜ | Day 19-20 | ⑩ ③ch6 | ticker 驱动原理 |
| Curves/Tween | ⬜ | Day 20 | ⑩ | 插值器 |
| Hero/页面转场 | ⬜ | Day 20 | ⑩ ①ch20 | 共享元素 |
| AnimatedBuilder/显式动画 | ⬜ | Day 20 | ①ch20 | 局部重建 |
| 交互动画/Stagger | 📖 | 进阶 | ⑧ch12 | 组合动画 |

## H. 自定义绘制与高级 UI

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| CustomPaint/CustomPainter | 📖 | 阶段 3（自定义绘制场景） | ⑩ Layout ⑧ch14 ⑤ch26 | 能画自定义图形 |
| Canvas 绘图 API | 📖 | 阶段 3 | 同上 | 画路径/文字 |
| 自定义 Widget 组合 | ⬜ | 随 Day 深化 | ③ch7 ⑦ch7 | 拆小组件复用 |
| Shader/特效 | 📖 | 极深水区 | ⑤ch26 | 认识即可 |

## I. 原生集成与平台

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| Platform Channel 原理 | 📖 | 阶段 3 | ⑥ch10 ⑨ch9 | MethodChannel 流程 |
| MethodChannel 手写 | 📖 | 阶段 3 | ⑥ch10 | 双端通信 |
| pigeon 类型安全 | 📖 | 进阶 | ⑥ch10 ⑤ch3 | 了解 |
| 插件开发/平台 UI | 📖 | 按需 | ④ch8 ⑪设置 App | Material vs Cupertino |

## J. 测试（「扎实」的硬指标）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 单元测试 | ⬜ | Day 21（此前探针训练铺垫） | ⑤ch16 ⑥ch11 | test 组测逻辑 |
| Widget 测试 | ⬜ | 已实践（探针/批改渲染） | ⑤ch16 ⑥ch11 | pumpWidget 断言 |
| 集成测试 | ⬜ | 阶段 2 | ⑥ch11 | 全流程跑 |
| mockito/打桩 | ⬜ | 阶段 2 | ⑥ch11 | 隔离依赖 |
| Golden 测试 | 📖 | 进阶 | ⑥ch11 | 视觉回归 |

## K. 调试与性能

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| debugPrint/断言/断点 | ⬜ | 贯穿日常 | ①ch32 | 三分类错误法（Day3 起练） |
| 性能 Overlay/DevTools | ⬜ | 阶段 2 | ①ch32 ⑥ch12 | 看帧率 |
| const 优化/避免重建 | ⬜ | Day 34 书+日常 | ①ch34 ⑥ch1 | const 为前置已练构造 |
| 长列表性能 | 📖 | 进阶 | ⑥ch1 | builder 原理 |
| RepaintBoundary | 📖 | 进阶 | ⑥ch1 | 局部重绘 |
| 包体积/启动优化 | 📖 | 发布前 | ⑤ | 认知 |

## L. 工程化 / 架构（工程化「专业级」）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 分层架构 | 📖 | 深度重构时 | ⑥ch8 ⑤ch6-8 | 分层理由 |
| Repository/DI/get_it | 📖 | 重构可选 | ⑥ch6-7 | 依赖注入 |
| pubspec/依赖管理 | ⬜ | Day 10 书主线 | ①ch10 | 会加包 |
| lint/analysis_options | ⬜ | 日常 analyze | ⑥ch12 ⑤ch13 | 会读警告 |
| 环境 Flavor/多环境 | 📖 | 发布前 | ⑤ch17 | 认知 |
| 安全/隐私 | 📖 | 按需 | ⑤ch18-20 | 认知 |

## M. 平台适配 / 多端（日历类应用不是纯手机端概念）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| MediaQuery/尺寸适配 | ⬜ | Day 8 布局期 | ⑥ch2 | 逻辑像素（Day2 首遇） |
| 响应式布局 | 📖 | 阶段 3 | ⑥ch2 ⑤ch22-23 ⑪ | 自适应 |
| 无障碍/字体缩放 | 📖 | 阶段 3 | ⑥ch2 ⑤ch21 | 认知 |
| i18n 国际化 | 📖 | 按需 | ⑤ch24 ⑪ | 多语言场景 |

## N. 生态服务（实战按需）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 第三方包使用 | ⬜ | Day 10 起 | ①ch10 ⑩ | 以 table_calendar 为例 |
| Firebase（认证/Firestore/FCM） | 📖 | 进阶选学 | ⑩ Firebase 群 | 认知 |
| 地图/定位 | 📖 | 按需 | ⑩ | 认知 |
| 设备能力（相机/传感器） | 📖 | 按需 | ⑩ Device 群 | 认知 |

## O. 发布与交付

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| Release/Profile 模式 | ⬜ | 三种构建模式（②ch1） | ①ch35 | 区别 |
| Android 签名/APK/AAB | ⬜ | 发布前 | ①ch35 | 发布前需要 |
| 上架流程（Play/App Store） | 📖 | 需要时 | ⑩ Distributing | 认知 |
| macOS/桌面跑 | ⬜ | macOS 桌面运行 | ⑩ Web&Desktop | — |

## P. 开源贡献（贡献者段 · C1-C10 · 毕业硬指标）

| 知识块 | 状态 | 计划/进度 | 来源 | 学透标准 |
|--------|------|----------|------|---------|
| 仓库地图（monorepo 结构/bin internal/dev bots） | ⬜ | C1 | 官方 contributor docs + 仓库实勘 | 画顶层目录职责图并口述 |
| 版本与发布机制（分支模型/engine 锁版） | ⬜ | C2 | 官方 release 文档 + bin/internal 实读 | 口述「改一行何时进 stable」 |
| issue 侦察与分诊 | ⬜ | C3 | GitHub label 实操 | 双仓各选 1 个可修候选 + 侦察笔记 |
| 复现与最小化（先让测试变红） | ⬜ | C4 | 框架测试格式实操 | 复现测试红且解释每层 |
| 根因定位方法论（断点/dump/bisect） | ⬜ | C5 | devtools + git bisect 实操 | 定位链笔记全程无「猜」 |
| 仓库测试体系（含 golden） | ⬜ | C6 | ⑤ch16 + 仓库 test/ 实读 | 新增测试改动前后红绿正确 |
| 提交规范与 PR 工程（CLA/模板/commit） | ⬜ | C7 | 官方 PR checklist | packages 首 PR 提交 + CI 首轮 |
| review 往返迭代 | ⬜ | C8 | 真实 PR 实操 | ≥1 轮往返记录归档 |
| 框架仓 PR 全流程 | ⬜ | C9 | 真实 PR 实操 | 框架仓 PR 提出且往返 ≥1 |
| 贡献复盘与答辩 | ⬜ | C10 | — | 贡献答辩通过 = 全课程毕业 |

## Q. 七维补位（并行训练轨 · 2026-09-27 诊断「实战量/生态生存/元能力」三缺后设立）

> 前三维（实战量/生态生存/元能力）不占 B/D/C 主线学时，走**并行轨**；每块标了触发时机与硬判据，节点考核照此对账。

| 知识块 | 状态 | 触发时机 | 来源 | 硬判据 |
|--------|------|----------|------|---------|
| 算法/数据结构晨练（Dart 写） | ⬜ | 每日 15-20min，B 段起持续 | 自选题库（数组/字符串/哈希/树/排序） | 每周节点考 1 道「没见过的题」当场写；季度一次限时 3 题 |
| 节点小产品（实战量） | ⬜ | 每个 7 日节点 1 个，D 段起 | 课程外自拟需求（如倒计时/记账页/天气卡） | 从 0 到 1 独立跑通 + 一句话讲清用了哪些已学块；不许抄模板 |
| D38 项目迭代二段 | ⬜ | D38 交付后 2 周 | 自己的毕业项目 | 加 1 个新需求 + 修 2 个自己项目里挖出的真 bug（体验「维护比新建难」） |
| 生态巡检（breaking change 跟踪） | ⬜ | 每周 15min（周考核对项） | flutter.dev release notes + 主用包 changelog | 能说出「上个大版本哪个变更会影响我的项目」并实际升级演练一次/学期 |
| 升级迁移实操 | ⬜ | C2 当日 | 官方 migration 指南（英文原文） | 拿一个跨 2 个 breaking 版本的迁移清单实际跑通一次 |
| 英文文档/issue 阅读 | ⬜ | C3 起随用随练 | GitHub issue 原文 + API doc 原文 | 读 1 条真实 issue 线程，向导师复述「报告者主张什么、维护者为何关」 |
| 模拟评审（评审别人代码） | ⬜ | C8 前置 | 3 个真实 open PR + 学员代码互卷（如有同窗）/往期 own 代码 | 书面评审意见 + 对照 maintainer 实际结论自评命中率 |
| 公开输出（教 = 最高维） | ⬜ | 每周 1 篇，D 段起 | public-blog 线（已存在，纳入考核） | 脱敏检查 0 问题后发布；被他人提问时答不出 = 该篇知识标记回炉 |

---

## 💎 资深核心块清单（L3 必通 · 每块的渲染机制验证动作）

> 用法：学完对应 Day，导师按此表逐条口述/实测验收，**全部能讲透才算该块 ✅ 通过**。
> 每块给出「必须能讲通的渲染机制 + 验证问题」——答不上来 = 未达 L3，安排补课。

| # | 核心块 | 对应 Day | 渲染机制必须讲透（L3 验证动作） |
|---|--------|---------|-------------------------------|
| 1 | runApp/MaterialApp/Scaffold | D1 | runApp 之后发生了什么？Widget→Element→RenderObject 首帧如何建立？Scaffold 为什么能撑满屏？ |
| 2 | Container/Padding/SizedBox/Center | D2 | 每个是「组合」还是「真实 RenderObject」？父约束如何传给子？无 width/height 时尺寸怎么定？ |
| 3 | 约束传递模型（BoxConstraints） | D2-3 | 「父给约束→子报尺寸→父定位置」三步走，画图讲；tight/loose 约束区别；Stack 为什么给宽松约束？ |
| 4 | Expanded/Flexible/Flex | D3 | RenderFlex 布局算法：主轴剩余空间怎么分？flex 系数与 fit 的关系？为什么 Expanded 报错信息说「RenderFlex overflowed」？ |
| 5 | SafeArea/SingleChildScrollView | D3 | SafeArea 读的是谁（MediaQuery.padding）？SCSV 内部 RenderViewport 如何工作？为什么不能和 Expanded 直接共存？ |
| 6 | GestureDetector 命中测试 | D4 | hitTest 从哪开始、如何命中 RenderProxyBox？无 child vs 有 child 的 behavior 差异？竞技场（arena）如何判定手势赢家？ |
| 7 | Stack/Positioned | D4 | Stack 的 fit/alignment 默认值；Positioned 是 ParentDataWidget——它的数据如何写进 RenderStack 的 ParentData？ |
| 8 | Text/TextSpan | D5 | Text 的 layout 依赖什么（TextPainter）？富文本混排时 RenderParagraph 如何切行？ |
| 9 | Image/BoxFit | D6 | Image 加载管线：ImageProvider→resolve→缓存；BoxFit 各值在 paint 时如何算绘制矩形？fit:cover 为什么裁剪？ |
| 10 | Button 体系 | D7 | Material 按钮的 InkWell 水波纹在哪个层？按钮 disabled 状态怎么影响 hitTest？ |
| 11 | Row/Column/主轴交叉轴 | D8 | 同 RenderFlex；mainAxisAlignment 各值如何算 offset？crossAxisAlignment.stretch 如何撑满交叉轴？ |
| 12 | ListView/GridView 懒加载 | D9 | RenderViewport + Sliver 协议：为什么 builder 只 build 可见项？cacheExtent 是什么？ListView 为什么不能嵌无限高 Column？ |
| 13 | StatefulWidget/生命周期 | D10 | 为什么必须两 Class？Element 如何复用 State（didUpdateWidget）？setState→markNeedsBuild→buildScope 完整链路？dispose 时机与坑？ |
| 14 | InheritedWidget/.of | D22 | dependOnInheritedWidgetOfExactType 如何建立依赖？为什么祖先 rebuild 只重建依赖它的子树？ |
| 15 | Provider/ChangeNotifier | D23 | Provider 底层就是 InheritedWidget+Listenable；notifyListeners→哪些消费者 rebuild？为什么 context.watch 和 read 有别？ |
| 16 | Stream/BLoC | D24 | Stream 事件循环里怎么调度？StreamBuilder 内部如何订阅并 setState？BLoC 为什么能解耦 UI 与业务？ |
| 17 | Future/async-await/事件循环 | D17 | Dart 事件循环：microtask vs event queue 顺序？Future 回调何时进哪个队列？为什么 UI 不卡？ |
| 18 | HTTP/JSON 序列化 | D18 | 网络请求在哪个 isolate/线程？JSON 大列表为什么卡 UI？（铺垫 isolate） |
| 19 | 三棵树（Widget/Element/RO） | D33 | 三棵树各存什么、为何三层？Element 复用/更新 diff 规则？GlobalKey 如何跨树搬 State？ |
| 20 | 变更检测/rebuild | D32 | 什么触发 rebuild？child widget 重建为何不一定重绘（RepaintBoundary）？const 优化到底省了什么？ |
| 21 | Keys/GlobalKey | D32 | 无 Key 时列表元素为何错位？ValueKey/UniqueKey/GlobalKey 各自适用？读 Element.updateChild 源码讲清 |
| 22 | 隐式动画 | D27 | AnimatedContainer 内部是什么（ImplicitlyAnimatedWidget→TweenAnimationBuilder）？动画期间 rebuild 几次？ |
| 23 | AnimationController/Ticker | D28 | Ticker 由谁驱动（vsync→SchedulerBinding）？Controller 与 vsync 的关系？为什么 dispose 必须调？ |
| 24 | Theme/ColorScheme | D35 | Theme 靠什么下传（InheritedWidget！）？ColorScheme.fromSeed 色板如何生成？ |
| 25 | 性能：const/RepaintBoundary/长列表 | D31 | 掉帧的根因链：build→layout→paint 哪步慢？RepaintBoundary 隔离什么？ListView.builder vs 普通 ListView 差在哪？ |
| 26 | 布局诊断（overflow/无限约束） | 贯穿 | 报错「RenderFlex overflowed / infinite size」时，不看报错也能推出哪个约束环节出问题；能教别人 |

> **验收方式**：每题 = 先口述（讲机制）→ 导师追问 2 层（为什么/源码在哪行）→ 关键机制 flutter test 探针实测复现。三项过才算 L3。

---

## 📊 总览：你现在的位置（脚本实测统计 · 改表格后必须重跑 tools/flutter_skills_map_stats.py 回填，勿手改）

| 域 | 已统计知识块 | ✅ 已学 | 🟡 欠账 | 🔵 学习中 | ⬜ 主线计划 | 📖 补充/进阶 |
|----|-------|---|---|---|---|---|
| A Dart | 15 | 0 | 0 | 0 | 14 | 1 |
| B UI/布局 | 16 | 0 | 0 | 0 | 16 | 0 |
| C 状态 | 8 | 0 | 0 | 0 | 6 | 2 |
| D 导航/表单 | 9 | 0 | 0 | 0 | 8 | 1 |
| E 数据 | 8 | 0 | 0 | 0 | 6 | 2 |
| F 渲染原理 | 7 | 0 | 0 | 0 | 6 | 1 |
| G 动画 | 6 | 0 | 0 | 0 | 5 | 1 |
| H 绘制 | 4 | 0 | 0 | 0 | 1 | 3 |
| I 原生 | 4 | 0 | 0 | 0 | 0 | 4 |
| J 测试 | 5 | 0 | 0 | 0 | 4 | 1 |
| K 调试性能 | 6 | 0 | 0 | 0 | 3 | 3 |
| L 工程化 | 6 | 0 | 0 | 0 | 2 | 4 |
| M 平台 | 4 | 0 | 0 | 0 | 1 | 3 |
| N 生态 | 4 | 0 | 0 | 0 | 1 | 3 |
| O 发布 | 4 | 0 | 0 | 0 | 3 | 1 |
| **P 开源贡献** | **10** | **0** | **0** | **0** | **10** | **0** |
| **Q 七维补位** | **8** | **0** | **0** | **0** | **8** | **0** |
| **合计** | **124** | **0（0%）** | **0（0%）** | **0（0%）** | **94（76%）** | **30（24%）** |

> 注：本表由 `tools/flutter_skills_map_stats.py` 从上方各域表格逐行统计。**每次更新全景图后重跑脚本，勿手改总数**（脚本域匹配范围 `[A-Q]`，新增域须落在 A-Q 字母内）。
> **读法**：主线 ⬜ 是课程会排给你的；📖 是「按需拉入」的部分——不都要现在学。**P 域 10 块 + Q 域前两块（算法晨练、节点小产品）例外：那是毕业硬指标/每周固定动作，不是按需。**

---

## ⚠️ 诚实说明（本图边界）

1. **✅ ≠ 全知**：✅ 表示「学过并通过了当时的验证」，深度分（mastery 7-9）在 progress.json 可查。
2. **主线顺序以 curriculum.md 为准**：本图是「全图」，curriculum 是「走路顺序」，两者用 Day 编号互相对齐。
3. **📖 不是必学**：标 📖 的是「学透/专业级」或「工作按需」——想全覆盖就按计划走，想快速交付就只走主线 ⬜ + 必要的 📖。
4. **错误率监测**：薄弱点记录在 progress.json weak_points，覆盖本图对应块时自动回填。

---

## 🔧 统计脚本（更新本图后重跑，勿手改总数）

```python
#!/usr/bin/env python3
# 用法: python3 flutter_skills_map_stats.py flutter_skills_map.md
# 从各域表格逐行统计状态符号，输出总览表数字。
import re, sys

text = open(sys.argv[1], encoding="utf-8").read()
sections = re.split(r'^## ', text, flags=re.M)
domain_stats = {}
for sec in sections:
    title_line = sec.split('\n', 1)[0].strip()
    m = re.match(r'^([A-Q])\.\s', title_line)
    if not m:
        continue
    dom = m.group(1)
    rows, cnt = 0, {"✅": 0, "🟡": 0, "🔵": 0, "⬜": 0, "📖": 0}
    for line in sec.split('\n'):
        line = line.strip()
        if not line.startswith('|') or re.match(r'^\|[-: ]+\|', line):
            continue
        cells = line.split('|')
        if len(cells) < 4 or '状态' in cells[1] or '知识块' in cells[1]:
            continue
        rows += 1
        for sym in cnt:
            if sym in cells[2]:
                cnt[sym] += 1
    if rows:
        domain_stats[dom] = (rows, cnt)

tr = 0; tc = {k: 0 for k in ["✅","🟡","🔵","⬜","📖"]}
for d in sorted(domain_stats):
    r, c = domain_stats[d]; tr += r
    for k in tc: tc[k] += c[k]
print(f"合计 {tr} 行  ✅{tc['✅']}  🟡{tc['🟡']}  🔵{tc['🔵']}  ⬜{tc['⬜']}  📖{tc['📖']}")
print(f"占比  ✅{tc['✅']/tr*100:.0f}%  🟡{tc['🟡']/tr*100:.0f}%  🔵{tc['🔵']/tr*100:.0f}%  ⬜{tc['⬜']/tr*100:.0f}%  📖{tc['📖']/tr*100:.0f}%")
```
