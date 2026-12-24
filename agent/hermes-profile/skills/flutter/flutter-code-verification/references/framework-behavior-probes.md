# 框架行为结论的实测探针：配方 + GestureDetector 已验证事实（Day 4 会话沉淀）

## 为什么需要这份文件

本 profile Day 4 概念问答：导师凭记忆断言「空 GestureDetector 默认 deferToChild ⇒ 事件穿透、onTap 不触发，需手动 behavior: HitTestBehavior.opaque」——**实测 + 源码证明是错的**，学员照此讲义答「不写 child 就没有可点击的东西」被纠偏，但纠偏方向本身也错了。教训：任何「框架默认 X / 会崩 Y / 必须加 Z」的行为结论，**教之前先跑 flutter test 探针实测；包括自己上一轮讲过的结论**。

## 通用配方（探针测试）

```bash
cd /tmp && flutter create probe --platforms=macos   # 用 /tmp，别 rm -rf
# 写 test/probe_test.dart（testWidgets + tapAt + getSize + debugPrint 关键数值）
flutter test                                  # 打印实测尺寸/触发次数，断言期望值
```

- `flutter test` 默认画布 800×600 逻辑像素，`tester.tapAt(Offset)` 走真实 hit-test。
- 探针项目存 `/Volumes/external/learning/flutter-learning/shared/probes/<topic>/`（含 pubspec + test/ + RESULTS.md），可复跑留证。历史上做过 `gd_hittest`（GestureDetector 命中）等探针，目录未随课程迁移；重建方法与实测结论见技能 `flutter-mentor-knowledge` 的 `verified-flutter-behaviors.md`。
- 断言先行，但**先打印再断言**——失败时数值就是证据。

## GestureDetector 无 child 行为：已验证事实（2026-09-02 实测）

### 源码定位
`packages/flutter/lib/src/widgets/gesture_detector.dart:1571`（RawGestureDetectorState._defaultBehavior）：
```dart
HitTestBehavior get _defaultBehavior {
  return widget.child == null ? HitTestBehavior.translucent : HitTestBehavior.deferToChild;
}
```
GestureDetector 把 behavior 传 RawGestureDetector，null 时走 `_defaultBehavior`。

### 实测结论
| 场景 | 结果 |
|---|---|
| 空 GD 作 Scaffold body（loose 约束 0..800×0..600） | 尺寸取可用范围最大值 = 800×600 铺满；**点空白 onTap 触发（无需 opaque）**——「穿透点不中」说法错误 |
| 空 GD 放 Column / ListView（主轴无界） | 取 constraints.biggest = ∞ ⇒ 布局崩溃 `RenderPointerListener object was given an infinite size during layout`（**不是塌成 0**）→ 必须 SizedBox 给显式尺寸 |
| 有 child 时 | 尺寸跟随 child（loose 下 GD=child 大小）；默认行为变回 deferToChild |

### HitTestBehavior 三值语义（RenderProxyBoxWithHitTestBehavior.hitTest）
| 值 | 默认场景 | child 未命中时 GD 自身区域算命中吗 | 是否阻断后面组件 |
|---|---|---|---|
| deferToChild | 有 child | 否（仅点中 child 算） | 否 |
| opaque | — | 是 | 是 |
| translucent | 无 child | 是 | 否 |

### 未获实证、不要教的说法
「有 child 但 GD 被撑大时 child 外空白是死区、需 opaque」——反复构造测试**无法复现**，不作教学结论。行为差异的真实可感场景遇到后再补。

## 探针设计踩坑：tight 约束会把 child 一起拉满

本想造「大 GD 内 100×100 小 child + 点空白」死区场景，用 `SizedBox.expand(child: GestureDetector(child: Container(100×100)))`，结果空白区照样触发——因为 RenderProxyBox **把紧约束原样传给 child**，Container 被拉成 800×600 全屏，探针假设（child 只有 100×100）根本不成立，测试全部无效。

**规则**：探针里要验证「小 child 在大区域里」时，先打印 `tester.getSize(find.byType(...))` 确认每个参与布局的 widget 实际尺寸，再信结果；若 child 会被拉伸，改用 loose 父级 + 给 GD 显式 SizedBox 尺寸，或让 child 外再包一层拒绝拉伸的结构。
