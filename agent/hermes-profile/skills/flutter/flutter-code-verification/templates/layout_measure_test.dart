// 布局测量测试模板 —— 复制到 <临时 flutter 项目>/test/measure_test.dart
// 用途：批改布局类练习时，真实渲染 + 读 RenderBox 几何，量化「像素效果」。
// 用法：flutter test test/measure_test.dart 2>&1 | grep -E "MEASURE|passed|failed"
// 本项目必须已有 lib/main.dart（学员提交的代码），package 名按 flutter create 生成的实际值改 import。
//
// ⚠️ 三个已知坑（本模板已处理）：
//  1. Card.margin 构造参数默认是 null（Card 内部才 fallback EdgeInsets.all(4)）→ 读字段要 `?? const EdgeInsets.all(4)`
//  2. Card.margin 类型是 EdgeInsetsGeometry?，没有 .top/.left → 必须先 .resolve(TextDirection.ltr)
//  3. Column 默认 crossAxisAlignment.center：短内容窄卡片会居中，Text 坐标会偏离「左对齐」预期 → 测量前先想清对齐方式
//
// 实测样例（Day 3 · 500x900 · DPR 1.0）：
//   margin horizontal:16 + Padding 16 → Text x = 32.0  ✅
//   margin 没写（默认4）+ Padding 16 → Text x = 20.0  ❌ 差 12px
//   相邻卡片 margin vertical:8 → 间距 = 8+8 = 16.0

import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:app/main.dart'; // TODO: 改成实际 package 名

void main() {
  testWidgets('measure real layout', (tester) async {
    // 1. 固定屏幕尺寸与 DPR，保证测量可复现
    tester.view.physicalSize = const Size(500, 900);
    tester.view.devicePixelRatio = 1.0; // 1.0 = 直接读逻辑像素；2.0 = 物理像素
    addTearDown(tester.view.reset);

    await tester.pumpWidget(const MyApp());
    expect(tester.takeException(), isNull); // 运行时布局异常在这里现形

    // 2. 结构存在性
    print('MEASURE has_scroll=${find.byType(SingleChildScrollView).evaluate().isNotEmpty}');
    print('MEASURE has_safearea=${find.byType(SafeArea).evaluate().isNotEmpty}');
    print('MEASURE card_count=${find.byType(Card).evaluate().length}');

    // 3. 每张卡片内 Text 的全局坐标（验证 margin + padding 的像素效果）
    final cardBoxes =
        find.byType(Card).evaluate().map((e) => e.renderObject! as RenderBox).toList();
    for (var i = 0; i < cardBoxes.length; i++) {
      final t = tester.renderObject<RenderBox>(find
          .descendant(of: find.byType(Card).at(i), matching: find.byType(Text))
          .first);
      final to = t.localToGlobal(Offset.zero);
      print('MEASURE card${i + 1}_text_x=${to.dx} text_y=${to.dy} '
          'cardBox_y=${cardBoxes[i].localToGlobal(Offset.zero).dy} '
          'cardH=${cardBoxes[i].size.height}');
    }

    // 4. 相邻卡片可见区域垂直间距 = 上一张 margin.bottom + 下一张 margin.top
    for (var i = 0; i < cardBoxes.length - 1; i++) {
      final cur = tester.widget<Card>(find.byType(Card).at(i));
      final nxt = tester.widget<Card>(find.byType(Card).at(i + 1));
      final curM = cur.margin ?? const EdgeInsets.all(4); // Card 默认 margin 实际是 null
      final nxtM = nxt.margin ?? const EdgeInsets.all(4);
      final gap = nxtM.resolve(TextDirection.ltr).top +
          curM.resolve(TextDirection.ltr).bottom;
      print('MEASURE gap${i + 1}_${i + 2}=$gap curM=${cur.margin} nxtM=${nxt.margin}');
    }

    // 5. 卡片内 Padding 实测：Text 左边缘 - (卡片外盒左边缘 + margin.left)
    final card1 = tester.widget<Card>(find.byType(Card).first);
    final t1 = tester.renderObject<RenderBox>(find
        .descendant(of: find.byType(Card).first, matching: find.byType(Text))
        .first);
    final m1 = (card1.margin ?? const EdgeInsets.all(4)).resolve(TextDirection.ltr);
    final padLeft = t1.localToGlobal(Offset.zero).dx -
        (cardBoxes[0].localToGlobal(Offset.zero).dx + m1.left);
    print('MEASURE card1_inner_pad_left=$padLeft');
  });
}
