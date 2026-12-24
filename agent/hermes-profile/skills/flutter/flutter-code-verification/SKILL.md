---
name: flutter-code-verification
description: 验证独立 Flutter/Dart 代码能否编译通过，及委派代码生成子 Agent 的超时踩坑。
version: 1.0.0
platforms: [macos, linux, windows]
---

# Flutter 代码验证

## 触发条件
- 需要验证某个独立的 `.dart` 文件（练习答案、代码片段）能否编译通过时
- 委派子 Agent 生成代码文件后，需要确认文件真的可运行时
- 批改学习者提交的 Flutter 代码前，先确认代码能编译时

## 背景：为什么父会话要亲自验证

Flutter 教学/辅导流程里，常让子 Agent（代码教练）生成练习文件 + 参考答案。但**编译验证绝不能交给子 Agent**——这是 Day 1 实战踩出来的坑：

- 子 Agent 跑 `flutter create` 很慢（需下载平台 artifacts），且它常会顺手 `rm -rf` 清理临时目录，触发审批、被中断，最终 300s 超时。
- 但此时文件通常已全部写完，纯属时间浪费。

**正确分工**：子 Agent 只写文件 + 返回文件清单；父会话用下面的脚本亲自验证。

## 验证步骤

1. 用脚本验证（脚本已内置全部要点）：
   ```bash
   bash scripts/verify_flutter_solutions.sh <练习目录> "solution*.dart"
   ```
2. 核心要点：
   - `mktemp -d /tmp/flv_XXXXXX` 建临时项目（**不要** `rm -rf`，会触发审批）
   - `flutter create app --platforms=web --empty` 最快（不拉 Android/iOS 工具链）
   - `flutter analyze --no-pub` 比 `flutter run` 快得多，且能查出 const/类型错误
   - 临时目录留在 /tmp，macOS 会定期清理，无需手动删

## Windows：命令 not found ≠ SDK 未装（注册表 PATH 取证）

Agent 会话的 PATH 是会话启动时的快照，**之后配进注册表的环境变量不会刷进来**——`flutter: command not found` 很可能是假阴性，先取证再下「没装」结论：

1. 读注册表真值（PowerShell 是唯一可靠入口）：
   ```bash
   powershell.exe -NoProfile -Command "[Environment]::GetEnvironmentVariable('Path','User'); '==='; [Environment]::GetEnvironmentVariable('Path','Machine')" | tr ';' '\n' | grep -iE 'flutter|dart'
   ```
2. 注册表有 → 本会话补 `export PATH="$PATH:/c/<对应目录>/bin"` 后复跑验证（如 `flutter --version`），并把 SDK 真实位置与环境注记写进仓库 AGENTS.md，让后续会话不再误判。
3. 判定「未安装」只允许基于：注册表 User+Machine 均无 + 常见目录扫描无。preflight 类脚本同理——判 C 档先怀疑 PATH 快照，别直接告诉学员装 SDK。

## 委派踩坑（delegate_task 生成代码时）

1. **委派目标里明确写「只写文件，不要做编译验证」**，否则子 Agent 会自作主张跑 `flutter create` 而超时。
2. **子 Agent 超时 ≠ 失败**：先用 `read_file` 读它的 live transcript、用 `search_files`(target='files') 列目标目录，文件往往已写完，补做验证即可，不必重新委派。
3. **只验证答案文件**（`solution_*.dart`）；填空模板（`exercise_*.dart`）含 `___TODO___` 占位无法编译，跳过。
4. **任务对象禁止空值字段**：tasks 里混进空字符串条目或空数组元素（如 `images:[""]`、多余的 `"":null` 键）会让整批 dispatch 被 schema 校验拒绝，一个子代理都不会启动——可选字段要么给真值要么整个省略；批量多任务委派前逐字段自检非空。

## 常见编译错误速查

- `Const variables must be initialized with a constant value` → const 上下文里用了运行时值（如 `Colors.grey[600]`），去掉 const 或改用 `Color(0xFF...)`
- 报找不到 `package:flutter` → 没有在 flutter 项目里 analyze，必须先 `flutter create` 项目再把代码 cp 进 `lib/main.dart`

## 学员环境排查（黑屏 / 旧界面 / "没变化"）

学员报「黑屏」「改了没反应」「还是旧界面」时，**代码本身往往没问题**，先做环境排查：

1. **对比时间戳**：
   ```bash
   ls -la build/macos/Build/Products/Debug/*.app   # 构建产物时间
   ls -la lib/main.dart                             # 源码时间
   ```
   build 早于 main.dart → 学员打开的是**旧构建产物**（双击了 build 里的 .app / 没重新构建）。
2. **标准操作流程**：`flutter clean && flutter run -d macos`。明确教学：**不要双击 build/ 里的 .app**，改完代码必须重新 `flutter run`。
3. **成功标志**：`flutter run` 输出 `✓ Built ... .app` + `Flutter run key commands` = 启动成功。
4. **系统噪音**（不是代码错误，别误判）：`Failed to foreground app; open returned 1`、`error messaging the mach port for IMKCFRunLoopWakeUpReliable`。
5. 教学时把「环境操作规范」写进每日学习包头部，预防黑屏问题。

## 验证「自动触发」类行为（文件监听 / 热重载 / watcher）

要证明「改了代码之后工具自己动了」而不是有人手动按了按钮，靠**日志增量对比**，不靠盯屏幕：

```bash
# 1) 长驻进程后台起，同时把日志落文件
flutter <子命令> start --web-server 2>&1 | tee /tmp/x.log
# 2) 记基线 → 改代码（塞一个唯一标记字符串）→ 读增量
wc -l < /tmp/x.log                       # 改之前的行数 = 基线
grep -n 'DEMO-2' lib/<file>.dart          # 自证文件真的被改了
sleep 50; tail -n +<基线+1> /tmp/x.log     # 只有这里出现 reload/hot reload 才算自动触发
curl -s -o /dev/null -w "HTTP %{http_code} size=%{size_download}\n" http://localhost:<端口>
pkill -f '<子命令> start'; sleep 3
curl --max-time 3 -s -o /dev/null -w "HTTP %{http_code}\n" http://localhost:<端口>   # 期望 000=真关掉了
```

- 改文件时在字符串里塞一个**唯一标记**（`DEMO-2` 之类），grep 与日志两头对得上，才排掉「其实没改成功」这种假绿。
- 日志出现 `No client connected.` 而 `Performing hot reload...` 照跑 = 重编译链路与有没有浏览器连着无关，别当失败读。
- 观察长驻进程的正确姿势：`background=true` + `tee` 落文件，之后的等待/读取放到**另一次调用**里；别为拿输出反复重启进程（端口与临时 scaffold 会重分配，前后日志对不上）。
- `--web-server` 这类「只给 CLI 用、不进浏览器」的开关，一律先读 `--help` 真实输出再写进给你的命令清单。

## shell 细节坑（macOS BSD 工具链）

- **`sed -i ''` 多条替换必须拆成多个 `-e`**：在一个引号串里用 `;` 串两条表达式会报 `bad flag in substitute command`（脚本改文件时最容易撞）。
- **`flutter create` 没有 `-n` 选项**（报 `Could not find an option or flag "-n"`）：项目名取自目录名，写 `flutter create --platforms=web .`；想少掉模板噪音加 `--empty`。

## 参考
- 脚本：`scripts/verify_flutter_solutions.sh`
