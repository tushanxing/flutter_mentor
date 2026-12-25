# B0 练习包 —— 工具与环境（终端 / PATH / flutter doctor / dart run）

> 课程：Flutter 基础营 B0 ｜ 主题：让电脑听你的话——开终端、找命令、给环境体检、跑起第一个 Dart 文件
> **预计总动手时长：60–90 分钟**（约 80）：🟢 照做级 20–25 分钟 / 🟡 改造实验 20–25 分钟 / 🔴 诊断卷 10–15 分钟 / 📝 解决卷 10–15 分钟 / 🌀 混合复习 5–10 分钟。可以拆成两次做完，但别拖到明天。
> 先读当日笔记 `D:\agent\learning\flutter\dayB0_study.md`（§三 全局认知 ～ §十 诊断视角）再来。每题都自带操作说明，笔记没读完也能开工；但口述 3 句和自查题要回笔记。

## 一、包里有什么

| 文件 | 内容 | 档位 |
|---|---|---|
| `01_green.md` | 第一次跑通 dart run：在 solve/ 自己敲一份 hello.dart → dart analyze → dart run → 改文案存盘重跑；画骨架卡；抄版本号并对字段 | 🟢 照做级 |
| `02_yellow.md` | 把 flutter 从 PATH 里临时摘掉、再装回来；flutter doctor 逐行贴标签 + 必答三问 | 🟡 改造实验 |
| `03_red.md` | 三个报错现场：命令不认识 / dart run 找不到文件 / 代码里的全角标点——自己复现、抄自己终端里的原文、两步定位归类 | 🔴 诊断卷 |
| `solve/README.md` | 零基础解决卷 S1–S3：只给需求、不给骨架，从零写（导师放的题面，不要改） | 📝 解决卷 |
| `hello.dart` | 导师放好的示例夹具：只许跑、只许看，**不许改** | 夹具 |
| `broken1.dart`、`broken2.dart` | 导师放好的两个「病例」：故意写坏的程序。只许复制到 solve/ 再修，**不许改原件** | 夹具 |
| 本文件第六节 | 🌀 混合复习（两题） | 🌀 综合 |

## 二、开工前：三件事（约 5 分钟）

1. **开一个 PowerShell 窗口**：开始菜单 → 输入 `powershell` → 回车。窗口里出现一行以 `PS` 开头的提示符，说明终端活了。全程建议都用它；🟡 的 PATH 实验只能在 PowerShell 里做。（用 CMD 的话，下面所有命令同名通用；用 Git Bash 的话：列目录用 `ls`，查命令路径用 `where flutter`，做 🟡 实验时另开一个 PowerShell 窗口。）
2. **走进练习目录**：在窗口里敲下面两行，一行一回车：
   ```powershell
   cd D:\agent\learning\flutter\exercises\dayB0
   dir
   ```
   `dir` 列出来的东西里应该有 `hello.dart`、`broken1.dart`、`broken2.dart`、`solve` 文件夹和几份 `.md` 文件。少了哪个都先别往下做，把 `dir` 的输出抄下来发给导师。
3. **建作答记录**：在 `solve` 文件夹里新建 `B0_作答记录.md`（建文件的方法见第四节第 1 条）。今天所有的预测栏、逐字抄的输出、标签表、错题卡，都写进这一个文件。

## 三、命令白名单（今天只准敲这些）

| 命令 | 干什么 | 备注 |
|---|---|---|
| `cd 某个路径` | 走进那个目录 | |
| `pwd`（PowerShell；用 CMD 的同学改敲 `cd`） | 问：我现在站在哪个目录？PowerShell 的 `pwd` 打出一个两行小表格，`----` 下面那一行就是路径 | 混合一第 1 步用它；PowerShell 里单独敲 `cd` 不会有任何输出（实测 2026-12-17） |
| `dir`（Git Bash 用 `ls`） | 列出当前目录里有什么 | 后面跟一个路径，就列那个路径里的东西 |
| `Get-Command flutter \| Select-Object -ExpandProperty Source`（PowerShell）；`where flutter`（CMD、Git Bash） | 问电脑：你沿 PATH 找到的 flutter 是哪个文件 | 回答是一行路径；🟡 实验拿它留底 |
| `flutter --version` / `dart --version` | 打印版本号 | |
| `flutter doctor` | 给开发环境做全身检查 | 可能要等半分钟到一分钟，不是卡死 |
| `dart run 某个.dart` | 跑一个 Dart 文件 | 今天唯一的「执行程序」方式 |
| `dart analyze 某个.dart` | 请 dart 只读不跑地挑语法毛病；末行是 `No issues found!` 就是通过 | 今天只看末行；报错细节 B1 才教 |
| `$env:PATH = …`（实验专用，只在 🟡 T02-1 出现一次） | 把**当前窗口** PATH 清单里带 flutter 字样的条目临时划掉 | 只影响这一个窗口，关窗自动复原；不碰系统设置 |

**其余命令今天一律禁止**，包括 `flutter run`、`flutter create`、`flutter upgrade`、`flutter devices`、`dart pub`、`setx`，以及「系统属性 → 环境变量」设置界面。碰了算违规，该题作废重做。

## 四、提交规则（对应当日五件套，缺一 = 当日未完成）

1. **代码全部落在 solve/，文件自己建。**
   - 作答目录（绝对路径）：`D:\agent\learning\flutter\exercises\dayB0\solve\`。这个文件夹现在存在，里面**只有一份**题面 `README.md`（解决卷的题目），不要改它。
   - 建目录指令（只在它不见了时才用）：用资源管理器打开 `D:\agent\learning\flutter\exercises\dayB0`，在空白处右键 → 新建 → 文件夹，命名 `solve`。不要用终端命令建目录——白名单里没有。
   - 建文件指令（每道题都要用）。方式 A：资源管理器进到 `solve` 文件夹，右键 → 新建 → 文本文档，把名字连同扩展名改成题目要求的名字（比如 `hello.dart`）；弹出「可能不可用」的提示就选「是」。然后在「查看 → 显示」里勾上「文件扩展名」，确认它不是 `hello.dart.txt`。方式 B：用 VS Code，文件 → 打开文件夹 → 选 `dayB0`，在左侧文件树的 `solve` 上右键 → 新建文件，输入完整文件名。
   - 导师不会替你预建任何作答文件；你的每一个文件都是你自己新建的。
2. **预测栏先写再跑。** 凡是标了「实验」或「诊断」的题，先把下面四行写进作答记录，再动手；跑完补「实际」和「为什么」。预测写错不扣分，跳过预测栏 = 这题没做。
   ```text
   【题号】＿＿＿＿
   我预测：＿＿＿＿＿＿＿＿＿＿，因为＿＿＿＿＿＿＿＿＿＿
   实际：＿＿＿＿＿＿＿＿＿＿（逐字抄屏幕；报错一个字不改，包括看不懂的英文、冒号和 ^）
   为什么：＿＿＿＿＿＿＿＿＿＿
   ```
3. **报错三分类错题卡 ≥ 1 条**：至少一张卡，报错原文逐字抄，并按「环境层 / 代码层 → 编译错 / 运行错 / 行为错」归类。卡的格式在 `03_red.md` 末尾；📝 解决卷 S3 会带你完整做一张。
4. **口述 3 句**：笔记 §五 的三句机制结论，合上笔记，各用一句自己的话写下来，存进 `D:\agent\learning\flutter-learning\shared\student-evidence\oral\dayB0.md`。`oral` 文件夹已经存在，文件由你自己新建。
5. **笔记 §十三 自查题闭卷作答**：先不翻任何答案，把答案写进 `solve\B0_自查作答.md`（自己新建），写完再交给导师批改。

另外三条：代码本人逐字敲，整段复制粘贴不算；屏幕是唯一事实来源，要求「逐字抄」的地方跑完立刻抄，凭记忆补写 = 没跑；三个夹具（`hello.dart`、`broken1.dart`、`broken2.dart`）一个字不改。

## 五、完成定义（全部勾上才算 B0 过关）

- [ ] `solve\hello.dart` 是我亲手敲的；`dart analyze solve/hello.dart` 末行是 `No issues found!`；`dart run solve/hello.dart` 打出我的文案；改文案「不存盘」「存盘」两次重跑的输出都在作答记录里（🟢 T01-1）
- [ ] 骨架卡画好了（纸卡或 `solve\骨架卡.txt`），上面只有结构、没有文案（🟢 T01-1 第 7 步）
- [ ] `flutter --version` 输出原文 + 五字段表填完，并写了两处 Dart 版本是否一致的结论（🟢 T01-2）
- [ ] PATH 摘除实验的四栏写满，摘除后两条报错逐字抄了，新窗口里用 `Get-Command flutter` 证实环境已恢复（🟡 T02-1）
- [ ] `flutter doctor` 的每个检查项都贴了标签，必答三问都写了（🟡 T02-2）
- [ ] 三个报错现场各自完成「预测 → 复现 → 抄自己终端的原文 → 两步定位归类」；加赛和诊断总题都答了（🔴）
- [ ] 解决卷三个文件：`solve\lines3.dart`（闭卷写的）、`solve\predict.dart`、`solve\broken2.dart`（修好的），`dart analyze` 末行都是 `No issues found!`，`dart run` 的行数与题面一致（📝）
- [ ] 错题卡 ≥ 1 条：报错原文 + 三行假设 + 归类 + 修法 + 验证证据（📝 S3）
- [ ] 混合一的 7 步每步都有输出或结论句；混合二的四栏写满（🌀）
- [ ] 口述 3 句已存进 `D:\agent\learning\flutter-learning\shared\student-evidence\oral\dayB0.md`
- [ ] 笔记 §十三 自查题已闭卷作答，存进 `solve\B0_自查作答.md`
- [ ] 全程只用了白名单里的命令；三个夹具一个字没动

## 六、🌀 混合复习

首日口径说明：B0 是开课第一天，没有前几天的内容可混，所以这一档改为**当日跨节综合**——把 🟢🟡🔴 三档的技能串成一条完整的工作流。从 B1 起恢复「前 2–3 天」的螺旋口径。

### 混合一：一条不断链的标准工作流（考 🟢 全部 + 🟡 doctor）

**开一个全新的 PowerShell 窗口**，不回头看任何笔记和练习，按下面顺序走完，每一步的输出原样抄进作答记录：

1. `pwd` —— 看自己现在站在哪个目录（它会打出一个两行的小表格，`----` 下面那一行就是路径，抄它。用 CMD 的同学改敲 `cd`，会直接打出一行路径）
2. `cd D:\agent\learning\flutter\exercises\dayB0` —— 走进练习目录
3. `dir` —— 确认 `hello.dart`、`broken1.dart`、`broken2.dart`、`solve` 都在
4. `dart run hello.dart` —— 跑导师的夹具
5. `dart analyze solve/hello.dart`，再 `dart run solve/hello.dart` —— 跑你自己那份
6. `flutter --version` —— 口头说出五个字段各是什么（写进作答记录，不用抄整段）
7. `flutter doctor` —— 每个带 `[!]` 的项写一句病因；一个都没有就写「全绿」，并用人话说末行那句是在汇报什么

检查点：7 步每步都有抄下来的输出或结论句。中间任何一步卡住，记下「卡在第几步 + 屏幕原文」，然后用 `03_red.md` 的两步定位法自己排查——排查过程本身写进作答记录，这比全跑通更有价值。第 4 步和第 5 步打出的文案应该不一样（一个是夹具的，一个是你的），这是「真的跑了两个文件」的证据。

### 混合二：断链与复链（考 🟡 PATH 实验 + 🟢 dart run + 🔴 归类）

在 PowerShell 里做。**先写四栏里的「我预测」，再动手。**

1. 留底：`Get-Command flutter | Select-Object -ExpandProperty Source`，抄下这一行路径
2. 预测：按 🟡 T02-1 第 3 步把 PATH 里带 flutter 的条目划掉后，在 `dayB0` 目录里敲 `dart run hello.dart`，会发生什么？
   - 我预测：＿＿＿＿＿＿，因为＿＿＿＿＿＿
   - 提示：`hello.dart` 这个文件明明在目录里躺着。再想想 🟡 里 `dart --version` 的下场。
3. 动手：执行 🟡 T02-1 那条 `$env:PATH = …`，然后敲 `dart run hello.dart`，把屏幕上的内容逐字抄进「实际」
4. 归类：这是环境层还是代码层？和 🔴 的哪一个现场是同一种病？写进「为什么」
5. 复链：关掉这个窗口，新开一个 PowerShell，`cd` 到 `dayB0`，先 `Get-Command flutter | Select-Object -ExpandProperty Source` 确认 flutter 回来了，再 `dart run hello.dart`——应该重新打出夹具的文案

「为什么」栏必须回答：PATH 摘掉以后，为什么连「文件存不存在」都轮不到被检查？这说明 flutter 和 dart 两个命令是什么居住关系？（证据就是你第 1 步抄到的那行路径，以及 🟡 第 1 步 `dir` 那个文件夹时看到的文件名。）
