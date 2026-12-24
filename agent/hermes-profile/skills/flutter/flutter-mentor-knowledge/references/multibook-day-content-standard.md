# 多书集合 Day 学习包的内容标准（学员 2026-09-06 定）

> 场景：学员要求学习包/笔记「按外部记忆体多本书集合而成」「讲明原理」「学会知识点」「介绍好函数传参：为什么这么传、传了有什么效果」。
> 适用：生成/重生成任何 Day 学习笔记。目标不是列书单，而是**每节内容真实来自某书/某源并在文中标注来源**。

## 一、多书来源标注（每节必标）
- 笔记头部给「本书知识来源」表：主教材① + 用到的参考书（②-⑪ 按 books_knowledge_map 的章）+ SDK 源码 + 在线资源，每本一句话说明**它贡献哪一层**（位置/清单/参数/机制）。
- 正文小标题/段落下可标 `（⑧ ch3 源）` `（② ch5 源）` 等；机制结论标 `（SDK 3.44 源码 button_style_button.dart 实读）`。

## 二、先翻书核对版本，再写「教什么」——别让旧 API 流进笔记
- 主教材写作年代早于当前 Flutter：实例——①ch15 Buttons 教的是 **FlatButton/RaisedButton/OutlineButton（Flutter 2021 已废弃、3.x 已删）**，照抄会编译错「FlatButton isn't defined」。
- 生成笔记前**必须解包 epub 抽查该章实际 API**（见下「书库抽章方法」），发现旧 API → 笔记开头加「版本警示」节：该章只能当历史/反面教材，现代写法以参考书（⑧ 组件详解 / ② Flutter for Beginners）+ SDK 源码为准。
- 这正是「多书集合」必要性的教学话术：主教材给位置、参考书给现代参数细节、SDK 给机制真相——任何单本凑不齐。

## 三、参数逐条三问（学员硬性标准，每参数都要能答）
看每个 API/Widget 参数问三件事，写进笔记：
1. **是什么**：类型 + 一句话职责。
2. **为什么要传（不传会怎样）**：required 就说 required（删行=编译错 vs 显式 null=禁用）；可选就说不传时的默认/缺省行为。
3. **传了效果**：这个值让什么变、变在哪一层（例：styleFrom.backgroundColor → Material 层底色；onPressed:null → InkWell.onTap null → tap 手势没注册）。
- 新手坑要有「错误写法 vs 正确写法」对照（例：`onPressed: _snack(ctx,'x')` 传了调用结果 vs `() => _snack(...)` 传函数）。
- 数组/表格式逐参数比散文更满足「讲透传参」；源码里 grep 到的真实签名（如 `styleFrom({...})` 全参数）优于凭记忆列。

## 四、原理讲透（L3）
- 行为/禁用/水波纹等机制给「为什么」链路 + 源码行号（如 onPressed:null → button_style_button.dart L556 InkWell(onTap: widget.onPressed) → ink_well.dart L1409 `_primaryEnabled ? handleTap : null`）。
- 含取舍对比（例：按钮 vs GestureDetector 各自多给什么/少给什么）。

## 五、书库抽章方法（epub = zip，正文可抽）
- 所有书文件在 /Volumes/external/learning/flutter-learning/ 根目录。epub 用 python `zipfile` 打开：先列 namelist 找 `toc.ncx`/`nav.xhtml`/`toc.xhtml` 读章节→文件映射，再抽对应章节 `.xhtml`。
- 主教材 Clow 书是**单个巨大 html**（OEBPS/text00000.html，~3.8MB），标题不用 h 标签 → 用关键词 grep 定位（如 'Buttons'、'RaisedButton'）再切窗口清洗。
- 清洗函数要点：去掉 script/style → 块标签换行（p/div/h1-li/tr/td）→ 去其余标签 → unescape → 压空白。
- ⚠️ 有些 epub 正文是**图片层**（如 ⑦ 从零基础：章节文件只有 `bodyPic` 的 img 引用、无文本）——这类书只能当目录/伴读定位，正文内容无法抽取，别浪费时间抽。
- 附参考：可抽文字且讲解细的书优先作参数源（如 ⑧ 组件详解 王浩然 ch3 按钮讲 ElevatedButton/TextButton/styleFrom/MaterialStateProperty 全参数）。

## 六、成品自查清单
- 每节有来源标注；无旧 API 无警示残留；每个核心参数过了三问；机制结论有源码行号或探针；自查题不内嵌答案；L3 验收口述句在笔记开头。

## 七、术语与自查题（两条补充规矩）
- **新术语首次出现必须当场定义**（一句话本质 + 源码依据 + 一句话记法 + 常见误解），不许「正文先用、定义欠奉」：学员曾直接问「什么叫弹性子」，而笔记已在 §三/§五 用过该词三次。发现学员问「X 是什么」= 术语缺口信号，答疑后**同时把定义块补进笔记**（放在该词第一次出现之前）。
- **学后自查题必须同时产出导师侧答案 key**（`shared/solutions/dayN/…_参考答案.md`）：题目与答案分离（笔记只出题、不内嵌答案）；key 是**批改 rubric**，它错 = 批改错 —— 用它前先批量复核里面的 `文件:行号`；批改用完把「过 / 半过 / 未过」与补课点回写 key 或 progress.json weak_points。
