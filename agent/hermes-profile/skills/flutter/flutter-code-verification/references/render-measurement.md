# Flutter 真实渲染测量（不只编译）

> 本学习者的硬性偏好：批改 Flutter 练习必须**真实渲染并测量**实际几何/像素，
> 不接受「只看源代码 / 只 `flutter analyze` 通过」就下结论。
> 用户会亲自量效果，例如「代码写 24 怎么量出来是 45」「我改成黑色怎么显示棕色」。
> 这类疑问几乎都是 **逻辑像素 vs 物理像素** 或 **seedColor 派生** 的误解，
> 必须用实测数据回应，不要口头解释。

## 一、可靠的工作方法（widget test 里读 RenderBox 几何）

在 <临时 flutter 项目>/test/ 下写一个测量测试，`flutter test` 跑它，`print('MEASURE ...')` 输出到 stdout，父会话 grep 结果。

### 1. 设置真实屏幕
```dart
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:app/main.dart';          // 换成实际 package 名

void main() {
  testWidgets('测量实际布局', (WidgetTester tester) async {
    tester.view.physicalSize = const Size(500, 900);   // 屏幕物理尺寸
    tester.view.devicePixelRatio = 1.0;                 // 1.0→直接读逻辑像素；2.0→看物理像素
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const MyApp());
    // ... 测量 ...
  });
}
```

### 2. 用 find.ancestor 定位目标，读 RenderBox 真实坐标/尺寸
```dart
// 找到「包含已提交标题的 Card」的渲染盒子
final cardBox = tester.renderObject<RenderBox>(
    find.ancestor(of: find.text('已提交标题'), matching: find.byType(Card)).first);
final t = cardBox.localToGlobal(Offset.zero);   // 左上角逻辑坐标
final w = cardBox.size.width;                   // 实际渲染宽度
final h = cardBox.size.height;
```
> **⚠️ `Container.width`/`height` 是构造参数，不是可读字段**——`tester.widget<Container>(...).width` 会报 `The getter 'width' isn't defined for the type 'Container'`。测 Container 尺寸请读它的 `RenderBox.size`，或用 `find.ancestor(...matching: find.byType(Container))` 定位它再拿 box。

### 3. 测量间隙 / 内边距（两个 widget 坐标相减）
```dart
double top(RenderBox b) => b.localToGlobal(Offset.zero).dy;
final gap = top(priceBox) - bottom(titleBox);          // 元素间垂直间距（对 SizedBox？）
final padX = titleBox.localToGlobal(Offset.zero).dx
           - cardBox.localToGlobal(Offset.zero).dx;    // 内容到卡片边水平内边距
```

### 4. 判断「装饰/结构是否真的生效」
```dart
// 背景色是否落上
final img = tester.widget<Container>(
    find.ancestor(of: find.byType(Icon).first, matching: find.byType(Container)).first);
final hasBg = img.decoration is BoxDecoration &&
              (img.decoration as BoxDecoration).color != null;

// Padding 是否加对位置（Card → Padding → Column？）
final card = tester.widget<Card>(find.byType(Card).first);
final isCardPadded = card.child is Padding;
```

## 二、⚠️ 大坑：不要用 `RenderRepaintBoundary.toImage()` 导出截图

无头 `flutter test`（没有真实光栅化器）里：
```dart
final boundary = key.currentContext!.findRenderObject() as RenderRepaintBoundary;
final img = await boundary.toImage(pixelRatio: 2.0);   // 💥 会一直挂起
```
本会话实测 **300s 超时**，进程卡死。

**结论**：测量布局一律用 RenderBox 几何。回应用户「实际效果」时，用**量到的数值**
（如 padding 声明 24 → 实测逻辑 24.0，DPR 2.0 下物理 48.0）。不要依赖导出图片。

## 三、本会话的真实测量样例（可直接复用思路）

### 样例 A：Container padding 声明 24，用户量到 45
```dart
// 输出结果
MEASURE_RESULT padding_logical_x=24.0 padding_logical_y=24.0 dpr=2.0 physical=48.0
```
结论：代码 `EdgeInsets.all(24)` 渲染 = **24 逻辑 px**；物理像素 = 24 × DPR。
用户量到 45 是屏幕 DPR≈1.875 / 截图缩放 / 测量单位不一致，**不是 bug**。
教学点：Flutter 单位是逻辑像素（dp），物理像素 = 逻辑 × devicePixelRatio。

### 样例 B：判断卡片内 Padding 是否加对
```dart
// 输出结果
CHECK card_direct_child_is_Padding=false
CHECK img_block_padding=EdgeInsets.all(10.0)
```
结论：学员把 padding 加在了「内层商品图 Container」，而非「包住整列的 Card 内」。
教学点：`Padding` 包得越靠外、推开越多。要让整列内容不贴卡片边 → 放 Card 和 Column 之间。

## 四、seedColor 派生实测表（讲解「黑种子出棕色」用）

| seedColor | 派生 primary |
|-----------|-------------|
| 钢蓝 #385A85 | #3A608F（钢蓝） |
| 微调蓝 #4A6A9A | #3E5F90（还是钢蓝） |
| 黑 Colors.black | #8C4A60（棕红） |
| 白/灰 Colors.white/grey | #006874（暗青） |
| 橙 Colors.orange | #855318 |
| 绿 Colors.green | #3B6939 |
| 紫 Colors.purple | #7B4E7F |
| 红 Colors.red | #904A42 |
| 直接 color: Colors.black | #000000（纯黑） |

要点：seedColor 经 HCT 派生 tonal palette，primary 只是其中一档。
同色相微调 → primary 几乎不变；黑/白/灰（0 彩度）→ 默认借暖色相 → 棕色/暗青。
精确控色用 `color:` 直接写
