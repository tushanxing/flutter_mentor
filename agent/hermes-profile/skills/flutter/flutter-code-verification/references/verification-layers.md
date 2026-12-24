# 验证三层：analyze ≠ 冒烟 ≠ 实测 —— 以及代码教练超时怎么办

> 本会话实战提炼：① `flutter analyze` 通过 ≠ 代码真的能跑；② 子 Agent（代码教练）超时 ≠ 一定已写完文件。

## 一、验证分三层，缺一不可

| 层 | 手段 | 能查出 | 查不出 |
|----|------|--------|--------|
| ① 编译/类型 | `flutter analyze --no-pub` | const/类型/废弃 API | 运行时布局错误 |
| ② 运行时冒烟 | `pumpWidget` + `takeException` | Expanded 放错、`unbounded`、溢出 | 精确几何/像素 |
| ③ 真实测量 | 读 RenderBox 几何（见 `render-measurement.md`） | 精确的间距/尺寸/像素 | —— |

**不要只做第①层就下结论。** `flutter analyze` 查不出 `Expanded/Flexible` 放错、`SingleChildScrollView` 的 Column 里放 `Expanded` 的 `RenderFlex ... unbounded` 错误、布局溢出——这些全是运行时才抛。

### 第 ② 层：运行时冒烟测试（写在临时项目的 test/widget_test.dart，覆盖 create 自带的模板测试）
```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:app/main.dart';
void main() {
  testWidgets('real render no runtime exception', (tester) async {
    await tester.pumpWidget(const MyApp());
    expect(tester.takeException(), isNull); // 布局异常会在此处抛出
  });
}
```
```bash
flutter test test/widget_test.dart   # All tests passed! 才算真的能跑
```
> 注意：`flutter create` 自带的 counter `widget_test.dart` 对任意非模板代码会失败，务必用上面这个替换掉。
> **⚠️ `flutter create --platforms=web --empty` 根本不生成 `test/` 目录**——直接写 `test/widget_test.dart` 会报 `No such file or directory`。先 `mkdir -p test` 再写。

## 一·补：任何「带占位符的模板」还要加验第 ⓪ 层——全默认值展开

三层验的是「一份写好的代码」。给模板/片段/骨架生成器（VS Code snippet、填空模板、脚手架脚本）下结论时，先把**占位符全部按默认值展开**再走三层：

- 替换规则：`${n:默认}`→默认值、`${n}`→镜像值、`$0` 与**无默认值的 stop→空串**、转义符还原。
- 为什么单独一层：无默认值的占位符展开成空串会产出**非法语法**（实案：Dart 插值写成 `${2}` → 展开成 `print('x = ${}');`），而源码肉眼看完全正常，只有展开后 analyze 才炸。
- 模板产出是测试代码时，默认展开必须 `flutter test` **真跑绿**（例：夹具默认 `SizedBox(100,100)` + `expect(size, const Size(100,100))`），这样它既是模板又是可用探针。
- 判据 = **0 error / 0 warning**；info 级 lint（`avoid_print`、`unnecessary_brace_in_string_interps`）属模板设计代价，向用户解释取舍，不靠砍功能凑「No issues found」。

## 二、代码教练（delegate 生成练习/答案）超时 ≠ 一定写完

**场景**：委派「代码教练」生成 exercise/solution 文件，它 300s 超时。

**正确处置步骤**（按顺序，别急着重新委派）：
1. `read_file` 读它的 live transcript（日志路径在委派结果里），看到它最后在做什么。
2. `search_files(target='files', path=<练习目录>)` 列目标目录，**看目录里有没有文件**。
3. **分支判断**：
   - **目录有文件** → 它只是卡在尾部慢 API/网络，文件已写完。补做（上面三层）验证即可，不用重新委派。
   - **目录为空** → 它是在**读样例文件之后卡住**（本会话真实发生：代码教练读完 day2 样例后从 15:41:37 一直卡到 300s 超时，0 个文件写出）。此时**不要**盲目重新委派——再委派大概率再烧 5 分钟又卡。**由父会话亲自写模板 + 参考答案**，再按三层验证。

> 判断口诀：**顺读日志 → 看目录 → 有文件验证、没文件自己写**。只重试一次，超时又空目录就自己写，别无限循环委派。

## 三、本会话验证流水线（可直接复用）

对一个 `solution*.dart`：
```bash
TMP=$(mktemp -d /tmp/flv_verify_XXXXXX)
cd "$TMP" && flutter create app --platforms=web --empty >/dev/null 2>&1 && cd app
cp <solution.dart> lib/main.dart
# 替换 test/widget_test.dart 为上例冒烟测试
flutter analyze --no-pub | grep -E "No issues found"
flutter test test/widget_test.dart | grep -E "All tests passed"
```
两个都过 = 这一层验证完成；要精确几何再单独写测量测试。
