# Flutter 新手常见误区

> 维护于实际教学过程中发现的高频坑点。每个条目包含错误表现、根因、正解。

---

## 1. `const` Widget 内不能用 `Colors.grey[600]`

### 错误表现
```dart
const Text(
  '开始我的 Flutter 之旅',
  style: TextStyle(fontSize: 16, color: Colors.grey[600]),  // 💥 编译错误
),
```

报错信息类似：`Const variables must be initialized with a constant value.`

### 根因
`Colors.grey` 是一个 `MaterialColor`，`grey[600]` 本质是调用 `[]` 运算符去查色表——这是**运行时操作**，不是编译时常量，不能被 `const` 接受。

同理：`Colors.blue[200]`、`Colors.red[400]` 等所有 `MaterialColor[shade]` 都不能用于 `const` 上下文。

### 正解

**方案一（推荐）：去掉外层 `const`**
```dart
Text(  // ← 去掉 const
  '开始我的 Flutter 之旅',
  style: TextStyle(fontSize: 16, color: Colors.grey[600]),
),
```

**方案二：用 const 兼容的写法**
```dart
const Text(
  '开始我的 Flutter 之旅',
  style: TextStyle(fontSize: 16, color: Color(0xFF757575)), // grey[600] 的 ARGB 值
),
```

**方案三：用 shade 属性（同样不是 const）**
```dart
// Colors.grey.shade600 也不是 const，同样需要去掉外层的 const
Text(
  '开始我的 Flutter 之旅',
  style: TextStyle(fontSize: 16, color: Colors.grey.shade600),
),
```

### 适用范围
任何父组件标注了 `const`，其子树中都不能出现非 const 表达式。常见触发场景：
- `const MyWidget({super.key})` 构造函数的子 Widget 树
- `const Column(children: [...])` 列表中的子组件
- `const Scaffold(body: ...)` 的 body 参数

### 教学提示
当学习者报告 "Colors.xxx[y] 不支持这种写法"，先检查是否被 `const` 包裹。这是 App 1-5 阶段最高频的坑，值得花 2 分钟讲清楚原理而不只是给答案。

---

## 2. 忘记 `runApp()` → 白屏

### 错误表现
```dart
void main() {
  MyApp();  // ❌ 没调用 runApp()
}
```
运行后屏幕一片空白，但不报错。

### 正解
```dart
void main() {
  runApp(const MyApp());  // ✅
}

```

---

## 3. 缺少 `Scaffold` → 黑屏或布局异常

### 错误表现
```dart
MaterialApp(
  home: Center(child: Text('Hello')),  // ❌ 没有 Scaffold 包裹
)
```
可能黑屏，或文字出现在屏幕左上角无 Material 背景。

### 正解
```dart
MaterialApp(
  home: Scaffold(          // ✅
    body: Center(child: Text('Hello')),
  ),
)
```
`Scaffold` 负责正确背景色、安全区域适配（刘海、状态栏），不可省略。

---

## 4. `CircleAvatar` 用错 `child` vs `backgroundImage`

### 错误表现

**错误A：把 `Image.asset()/Image.network()` 当 `child` 传入**
```dart
// ❌ Image.asset 作为 child — 文件不存在会崩溃，且不是正确用法
CircleAvatar(
  child: Image.asset('assets/images/profile.jpg'),
),

// ❌ Image.network 作为 child — URL 若无效则显示破损图标
CircleAvatar(
  child: Image.network('https://example.com/avatar.jpg'),
),
```

**错误B：用无效 URL 测试**
```dart
// ❌ 这是一个搜索页面 URL，不是图片链接
CircleAvatar(
  child: Image.network('https://www.baidu.com/s?...'),
),
```

### 根因
`CircleAvatar` 有两个不同的图片/内容入口，用途不同：

| 参数 | 用途 | 裁剪行为 |
|------|------|---------|
| `backgroundImage` | 显示图片作为头像背景 | 自动裁剪为圆形 |
| `child` | 在圆形背景上叠加 Widget | 不裁剪（子组件需自行适配） |

用 `child` 塞 `Image.asset/networtk` 时，`Image` Widget 不知道自己在圆形容器内，会溢出。正确做法：图片用 `backgroundImage`，文字/图标用 `child`。

### 正解

**方案一（推荐）：文字头像 — 最简单、不依赖外部文件**
```dart
const CircleAvatar(
  radius: 50,
  backgroundColor: Colors.blue,
  child: Text(
    '张',  // 姓名首字
    style: TextStyle(fontSize: 40, color: Colors.white),
  ),
),
```

**方案二：真实图片头像**
```dart
CircleAvatar(
  radius: 50,
  backgroundImage: AssetImage('assets/images/profile.jpg'), // 需先在 pubspec.yaml 声明 assets
),
// 或网络图片
CircleAvatar(
  radius: 50,
  backgroundImage: NetworkImage('https://example.com/avatar.jpg'),
),
```

**方案三：图标头像**
```dart
const CircleAvatar(
  radius: 50,
  backgroundColor: Colors.grey,
  child: Icon(Icons.person, size: 50, color: Colors.white),
),
```

### 教学提示
学习者在做"个人名片"练习时很容易直接用 `Image.asset/networtk` 塞进 `child`。引导他们先做文字头像（零依赖、立刻能跑），再讲 `backgroundImage` 的用法。教他们：
- `child` = "头像上面的装饰"（文字、图标）
- `backgroundImage` = "头像的背景图"（照片）

---

## 5. Expanded / Flexible 必须放在 Row / Column / Flex 里

### 错误表现
```dart
// ❌ 脱离了 flex 布局，直接放 Scaffold body 或 Center 里
Scaffold(
  body: Expanded(child: const Text('我是谁？')),
)
```
运行直接报错，类似：`ParentDataWidget<Flex> ... expects a parent of type Flex`。

### 根因
`Expanded`/`Flexible` 是 Flex 布局的**成员组件（ParentDataWidget）**，它们只能读取 `Row`/`Column`/`Flex` 提供的主轴空间。脱离了 flex 父容器，就没有"剩余空间"这个概念，自然用不了。

### 正解
```dart
Scaffold(
  body: Column(
    children: [
      Expanded(child: const Text('我在 Column 里吃掉垂直剩余空间')),
    ],
  ),
)
```

### 适用范围
任何直接出现在 `body`/`Center`/`Stack`/`Scaffold` 下的 `Expanded`/`Flexible` 都会触发。记忆锚点：**Expanded/Flexible 是 flex 布局的"专属成员"，不能单独站立**。

---

## 6. SingleChildScrollView 的 Column 里不能放 Expanded（unbounded error）—— 最常见且最隐蔽

### 错误表现
```dart
// ❌ 想"上半部分撑满 + 下半固定"，于是把 Expanded 放进滚动容器里
Scaffold(
  body: SingleChildScrollView(
    child: Column(
      children: [
        Expanded(child: const Text('想撑满?')),
        const Text('底部固定内容'),
      ],
    ),
  ),
)
```
运行报错：`RenderFlex children have non-zero flex but incoming height constraints are unbounded.`

### 根因
`SingleChildScrollView` 给它的 child（Column）沿滚动方向提供的是**无限高度（unbounded）**，而 `Expanded`（以及 `Flexible(fit: tight)`）需要**有限的剩余空间**才能撑满。一个要无限高、一个要有限空间，两者水火不容——这就是最常见的"Expanded 撑不起来的坑"。

### 正解
- ✅ 想"可滚动 + 撑满" → 改用 `ListView` 等**可滚动的列表**，或放弃滚动改用普通 `Column` + `Expanded`。
- ✅ 想"撑满 + 固定，但不滚动" → 用普通 `Column` + `Expanded`。

### 适用范围
`Expanded`（及 tight 的 `Flexible`）不能出现在任何**主轴无限**的容器里：`SingleChildScrollView`、`ListView`、`GridView`、以及外部被这些滚动物包裹的 `Column`。

### 教学提示
一句话给新手：**「滚动」和「Expanded 撑满」互斥**——滚着滚着就没有"还剩多少空间"可说了，自然无法撑满。这是本书第 17 章单子布局里必讲的坑。

---

## 7. 练习模板占位符写成 `___TODO___((` 双括号 → 误导学员多包一层

### 错误表现
生成练习模板时（子 Agent 或手写），嵌套 Widget 的占位符写成：
```dart
body: ___TODO___((        // ❌ 两个左括号
  child: ___TODO___((      // ❌ 两个左括号
    child: Column(...),
  )),                       // ❌ 对应两个右括号
)),
```
括号配对虽自洽（`((` 配 `))`），但**视觉上强烈暗示"这里还要再嵌一层"**。Day 3 学员因此在 `SingleChildScrollView` 和 `Column` 之间多包了一个 `Expanded`（以为 `((` 要求补一层），导致运行时崩溃：`Incorrect use of ParentDataWidget ... placed inside a _SingleChildViewport widget`。

### 根因
模板作者为了「括号配对不报错」把占位符写成 `XXX((`，把「提示要写组件名」和「组件调用括号」混进了占位符，双括号在语义上等于挖坑。学员对「占位符替换」机制理解不深时，双括号 = 指令"多嵌一层"。

### 正解（模板规范）
- **每个 `___TODO___` 后面只跟一个 `(`**，且这一层本来就要写组件名：
```dart
body: ___TODO___(          // ✅ 学员把 ___TODO___ 换成 SafeArea 即可，别多包
  child: ___TODO___(        // ✅ 换成 SingleChildScrollView
    child: Column(...),     // ✅ 已写好
  ),
),
```
- 模板头部注释里写明：**「每个 ___TODO___ 只替换一层，占位后已有 (，不要再包」**。
- 生成模板后，父会话交付前**逐文件检查占位符括号**：`___TODO___(` 数量 = 预期层级数；出现 `((` 立即修。
- 学员提交代码里出现「多包一层」时，**先检查模板是不是误导源**，再判定学员错误——模板 bug 造成的结构错误不该全算学员头上（Day 3 实战：学员因模板 `((` 加 Expanded，批改时先认模板的锅，再讲原理）。
