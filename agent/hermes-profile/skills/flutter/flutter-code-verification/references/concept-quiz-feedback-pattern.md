# 概念问答答错时的反馈姿势：不给台阶，认账 + 排补全（Day 4 会话沉淀）

> ⚠️ 本文件是 Day 4 会话沉淀，内容应并入 `teaching-iteration-patterns.md`（第六节）。当时因写保护未能合并，后续 curator 请合并去重。

## 场景还原

导师批改 6 道概念题后反复强调「你照讲义答不算错」——学员打断：「我要的是学习透彻，不是说我根据讲义回答就不算错误；如果是错误的，你就在明天生成补全就可以了」。

学员要的不是免责，是**把错的机制补透**。

## 正确姿势

1. **学员答错/不完整 = 没掌握，直接指出，不找「讲义有坑所以你没责任」的台阶**——台阶话术在稀释学习目标，学员反感。
2. **认账要具体**：指出错在哪个机制理解，给正确版本。例：「无 child 就点不中」错在忽略了 child==null 时默认行为是 translucent（不是 deferToChild）——机制层面纠正，不是泛泛说「你回去再看看」。
3. **补全要可执行**：明确写进下一份学习包的生成任务。本 profile 做法：在 `progress.json` 对应 day 条目的 note 写「⚠️ 生成学习包时必须内置纠错补全模块」+ 列出补全清单；错因同步进 weak_points。学员说「明天生成补全就可以了」= 他要的是这个排期，不是当下更多解释。
4. **若导师自己上一轮说法有误**：主动认「我之前讲错了」，修正讲义源 + 同步修正 weak_points/记忆，别让错误结论二次传播。学员坚持「学习透彻」而逼出的实测，往往能抓出导师自己的 bug——这本身就是教学闭环的价值。

## 导师自我验证义务

概念结论教之前先实测（`flutter test` 探针，见 `framework-behavior-probes.md`）。本会话导师的「空 GestureDetector 默认 deferToChild ⇒ 穿透、需 opaque」结论即被探针推翻：源码 gesture_detector.dart:1571 `_defaultBehavior` = child==null → translucent；实测空 GD 铺满 Scaffold body 且整块可点；放 Column 无界容器则崩「given an infinite size during layout」。
