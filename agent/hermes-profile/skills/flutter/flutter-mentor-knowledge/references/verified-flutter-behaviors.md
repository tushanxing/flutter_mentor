# 实测验证的 Flutter 行为（讲机制前先查，没有就先实测再讲）

> 起因 2026-09-02：GestureDetector 无 child 默认行为凭记忆讲错，被 flutter test 探针 + SDK 源码推翻。
> 方法：临时 `flutter create` 项目 → widget test 探针（`tester.getSize` 量尺寸、`tester.tapAt`+计数器数触发、`pump(Duration(milliseconds:750))` 等 SnackBar 动画）→ 必要时 grep SDK 源码（<flutter-sdk>/packages/flutter/lib/src/...）。
> 存档惯例：`/Volumes/external/learning/flutter-learning/shared/probes/<topic>/` 含 RESULTS.md；本清单条目尽量标注出处以便复核。

## GestureDetector：命中与尺寸（实测 + 源码）
- 源码 `RawGestureDetectorState._defaultBehavior`（flutter/lib/src/widgets/gesture_detector.dart ~L1571）：
  `widget.child == null ? HitTestBehavior.translucent : HitTestBehavior.deferToChild`
- **无 child**：约束有界（如 Scaffold body）→ 铺满可用区（800×600 实测）且**默认整块可点，无需手动 opaque**（曾错误教学为「deferToChild 穿透」）
- **无 child 放 Column/ListView 等无界主轴** → 取 constraints.biggest=∞ → 布局崩溃
  `RenderPointerListener object was given an infinite size during layout`（**不是塌成 0**）→ 须 SizedBox/Container 给尺寸
- HitTestBehavior 语义（以 RenderProxyBoxWithHitTestBehavior.hitTest 为准）：deferToChild=仅 child 命中才算；opaque=自身区域算且阻断后方；translucent=自身算不阻断
- ⚠️「有 child 时 child 外空白=死区需 opaque」说法**构造测试无法复现**（tight 约束会把 child 一起拉满；loose 下 GD 缩成 child 尺寸）——未实证，勿当结论讲

## Card / 盒子尺寸（实测数字：800×600 测试面、body Padding 16、无 AppBar）
- **Card 没有 width/height 参数**（只有外观参数：color/elevation/shape/margin…）→ 定尺寸须外层包 SizedBox/Container
- Stack 内非定位 Card + 内部 Column 默认 `mainAxisSize.max` → 实测 **94.8×568 = 纵向长条**（高被可用空间撑满、宽只跟内容）
- 内部 Column 加 `mainAxisSize.min` → 实测 94.8×97（贴内容）
- `SizedBox(width:240,height:160)` 包 Card → 实测精确 240×160
- **「卡间 N 间距」要按 Card 的 margin 算**（三种写法实测）：两张**默认 margin** 的 Card 紧挨着 = 视觉间距 **8**（4+4，不用再加 SizedBox）；`Card(margin: EdgeInsets.zero)` + `SizedBox(width:8)` = **8**（推荐，显式可控）；**默认 margin 再叠 `SizedBox(width:8)` = 16**（学员与导师都踩过）。凡「等宽 + 固定间距」的题，批改时先量一次两张卡之间的真实间距。
- Container 不加 color/decoration = 透明约束盒，可只给尺寸；**全参数 null 时它更是「透传壳」——`build` 里所有包装都是条件性的，直接返回 child（不产生任何 RenderObject）**：`Container(child: Expanded(child: …))` 实测**无异常**（Expanded 的父级还是外层的 Flex）。一旦给它 height/color/decoration 就插真盒子（ConstrainedBox/DecoratedBox），其下的 `Expanded` 立刻报 `Incorrect use of ParentDataWidget … incompatible type ParentData … Typically, Expanded widgets are placed directly inside Flex widgets`（挂载期）。教学/批树口径：**「什么都没写的 Container」= 没写**——按「必然会带参数」的版本判断（统计卡、进度槽必然要带尺寸底色）
- **Container 带边框会吃尺寸**：`Container(height:200, decoration: 带 Border.all)` 里子拿到 **198**（边框经 `decoration.padding` 变内边距）；要「外框不占尺寸」用 `SizedBox + DecoratedBox + Align`
- **松 vs 紧约束的可视差异**：`SizedBox(height:200)` 直接包住 Column = 紧约束（`.min` 也顶不住，实测 200）；要演示松约束用 `Align`/`Container(alignment:)`（实测 `.min` = 40、`.max` = 200）
- **父给的约束永远赢，而且可能是静默夹断（不报错）**：`SizedBox(height: X)` 内再套 `Padding(all: n)` 包 `Container(height: X)` → Container 实测只有 **X − 2n**（`BoxConstraints.enforce`：自己写的值只是“愿望”，被父约束夹掉后照常渲染、无异常、无黄黑条）。凡“指定高度”的版式（柱状图、进度槽）要把 padding/边框预留出来，或外层盒子给足余量；批改这类题**必须量**，光读代码会以为值生效。
- Scaffold 布局槽参数是 **body:**（不是 child:）
- 尺寸哲学一句话：每个盒子的尺寸 = 内容决定的，或被外层 tight 约束给定；Container/SizedBox 是给 tight 的常用工具

## 其他已核实教学点
- SnackBar：用 `ScaffoldMessenger.of(context).showSnackBar(...)`，但**它有层级要求**（旧说法「不怕 context 层级」是错的）：`ScaffoldMessenger` 由 `MaterialApp` 装在自己内部，所以取 context 的位置必须**低于 MaterialApp**。在最外层 `MyApp.build` 里定义 `_snack(context, …)` 再传给子树回调，会在**点按瞬间**抛 `No ScaffoldMessenger widget found. MyApp widgets require a ScaffoldMessenger widget ancestor.`（构建期不报、analyze 不报）→ 正解：拆两层（外层只 `return MaterialApp(home: …)`，内层 HomePage 持 Scaffold 与回调）。细节与第三种写法原记在技能 `flutter-widget-test-probes` 的分册里，该技能未随课程迁移；相关的 context 层级坑可对照技能 `flutter-code-verification` 的 `references/day6-image-and-context-pitfalls.md`
  - **讲给学员的模型（卡住学员最久的点）**：`context` 不是全局变量，而是「你手里那张位置凭证」；`of(context)` 只朝**树根方向**找祖先、从不往下看；**helper 方法里的 `context` 也是参数**——传谁就是谁，方法体里套多少层、返回值放进 body 哪一层都不影响。所以「我明明写在 MaterialApp 里面」和「我的 widget 也在 Scaffold 里」都不构成理由。
  - **实测三层对照**（同一 App 三个位置）：① App 根（`MyApp.build` 的 context，MaterialApp 之上）→ ScaffoldMessenger ❌ / Scaffold ❌；② `home: Builder` 的 builder → ✅ / ❌；③ Scaffold body 里的 Builder → ✅ / ✅。
  - **给学员的两把自助工具**：`debugPrint('${context.widget.runtimeType}')`（打出 `MyApp` 就说明手里是外层 context——「破案指纹」）、`ScaffoldMessenger.maybeOf(context)`（打 `null` 就是此处找不到）。最小改法：把 `body` 包一层 `Builder(builder: (ctx) => …)` 并把 `ctx` 传给所有回调。
- `Color.fromARGB(a,r,g,b)` 首位 alpha 0-255：**A=3 ≈ 1.2% 不透明 ≈ 隐形**；不透明用 `Color(0xFF......)`
- GestureDetector 冒烟测试套路：`await tester.tap(find.byType(Card)); await tester.pump(); await tester.pump(const Duration(milliseconds: 750)); expect(find.byType(SnackBar), findsOneWidget);`

## 命中测试 / 报错原文（2026-09-14 实测，探针 shared/probes/exam1_grade/，flutter test 全绿）
- **带 decoration 的 Container 自己就是可命中形状**（卡内空白也算命中 GD）：`RenderDecoratedBox.hitTestSelf`（proxy_box.dart L2468-2470）= `_decoration.hitTest(size, position, …)`；`BoxDecoration.hitTest`（box_decoration.dart L375-383）在 `borderRadius != null` 时按圆角矩形判定 → 实测距卡片角 2px 点击不弹、6px 弹（死区≈圆角小三角）
- **Image 只给 height**（在 Stack 宽松约束下）按图片宽高比定宽：1280×960 的图给 height:150 → 实测宽 200；想铺满必须钉 width；「圆角图」= 图片铺满卡宽、图片自己的角落到卡片圆角上，clipBehavior 才真的切到图
- **两种「Expanded 放错」不是同一个错**：① Expanded 直接进 SingleChildScrollView → `Incorrect use of ParentDataWidget … Expanded(flex: 1) … FlexParentData … incompatible type ParentData … inside a _SingleChildViewport widget`；② SCSV > Column > Expanded → `RenderFlex children have non-zero flex but incoming height constraints are unbounded.`；Positioned 进 Column → `… StackParentData … incompatible type FlexParentData … inside a Column widget`
- **三种「ParentDataWidget 用错」要分清（第三种报错完全不同，别混讲）**：① **放错父级**（类型不符）→ 报错含 `incompatible type`；② **同一层叠两个同类指令型 widget**（如 `Flexible(child: Expanded(…))`）→ `Incorrect use of ParentDataWidget. Competing ParentDataWidgets are providing parent data to the same RenderObject:` + `- Expanded(flex: 1), which writes ParentData of type FlexParentData` + `- Flexible(flex: 1), …`（两个 ParentDataWidget 抢写同一个 RenderObject 的 FlexParentData；框架宁可报错也不允许静默互相覆盖）→ 处置：**同一层只留一个**（要 tight 就只用 `Expanded`）；③ **无界主轴 + 弹性子**（约束不足）→ 报错含 `unbounded`。判据：看报错里是 `Competing` / `incompatible type` / `unbounded`，分别对应②/①/③。学员侧症状：②会让项目冒烟测试 B1 直接变红（构建期抛），但画面照样能点、能弹条 —— 光看效果会以为没问题
- **无 Material 祖先的 InkWell：构建期即抛**：`No Material widget found. _InkResponseStateWidget widgets require a Material widget ancestor within the closest LookupBoundary.`
- **「屏幕上真实颜色」用逐段解析而不是读代码**：从 `RichText.text` 递归 visitChildren，按祖先 style 向下 merge 算每个叶子 span 的最终 color/fontWeight（`Text.rich` 的 `rt.text.style` 可能是 null，单点断言不可靠）
- 命名口径：`Container` = 约束+装饰+命中的真渲染盒子；**Card 才是「卡片」组件**——学员把 Container 说成「卡片」是概念错，要纠
- **冗余 `is` 检查（analyze warning）**：静态类型已是 T 的变量写 `x is T` 恒真，`dart analyze` 报 `Unnecessary type check; the result is always 'true'`（`unnecessary_type_check`）。这正是「Object 大盒子」教学点的用场：先 `Object o = x;` 再 `o is T`，is 才真的在查「格子里实际装的货」（静态声明类型 ≠ runtime 内容），Object 版无 warning

## Text 溢出：ellipsis 与 maxLines 的真实耦合（旧教学断言已被推翻，SDK 3.44 + 引擎文档 2026-09-24 三重复验）
- **旧说法「ellipsis 必须配 maxLines 才生效，否则只换行不打点」是错的**。实测四臂等高（探针 `shared/probes/day5_text_truncate/`，含 09-24 补臂段）：长中文串限宽 100px——裸串高 80.0（四行）/ 只给 ellipsis 高 **20.0（单行截断）**/ ellipsis+maxLines:1 高 20.0 / maxLines:1 无 overflow 高 20.0。
- **机制终审在引擎层**：sky_engine `bin/cache/pkg/sky_engine/lib/ui/text.dart:2024-2031`（ParagraphStyle 文档）：maxLines 为 null 而 ellipsis 非 null 时「首条超宽行打省略号、后续行丢弃」。框架层 `widgets/text.dart:663` 那句「exceeds the given number of lines」只描述了 maxLines 非 null 的路径，不能外推成必要条件。
- **正确教学口径**：配对（`maxLines:1 + ellipsis`）不是生效前提，是「钉死只留 1 行」的保险——不写 maxLines 时判定线可能被 DefaultTextStyle 底版抢先（text.dart:669-671）。「省略号没出来」的真实病因首位是**宽度无界**（Row 裸 Text 永远装得下，任何 overflow 都不触发），不是缺配对。
- **⚠️ 测试字体画不出「…」**：widget test 环境缺省字体（Ahom）缺省略号字形，ellipsis/clip 各臂出图 **MD5 完全相同**（同形豆腐块）——像素裁决只能断几何/截断形状，「有没有打点」必须拿引擎文档断，禁拿测试截图当肉眼证据教学员排查。
- 同款教训：框架文档没写的行为要去引擎层（sky_engine dart:ui）找 ParagraphStyle/Paragraph 文档条目终审，`ov read` 或直接读 bin/cache/pkg/sky_engine/lib/ui/text.dart。

## Row / Column / Flex（弹性布局，SDK 3.44 实测 + 源码；完整版 `shared/probes/day8_flex/RESULTS.md`，34 项可复跑）
- **分配是一次性的，剩的空间不会重分**：`flexSpace = max(0, maxMainSize − 非弹性子尺寸和)`、`spacePerFlex = flexSpace / totalFlex`、弹性子份额 `= spacePerFlex × flex`（`flex.dart` L1258-1259、L1267）。实测：Row 800 里 `Expanded(1:2:3)` = **133.33 / 266.67 / 400**；外层 `Padding(20)` 后变 760 → 126.67/253.33/380
- **`Flexible(loose)` 的“省下的空间”不还给兄弟**：loose 也是弹性孩子、额度照占 —— 实测 Row 360：固定 60 + `Flexible(loose)` 50 + `Expanded` 120 + 固定 60 = 290，**行尾留 70 空洞**（兄弟没拿到）；`loose` 只改约束下限（`flex.dart` L908-911：tight → min=max、loose → min=0）
- **`Expanded` ≡ `Flexible(fit: FlexFit.tight)` 的源码证据**：`basic.dart` L6135 `class Expanded extends Flexible` + L6139 `: super(fit: FlexFit.tight)`；`Flexible` 默认 `flex = 1 / fit = loose`（L6047）。⚠️ ⑦书 4.3.7 写 `Expanded({int flex = 2})` 是**错的**（以源码为准）
- **`mainAxisSize` 默认 `max`**（`basic.dart` L5425）；落点在 `flex.dart` L1298-1301 `idealMainSize = switch (mainAxisSize)`（max && isFinite → 撑满）→ L1303-1306 applyConstraints 收口。`.min` 只在父给**松约束**时有效
- **交叉轴定尺寸的是 `stretch`**：`flex.dart` L892 `fillCrossAxis ? BoxConstraints.tightFor(height: constraints.maxHeight) : ...` → 无界时 = 要求“无限高” → 崩 `BoxConstraints forces an infinite height.`（修：给交叉轴有限尺寸或改 center/start）
- **`CrossAxisAlignment` 三档实测**（Row 里放高 20/60/35 的孩子，行高 100）：`start`=顶齐 / `center`=中线齐（**默认**）/ **`end`=底齐**——实测 end 时三者 `bottom` 全 = **100.0**（「7 根柱子底部齐平」就靠它）
- **同名两错不同阶段（追问必考）**：`SCSV→Expanded` 死在**挂载期**（`framework.dart` L6876-6886 `_updateParentData` 做 parentData 类型检查）；`SCSV→Column→Expanded` 死在**布局期**（`flex.dart` L1102-1202 `_debugCheckConstraints`，抛在 L1324，报错行 `RenderFlex children have non-zero flex but incoming height constraints are unbounded.` L1123）——记法：**一个死在“挂”、一个死在“排”**
- 主轴六值实测（Row 360、3×50、空闲 210）：start 0/50/100｜end 210/260/310｜center 105/155/205｜between 0/155/310｜around 35/155/275｜evenly 52.5/155/257.5；**前提**：弹性子吃满主轴时六值长得一模一样（不是“没生效”，是没空间可分）
- 尺寸有界性只由**父给的约束**决定，与用 Row 还是 Column 无关（同一个 Column：Scaffold body 里高有界 600，进 SCSV 就变 ∞）

## const / 常量（Dart 语法，2026-09-15 实测 + **一处未解**，别当结论教）
- **本项目 flutter_lints 6.0.0 已不含 `prefer_const_constructors`**（4.0.0 含）→ 学员不写 const，`flutter analyze` **不报**。这也是「模板到处是 const、我自己写不加也没事」的原因：**推荐项，不是强制项**。
- **两个确定报错的边界**（可放心教）：① 参数里有运行期表达式（`Colors.grey[600]`、变量、`Theme.of(context)`）落进 const 上下文 → `Invalid constant value`；② const 子树里出现非 const 构造函数（最典型 `Container`）→ `The constructor being called isn't a const constructor`（整棵都不能 const）。
- ⚠️ **未解（查明前别当机制讲）**：`identical(const SizedBox(height:8), const SizedBox(height:8))` 实测 **false**（同一文件里自定义 const 类却返回 true），与「相同 const 表达式会被规范化成同一实例 → const 子树在父级重建时可走 `Element.updateChild` 的 `child.widget == newWidget` 快速通道、连 build 都不跑」的通行说法**对不上**。已验证到的只有一条：**自定义 const 类的孩子**在父级重建 3 次时 build 次数 **1 vs 非 const 的 3**。
- 教学口径（学员问「为什么要加 const」）：三兄弟表（`var` 运行时可改 / `final` 运行期只赋一次 / `const` 编译期定值）+ 两个报错边界 + 「现阶段真正影响成绩的是布局机制，别为 const 卡节奏」；const 系统化排进 Dart 模块与 Day 10（setState/重建边界）。

## 动画：隐式/显式实测事实（Flutter 3.44，探针 shared/probes/day27_implicit_anim + day28_explicit_anim，flutter test 全绿）
- **AnimatedContainer 的 color 与 decoration 二选一**：同时给 → implicit_animations.dart:629 区 assert 当场炸（写「答案」时实测踩过）。
- **widget test 动画时序两拍法**：`tester.tap` 后必须先 `await tester.pump()` 启动动画帧、再 `pump(Duration)` 推进——否则插值起点记到第二次 pump 时刻，测「中途值」永远读到起点值（100→200 宽度案例假红成 100.0）。
- **`repeat()` 让测试永不收敛**：pumpAndSettle 退出条件=无 pending 帧回调，`_RepeatingSimulation.isDone` 恒 false → 烧完 fake clock 抛 `pumpAndSettle timed out`（widget_tester.dart:717）。正解=先 `stop()` 再 settle，或用有限 `pump(duration)` 步进。
- **跑满 duration 的那一拍不宣布完成**：恰好 pump 到 duration 时 value 已钳到 1.0 但 isAnimating 仍 true——`_InterpolationSimulation.isDone` 判据是 elapsed **严格大于** duration，下一拍才 completed、ticker 才停。
- **忘 dispose 的泄漏有两条不同路径，分开教**：①页面不拆/controller 被别处持有 → 真实 App **完全静默**烧 CPU（实测 tick 计数拆页后 3→5 照涨），只有测试期 binding 终检 `debugAssertNoTransientCallbacks` 拦（`An animation is still running even after the widget tree was disposed`）；②拆页时 mixin 的 ticker 仍 active → SingleTickerProviderStateMixin 的 State.dispose assert 才炸：`... was disposed with an active Ticker`（ticker_provider.dart:357）。
- **SingleTickerProviderStateMixin 一个 State 造两个 controller** → 第二次 createTicker 在 initState 当场 FlutterError（ticker_provider.dart:329-337），换 TickerProviderStateMixin 通过。
- **AnimatedBuilder 隔离边界（纠正常见误讲）**：动画 tick 只点 builder、完全不碰父级 build（实测父 2→2、builder 2→4）；**但父级 setState 时 builder 仍会重跑一次**（父 build 产出新 AnimatedBuilder 实例、builder 闭包含 setState 环境无法 const），被保护的只有 `child:` 参数递进去的子树（const 实例短路）。准确口径=AnimatedBuilder 隔离的是 tick 波及面 + child 保护，不承诺省父级 rebuild 时的那一次 builder。
- **statusListener 时序**：`forward()` **返回之前** status 回调就收到 forward（`_startSimulation` 里 `_checkStatusChanged()` 同步调，animation_controller.dart:861-871）；完整序列 dismissed→forward→completed→reverse→dismissed。

## Dart 标准库：实测核实（写参考代码前查这里）
- **原生 Stream 没有 `Stream.merge` 静态方法**（那是 rxdart 的）。两路流合并=单喂料 controller + 每路 `listen(.. add)` 汇入。
- **双链 fan-in 事件序**：两个输入源背靠背同步发事件时，汇入后的出队顺序**跨链无序**（微任务交错，实测 Add(2)→Clear→Add(3) 乱序）。测试里逐拍驱动每条链、或每步之间 `await Future(() {})`，断言序才稳定。

## Dart 语言行为：⑦书稿 vs 本机 Dart 3.12 实测冲突清单（B 段教学以此为准，2026-09-27 批生成时 ov 对读+实跑发现）
- **switch 非空 case 不写 break 不会「串档」**——⑦ch3 §3.6.2 写「不写 break 会落到下一条」是老 Dart 行为，Dart 3.12 实测非空 case 缺 break **编译期即拦**（不报错也 0 issue 的是穷尽写法）。教 switch 以本机 analyze 行为为准，书说法进笔记欠账牌位。
- **未初始化 `int` 局部变量不默认 null**——⑦§3.3「int aa 默认值为 null」与 3.12 冲突，实测直接 `not_initialized_non_nullable_local_variable`；同根：可空性是 B11 专课地基，B2 遇到只能按「没赋值=编译不过」教。
- 规律：**中文教材的 Dart 语法节普遍滞后一个语言世代**，B 段每日包生成/批改时凡书例与本机能跑性冲突，一律「实测为准 + 笔记 §欠账 标『书稿旧行为，本机不同』+ 留导师复验」，不静默采信任一方。
- B 段子代理实测错词表可直接复用的标本：`Instance of 'Person'`（裸 print 对象默认输出）、FormatException: Invalid radix-10 number（int.parse 非数字）、void Function(String) 传参写带括号调用的报错原文——均已实跑入 dayB* 包。

## Dart 报错定位与连锁（B 段地基，Dart 3.12.0 实跑）
- **同一 bug、两个工具的坐标不同**——删掉 `main` 末尾最后一个 `}`（其余合法）实测：
  - `dart analyze` → `no_close_brace.dart:5:1 - Expected to find '}'. - expected_token`（报在**文件尾**=察觉点：读到尽头还在等 `}`）
  - `dart run` → `:1:13: Error: Can't find '}' to match '{'.` 并把 `void main() {` 那行的 `{` 用 ^ 指出（报在**开头**=欠账点）
  - 教学模型（B 段禁引源码，用现象说话）：电脑**从第一行往后逐行读、见 `{` 记一笔欠账**；报错位置 = 电脑察觉不对的位置 ≠ 漏写东西的位置。学员常答反：「先确定函数范围再读里面」——错，读取顺序就是逐行，学员侧固定错形第⑥类。
- **删中间一行 print 末尾的分号**：`dart analyze` 报在**下一行**（实测 `:4:19`，指向下一条语句开头）——分号缺失要读到下一个无法接上的 token 才暴露。报错文案恒为 `Expected to find ';'.`（expected_token）。
- **块注释忘关 `*/` 的连锁报错**：`dart run` 一次吐两段红字——`Comment starting with '/*' must end with '*/'.`（指 `/*` 行）+ `Can't find '}' to match '{'.`（因为被吞掉的 `}` 在注释里）。**一个洞、两条报错=连锁**。批改口径：数「洞」用 `dart analyze`，数红字行数当错误个数 = 没理解连锁（solutions/dayB1 🟡 同款教学点）。
- **块注释吞 print 的输出验证**：`/* … */` 包住一条 print 后 `dart run` 恰好少那一行（实测只印未被按住的那行）——学员若照抄实验道具「`/* 这行注释忘了关`」进从零默写的文件，会把想输出的 print 一起吞掉（输出 2 行 ≠ 需求 4 行，而 `dart analyze` 照样 `No issues found!`——注释吞代码是**行为错**，语法工具永远查不出，只有 run+数行数能发现）。
- **入口改名（main→mai）**：analyze `No issues found!`；run 拒启并打 `Invoked Dart programs must have a 'main' function defined:` + 链接。课程三分类按**检出手段**划档（analyze 查不出、run 才炸=运行错）——虽然底层是 run 前置编译拦截，**按口径判运行错**，别用更严理论改判学员。
- **行注释 `//` 只按住同一行**：把「// 下面这条被按住」写成独立说明行，下一行的 print 照常执行——「恰好 N 行」类题实测输出 N+1 行（导师参考实现与学员解答都高度易踩，solve 卷判行数不符先查此话术）。按住某条 print 必须 `//` 行首、print 跟在同一行其后。〔与「块注释吞 print」条对照：块=吞多行、行=只管本行尾后〕
- **块注释忘关在 `dart analyze` 面报两条**：`unterminated_multi_line_comment`（指 `/*` 行）+ `Expected to find '}'`（指 EOF）——与 run 面两红字同款：**一个洞、二三条报错=连锁**，数洞用 analyze 归类、数红字行数当错误个数=没理解连锁。
- **命名参数（花括号版）按位置传**：`greet('李四', '激动')` → analyze `Too many positional arguments: 1 expected, but 2 found.`（`extra_positional_arguments_could_be_named`），报错文案自带「or specifying the name for named arguments」——「带标签 vs 排队」教学的好对照。
- **map/where 结果直接 return 给 List 槽**：`List<String> f(...) { return items.map(g); }` → analyze `A value of type 'Iterable<String>' can't be returned from the function 'f' because it has a return type of 'List<String>'.`（`return_of_invalid_type`）——`.toList()` 漏了**拦得住**（编译错），与「忘拨回调静默不拦」（行为错）对照，正好复习报错三分类：拦不拦本身就是分类线索。
- **`dart run` 的三种「找不到」报错各不相同**：站错目录或文件名不存在 → ``Could not find file `xxx.dart` ``；**漏写 `.dart` 后缀**（`dart run hello`）→ ``Found no `pubspec.yaml` file in '<当前目录>' or parent directories``——无后缀参数被当成「包名」去找 pubspec，报错字面完全不像扩展名问题。
- **命令行「命令不认识」的报错不区分病因**：命令打错（`fluter`）与 PATH 里根本没有（摘掉 PATH 条目后敲对的 `flutter`）在同一终端报错**一字不差**——PowerShell `无法将“x”项识别为 cmdlet、函数、脚本文件或可运行程序的名称…CommandNotFoundException`、CMD `'x' 不是内部或外部命令，也不是可运行的程序`、Git Bash `bash: line 1: x: command not found`。诊断必须分两步：先核拼写，再用 `where x` / `Get-Command x` 问 PATH 里有没有它。
- **同一个 SDK `bin` 目录里 `flutter` 与 `dart` 各有两份入口**：无后缀的那份给 Git Bash，`.bat` 那份给 PowerShell/CMD——`where flutter` 列出两行、`Get-Command flutter` 只给 `.bat`、Git Bash `type flutter` 只给无后缀那份，三个结果都对。
- **`flutter doctor` 带 `[!]` 警告时退出码实测仍为 0**（有警告与全绿两次都是 0）——别把「有警告则非 0」写进笔记或脚本的判断条件。

## Widget Previewer（`@Preview` 注解 + `flutter widget-preview`）—— SDK 3.44.0 源码 + 本机实跑，2026-10-31
- **一句话本质**：`@Preview` 自己不画任何东西，它只是「贴给外部工具看的标签」；扫描、造宿主、渲染全在 flutter_tools 侧。
- **框架侧证据**：`packages/flutter/lib/src/widget_previews/widget_previews.dart` 全文 437 行，只有 4 个数据类 + 3 个 typedef（`base class Preview` :72、`abstract base class MultiPreview` :250、`PreviewLocalizationsData` :335、`PreviewThemeData` :404）；grep `RenderObject|Element|createRenderObject|runApp` **零匹配**；框架内部除自身导出文件外**无任何引用点** → 证明注解对 app 运行时零作用。
- `Preview` 构造参数（:74-92）= group / name / size / textScaleFactor / wrapper / theme / brightness / localizations。`size` 是「人工约束」，不传则 widget 自己定（:121-133）；**注解实参必须全常量、回调必须静态公有**（:62-65，源码注释 NOTE: interface not stable and **will change**）。
- **工具侧** `packages/flutter_tools/lib/src/widget_preview/`：`PreviewDetector`（`package:watcher` 文件监听 + `package:analyzer` 读 AST）→ `PreviewCodeGenerator`（doc 注释原文：把开发者项目里的 preview 导入 "widget preview scaffold"，宿主 = `.dart_tool/` 下独立 scaffold 项目）→ `preview_manifest.dart` / `commands/widget_preview.dart`。
- **实跑全链条**（`flutter widget-preview start --web-server`，日志逐行）：Creating widget preview scaffolding（临时目录）→ manifest → `Launching analysis server...` → `Connecting to DTD` / `Connected to DTD`（Dart Tooling Daemon）→ `Launching the Widget Preview Scaffold on Web Server` → `is being served at http://localhost:65232`（curl 实测 **HTTP 200 / 1512B**）。
- **「旁边实时变」到底是不是热重载？是**。改 `lib/wp_demo.dart`（不重启进程、不手动按 r）50s 内日志出现 `Triggering reload based on update to script: [file:///...wp_demo.dart]` + `Performing hot reload...  130ms` + `Recompile complete. No client connected.`（末句=没有浏览器连着也照样重编译，说明 watcher→reload 链路自动跑）。
- 样例工程 `widget_previewer_demo`（原课程机器上的**导师实测产物**，目录未随课程迁移；**学员亲手重跑才计掌握**）。
- 教学口径：热重载管「多快看到变化」，模拟器/预览面板管「在哪里看到」——两个正交维度，视频里叠着用。热重载**仅 debug 模式可用**（官方硬约束）。

## B0 工具与环境：终端与 dart 命令实测（Flutter 3.50.2 / Dart 3.14.2，Windows 11，2026-12-17）

> 采集方式：除非注明「真实窗口」，均为 python `subprocess` 管道采集（输出不是屏幕原样，折行位置与屏幕不同）。原始日志在 hermes scratch `b0probe/verify/`（`verify_log.txt`、`verify_log2.txt`、`verify_log3.txt`、`real_console.txt`），scratch 约 24 小时清理。

- **首次运行 dart 命令会先打印一段英文遥测告知，只出现一次**：真实 PowerShell 窗口（`CREATE_NEW_CONSOLE`）里跑 `dart run hello.dart`，程序输出上方先出现 15 行，首行 `The Dart CLI developer tool uses Google Analytics to report usage and diagnostic`，含 `dart --disable-analytics` 建议与 Privacy Policy 网址；再开一个新窗口跑同一命令不再出现。**管道采集看不到这段**——只靠管道取料会漏掉它。零基础学员第一次跑最容易把它当成报错。
- **中文输出在真实窗口正常**：同一轮实测 `GetConsoleOutputCP` = 65001——dart 启动时把控制台代码页切成了 UTF-8。管道采集时 PowerShell 按 GBK（936）解码原生输出，会得到「绀轰緥…」这类乱码，那是采集假象，不要据此去教学员改编码。
- **PowerShell 里单独敲 `cd` 没有任何输出**（exit 0）；`pwd` 打出 `Path` / `----` / 路径的小表格；`Get-Location | Select-Object -ExpandProperty Path` 打出纯路径；CMD 里单独敲 `cd` 会打出一行路径。题面写「敲 `cd` 看自己在哪」在 PowerShell 下会落空。
- **PATH 摘除后的报错（环境变量层摘除、每条命令单独敲）**：PowerShell `dart --version` / `dart run hello.dart` / `flutter --version` 均 `无法将“…”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确，然后再试一次。` + `所在位置 行:1 字符: 1` + `+ <原命令>` + 波浪线（`dart` 四个、`flutter` 七个）+ `CategoryInfo : ObjectNotFound` + `FullyQualifiedErrorId : CommandNotFoundException`；CMD `dart run hello.dart` → `'dart' 不是内部或外部命令，也不是可运行的程序` / `或批处理文件。`；CMD `where flutter` → `信息: 用提供的模式无法找到文件。`（exit 1）；Git Bash → `bash: line 1: dart: command not found`（exit 127）。把摘 PATH 与命令拼在同一行采集会得到「所在位置 行:1 字符: 82」这种拼接产物，不是学员口径。
- **命令名拼错的报错，主语跟着命令名变**：PowerShell `dat run hello.dart` → `dat : 无法将“dat”项识别为…`，回显 `+ dat run hello.dart`、`+ ~~~`；CMD → `'dat' 不是内部或外部命令…`；Git Bash → `bash: line 1: dat: command not found`。
- **`dart analyze` 抓不到入口函数名拼错，`dart run` 才报**：`main` 写成 `mian` 的文件 analyze 绿，run 报 `…`（含 `must have a 'main' function defined`）。文件名漏 `.dart` 后缀时 dart 把它当「包名」处理；文件真缺失报 `Could not find file`。
- **全角分号病例 `broken1.dart`（第 2 行 `print('你好')；`）**：analyze → `error - broken1.dart:2:13 - Expected to find ';'.` / `2:14 Expected to find ';'` / `2:14 Illegal character '65307'.` / `2:14 Undefined name '；'.`，`4 issues found.`（exit 3）；run → `broken1.dart:2:14: Error: The non-ASCII character '；' (U+FF1B) can't be used in identifiers, only in strings and comments.` + `Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).` + `2:13` / `2:14 Error: Expected ';' after this.` + `2:14 Error: Undefined name '；'.`（exit 254）。**漏英文分号病例 `broken2.dart`**：analyze → `error - broken2.dart:2:13 - Expected to find ';'.`，`1 issue found.`（exit 3）；run → `broken2.dart:2:13: Error: Expected ';' after this.`（exit 254）。
- **双引号整行可运行**：`print("我把文案改了：这是第二版");` 与 `print("你好");` 所在文件 analyze `No issues found!`，run 输出与引号内文字一致。
- **「改了没存盘就 run」输出不变**：只在内存里改文案、不写盘，`dart run` 仍输出磁盘上的旧文案；写盘后再跑才变。依据 = `dart run` 跑的是磁盘上那一版文件。
- **版本与 doctor（2026-12-17 09:50 / 09:53 两次采样）**：`Flutter 3.50.2 • channel stable`，Framework revision `7ba05ddf9b`（2026-12-04），Engine `30b324ad2b91dcbebcffcb12b29235730e06170e`（revision `243fd89367`，2026-12-02），Tools • Dart 3.14.2 • DevTools 2.61.0；`dart --version` = `Dart SDK version: 3.14.2 (stable) (Tue Dec 1 00:07:37 2026 -0800) on "windows_x64"`。两次 `flutter --version` 均无「A new version」方框。`flutter doctor` 六项 `[√]`，`[!] Network resources` 报 `X An HTTP error occurred while checking "https://github.com/": 信号灯超时时间已到`（时有时无），`! Doctor found issues in 1 category`，exit 0；首行 `Flutter assets will be downloaded from https://storage.flutter-io.cn`。

## 尚未并入本清单的实测行为（只有早期记忆，未见源码行号背书）
- MaterialApp 路由自带 4 个 FadeTransition（widget test 里 find 必须 descendant scope 到被测组件）；easeOut 曲线 50% 时刻已走约 94% 行程；ListView.builder 一次 setState 重建的是「视口 + cacheExtent 构造区」；EdgeInsets.all(24) 是 24 逻辑像素，DPR 2.0 下等于 48 物理像素。原文见 `teaching-lessons-from-memory.md` 第一节；**下次用到其中任何一条时，先在本机用探针或源码复核，再升格为本清单的正式条目**。

## 探针项目（可复跑）
> 下列四个探针目录是原课程机器（macOS）上的产物，未随课程迁移、当前不存在；各条结论另有源码行号背书，仍然有效。需要复跑时按对应条目写的方法在本机重建，存到 `/Volumes/external/learning/flutter-learning/shared/probes/<topic>/`。
- （原课程机器上的位置）shared/probes/gd_hittest/（GestureDetector 三组探针 + RESULTS.md）
- （原课程机器上的位置）shared/probes/exam1_grade/（周考批改取证：命中路径、圆角死区、卷面报错原文）
- （原课程机器上的位置）shared/probes/day8_flex/（Row/Column/Flex 34 项可复跑）
- （原课程机器上的位置）shared/probes/day5_text_truncate/（Text 溢出四臂几何 + 09-24 补臂裁决段）
