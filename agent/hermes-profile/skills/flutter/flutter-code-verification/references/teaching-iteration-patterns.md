# 教学实测新技术与迭代批改模式（Day 3 会话沉淀）

> 本文件收录三次会话沉淀的三类可复用经验：A/B 对比教学法、旧构建黑屏排查、迭代批改防漏改工作法。全部来自真实学员会话，数据可复现。

## 一、A/B 对比教学法：同一个属性，两版渲染数据并排

学员问「为什么必须加 XX 属性」时，**不要口头解释**——写一个测试，**同一布局加/不加该属性各 pump 一次**，打印两组几何数据并排给他看。Day 3 ellipsis 案例（400px 宽屏、超长标题「Flutter 入门课程完整版教程 Flutter 入门课程完整版教程」）：

| 测量项 | ❌ 不加 maxLines/ellipsis | ✅ 加 |
|--------|--------------------------|------|
| 标题高度 | 40.0（**换行成 2 行**） | 20.0（1 行） |
| 整行 Row 高度 | 40.0（被标题撑高） | 24.0（正常） |
| ⋯ 图标 y 坐标 | 8.0（被挤得错位） | 0.0（顶部对齐） |

模板（同一测试里 pump 两次）：
```dart
Widget buildRow({required bool withProps}) => /* 同一布局，开关属性 */;
await tester.pumpWidget(buildRow(withProps: false)); // 测 A 组
await tester.pumpWidget(buildRow(withProps: true));  // 测 B 组
```
教学效果：学员看完两组数字立刻懂「不加 = 行被撑散、图标错位」。**适用于一切「防御性写法」教学**（maxLines/ellipsis、Clip、overflow、SafeArea 双套等）。配套话术：先讲清属性作用（maxLines=最多一行、ellipsis=超长省略），再甩实测对比，最后给「真实项目里文本长度不可控，所以必须防御」。

## 二、学员报「编译出来黑屏」→ 先查旧构建产物（别急着怀疑代码）

**场景**：学员改了代码，说「编译出来黑屏 / 显示的是旧内容」。

**第一步（30 秒定位）**：对比两个时间戳
```bash
ls -la build/macos/Build/Products/Debug/*.app   # 构建产物时间
ls -la lib/main.dart                            # 代码修改时间
```
**产物时间早于代码修改时间 = 打开的是旧构建**——学员常直接双击 `build/` 里的 `.app`（不会自动重编译），或改了代码后没重新 run。Day 3 实战：app 构建于 22:38、main.dart 改于 23:25，学员报黑屏，实际是旧产物，代码本身完全正常。

**正确流程**：
```bash
cd <项目目录>
flutter clean          # 清旧构建缓存（黑屏/诡异现象的万能第一步）
flutter run -d macos   # 重新构建 + 启动；代码有错会直接打印
```
**禁止**：双击 `build/` 里的 `.app` 看效果——那是构建产物，改代码后必须重新 `flutter run`。

**父会话替学员验证**：后台 `flutter run -d macos`（background=true）+ watch_patterns 等 `Flutter run key commands`，出现即启动成功；`Dart VM Service` 行说明连接正常。输出里 `Failed to foreground app; open returned 1`、`IMKCFRunLoopWakeUpReliable` 是 macOS 系统噪音，与代码无关，别误判为错误。

## 三、迭代批改防漏改：批改清单逐条打勾 + 复制粘贴核对

### 现象 A：批改清单列了 4 条，学员只改了 3 条
Day 3 进阶题真实案例：迭代 2 批改列 ①ellipsis ②电脑 ③平板 ④Padding，学员迭代 3 只改了 ②③④；ellipsis 直到第三次要求才加上——**理解 ≠ 落实**，这是迭代式教学最常见的问题。

### 现象 B：复制粘贴后忘了改内容
TODO-6 整段复制 TODO-5，三列卡片全是「手机 + 电话图标」；TODO-7 只改了一半（文字对了、图标没改）。实测证据：`find.text('手机')=2`、`find.byIcon(Icons.phone)=3`。学员常意识不到，必须用测量数据指认。

### 正解（教给学员的工作法，比代码本身更重要）
- 收到批改后：**把批改清单抄到代码文件顶部，改完一条划一条**，提交前逐条对——「任务清单」工作法，专业开发者的基本习惯，能根治「漏改」。
- 复制粘贴后：**逐项核对「文字 ↔ 图标 ↔ 注释」三者一致**；写完扫一眼屏幕，该看到 N 个不同文字 + N 个不同图标。
- 批改时用实测数据指认（如 `find.text('手机')=2`），学员无法反驳且最直观。

## 四、教学沟通小教训：学员问「为什么必须用 Padding」时

最有效的回答就一句：**「padding 决定内容贴不贴边」**（不加=贴边，实测图标距卡顶 4px；加了=有间距）。先确认学员的直觉理解（内边距=留白）正确，再补一句「Flutter 把间距这件事交给 Padding 单独做（单一职责）」即可。**不要先讲哲学类比**——那是工程原理，初学者第一遍只需要「加不加=贴不贴边」这个因果。

## 五、Card.margin 构造参数实测（测量脚本注意点）

```dart
// 学员第 3 张卡片没写 margin，量出 Text x=20.0（前两张 32.0）
print(tester.widget<Card>(find.byType(Card).at(2)).margin); // → null！
// 渲染默认 ≈ EdgeInsets.all(4)：20 = 4(默认margin) + 16(padding)
```
`Card.margin` **构造参数默认是 null**（不是 `EdgeInsets.all(4)`），默认 4 是 Card 内部 build 时补的。判「学员有没有写 margin」看构造参数是否为 null；量「实际边距」读 RenderBox 坐标。测量脚本里对 `margin == null` 的 Card 要 `?? const EdgeInsets.all(4)` 处理，否则 `margin!.resolve()` 抛 null 断言。
