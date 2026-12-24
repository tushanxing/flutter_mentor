# 知识库构建与无书降级指南（接收方必读）

原课程的生成质量建立在一个本地知识库（OpenViking）上：11 本 Flutter 书全文（按章拆分索引）+ Flutter SDK 框架源码。**共享包因版权原因不携带书文**，本指南给出三档能力与构建方法。

## 三档能力对照（诚实声明）

| 档 | 你有什么 | 生成质量 |
|---|---|---|
| A 完整档 | 自备 11 本书 + OpenViking + Flutter SDK | ≈ 原课程完整复现（多书互补视角 + 读原文预检门禁） |
| B 降级档 | 只有 Flutter SDK + 官方文档（全免费） | 结构/深度/实测严谨性 ≈ 原课程；**无多书对照视角**；机制权威 = 源码+实测（比书引更硬） |
| C 不建议 | 什么知识库都没有 | 「读原文预检」门禁失效，只能靠模型记忆——幻觉风险不可控，违反本课程铁律 |

## A 档：构建完整知识库

1. **购书**：11 本清单及各本角色见 `shared/study-plans/books_resource_map.md`（主教材 Mark Clow《Learn Google Flutter Fast》；正典 Dart 教材《Flutter for Beginners》4th ed；中文源码书《Flutter内核源码剖析》等——多为 Packt/清华/北大出版社在售正版）。
2. **部署 OpenViking**（https://github.com/OpenViking，本地服务 127.0.0.1:1933）。
3. **注入**（书文件与 SDK 各一条命令，OpenViking 自动拆章 + 建索引 + 生成摘要层）：
   ```bash
   ov add /path/to/your/books/        # 11 本书（pdf/epub 均可）
   ov add $(dirname $(dirname $(which flutter)))/packages/flutter   # SDK 框架源码
   ```
4. 注入后目录组织参照 `shared/study-plans/viking-memory-map.md`（书按章节拆文档、源码带 `文件:行号` 可引用）。

## B 档：无书降级生成规范（对 l3-output-standard.md 的条款替换）

只有 SDK + 免费官方材料时，按以下替换执行，其余规范（章节模板/四带自查题/三档练习/13 项自检单）**全部不变**：

1. **自检单第 ⓪ 条「读原文预检」对象替换**：原「每个引用书章节必须 ov read 完整读过原文」→「每个机制结论必须完整读过对应 **SDK 源码文件** 或 **官方文档页**；引用给 `文件:行号` 或文档 URL」。
2. **「知识来源清单」栏位降级**：书章节指针（①ch15 等，books_knowledge_map.md 已随包提供）保留为**延伸阅读指引**；必填出处栏 = SDK 源码行号 或 探针实测记录。
3. **机制权威单一化（更严格）**：所有机制性论断 = 源码行号 或 探针实测，二者必居其一——原课程允许「书原文」作为出处之一，降级档不允许（没有书稿可核对，模型记忆一律不算数）。
4. **「多书合集」栏删除**：笔记头部的多书对照视角标注「待有书后补充」，不得凭记忆编造「某书怎么说」。
5. **书稿纠错环节跳过**：原课程有「实测发现书稿与新版 Dart 行为冲突」环节（如 ⑦ch3 三处冲突），降级档无书可对——发现「网上教程/模型记忆与实测冲突」时同样记录，性质等价。

### B 档免费替代材料清单（可 ov add 注入或直接在线读）

| 材料 | 顶替什么 |
|---|---|
| api.flutter.dev（SDK API 文档，含源码链接） | 组件属性/参数详解（原「组件字典」类书） |
| docs.flutter.dev（官方指南/cookbook） | 入门叙事 + 菜谱实战（原主教材/Cookbook 的大部分场景） |
| Dart Language Tour（dart.dev） | B 段正典 Dart 教材（原 ⑦ch3） |
| SDK 源码 `packages/flutter/lib/`（本机装完即有） | 一切机制结论的最终权威（原「内核源码剖析」类书的超集） |
| github.com/flutter/samples | 工程范例（原项目实战类书） |
| This Week in Flutter / releases 页 changelog | Q 轨生态巡检材料（本来就不用书） |

## 版权边界（为什么书文不随包）

书文目录为版权出版物的文本化副本，分发即侵权，故共享包不携带、也不应由任何接收方再分发。SDK 源码为 BSD 3-Clause 可自由再分发，但**建议接收方注入自己本机的 SDK**（与自己的 Flutter 版本严格一致，避免版本漂移——原环境为 3.44.0）。
