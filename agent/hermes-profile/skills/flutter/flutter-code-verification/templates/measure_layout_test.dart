// =============================================================
// 模板：Flutter 布局/像素「实测」测试（复制到 <项目>/test/ 下，改 import）
// 用途：flutter analyze 只能查语法/类型；这样测能验证「真实渲染 + 运行时无布局错误 + 量出实际像素」。
// 触发：学员强调「要看实际效果」、或要确认 Expanded/SafeArea/间距真的生效时。
// =============================================================
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:app/main.dart'; // ← 改成你项目的包名（flutter create 默认=目录名）

void main() {
  testWidgets('布局实测 + 运行时冒烟', (WidgetTester tester) async {
    // 设定测试屏幕：physicalSize(物理像素) 与 devicePixelRatio(DPR)
    // DPR=1.0 → 直接读逻辑像素更直观；=2.0 → 模仿 retina，量出的是物理像素
    tester.view.physicalSize = const Size(400, 700);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(const MyApp());

    // ① 运行时冒烟：Expanded 放错 / 溢出(SingleChildScrollView+Expanded) / SafeArea 越界
    //    这些 analyze 查不出，只有真实渲染时抛异常。
    expect(tester.takeException(), isNull);

    // ② 量渲染对象的实际位置 / 尺寸（逻辑像素，单位 dp）
    double top(RenderBox b) => b.localToGlobal(Offset.zero).dy;
    double left(RenderBox b) => b.localToGlobal(Offset.zero).dx;

    final titleBox = tester.renderObject<RenderBox>(find.text('标题'));
    // ⚠️ 关键：Container 的 width/height 是【构造参数】，不是可读字段！
    //    要用 find.ancestor(匹配 Container)，千万别按 w.width == 160 去筛。
    final containerBox = tester.renderObject<RenderBox>(
        find.ancestor(of: find.byType(Icon).first, matching: find.byType(Container)).first);

    print('title_left=${left(titleBox)} top=${top(titleBox)}');
    print('container_size=(${containerBox.size.width},${containerBox.size.height})');

    // ③ 逻辑像素 × devicePixelRatio = 物理像素（真机/截图上的数值）
    final dpr = tester.view.devicePixelRatio;
    print('physical_px = ${containerBox.size.width * dpr} x ${containerBox.size.height * dpr}');
  });
}
