# 图片/资产 widget test 验证 + ScaffoldMessenger context 层级（Day 6 沉淀）

## 图片/资产（Image.asset 练习验证）

- 测试要加载 `Image.asset`：临时验证项目的 `pubspec.yaml` **必须声明 assets**（`flutter: assets: - assets/sample.png`）且文件真实存在。
- 断言属性而非像素：
  ```dart
  final img = tester.widget<Image>(find.byType(Image));
  expect(img.image, isA<AssetImage>());
  expect((img.image as AssetImage).assetName, 'assets/sample.png');
  expect(img.fit, BoxFit.cover);
  ```
- 多张图（BoxFit 对照题）用 `widgetList<Image>(...).map((e) => e.fit).toList()` 顺序断言 cover/contain/fill。
- `Image.network` 在 flutter test 默认必失败（HttpOverrides 400）——网络图演示请带 `errorBuilder` 或真机跑。
- 占位图无需 PIL：`python3` + `zlib`/`struct` 手写合法 PNG（`scripts/make_sample_png.py`）。

## ScaffoldMessenger context 层级坑（参考答案自身踩到）

根 widget 的 build 里直接写 `MaterialApp(home: Scaffold(...))` 并在手势回调里用该 context 调
`ScaffoldMessenger.of(context)` → context 在 **MaterialApp 之上** → 运行报：
`No ScaffoldMessenger widget found. Xxx widgets require a ScaffoldMessenger ancestor.`

**规则**：`ScaffoldMessenger.of` / `Theme.of` 的 context 必须来自 **MaterialApp 之下的组件**。
解法：拆内层 widget（或 Builder）——`MaterialApp(home: AlbumHome())`，回调写在 `AlbumHome.build` 里。
（学员的 HomePage 写法一直没问题，正是 context 在 MaterialApp 之下；这是给学员讲 context 层级的现成案例。）
