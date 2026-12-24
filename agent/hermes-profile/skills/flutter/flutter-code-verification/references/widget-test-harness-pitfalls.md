# widget test 冒烟/评分脚手架自身的坑（Day 4-5 评分实测沉淀）

与 `framework-behavior-probes.md`（框架行为探针）配套：那篇讲"测框架默认行为"，这篇讲"写测试脚手架本身"。

## finder 多命中

- `tester.getSize(find.byType(Stack))` → `Bad state: Too many elements`：MaterialApp/Scaffold 内部自带 Stack/Row/GestureDetector。Card/Text 通常唯一；Stack/Row/GestureDetector 极易多命中。
- 修法：`find.byType(Stack).first`，或精确定位 `find.descendant(of: find.byType(X), matching: find.byType(Stack))`。

## 多文件共用类名

- 同一临时验证项目放多个学员/答案文件时，**每个文件别共用 `MyApp`/`HomePage` 类名**：测试同时 import 会撞名（ambiguous），或引用不存在的类名 → 测试在 "loading" 阶段就失败，报错误导（看起来像编译错）。
- 各自用唯一类名：BasicApp / AdvancedApp / LearnerXxx。

## 断言要查属性，不只查存在

- 评分断言别只 `expect(find.text(...), findsOneWidget)`；对关键配置用 `tester.widget<Text>(finder)` 后断言 `maxLines/overflow/style.fontSize/style.fontWeight/style.color`——代码"看起来对"≠配置对（学员填了 ellipsis 但漏 maxLines 就靠这个抓）。

## 视觉结论要数字证据

- 布局/尺寸类判断（"卡片是不是长条/被撑满"）先 `debugPrint('尺寸: ${tester.getSize(find.byType(Card))}')` 再下结论；实测能证明 Card 被外层撑成 450×450、或 loose 下 94.8×568 长条（Day4 Card 直进 Stack + Column 默认 max 案例）。

## import 要带齐

- 测试文件只 import flutter_test 时，`Text`/`Scaffold`/`TextOverflow`/`Colors` 未定义（undefined_class / undefined_identifier）——`find.byType(Scaffold)` 这类断言同样要 material。material 和 flutter_test 都 import。
- 症状是测试在 **loading 阶段**就失败、报错长得像编译错——先查 import 与被测类名，别误判被测文件坏了。

## 裸 pump Material 系组件炸 Directionality

- `pumpWidget(const SomePage())` 直接 pump Scaffold/Text 一族 → `No Directionality widget found`（Scaffold 明确要求 Directionality 祖先；正式 App 里由 MaterialApp 提供，测试里没有）。
- 修法：测试里包一层 `pumpWidget(const MaterialApp(home: SomePage()))`。
- 这个报错也是探针库教材（裸 Text 第一坑）——评分测试里撞见先疑没包 MaterialApp，而不是被测组件有错；学员撞见算有效观察，别当失败判。

## 冒烟测试里验证"有交互"的三个动作

```dart
await tester.tap(find.byType(GestureDetector).first);   // 或 tap(find.text('xx'))
await tester.pump();                                    // 开始动画
await tester.pump(const Duration(milliseconds: 750));   // 等 SnackBar 出现
expect(find.text('内容'), findsOneWidget);
```
长按用 `tester.longPress(finder)`。
