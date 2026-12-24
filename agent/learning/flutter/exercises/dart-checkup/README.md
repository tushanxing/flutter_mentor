# Dart 自主化体检 · dart-checkup

> 目的：把「大概看懂」变成「能写、能跑、能讲」。做完这里全部内容并批改通过后，你才有资格说「学差不多了」。
> 规则：**不许复制粘贴**，全部逐字敲；不翻笔记、不看 dayN_study.md（做完再对照）。答案不预置，提交一题批改通过解锁一题。

---

## Part 0 · 先学会自己跑东西（30 分钟）

此前所有「实测/探针」都是导师演示给你看的。从这里开始，命令由你自己敲。在项目终端里逐条输入并看懂每一行输出：

```bash
cd /Volumes/external/learning/flutter/exercises/day01
flutter run -d macos          # ① 跑起来看到界面 → 按 r 热重载 → q 退出
flutter analyze               # ② 报什么？"No issues found" 是什么意思？
```

### 你的第一个探针（亲手，第一次）

1. 在 `day01` 项目里新建文件 `test/widget_test.dart`（`test/` 目录不存在就一起建）。
2. **打开公开文章 `posts/01_widget_is_not_ui.md`，把里面「同一个 Widget 放树里两次 → 两个 Element」的测试代码逐字敲进去**（import 语句自己补，提示：文章里用到的东西来自 `flutter_test` 和 `flutter/material.dart`，还有一个文章里没写全的遍历 helper——你可以只敲核心断言，遍历用文章给的方式或自己想办法）。
3. 跑：
   ```bash
   flutter test
   ```
4. 把终端输出**原样**保存到 `我的探针输出.txt`。

**判据**：`All tests passed!` = Part 0 过关。任何报错，把报错原文抄下来问——**读报错本身就是本期要练的 Dart/Flutter 基本功，不许让导师代读**。

---

## Part 1 · 读代码（只答不写，每题写出「为什么」）

### Q1 函数与参数
```dart
String greet(String name, {String word = '你好'}) {
  return '$word, $name!';
}
void main() {
  print(greet('张三'));
  print(greet('李四', word: 'Hi'));
}
```
(a) 两行 print 各输出什么？(b) `{String word = '你好'}` 的花括号和默认值各是什么意思？(c) `'$word, $name'` 里的 `$` 是什么语法？

### Q2 匿名函数与回调（Day 7 Q4 的账，今天清）
```dart
void doSomething(void Function(String) onDone) {
  onDone('做完了');
}
void main() {
  doSomething((msg) => print('收到: $msg'));
  doSomething(print);
}
```
(a) 输出几行、分别是什么？(b) `void Function(String)` 这个类型怎么读？(c) 为什么第二处可以直接把 `print` 当参数传，不用写 `(msg) => ...`？(d) 这和你天天写的 `onPressed: () { ... }` 有什么关系？

### Q3 类、继承、override
```dart
class Animal {
  String speak() => '...';
}
class Dog extends Animal {
  @override
  String speak() => '汪';
}
void main() {
  Animal a = Dog();
  print(a.speak());
}
```
(a) 输出什么？为什么不是 `...`？(b) `extends` 和 `@override` 各干了什么？(c) `StatelessWidget` 的 `build` 是不是同一个套路？它 override 了谁的方法？(d) 声明写 `Animal a` 却装着 `Dog`，最后一行听谁的？

### Q4 可空类型（Day 7 按钮的账）
```dart
class MyButton {
  final VoidCallback? onPressed;   // 注意这个 ?
  const MyButton({this.onPressed});
  void press() {
    if (onPressed != null) onPressed!();
  }
}
```
(a) `VoidCallback?` 的 `?` 什么意思？(b) `onPressed!()` 的 `!` 在干什么、什么情况下会炸？(c) 回看 Day 7：按钮传 `onPressed: null` 时按钮的**外观**和**点击行为**分别发生什么？这个 null 检查在源码里对应哪个概念？

---

## Part 2 · 写代码（从零敲，不许翻）

### W1 函数
写一个 `Widget buildTitle(String text)`，返回一个居中的、20 号加粗的 `Text`。在 `Scaffold` 的 `body` 里调用它两次显示两个不同标题。（提示：方法返回 Widget = 你 Day 3 欠的 `_infoCard` 账，今天还。）

### W2 回调传参
给 W1 的 `buildTitle` 加一个参数 `VoidCallback? onTap`，返回 `GestureDetector` 包着的标题，点击时在终端 `print('tapped $text')`。body 里一处传回调、一处传 `null`。

### W3 小类
不抄 `Text` 的写法：自己写 `class LabelText extends StatelessWidget`，带 `final String data` 和 `const` 构造函数，`build` 返回居中文本。替换掉 W1 的调用处。

**W1-W3 合起来就是 Flutter 每天都在做的事：用函数拆 UI → 把动作传进去 → 把重复提成类。**

---

## 提交与判分

- 提交：Q1-Q4 答案 + Part 2 代码 + 探针输出，一起发给导师批改。
- 判分口径：**Q 题「背出格式」不得分，必须能说出为什么；W 题必须在你自己终端 `flutter run -d macos` 跑出正确界面**（截图或描述实际渲染效果）。
- 通过后：progress.json 记 `dart-checkup completed`，Day 10（StatefulWidget）解锁——它会用到的每个语法你这里都练到了。
