# 📚 书库知识块映射（11 本书 · 章节级 · 实测提取）

> 目的：**把 11 本书的真实目录提取出来，按「Flutter 知识体系」而非「单本书边界」组织**，让每块知识都能定位到「哪本书哪章」。
> 提取方式：2026-09-05 用脚本实测读取各 epub/pdf/azw3 目录（非凭印象），中文注释保留原书用词。
> 关联文件：`books_resource_map.md`（书目角色）、`flutter_skills_map.md`（技能全景打勾图）、`curriculum.md`（D 段主线 Day 路线）、`zerobasis_track_plan.md`（**B 段基础营**：零基础 Dart+工具链地基，正典教材 ⑦ch3）、`contribution_standard.md`（**C 段贡献者**：真实仓库提 PR 毕业标准）、`flutter_roadmap_full.md`（三段总路线）
> ⚠️ 本文件是「原料索引」中的**第 ③ 路（讲法索引）**：学某主题时来这里查哪本书哪章，取「怎么讲、按什么顺序、学员容易在哪错」；它不是学习顺序本身，也**不作为机制或代码依据**——事实由 ① 本机 SDK（`shared/tools/sdk_symbol.py`，给 `文件:行号` 与报错原文）和 ② 官方文档（`viking://user/flutter_mentor/resources/flutter-docs/`）确定。

---

## 一、书目速查（编号 = 全库统一编号）

| # | 书 | 格式 | 章节数 | 角色一句话 |
|---|----|------|--------|-----------|
| ① | Learn Google Flutter Fast: 65 Example Apps（Clow） | epub | 36 章（主题式） | 学习路径主干 |
| ② | Flutter for Beginners 4th（Bailey/Biessek） | epub | 7+ 章（Early Access） | 讲透原理 |
| ③ | Flutter Essence（Bisette） | epub | 9 章 + 5 个 cheat sheet | 速查/复习卡 |
| ④ | Mastering Flutter & Dart（Parvin） | epub | 15 章 | 广度手册/全貌 |
| ⑤ | Flutter Engineering（Hajian） | pdf | 26 章 | 软件工程/专业级 |
| ⑥ | Flutter Design Patterns（Orlova） | pdf | 12 章 | 架构/状态管理深水区 |
| ⑦ | 从零基础到精通 Flutter（陈政） | epub | 14 章 | 中文纵贯线 |
| ⑧ | Flutter 组件详解与实战（王浩然） | epub | 15 章 + 附录A速查 | Widget 字典 |
| ⑨ | Flutter 内核源码剖析（赵裕） | epub | 11 章 | 源码级原理 |
| ⑩ | Flutter Cookbook 2nd（Alessandria） | epub | 20 大 recipe 群 | 菜谱式实战 |
| ⑪ | Cross-Platform UIs with Flutter（Edge/Miola） | epub | 6 个项目 | 项目实战/进阶 |

---

## 二、① 主教材完整 36 章（真实目录提取 · 修正版）

> ⚠️ **2026-09-05 实测修正**：此前 curriculum.md 写「36 章从 ch9 开始」，实际书有完整 ch1-36，其中 ch1-8 是背景/Dart/安装。**2026-09-27 定档**：Dart 地基首学由 B 段基础营承担（正典 ⑦ch3，见 zerobasis_track_plan.md），① 的 ch4-6 为复习式讲法（拿其他语言对比），B 段不使用、D 段仅作语法渐进查缺补漏依据。

| 章 | 标题 | 内容要点 | 主教材中的 Exercise/Example |
|----|------|---------|---------------------------|
| 1-2 | Table of Contents / Welcome | 前言、示例命名约定 | — |
| 3 | The Big Picture | 跨平台开发史、RN/Flutter 对比 | — |
| 4 | Introduction to Dart | Dart 平台、SDK、CLI | — |
| 5 | Basic Dart | 类型、字符串、OOP 基础、参数、级联 | — |
| 6 | More Advanced Dart | 运算符重载、反射、mixin、集合、断言、异常、Future/async | — |
| 7 | Introduction to Flutter | Flutter 架构（Engine/Foundation） | — |
| 8 | Installing Flutter | SDK/编辑器/模拟器安装 | — |
| 9 | Your First App | 运行第一个 App、热重载 | ⬜ Day 1 |
| 10 | Dependencies & Packages | pubspec、第三方包、发布自己的包 | ⬜ |
| 11 | Default Flutter Application Project | 项目文件夹结构、main.dart | ⬜ Day 1 |
| 12 | Introduction to Widgets | Widget 概念、Material/Cupertino、build/BuildContext | ⬜ Day 1-2 |
| 13 | Stateless Widgets | 无状态组件、build 执行时机、生命周期 | ⬜ Day 1 |
| 14 | Stateful Widgets | 两 Class 结构、setState、生命周期 | ⬜ Day 10 |
| 15 | Basic Material Widgets | Text/Image/Icon/Buttons | ⬜ Day 5-7 |
| 16 | Multi-Child Layout Widgets | Column/Row/Flex/ListView/ListTile/Stack | ⬜ Day 8-9 |
| 17 | Single-Child Layout Widgets | Padding/Container/Card/Expanded/Flexible/Center/GestureDetector/Positioned/SafeArea/SingleChildScrollView | ⬜ Day 2-4 |
| 18 | App Scaffolding Widgets | MaterialApp/Navigator/Theme/Scaffold/AppBar/BottomNavigationBar/Drawer/BottomSheet | ⬜ Day 11-12 |
| 19 | Other Widgets | Checkbox/Dialog/Dropdown/ExpansionPanel/GridView/PopupMenu/Radio/SnackBar/Spacer/Switch/TabBar/Table | ⬜ |
| 20 | Builders | AnimatedBuilder/FutureBuilder/ListView.builder/StreamBuilder/PageRouteBuilder… | ⬜ |
| 21 | Routing & Navigation | Navigator 栈、命名路由、带参路由、PageView | ⬜ |
| 22 | Forms | Form/FormState/校验/TextFormField/InputDecorator | ⬜ |
| 23 | HTTP, APIs, REST & JSON | HTTP 协议、REST、JSON 概念 | ⬜ |
| 24 | Flutter with HTTP/API/REST/JSON | JSON 序列化（手写+生成）、http 包 | ⬜ |
| 25 | State（总论） | 状态种类、存放位置决策、5 种方法 | ⬜ |
| 26 | State & StatefulWidget | setState 方案 | ⬜ |
| 27 | State & InheritedWidget | InheritedWidget 方案 | ⬜ |
| 28 | State & ScopedModel | ScopedModel 包方案 | ⬜ |
| 29 | State & BLoC w/Streams | BLoC + RxDart 方案 | ⬜ |
| 30 | Local Persistence | SQLite/sqflite、文件+path_provider、SharedPreferences | ⬜ |
| 31 | Mixins | mixin 语法（含 code generators） | ⬜ |
| 32 | Debugging & Performance Profiling | debugPrint/断言/Service Extensions/Observatory | ⬜ |
| 33 | Change Detection, Keys & Rendering | Widget/Element/RenderObject、Keys、GlobalKey | ⬜ |
| 34 | Other Performance | HTTP、单线程、const | ⬜ |
| 35 | Publishing Your App | Android/iOS 签名、发布 | ⬜ |
| 36 | Flutter Resources | 官方资源汇总 | ⬜ |

---

## 三、② Flutter for Beginners 4th —— 「讲透原理」

| 章 | 内容 | 定位（补主教材哪块） |
|----|------|---------------------|
| Ch1 | What Is Flutter + **渲染/Composability/三棵树入门** + 运行模式 | 主教材 ch7/9 的概念深挖 |
| Ch2 | **Dart 完整语法**（类型/null safety/late/集合/控制流/函数/Records） | 主教材 ch5-6 的语法总纲 |
| Ch3 | Flutter vs 其他框架（RN/Xamarin/MAUI） | 背景了解 |
| Ch4 | **Dart 类与构造**（OOP/泛型/异步/isolate） | 主教材 ch6 深挖 |
| Ch5 | **Widgets**（Stateless/Stateful/InheritedWidget/Key/内置组件/布局/手势动画入门） | 主教材 ch12-19 总览 |
| Ch7 | **Let's Get Graphical**（颜色/TextStyle/装饰/Slivers/SVG/Lottie） | 主教材 ch15/16 视觉深化 |
| （Ch6 缺失） | 该 4th 为 Early Access 版，目录无 Ch6 | — |

---

## 四、③ Flutter Essence —— 速查/复习卡

| 章 | 内容 | 何时用 |
|----|------|--------|
| Ch1 | Flutter Essentials | 入门 |
| Ch3 | Navigation and Routing | 路由章节做复习卡 |
| Ch4 | Designing Your First App | UI 设计 |
| Ch5 | Working with Data and Servers | 网络/数据章节 |
| Ch6 | **Deep Dive into Animations** | 动画章节 |
| Ch7 | Building Custom Widgets and Packages | 自定义组件 |
| Ch8 | Integrating Native Code | 原生集成 |
| Ch9 | **Advanced State Management** | 状态管理 |
| Ch10 | Best Practices | 全程 |
| 附录 | **Widgets Handbook / Layout Cheat Sheet / Dart Essentials / State Mgmt Synopsis / Performance Tips** | 现成复习卡 |

---

## 五、④ Mastering Flutter & Dart —— 广度全貌手册（15 章）

| 章 | 标题 | 覆盖 |
|----|------|------|
| 1-2 | Intro/Deep Dive into Dart | 语法 + OOP + 并发 |
| 3-4 | Setting the Stage / Flutter Basics | 历史 + 基础组件 |
| 5 | Intermediate Flutter Concepts | 布局/导航/主题 |
| 6 | Advanced UI | 动画/自定义 |
| 7 | **State Management Deep Dive** | Provider/Riverpod/BLoC |
| 8 | Flutter for iOS and Android | 平台特性 |
| 9 | Networking, APIs, and Data Persistence | 网络 + 存储 |
| 10 | Testing and Debugging | 测试调试 |
| 11-12 | **Social Media / E-commerce 全项目** | 综合实战（中型） |
| 13 | Cross-Platform Challenges | 多端差异 |
| 14 | Exploring the Flutter Ecosystem | 生态 |
| 15 | Future of Flutter | 展望 |

---

## 六、⑤ Flutter Engineering —— 软件工程主力（26 章）

| 章 | 标题 | 何时拉入 |
|----|------|---------|
| 1 | Core Concepts（工程 vs 编程/原则全景） | 阶段 0 末 |
| 2 | **Architecture Insights**（三棵树/生命周期/约束/Keys） | 渲染/三棵树 |
| 3 | Native Integration（Platform Channel/Pigeon/**Dart FFI**/FFIgen/JNIgen） | 原生集成 |
| 4 | Engineering Principles（SOLID/OOP/Mixin） | 工程化 |
| 5 | Design Patterns in Flutter | 架构 |
| 6-8 | Architecture Foundations / Styles / UI Architecture Patterns | 架构分层 |
| 9 | **Concurrency and Parallelism** | 异步深水区 |
| 10 | Offline Capabilities | 离线/缓存 |
| 11 | State Management | 状态管理对照 |
| 12 | **Dependency Injection** | DI |
| 13-15 | Rules/Style/Collaboration/Documentation | 团队规范 |
| 16 | Testing in Flutter | 测试 |
| 17 | **Environments and Flavors** | 多环境 |
| 18-20 | Security/Cryptography/Privacy | 安全 |
| 21 | Accessibility | 无障碍 |
| 22-23 | Adaptive UIs / Responsive UI | 响应式 |
| 24 | i18n and l10n | 国际化 |
| 25 | Theming | 主题 |
| 26 | **Custom Painters and Shaders** | 绘制深水区 |

---

## 七、⑥ Flutter Design Patterns —— 架构/状态深水区（12 章）

| 章 | 标题 | 核心内容 | 何时拉入 |
|----|------|---------|---------|
| 1 | Best Practices for UIs | 声明式/重建优化/滚动性能 | 阶段 0 末复习 |
| 2 | **Responsive UIs** | BoxConstraints/布局算法/MediaQuery/无障碍 | 布局章节后 |
| 3 | **Vanilla State Management** | 临时 vs App 状态/InheritedWidget/.of pattern/BuildContext 陷阱 | 状态章节 |
| 4 | **State Patterns** | MVX/MVVM/flutter_bloc/cubit/MVI/Segmented State | 状态深水区 |
| 5 | Consistent Navigation | **Navigator 1.0 vs 2.0 对比** | 路由章节 |
| 6 | **Repository Pattern** | 仓库/数据源/本地缓存/离线同步 | 网络+持久化后 |
| 7 | Inversion of Control | **DI/get_it/injectable** | 工程化 |
| 8 | Layered Architecture | 分层/feature-first/SOLID | 架构 |
| 9 | **Concurrent Programming** | 事件循环/Future/isolate | 异步深水区 |
| 10 | Bridge to Native | **Platform Channel 原理/pigeon** | 原生集成 |
| 11 | **Unit/Widget/Integration Tests** | 测试 + mockito + golden | 测试 |
| 12 | Static Analysis & Debug | lint/DevTools | 工程化 |

---

## 八、中文三书（⑦⑧⑨）—— 章节地图（实测确认）

### ⑦ 从零基础到精通（陈政 · 14 章）
ch1-2 概述 / ch3 **Dart** / ch4 组件 / ch5 手势事件 / ch6 动画 / ch7 自定义组件 / ch8 文件操作+网络 / ch9 路由导航+存储 / ch10 混合开发 / ch11 国际化 / ch12 项目实战 / ch13 发布 / ch14 App 升级

### ⑧ 组件详解与实战（王浩然 · 15 章 + 附录A）
基础篇：ch1 基础布局 / ch2 文字图片 / ch3 用户输入 / ch4 异步 / ch5 分页
进阶篇：ch6 进阶布局 / ch7 过渡动画 / ch8 人机交互 / ch9 悬浮弹窗 / ch10 界面导航
扩展篇：ch11 风格组件 / ch12 进阶动画 / ch13 滚动布局 / ch14 渲染特效 / ch15 深入布局
附录A = **按字母排序组件速查表**（Widget 字典）

### ⑨ 内核源码剖析（赵裕 · 11 章）
ch1-2 准备/环境 / ch3 flutter tool / ch4 **启动流程（Embedder）** / ch5 **渲染管道（首帧/三棵树）** / ch6 **Box 布局模型** / ch7 **Sliver 布局模型** / ch8 Framework（生命周期/动画/手势/路由）/ ch9 Embedder（Platform Channel）/ ch10 Engine（消息循环）/ ch11 优化实践

---

## 九、⑩ Flutter Cookbook 2nd —— recipe 群地图（菜谱索引）

| Recipe 群 | 覆盖（关键 recipe） | 何时查 |
|----------|-------------------|--------|
| Getting Started / First App | 安装、热重载、首个测试 | 环境 |
| Dart: A Language You Already Know | var/final/const、字符串、函数、**Switch Expressions/Records/Patterns**、类、集合、高阶函数、级联、扩展、null safety | Dart 语法做功能时 |
| Layout & Widget Tree | Scaffold/Container/Text/字体图片/布局树/CustomPaint 画形状/全局主题 | 布局卡壳 |
| Interactivity & Navigation | setState、按钮、滚动、列表 builder、TextField、导航、对话框、bottom sheet | 交互功能 |
| Basic State Management | MV 分离、InheritedWidget/InheritedNotifier、跨屏状态、Future/async/FutureBuilder | 状态入门 |
| Data Persistence & Internet | **JSON 模型转换**、SharedPreferences、path_provider、secure storage、HTTP CRUD | 数据功能 |
| Advanced State with Streams | Stream/StreamController/StreamBuilder/**BLoC** | BLoC 章节 |
| Flutter Packages | 包管理、自建包、**Google Maps + 定位** | 地图功能 |
| Animations | AnimationController/曲线/Hero/AnimatedList/Dismissible/animations 包 | 动画功能 |
| Firebase | 配置、登录、Google Sign-in、Analytics、**Cloud Firestore**、FCM 推送、云存储、ML | Firebase 集成 |
| Device & ML | 相机、**文字识别/条码/图像标注/人脸检测/语言识别/TFLite** | 设备功能 |
| Web & Desktop | 响应式 Web、macOS/Windows、鼠标事件、桌面菜单 | 多端 |
| Distributing | App Store/Play 上架、fastlane、签名、TestFlight | 发布 |

---

## 十、⑪ Cross-Platform UIs with Flutter —— 6 个项目的知识载荷

| 项目 | 承载知识 | 何时做 |
|------|---------|--------|
| 计数器 App（含历史） | **三棵树（widget/element/render object）** + const 优化 | 渲染章节后 |
| 赛事排名 App | 国际化/本地化、路由管理、自定义字体 | i18n 章节 |
| Todo App | **InheritedWidget/Provider** 状态管理 | 状态章节 |
| 原生设置 App | **Material vs Cupertino 平台差异化** | 平台 UI 章节 |
| Hacker News 克隆 | **Navigator 1.0/2.0/GoRouter** | 路由深水区 |
| 联系人 App | Form/FormField 校验、手势 | 表单章节 |

---

## 十一、知识块 → 书章速查总表（核心查询入口）

> 学/复习某主题时，先看这表定位到书和章，再打开对应书。

| 知识块 | 主教材① | 原理② | 速查③ | 广度④ | 工程⑤ | 架构⑥ | 中文⑦ | 字典⑧ | 源码⑨ | 菜谱⑩ | 项目⑪ |
|--------|--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| Dart 语法 | ch5-6 | ch2 | Dart 附录 | ch1-2 | — | — | ch3 | — | — | Dart 群 | — |
| Dart OOP/泛型/异步 | ch6 | ch4 | Dart 附录 | ch2 | ch9 | ch9 | ch3 | — | ch8 | Dart 群 | — |
| Widget 概念/三棵树 | ch12/33 | ch1 | Widgets 附录 | ch3-4 | ch2 | ch1-2 | ch4 | 基础篇 | ch5 | Layout 群 | 计数器 |
| Stateless/Stateful | ch13-14 | ch5 | — | ch4-5 | — | ch3 | ch4 | ch1 | ch8 | — | — |
| 布局（Box） | ch16-17 | ch5 | Layout 附录 | ch5 | ch2 | ch2 | ch4 | 基础篇/进阶 ch6 | ch6 | Layout 群 | — |
| 滚动/Sliver | ch16/19 | ch7 | Layout 附录 | ch5-6 | ch22-23 | ch2 | — | ch13 | ch7 | Layout 群 | — |
| 文本/图片/图标 | ch15 | ch7 | Widgets 附录 | ch4-5 | — | — | ch4 | ch2 | — | Layout 群 | — |
| 按钮/输入/表单 | ch15/22 | ch5 | Widgets 附录 | ch5 | — | — | ch4 | ch3 | — | Interactivity | 联系人 |
| 脚手架/导航组件 | ch18-19 | ch5 | — | ch5 | — | ch5 | ch9 | ch10 | — | Interactivity | 赛事 |
| 路由/Navigator | ch21 | — | ch3 | ch5 | — | ch5 | ch9 | ch10 | — | Interactivity | Hacker News |
| 状态管理全家桶 | ch25-29 | — | ch9+State 附录 | ch7 | ch11 | ch3-4 | — | — | — | Basic/Adv State | Todo |
| 网络/JSON | ch23-24 | — | ch5 | ch9 | ch10 | ch6 | ch8 | — | — | Persistence 群 | — |
| 本地持久化 | ch30 | — | ch5 | ch9 | ch10 | ch6 | ch8-9 | — | — | Persistence 群 | — |
| 动画 | （少） | — | ch6 | ch6 | — | — | ch6 | ch7/12 | ch8 | Animations 群 | — |
| 自定义绘制 | — | — | ch7 | ch6 | ch26 | — | ch7 | ch14 | — | Layout（CustomPaint） | — |
| 原生集成/通道 | — | — | ch8 | ch8 | ch3 | ch10 | ch10 | — | ch9 | — | — |
| 测试 | （少） | — | — | ch10 | ch16 | ch11 | — | — | — | — | — |
| 调试/性能 | ch32-34 | — | Performance 附录 | ch10 | ch13 | ch12 | — | — | ch10-11 | — | — |
| 工程化/架构/DI | — | — | ch10 | — | ch4-8/12 | ch7-8 | — | — | — | — | — |
| 发布 | ch35 | — | — | — | ch17 | — | ch13 | — | — | Distributing 群 | — |
| Firebase | — | — | — | — | — | — | — | — | — | Firebase 群 | — |
| 响应式/自适应/无障碍 | — | — | — | ch13 | ch21-23 | ch2 | — | — | — | Web 群 | 设置 App |
| i18n/国际化 | — | — | — | — | ch24 | — | ch11 | — | — | — | 赛事 |
| 地图/设备/ML | — | — | — | — | — | — | — | — | — | Packages+Device 群 | — |
