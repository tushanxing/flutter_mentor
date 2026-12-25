# Day B0: 工具与环境 — 学习笔记（B 段 · 首日）

> **今日目标**：① 在终端里用 `dart run` 跑起一个 .dart 文件，改文案重跑看到输出变化；② 读懂 `flutter doctor` 的每一行——哪些是检查项、哪个是警告、今天要不要管；③ 会用 `where` / `Get-Command` 证明「flutter 从哪个文件夹来」；④ 看到「命令不认识」和红字报错，知道先查什么、再查什么。
>
> **验收物**：A. `dart run hello.dart` 两次输出（原文案 / 改文案后）逐字抄进作答记录；B. 你自己那次 `flutter doctor` 的输出全文，逐行贴「检查项 / 警告 / 汇总 / 不是检查项」的标签；C. `where flutter`（或 `Get-Command flutter`）的输出 + 一句你自己的解释。
> 
> **怎么读输出档案**：本笔记题头之后，每个代码块里的「输出 / 报错」都是导师 2026-12-17 在本机跑出来的原文，逐字复制，块前标了采集时刻；唯一例外是「A new version」方框，它是 2026-12-14 的旧档，已单独标日期。输出会随环境变（相对天数、此刻网络、开窗口的先后），你跑出来和这里不一样，先看该命令小节写的「哪些会变」。节选里出现的 `...` 是导师省略中间行留下的记号，不是输出的一部分；你自己抄输出时不要写 `...`，要么全抄，要么注明「中间省略 N 行」。
> 
> **命令白名单（硬红线）**：今天只教 `flutter doctor`、`flutter --version`、`dart --version`、`dart run`、`dart analyze`（只看末行），`--help` 可以接在上面任一命令后面；`where` / `Get-Command` / `type` 是查路工具，`cd` / `dir` 用来走目录，`pwd` 用来报出现在站在哪个目录。`flutter run` 只认名字、不实操；`flutter create` / `flutter devices` / `flutter upgrade` / `dart pub` / `setx` 一律不教、不碰。
> 
> **学员当日五件套（缺一件 B0 不算过关）**：
> 1. 练习落 `D:/agent/learning/flutter/exercises/dayB0/solve/`——你自己敲的 `hello.dart`、作答记录、解决卷三个文件，全部本人建、本人敲；
> 2. 每道改造实验的「预测栏」先写再动手——预测错了不扣分，跳过预测栏才扣分；
> 3. 报错三分类错题卡 ≥1：报错原文逐字抄 + 先判「环境层还是代码层」+ 再判「编译错 / 运行错 / 行为错」+ 修法，写进作答记录（这是你学习生涯的第一张错题卡，批改后归档到 `student-evidence/error-logs/`）；
> 4. §五 的口述 3 句各用一句自己的话写下来，存进 `D:/agent/learning/flutter-learning/shared/student-evidence/oral/dayB0.md`（文件由你自己新建）；
> 5. §十三 的自查题闭卷作答——先答题，再翻答案册。

---

## 一、今日阅读

### 1.1 读什么、按什么顺序

人话：今天只读三样——这份笔记的主干、两条官方页的规定、你自己的终端输出。

1. **本笔记 §二 → §七** 是主干，按顺序读。读完一节，合上笔记，去 `dayB0_questions.md` 里找那一节的问句，用自己的话答一遍；答不上就回去重读那一节。
2. **官方页两节**（各 5 分钟，中文站在 docs.flutter.cn 的「手动安装」页）：一节是「将 Flutter 添加到 PATH」，一节是「验证你的配置」。读的时候只想一件事：它说的每一步，在本机对应哪个文件夹、哪条命令？答案都在 §六。
3. **你自己跑出来的输出**：每跑一条命令，先和笔记里的档案对一眼，再抄进作答记录。对不上先别慌，看 §九 和 §十。

### 1.2 今天不读什么

- `flutter doctor -v` 四十行的每一项含义：今天只看 §6.2 圈出的那几行，其余留欠账（§十一）。
- Android、模拟器、真机的任何教程：B0 不往设备上跑东西。
- VS Code 的 Dart/Flutter 插件教程：装不装由你决定（§十一）。

### 1.3 官方页怎么用

官方页是「口径」：它规定 PATH 该配什么、doctor 的输出该怎么看。导师从镜像库里读过原文、摘了两句，放在 §6.4 和 §6.2。镜像比本机的 Flutter 版本旧，所以官方页里的**输出示例不要照抄**，以你本机跑出来的为准。

## 二、前置补课 / 纠错

你自学过 Python，今天要先拆掉两个隐含认知。这两处是环境概念，允许拿 Python 做成对类比（相同点 + 差异点）；从 §七 起，Dart 语法一律不类比。

### 2.1 「运行程序 = 找到文件，点它」

人话：在这套工具里，运行程序没有「双击」这一说，正规的开法是在终端里对 dart 说一句「把这个文件跑起来」。

- 相同点：两边都是「让一个程序去读源文件、从头执行」，文件本身都是纯文本。
- 差异点：你以前的运行方式是图形界面替你喊话；今天开始，喊话的人是你，喊话的地方是终端窗口。终端不是装饰，它是这套工具唯一的正门——后面每一天的「改一个值、重跑、看现象」都在这里做。
- 为什么要拆：把「运行」等同于「点文件」的人，第一次遇到红字会去找「哪个按钮按错了」，而不会去读红字里写的「文件、行、列」。

### 2.2 「装完就能用」

人话：一个命令敲下去能用，不是因为它装了，而是因为它所在的文件夹被登记进了 PATH。

- 相同点：Python 安装向导里那个「Add Python to PATH」勾选框，和 Flutter 的「把 bin 目录加进 PATH」做的是同一件事——往一张清单里登记文件夹。
- 差异点：Python 的安装向导替你勾；Flutter 的 SDK 是解压出来的文件夹，登记 PATH 这一步本机是单独做的（怎么做的今天不教，§六.4 只教你**验证**它做没做成）。
- 为什么要拆：没勾那个框的 Python 装了也喊不出来；同样的道理，PATH 没登记的 Flutter 装了也喊不出来——报错长得和「打错字」一模一样（§十.1）。

## 三、全局认知

### 3.1 终端是什么，为什么从它进

人话：终端是一个窗口，你打一行字，它当场执行一行，把结果打回给你看。

细一点的机制链：你敲的那行字，先交给窗口里一个叫 **shell** 的程序；shell 把它拆成「命令名 + 参数」，拿着 PATH 这张文件夹清单去找命令名对应的程序，找到就启动它，把参数递过去，再把程序的输出显示回窗口。Windows 自带的 shell 有两种——PowerShell 和 CMD；装了 Git 之后还多一种 Git Bash。三种 shell 读的是同一份 PATH，所以同一条命令在哪跑结果都一样，只是提示符长相和报错措辞不同（§八.4）。

为什么非要从终端进：① Flutter 的工具只提供命令行入口，SDK 文件夹里没有「运行」按钮；② 报错原文只有在终端里才完整可见；③ 以后每天的改造实验，全靠「改完 → 重跑 → 看现象」这个循环。你不需要背命令，只需要习惯：**想让我电脑干活，先把这句话说给 shell 听**。（本节出现的术语——终端、shell、PATH、参数——完整卡片在 §四。）

### 3.2 flutter 和 dart 到底是谁

人话：flutter 和 dart 不是两个软件，它们是同一个工具箱里的两件工具，各有一个门口。

本机证据（采集 2026-12-17 09:58，CMD 里 `dir "C:\app\flutter\bin"` 的节选，完整列表见 §6.4）：

```
2026/12/05  07:36             2,160 dart
2026/12/05  07:36             1,965 dart.bat
2026/12/05  07:36             2,385 flutter
2026/12/05  07:36             2,894 flutter-dev
2026/12/05  07:36             3,427 flutter-dev.bat
2026/12/05  07:36             3,080 flutter.bat
```

读法：同一个文件夹里**同时**躺着 `flutter` 和 `dart` 两套入口，每一套各有两个版本——无后缀的那个给 Git Bash 用，`.bat` 给 PowerShell 和 CMD 用。它们都住在 `C:\app\flutter` 这一个 SDK 文件夹里。表里还有 `flutter-dev`、`internal`、`mingit`、`cache` 几项，今天不解释（§十一）。

### 3.3 一条命令从敲下到出字的旅程

人话：你敲的每一行字，都要经过「拆字 → 找门 → 启动 → 回话」四站。

以 `dart run hello.dart` 为例：

| 站 | 发生了什么 | 谁在干 | 本笔记哪里有证据 |
|---|---|---|---|
| ① 拆字 | 把这行字拆成命令名 `dart` 和两个参数 `run`、`hello.dart` | shell | §四「命令行参数」 |
| ② 找门 | 拿 PATH 清单挨个文件夹找 `dart`，在 `C:\app\flutter\bin` 找到 `dart.bat` | shell | §6.4 |
| ③ 启动 | 运行 `dart.bat`，它再把真活交给 SDK 里的 dart 程序；dart 从你站的目录读 `hello.dart`，跳到 `main` 开始执行 | dart | §6.1、§7.2 |
| ④ 回话 | `print` 把字打到窗口；如果出错，错误信息也打在这里 | dart 或 shell | §六、§十 |

记住这张表，诊断就有了地图：出了问题，先问「卡在第几站」。卡在②，是 shell 在报错（它不认识命令）；到了③，是 dart 在报错（它认识命令，但不认识文件或代码）。

## 四、术语卡

| # | 叫什么 | 是什么（一句） | 像什么 |
|---|---|---|---|
| 1 | **终端**（terminal） | 一个窗口：你打一行字，它执行一行，把结果打回给你看 | 银行柜台：隔着玻璃说一句（打字），柜员办完把回执递出来（输出） |
| 2 | **shell**（命令解释器） | 住在终端窗口里、把「你打的那行字」翻译成「启动哪个程序、带什么参数」的那个程序；PowerShell、CMD、Git Bash 是三种不同的 shell | 翻译官：同一句人话，三个口音不同的翻译官——报错措辞各不相同，意思一样 |
| 3 | **提示符**（prompt） | shell 每轮开始前打出的「我准备好了」记号，如 PowerShell 的 `PS C:\>`、CMD 的 `C:\>`、Git Bash 的 `$` | 叫号屏：亮了才轮到你说话；它是屏幕上的状态，不是你要打的内容 |
| 4 | **工作目录** | 终端窗口「此刻站在」的那个文件夹；不带路径的文件名都从这里找 | 你现在站在哪个房间：喊「拿一下桌上的水杯」，只能拿到这个房间里的 |
| 5 | **环境变量** | 操作系统记着的一堆「名字 = 值」便签；每个新开的窗口在打开那一刻抄一份随身带，之后不再更新 | 公告栏：新员工入职时抄一份，之后公告栏改了，他手里那份不变 |
| 6 | **PATH** | 一个特殊的环境变量：一串用分号隔开的文件夹清单；你敲一个裸命令，shell 就按清单顺序挨个文件夹找同名程序，找到第一个就停 | 找人用的门牌号清单：先登记的先敲，敲到就停 |
| 7 | **命令行参数** | 跟在命令名后面的那些词，告诉程序「这一次具体要什么」 | 点单：「拿铁」是命令，「少冰、大杯」是参数（`flutter doctor -v` 的 `-v` 就是） |
| 8 | **SDK**（软件开发工具包） | 一个装好就全套能用的文件夹，编译器、命令行工具都在里面；本机的在 `C:\app\flutter` | 整箱工具：不是某一件工具，是开箱即用的一箱 |
| 9 | **编辑器** | 写代码、存代码的软件；本机装了 VS Code | 写字用的笔和纸：写完不会自动落纸，你不按保存，纸上就没有 |
| 10 | **.bat**（批处理脚本） | Windows 上的一种小脚本文件：敲它的名字，它就按里面写好的一串动作执行；`flutter`、`dart` 两个命令在 Windows 上的真身就是两个 .bat | 前台接待：你喊「flutter」，接待去里屋把真正干活的程序叫出来 |
| 11 | **编译错** | 代码还没开始跑，就被 dart 发现写法不对，根本跑不起来 | 稿子还没开演，导演就看出台词写错了，戏开不了 |
| 12 | **运行错** | 程序跑起来了，跑到一半炸掉 | 戏演到一半，演员忘词卡住 |
| 13 | **行为错** | 程序从头跑到尾，一句红字也没有，但结果不是你要的 | 戏顺利演完，演的却是别的剧本：没人报错，只有核对结果才发现 |
| 14 | **镜像站** | 官方资源在国内的「中转站」，下载 Flutter 资源时改从它这里拿；本机设的是 `storage.flutter-io.cn` 和 `pub.flutter-io.cn`（原理今天不讲，§十一） | 官方仓库在你家附近开的分仓：东西从那里发，路近（怎么做到的今天不展开） |

编译错、运行错、行为错合称**报错三分类**，从今天起每次报错都要先归类再修（§十.3）。

## 五、今天结束前要能口述的 3 句

每句都是人话句；「依据」是导师口述验收时指着追问的本机实测。

1. **「电脑不是天生认识 flutter 这个词：它是拿着 PATH 这张文件夹清单挨个找，在 `C:\app\flutter\bin` 里找到的。」**
   依据：§6.4——注册表 PATH 实查两栏都登记了 `C:\app\flutter\bin`；`where flutter` 列出的两行都指向这个文件夹。
2. **「flutter 和 dart 是一家的：它们都住在 `C:\app\flutter` 这一个文件夹里，各有一个 .bat 当门口。」**
   依据：§3.2 / §6.4——`dir` 列表里 `flutter`、`flutter.bat`、`dart`、`dart.bat` 躺在同一个 bin 目录；`Get-Command flutter` 查到的是 `C:\app\flutter\bin\flutter.bat`。
3. **「`dart run` 跑的是存过盘的那份文件：我改了字、存了盘、再跑，输出才变。」**
   依据：§6.1 改文案重跑实验——第一次打印「示例夹具：我是导师敲的那份，该你敲自己的了」，改文案并存盘后第二次打印「我把文案改了：这是第二版」。

## 六、核心命令详解

> 每条命令按「一句话本质 → 关键细节及为什么 → 本机真实输出 → 常见坑（为什么会踩）」讲。输出块全部为 2026-12-17 原文（标了采集时刻）；相对天数、网络状态这类会变的字，各小节单独说明。

### 6.1 `dart run hello.dart` —— 让 dart 把一个文件跑起来

**一句话本质**：你喊的是 dart，干活的也是 dart——它读磁盘上的那个文件，从 main 开始一句句执行，把 print 的字打到屏幕上。

**关键细节及为什么**：

- 三个词各管一件事：`dart` 是命令名，shell 按 PATH 去找它；`run` 是第一个参数，意思是「运行」；`hello.dart` 是第二个参数，意思是「运行这个文件」。参数的顺序有意义，不能调。
- 文件按「你此刻站在哪个文件夹」找（工作目录）。站在 `exercises/dayB0` 里敲 `dart run hello.dart` 就能找到；站在别处，要么先走过去，要么把路径写全。
- 跑的是**磁盘上那一版**文件。编辑器里改了没存盘 = 磁盘没变 = 输出不变，下面的实验 ② 就是证据。
- 报错要看「是谁在说话」。`Could not find file` 这种话是 dart 说的——dart 能开口，说明它已经被找到并启动了，PATH 没有问题；问题出在文件名或你站的目录。

**本机真实输出**：

夹具是 `D:/agent/learning/flutter/exercises/dayB0/hello.dart`，导师放好的，只许跑、只许看，不许改：

```dart
// hello.dart —— B0 示例夹具（不要改这个文件，看懂结构后自己去 solve/ 敲一份）
// 一个最小 Dart 程序就三样东西：
//   1. void main() {          —— 程序入口，Dart 从这里开始执行
//   2.   print('……');         —— 把引号里的文字打印到终端
//   3. }                      —— 收尾的大括号

void main() {
  // 这格填什么：任意一句话，中文英文都行，写在引号里。
  // 这里只是示例文案——你要在 solve/hello.dart 里换成自己拟的文案。
  print('示例夹具：我是导师敲的那份，该你敲自己的了');
}
```

① 先检查、再运行（采集 2026-12-17，在 `exercises/dayB0` 目录内）：

```
Analyzing hello.dart...
No issues found!
```

```
示例夹具：我是导师敲的那份，该你敲自己的了
```

① 的补充（真实窗口首跑，实测 2026-12-17 11:00）：上面这段输出是在「这台电脑已经跑过 dart 命令」的窗口里采的。一台从没在终端里跑过 dart 命令的电脑，第一次敲 `dart run` 时，那行中文的**上方**会先出现约 15 行英文，第一行是 `The Dart CLI developer tool uses Google Analytics to report usage and diagnostic`，最后一句是一个 Privacy Policy 网址——这是 dart 工具首次运行时的一次性隐私告知，不是报错；再开一个窗口跑就不出现了。它建议的 `dart --disable-analytics` 不在今天白名单里。同一轮实测还确认：中文文案在 PowerShell 窗口里显示正常，因为 dart 启动时把窗口的代码页切成了 UTF-8（65001），你不需要做任何设置。

② 改文案重跑实验（采集 2026-12-17 10:00，git-bash）：把 print 里的文案改成另一句、**存盘**、再跑：

```dart
// hello.dart —— 「改文案重跑」实验用（scratch 副本，不是夹具）
void main() {
  print('我把文案改了：这是第二版');
}
```

```
我把文案改了：这是第二版
```

结论：`dart run` 跑的是**磁盘上那一版**文件，编辑器里改了没存盘 = 磁盘没变 = 输出不变。

③ 三种「找不到」（采集 2026-12-17，报错原文；方括号行是导师加的病例标签，其余为原文）：

```
[病例 1：站在没有 hello.dart 的目录，敲 dart run hello.dart]
Could not find file `hello.dart`

[病例 2：敲 dart run nothere.dart（文件名不存在）]
Could not find file `nothere.dart`

[病例 3：漏写后缀，敲 dart run hello]
Found no `pubspec.yaml` file in `D:\agent\learning\flutter\exercises\dayB0` or parent directories
```

读法：病例 1 和 2 是同一句话——dart 不会告诉你「你是不是站错了」，只说「没找到」；病例 3 完全换了措辞，因为漏了后缀，dart **不把 `hello` 当文件名**，而是把它当成「包名」去找一个叫 `pubspec.yaml` 的配置文件——报错字面完全不像扩展名问题。

**常见坑（为什么会踩）**：

1. **站错目录** → `Could not find file`。为什么会踩：你在文件管理器里进的是文件夹 A，终端窗口站在 B，两边不同步；终端只认自己窗口里站的那个目录。
2. **漏了 `.dart` 后缀** → `Found no pubspec.yaml`。为什么会踩：报错一个字不提扩展名，还冒出一个没学过的词 `pubspec.yaml`，人会往「我是不是少装了什么」想。记住：**看到 pubspec 这行红字，第一嫌疑是少打了 `.dart`**（pubspec 是什么 B3 再讲）。
3. **没存盘就跑** → 输出还是旧文案，一句红字也没有。为什么会踩：编辑器默认不自动保存，屏幕上明明是新文案，dart 读的却是磁盘上的旧版。这类「跑通但不对」叫行为错（§十.3）。

### 6.2 `flutter doctor` —— 给开发环境做体检

**一句话本质**：把「写 Flutter 需要的每一样东西」逐项检查一遍，用记号打分，**只报告，不修改任何东西**。

**关键细节及为什么**：

- 输出里只有 `[` 开头的行才是检查项。其余三种行都不是：顶部的下载来源提示行、`Doctor summary (to see all details, run flutter doctor -v):` 这句说明、末尾的汇总行。
- 记号有三种：`[√]` = 这一项合格；`[!]` = 这一项有情况，但不拦路；`[✗]` = 这一项缺失或不合格（本机两次都没出现 `[✗]`，它的长相以官方页为准，官方原句用的是 `[✓]`，本机打出来的是 `[√]`，一个意思）。
- 检查项下面**缩进的 `X` 行** = 这一项的具体病因。读警告就是读这一行，不是读方括号。
- 末尾汇总行有两种长相：全部合格是 `• No issues found!`；有情况是 `! Doctor found issues in N category.`（N = 有情况的类别数）。**别拿「命令有没有正常结束」当判据**，要读这几行字——有警告那次命令也是正常结束的。
- 它检查的是「这个窗口、这一刻」的环境：网络此刻通不通、这个窗口手里的 PATH 便签是新是旧，都会写进体检单。所以 doctor 的输出不是「这台机器的定论」。

**本机真实输出**（同一台机器，三分钟内两次）：

样本 1（采集 2026-12-17 09:50，有 1 项警告）：

```
Flutter assets will be downloaded from https://storage.flutter-io.cn. Make sure you trust this source!
Doctor summary (to see all details, run flutter doctor -v):
[√] Flutter (Channel stable, 3.50.2, on Microsoft Windows [版本 10.0.26300.10251], locale zh-CN)
[√] Windows Version (Windows 11 or higher, 26H2, 2009)
[√] Android toolchain - develop for Android devices (Android SDK version 36.1.0)
[√] Chrome - develop for the web
[√] Visual Studio - develop Windows apps (Visual Studio 生成工具 2022 17.14.45)
[√] Connected device (3 available)
[!] Network resources
    X An HTTP error occurred while checking "https://github.com/": 信号灯超时时间已到

! Doctor found issues in 1 category.
```

样本 2（采集 2026-12-17 09:53，三分钟后重跑，全绿）：

```
Flutter assets will be downloaded from https://storage.flutter-io.cn. Make sure you trust this source!
Doctor summary (to see all details, run flutter doctor -v):
[√] Flutter (Channel stable, 3.50.2, on Microsoft Windows [版本 10.0.26300.10251], locale zh-CN)
[√] Windows Version (Windows 11 or higher, 26H2, 2009)
[√] Android toolchain - develop for Android devices (Android SDK version 36.1.0)
[√] Chrome - develop for the web
[√] Visual Studio - develop Windows apps (Visual Studio 生成工具 2022 17.14.45)
[√] Connected device (3 available)
[√] Network resources

• No issues found!
```

教学点：**同一台机器三分钟内两种结果**。`Network resources` 这一项取决于此刻网络通不通（它去访问 github.com），不是环境坏了。

**逐行解释**（以样本 1 为例；你的作业是把你**自己那次**的输出抄下来，照这张表逐行贴标签）：

| 行（原文开头） | 是什么 | 是检查项吗 | 记号 | 今天要不要管 |
|---|---|---|---|---|
| `Flutter assets will be downloaded from https://storage.flutter-io.cn...` | 镜像站提示：以后下载 Flutter 资源都走这个国内地址，它先告诉你一声 | 不是 | — | 不用管，知道它是啥就行 |
| `Doctor summary (to see all details, run flutter doctor -v):` | 说明这是摘要版，想看明细加 `-v` | 不是 | — | 不用管 |
| `[√] Flutter (Channel stable, 3.50.2, ...)` | SDK 本体：版本 3.50.2、stable 稳定版通道、装在 Windows 上、系统语言中文 | 是 | √ | **今天唯一必须 √ 的一项** |
| `[√] Windows Version (Windows 11 or higher, 26H2, 2009)` | Windows 版本够不够新（做 Windows 桌面应用的前提） | 是 | √ | 不用管 |
| `[√] Android toolchain - develop for Android devices (Android SDK version 36.1.0)` | Android 工具链（做手机 App 的前提） | 是 | √ | 不用管 |
| `[√] Chrome - develop for the web` | Chrome 浏览器（做网页版的前提） | 是 | √ | 不用管 |
| `[√] Visual Studio - develop Windows apps (...)` | Visual Studio 生成工具（做 Windows 桌面应用的前提） | 是 | √ | 不用管 |
| `[√] Connected device (3 available)` | 此刻能当「运行目标」的设备有 3 台（明细在 `-v` 里） | 是 | √ | 不用管，B0 不往设备上跑 |
| `[!] Network resources` | 此刻能不能连上几个国外站点 | 是 | ! | **可以先记欠账**（下面解释） |
| `    X An HTTP error occurred while checking "https://github.com/": 信号灯超时时间已到` | 上一项的病因：访问 github.com 超时 | 不是（病因行） | X | 随上一项 |
| `! Doctor found issues in 1 category.` | 汇总：有 1 个类别有情况 | 不是（汇总行） | — | 读懂数字即可 |

**哪些警告可以先记欠账**：

- 官方口径（Add-to-PATH 页「Validate your setup」节原句）：\"You only need checkmarks (`[✓]`) for **Flutter** and the platforms you plan to target ... You can safely ignore `[!]` or `[✗]` warnings for tools like Android Studio or Xcode until you're ready to target those platforms.\" 翻译：只要 **Flutter** 本体和你打算做的那个平台是勾，其他平台的 `[!]`、`[✗]` 可以先不管。
- B0 的判断标准一句话：**这条警告拦不拦今天的活**。今天只跑本地 .dart 文件，一次下载都不做，所以只有 `Flutter` 那一项的 `[√]` 是必须的；`Network resources` 的 `[!]` 不拦路，记进欠账（§十一）。以后真遇到下载超时，它才是第一嫌疑。
- 考点（书里的输出已过时）：⑦《从零基础到精通Flutter开发》2.1.7 的示例是 Flutter 2.0.4 / macOS 时代的输出，含 `[√] Xcode`、`[√] VS Code (version 1.57.1)` 两行；本机 3.50.2 / Windows 的输出没有这两行，多了 `Windows Version` 和 `Visual Studio - develop Windows apps` 两行。书的「看到叉号就要查」这个读法可以借，输出样子不能照抄。

**`flutter doctor -v`**（采集 2026-12-17 09:53，全绿详细版；首行同样是镜像站提示，与摘要版相同，不重复贴）：

```
[√] Flutter (Channel stable, 3.50.2, on Microsoft Windows [版本 10.0.26300.10251], locale zh-CN) [659ms]
    • Flutter version 3.50.2 on channel stable at C:\app\flutter
    • Upstream repository https://github.com/flutter/flutter.git
    • Framework revision 7ba05ddf9b (12 days ago), 2026-12-04 15:16:04 -0800
    • Engine revision 243fd89367
    • Dart version 3.14.2
    • DevTools version 2.61.0
    • Pub download mirror https://pub.flutter-io.cn
    • Flutter download mirror https://storage.flutter-io.cn
    • Feature flags: enable-web, enable-linux-desktop, enable-macos-desktop, enable-windows-desktop, enable-android, enable-ios, cli-animations, enable-native-assets, enable-record-use, enable-swift-package-manager, omit-legacy-version-file, enable-lldb-debugging, enable-uiscene-migration

[√] Windows Version (Windows 11 or higher, 26H2, 2009) [2.3s]

[√] Android toolchain - develop for Android devices (Android SDK version 36.1.0) [797ms]
    • Android SDK at C:\app\android-sdk
    • Emulator version unknown
    • Platform android-36, build-tools 36.1.0
    • ANDROID_HOME = C:\app\android-sdk
    • Java binary at: C:\app\jdk\bin\java
      This JDK is specified by the JAVA_HOME environment variable.
      To manually set the JDK path, use: `flutter config --jdk-dir="path/to/jdk"`.
    • Java version OpenJDK Runtime Environment (build 17+35-2724)
    • All Android licenses accepted.

[√] Chrome - develop for the web [335ms]
    • Chrome at C:\Program Files\Google\Chrome\Application\chrome.exe

[√] Visual Studio - develop Windows apps (Visual Studio 生成工具 2022 17.14.45) [334ms]
    • Visual Studio at C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools
    • Visual Studio 生成工具 2022 version 17.14.37906.3
    • Windows 10 SDK version 10.0.26100.0

[√] Connected device (3 available) [706ms]
    • Windows (desktop) • windows • windows-x64    • Microsoft Windows [版本 10.0.26300.10251]
    • Chrome (web)      • chrome  • web-javascript • Google Chrome 158.0.8127.109
    • Edge (web)        • edge    • web-javascript • Microsoft Edge 159.0.4402.55

[√] Network resources [975ms]
    • All expected network resources are available.

• No issues found!
```

`-v` 今天只看这几行，其余（Feature flags、ANDROID_HOME、JDK、licenses、Windows 10 SDK……）留到用到的日子再讲（§十一）：

- `• Flutter version 3.50.2 on channel stable at C:\app\flutter`：SDK 本体在哪、什么版本——和 §3.2 的 bin 目录对得上。
- `• Dart version 3.14.2`：这套 SDK 自带的 Dart 版本——和 §6.3 的两处对得上。
- `• Pub download mirror https://pub.flutter-io.cn` 与 `• Flutter download mirror https://storage.flutter-io.cn`：两个镜像地址，首行那句提示说的就是第二行这个。
- `[√] Connected device (3 available)` 下面三行：三台设备分别是 Windows 桌面、Chrome、Edge。没有手机，因为没连真机也没开模拟器，B0 也不需要。
- `[√] Network resources` 下面 `• All expected network resources are available.`：这次全绿，是因为三分钟后网络通了。

**常见坑（为什么会踩）**：

1. **把 `[!]` 当成「装坏了」慌着修** → 为什么会踩：只看到黄色感叹号，没读它下面那行病因说的是什么；`[!]` 只代表「有情况」，`Network resources` 这种警告今天可以明确不管。
2. **把首行的镜像站提示当报错** → 为什么会踩：它是英文、出现在最顶上、还带着一个网址，看着像出错；其实它只是在说「下载走这个地址」。
3. **拿上一次的 doctor 截图当定论** → 为什么会踩：网络检查项时通时不通（本机三分钟内就变了两次）；要下结论，就现在、在一个新窗口里重跑一次。
4. **以为 doctor 会帮你装缺的东西** → 为什么会踩：名字叫 doctor，容易联想成「一键修复」；它只体检，每项提示里给的是让你自己去做的动作。

### 6.3 `flutter --version` / `dart --version` —— 报身份，不体检

**一句话本质**：只回答「我是哪个版本、自带的 Dart 是哪个版本」，几行就完，不检查其他任何东西。

**关键细节及为什么**：

- `--version` 是命令行参数，两个横杠是「长参数」的写法。它和 doctor 的分工：**只想确认「命令行认识 flutter 吗、版本对吗」用 `--version`；想知道「环境缺什么」才用 `doctor`**（§八.1）。
- `flutter --version` 四行，每行一个字段：第 1 行 Flutter 版本 + 通道 + 来源仓库；第 2 行 Framework（框架层）的版本指纹和时间；第 3 行 Engine（引擎层）的指纹和时间；第 4 行 Tools——自带的 Dart 版本和 DevTools 版本。
- 第 4 行的 `Dart 3.14.2` 就是 `dart --version` 报的那个数，也是 `flutter doctor -v` 里 `• Dart version 3.14.2` 那一行。三处同一个数，因为 dart 不是另装的，它就在这套 SDK 里（§3.2）——**这就是为什么今天跑 `dart` 不需要另外装任何东西**。
- 会变的字：`(12 days ago)` 这种相对天数随日期变；版本号、指纹不变。
- 时有时无的项：顶部那个「A new version of Flutter is available」方框。下面两种结果都贴了。

**本机真实输出**：

`flutter --version`（采集 2026-12-17 09:50 与 09:53 两次，输出相同；两次都**没有**出现新版本方框）：

```
Flutter 3.50.2 • channel stable • https://github.com/flutter/flutter.git
Framework • revision 7ba05ddf9b (12 days ago) • 2026-12-04 15:16:04 -0800
Engine • hash 30b324ad2b91dcbebcffcb12b29235730e06170e (revision 243fd89367) (14 days ago) • 2026-12-02 22:13:26.000Z
Tools • Dart 3.14.2 • DevTools 2.61.0
```

有时会出现的另一种结果（**旧档，采集 2026-12-14**；注意它的相对天数是 9 天 / 11 天，三天后就成了上面的 12 天 / 14 天）：

```
┌─────────────────────────────────────────────────────────┐
│ A new version of Flutter is available!                  │
│                                                         │
│ To update to the latest version, run "flutter upgrade". │
└─────────────────────────────────────────────────────────┘
Flutter 3.50.2 • channel stable • https://github.com/flutter/flutter.git
Framework • revision 7ba05ddf9b (9 days ago) • 2026-12-04 15:16:04 -0800
Engine • hash 30b324ad2b91dcbebcffcb12b29235730e06170e (revision 243fd89367) (11 days ago) • 2026-12-02 22:13:26.000Z
Tools • Dart 3.14.2 • DevTools 2.61.0
```

`dart --version`（采集 2026-12-17 09:50）：

```
Dart SDK version: 3.14.2 (stable) (Tue Dec 1 00:07:37 2026 -0800) on "windows_x64"
```

读法：版本 3.14.2、stable 通道、构建时间（`-0800` 是时区）、平台 windows_x64。

**常见坑（为什么会踩）**：

1. **看到方框就照着去跑 `flutter upgrade`** → 为什么会踩：方框用祈使句给了一条现成命令，看起来像「系统要求你做的下一步」；其实它只是「有新版本可下」的提醒。一升级，整套 SDK 就换成另一个版本，讲义里的版本号和报错原文都可能对不上。**本课程统一停在 3.50.2，方框出现时不理会**；`flutter upgrade` 不在白名单里。
2. **拿它能跑当「环境 OK」的证据** → 为什么会踩：它能跑只证明 PATH 认得 flutter，证明不了 Android、Chrome 那些组件到位——那是 doctor 的活。
3. **把 `(12 days ago)` 当成「版本太旧」** → 为什么会踩：这是「这个版本是多少天前发布的」，每天都在变，和旧不旧没关系；旧不旧看的是有没有方框。

### 6.4 `where` / `Get-Command` / `type` —— 查「这个命令到底从哪个文件夹来」

**一句话本质**：系统自带的「查户口」命令——告诉你在你这个窗口里，shell 顺着 PATH 最后抓到的是哪个文件。

**关键细节及为什么**：

- 三种终端各有一条查路命令：CMD 用 `where`，PowerShell 用 `Get-Command`（`where` 也能用），Git Bash 用 `type`。它们是 §十.1 两步定位法的第 2 步，也是你以后区分「我跑的到底是哪套工具」的照妖镜。
- `where` 会把 PATH 里**所有**同名文件按顺序列出来，排最前的就是实际执行的；`Get-Command` 只报实际执行的那一个；`type` 回答「这个名字在 shell 眼里是什么」。
- 查到的路径里带着 `C:\app\flutter\bin`，就说明这个文件夹在 PATH 里——因为 shell 是按 PATH 找到的它。
- 注意：`type` 是 Git Bash 的查路命令；CMD 里同名的 `type` 是另一个意思（显示文件内容），CMD 里请用 `where`（这是常识提醒，本机未单独实测）。

**本机真实输出**（证据链，采集 2026-12-17）：

| 命令 | 在哪种终端敲 | 输出（逐字） | 采集 |
|---|---|---|---|
| `where flutter` | CMD | 两行：`C:\app\flutter\bin\flutter`、`C:\app\flutter\bin\flutter.bat` | 09:58 |
| `where dart` | CMD | 两行：`C:\app\flutter\bin\dart`、`C:\app\flutter\bin\dart.bat` | 09:58 |
| `Get-Command flutter \| Select-Object -ExpandProperty Source` | PowerShell | `C:\app\flutter\bin\flutter.bat` | 09:53 |
| `type flutter` | Git Bash | `flutter is /c/app/flutter/bin/flutter` | 09:53 |

再看文件夹里到底有什么（CMD，`dir "C:\app\flutter\bin"`，采集 09:58）：

```
 驱动器 C 中的卷没有标签。
 卷的序列号是 1857-D764

 C:\app\flutter\bin 的目录

2026/12/05  07:39    <DIR>          .
2026/12/08  16:22    <DIR>          ..
2026/12/17  09:59    <DIR>          cache
2026/12/05  07:36             2,160 dart
2026/12/05  07:36             1,965 dart.bat
2026/12/05  07:36             2,385 flutter
2026/12/05  07:36             2,894 flutter-dev
2026/12/05  07:36             3,427 flutter-dev.bat
2026/12/05  07:36             3,080 flutter.bat
2026/12/05  07:36    <DIR>          internal
2026/12/05  07:39    <DIR>          mingit
               6 个文件         15,911 字节
               5 个目录 296,339,947,520 可用字节
```

读法：

- `where` 列出的 `flutter` 与 `flutter.bat` 两条，就是上表里无后缀和 `.bat` 两个文件。CMD 和 PowerShell 实际执行的是 `.bat`（`Get-Command` 查到的就是它）；无后缀的那个是给 Git Bash 用的——`type flutter` 回答的正是它（`/c/app/flutter/bin/flutter` 是 Git Bash 写 `C:\app\flutter\bin\flutter` 的方式）。
- `flutter`、`dart` 两套入口同住一个文件夹，都是 2026/12/05 同一分钟装进来的——它们是一套 SDK 的两件工具。
- 官方口径（Add-to-PATH 页原句）：\"add the Flutter SDK's `bin` directory to your `PATH` environment variable. Adding Flutter to your `PATH` allows you to use the `flutter` and `dart` command-line tools in terminals and IDEs.\" 翻译：把 SDK 的 bin 目录加进 PATH，是为了让你能在终端里用 `flutter` 和 `dart` 这两个命令。Windows 页原句：\"To run `flutter` and `dart` commands in a terminal on Windows, add the Flutter SDK's `bin` directory to the `Path` environment variable.\"

最后看 PATH 本身（注册表实查，学员新开窗口的视角，采集 09:53）：

```
MACHINE index=11 C:\app\flutter\bin
USER index=11 C:\app\flutter\bin
```

读法：机器级（MACHINE）和用户级（USER）两栏 PATH 里各登记了一条 `C:\app\flutter\bin`，两条重复无害。证据链到此闭合：**PATH 里有这个文件夹 → 文件夹里有 flutter.bat → 所以你敲 `flutter` 能跑**。

**常见坑（为什么会踩）**：

1. **在 PowerShell 里打 `which flutter`** → 为什么会踩：`which` 是 Linux/Mac 教程里的习惯，本机 PowerShell 没有这条命令，会得到一句「不认识」（§十.1 第 1 步的现场）。
2. **查到两个同名结果就慌** → 为什么会踩：不知道 `where` 是「按 PATH 顺序全列出来」，第一个才是被执行的。
3. **以为 `flutter` 和 `dart` 各自独立安装** → 为什么会踩：命令行里它们是两个词，看着像两个软件；`dir` 一看就明白它们住在一起。

### 6.5 `--help` —— 不会就问

**一句话本质**：在任一命令后面加 `--help`（或简写 `-h`），它就把自己「是干什么的、怎么拼、有哪些参数」打印出来——这是你以后唯一必须记住的自助办法。

**关键细节及为什么**：

- 读 help 的顺序：先看第一行（这句命令干什么）→ 再看 `Usage:` 行（怎么拼）→ 最后在参数表里找你要的那个词。
- `-h` 是 `--help` 的简写，两者等价（`flutter doctor --help` 的参数表第一行就写着）。
- 记不住某个参数怎么写，不要猜，问 help；猜错的代价是又一句「不认识」。

**本机真实输出**（节选，采集 2026-12-17；`...` 是导师省略中间行留下的记号）：

`dart --help` 首行与相关行：

```
A command-line utility for Dart development.

Usage: dart <command|dart-file> [arguments]
...
  run         Run a Dart program from a file or a local or remote package.
...
  analyze     Analyze Dart code in a directory.
...
See https://dart.dev/tools/dart-tool for detailed documentation.
```

读法：第一行说 dart 是干什么的；`Usage:` 行告诉你 dart 后面跟「一个子命令或一个 dart 文件」再加参数；参数表里能查到 `run` 和 `analyze` 各是干什么的。

`dart run --help` 开头：

```
Run a Dart program from a file or a local or remote package.

Usage:

Running a local script or package executable:
  dart run [vm-options] <dart-file>|<local-package>[:<executable>] args
...
<dart-file>
  A path to a Dart script (e.g., `bin/main.dart`).
```

读法：`<dart-file>` 那一段回答了「文件该怎么写」——一个 Dart 脚本的路径，比如 `bin/main.dart`。方括号里的 `[vm-options]` 今天不用管。

`flutter doctor --help` 全文：

```
Show information about the installed tooling.

Global options:
-h, --help                  Print this usage information.
-v, --verbose               Noisy logging, including all shell commands executed.
                            If used with "--help", shows hidden options. If used with "flutter doctor", shows additional diagnostic information. (Use "-vv" to force verbose logging in those cases.)
-d, --device-id             Target device id or name (prefixes allowed).
    --version               Reports the version of this tool.
    --enable-analytics      Enable telemetry reporting each time a flutter or dart command runs.
    --disable-analytics     Disable telemetry reporting each time a flutter or dart command runs, until it is re-enabled.
    --suppress-analytics    Suppress analytics reporting for the current CLI invocation.

Usage: flutter doctor [arguments]
-h, --help                Print this usage information.
    --android-licenses    Run the Android SDK manager tool to accept the SDK's licenses.

Run "flutter help" to see global options.
```

读法：第一行「Show information about the installed tooling」就是 doctor 的一句话本质；`-v, --verbose` 那一行解释了 `-v` 为什么能看到更多诊断信息；`--android-licenses` 和 analytics 三项今天不碰。

`flutter --help` 里 doctor 那一行：

```
doctor            Show information about the installed tooling.
```

读法：忘了有哪些子命令，`flutter --help` 会把整张清单列出来，每行一句说明。

**常见坑（为什么会踩）**：

1. **少打两个横杠，敲成 `flutter version`** → 为什么会踩：`--version` 是「选项」（双横杠开头），`version` 却不是 flutter 认识的子命令。本机旧档（采集 2026-12-14）的报错原文：

   ```
   Could not find a command named "version".
   Run 'flutter -h' (or 'flutter <command> -h') for available flutter commands and options.
   ```

   注意报错本身就在教你自助：它让你去问 `-h`。

2. **对着 help 全文从头读到尾** → 为什么会踩：help 是字典不是课文；先带着问题（「文件参数怎么写」），再去找那一行。

### 6.6 `dart analyze hello.dart` —— 只读不跑地挑写法毛病

**一句话本质**：请 dart 把文件**读一遍但不运行**，把写法上的毛病列出来；没问题就回一句 `No issues found!`。

**关键细节及为什么**：

- 它和 `dart run` 各管一段：analyze 只看写法，run 才真的执行。写法没毛病 ≠ 能跑——§十.2 的 `mian` 病例就是硬证据。
- 今天只看末行：`No issues found!` = 通过；`N issues found.` = 有 N 处问题。中间每条怎么逐条读，B1 再教。

**本机真实输出**（夹具，采集 2026-12-17）：

```
Analyzing hello.dart...
No issues found!
```

**常见坑（为什么会踩）**：

1. **analyze 绿了就直接当成「能跑」** → 为什么会踩：它不检查「入口叫不叫 main」这类运行时才提的要求（§十.2）。
2. **改完文件只跑 analyze 不跑 run** → 为什么会踩：analyze 不会执行 print，你看不到输出，也就发现不了行为错。

## 七、🔤 今天的 Dart 语法

今天唯一的 Dart 程序就是 §6.1 的 hello.dart。下面把它用到的每个构造逐个讲透，**不类比任何其他语言**。每个小例都只用本机实测过的代码形态；小例里「第 N 行」指的是 §6.1 夹具的行号。

### 7.1 注释：`//`

**语法本质**：两个斜杠 `//` 写在行首，这一整行就是注释——写给人看，dart 运行时完全跳过。

**本笔记哪里用到**：夹具第 1–5 行（文件说明）、第 8–9 行（main 里 print 上方的说明）。运行结果只打印了第 10 行那句文案，注释一个字都没出现——这就是「跳过」的证据。

**3 行内小例**（注释行不算代码行；形态同夹具第 7–11 行）：

```dart
void main() {
  // 这一行是注释，电脑跳过不执行
  print('你好');
}
```

### 7.2 入口：`void main() {}`

**语法本质**：`main` 是程序的起跑线——dart 运行一个文件时，直接找名叫 `main` 的这一段，从它花括号里的第一行开始执行；`void` 在这里表示「这段程序不向任何人交回一个值」（有没有返回值 B7 再讲）；`()` 表示启动它不需要递东西；`{` 到 `}` 圈出这段的范围。

**本笔记哪里用到**：夹具第 7 行 `void main() {` 和第 11 行 `}`。

**3 行内小例**（形态同 C6 病例，采集 2026-12-17 10:00，analyze `No issues found!`，run 输出 `你好`）：

```dart
void main() {
  print('你好');
}
```

**拼错名字会怎样**：把 `main` 拼成 `mian`（C5 病例，采集 2026-12-17 10:00）：

```dart
void mian() { print("你好"); }
```

```
--- dart analyze ---
Analyzing e8_misnamed_main.dart...
No issues found!
--- dart run ---
Invoked Dart programs must have a 'main' function defined:
https://dart.dev/to/main-function
```

读法：analyze 说没问题——因为 `mian` 是个合法的名字，写法上没毛病；run 却拒绝运行——因为 dart 只认叫 `main` 的入口。**写法没毛病 ≠ 能跑**，这是「analyze 与 run 各管一段」的硬证据（§十.2）。这个病例也顺便证明：整段程序写在一行、不加缩进，analyze 一样不挑——花括号才是语法，换行和缩进只是给人看的（§7.6）。

### 7.3 打印：`print('...')`

**语法本质**：`print` 把括号里的内容显示到终端，然后换行。括号里放一个用引号包住的字符串，打印出来的就是引号里的字，一个不差。

**本笔记哪里用到**：夹具第 10 行；§6.1 实验 ② 的文案改了，输出就跟着变。

**3 行内小例**（形态同 §6.1 实验 ②，采集 2026-12-17 10:00，输出 `我把文案改了：这是第二版`）：

```dart
void main() {
  print('我把文案改了：这是第二版');
}
```

### 7.4 分号：`;`

**语法本质**：分号是一条语句的句号——`print(...)` 这一句写完了，末尾必须用 `;` 收尾。

**本笔记哪里用到**：夹具第 10 行末尾。

**3 行内小例**（同 C6 病例，末尾分号不能少）：

```dart
void main() {
  print('你好');
}
```

**漏了会怎样**（C3 病例 `print("你好")`，第 2 行，采集 2026-12-17 10:00）：

```
--- dart analyze ---
Analyzing e6_missing_semicolon.dart...

  error - e6_missing_semicolon.dart:2:13 - Expected to find ';'. - expected_token

1 issue found.
--- dart run ---
e6_missing_semicolon.dart:2:13: Error: Expected ';' after this.
  print("你好")
            ^
```

读法：analyze 和 run 说的是同一件事——在第 2 行第 13 列附近，它期望一个 `;`。`^` 指着它认为「该有分号」的位置（`)` 的后面）。

### 7.5 引号：单引号 `'...'` 与双引号 `"..."` 都合法，但必须是半角

**语法本质**：引号用来包住一段文字（字符串）。半角单引号 `'` 和半角双引号 `"` 都是合法的包法，一对引号必须同种、首尾配对；中文输入法打出的全角引号 `‘ ’ “ ”` 不是 Dart 的引号，放进去就是错。

**本笔记哪里用到**：夹具第 10 行用的是单引号；C1、C3、C4、C7 病例用的是双引号。

**3 行内小例**（C6 病例，单引号，采集 2026-12-17 10:00，analyze `No issues found!`，run 输出 `你好`）：

```dart
void main() {
  print('你好');
}
```

双引号合法的证据来自 C1 病例：`print("你好")；` 这一行 analyze 报的全是分号的毛病（第 13、14 列），对第 9 列和第 12 列的两个 `"` 一字不提——说明 `"你好"` 被当成了一个合格的字符串。C7 病例的报错也在说这件事：`String starting with " must end with ".`——`"` 被当作字符串的开头，要求有一个配对的结尾。本机没有「整行双引号正常跑通」的单独档案，这个对照实验留给你在练习里自己做。

**全角引号会怎样**（C2 病例 `print(“你好”);`，第 2 行，采集 2026-12-17 10:00）：

```
--- dart analyze ---
Analyzing e5_fullwidth_quote.dart...

  error - e5_fullwidth_quote.dart:2:9 - Illegal character '8220'. - illegal_character
  error - e5_fullwidth_quote.dart:2:9 - Undefined name '“你好”'. Try correcting the name to one that is defined, or defining the name. - undefined_identifier
  error - e5_fullwidth_quote.dart:2:10 - Illegal character '20320'. - illegal_character
  error - e5_fullwidth_quote.dart:2:11 - Illegal character '22909'. - illegal_character
  error - e5_fullwidth_quote.dart:2:12 - Illegal character '8221'. - illegal_character

5 issues found.
--- dart run ---
e5_fullwidth_quote.dart:2:9: Error: The non-ASCII character '“' (U+201C) can't be used in identifiers, only in strings and comments.
Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).
  print(“你好”);
        ^
e5_fullwidth_quote.dart:2:10: Error: The non-ASCII character '你' (U+4F60) can't be used in identifiers, only in strings and comments.
Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).
  print(“你好”);
         ^
e5_fullwidth_quote.dart:2:11: Error: The non-ASCII character '好' (U+597D) can't be used in identifiers, only in strings and comments.
Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).
  print(“你好”);
          ^
e5_fullwidth_quote.dart:2:12: Error: The non-ASCII character '”' (U+201D) can't be used in identifiers, only in strings and comments.
Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).
  print(“你好”);
           ^
e5_fullwidth_quote.dart:2:9: Error: Undefined name '“你好”'.
  print(“你好”);
        ^^^^
```

读法：全角引号在 dart 眼里不是引号，于是 `你好` 两个字失去了引号的保护，被当成「名字」来读——所以连中文都报了 `non-ASCII character`。**中文只能待在半角引号里面**；引号外面出现中文，就是这个下场。

### 7.6 花括号 `{ }` 与缩进

**语法本质**：`{` 和 `}` 圈出一段代码的范围——从 main 的 `{` 开始，到配对的 `}` 结束，中间的语句都属于 main。缩进（行首的空格）不是语法，是写给人看的对齐。

**本笔记哪里用到**：夹具第 7 行的 `{`、第 11 行的 `}`；第 10 行开头的两个空格是缩进。

**3 行内小例**（标准形态：`{` 单独占一行、里面的语句缩进两个空格、`}` 单独占一行）：

```dart
void main() {
  print('你好');
}
```

缩进不是语法的证据：C5 病例把整段程序写在了一行（`void mian() { print("你好"); }`），analyze 照样 `No issues found!`——它挑的只是 run 时入口的名字，对换行和缩进一个字不提。旧档里还有一次专门实验（采集 2026-12-14）：把 hello 的缩进故意打乱，`dart run` 照常跑通打印。缩进随便改也能跑，但请保持「两个空格」的习惯——以后一段代码十几行，全靠缩进认路。

### 7.7 文件名：`.dart`

**语法本质**：`.dart` 是文件后缀，向工具声明「我是 Dart 源码」；`dart run` 后面的文件名必须带着它。

**本笔记哪里用到**：夹具文件名 `hello.dart`；§6.1 病例 3 漏了后缀的报错。

**3 行内小例**（文件必须存成 `hello.dart`，不是 `hello`、不是 `hello.dart.txt`）：

```dart
void main() {
  print('你好');
}
```

漏了后缀的后果见 §6.1 病例 3：dart 不说「文件不存在」，而是把 `hello` 当成包名去找 `pubspec.yaml`——报错字面完全不像扩展名问题。

## 八、边界对比

### 8.1 `flutter doctor` vs `flutter --version`：体检 vs 报身份

| | `flutter --version` | `flutter doctor` |
|---|---|---|
| 回答什么 | 「我是哪个版本、自带的 Dart 是哪个」 | 「整个开发环境缺不缺东西」 |
| 查几项 | 不查，只报 | 逐项检查，每项一个记号 |
| 联网吗 | 不依赖网络（后台会顺手查一次有没有新版本，于是有时出现方框） | 至少 Network resources 一项要联网 |
| 什么时候用 | 只想确认「命令行认识 flutter 吗、版本对吗」 | 想知道「环境哪里有问题」 |

一句话：version 是看身份证，doctor 是做全身体检。

### 8.2 `dart analyze` vs `dart run`：只读检查 vs 真跑

| | `dart analyze` | `dart run` |
|---|---|---|
| 做什么 | 把文件读一遍，挑写法毛病，**不执行** | 真的执行：找 main，一句句跑，print 出字 |
| 能抓到什么 | 写法错误：漏分号、全角标点、括号不配对…… | 写法错误 + 运行时才提的要求（比如入口必须叫 main） |
| 抓不到什么 | 入口名拼错（`mian`）、行为错 | 行为错（它不会替你判断输出对不对） |
| 通过的样子 | `No issues found!` | 打印出你要的输出 |

一句话：analyze 绿了只说明「写法没毛病」，能跑要看 run，跑对了要看输出。

### 8.3 `dart run` vs `flutter run`：跑一个文件 vs 跑一个应用

| | `dart run 文件.dart` | `flutter run` |
|---|---|---|
| 跑的东西 | 一个 .dart 文件 | 一个完整的应用（多文件 + 配置 + 画面） |
| 需要设备吗 | 不需要，终端直接出字 | 需要（画面要跑在某个设备上） |
| B0 的定位 | 今天的主角 | 只认名字，不实操（B3 之后再用） |

一句话：B0–B2 你跑的全是「一个文件」，用的全是 `dart run`。

### 8.4 三种终端与三条查路命令

| 终端 | 提示符长相 | 查路命令 | 「不认识」时怎么说 |
|---|---|---|---|
| PowerShell | `PS C:\>` | `Get-Command flutter` | `无法将“flutter”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。` |
| CMD | `C:\>` | `where flutter` | `'flutter' 不是内部或外部命令，也不是可运行的程序` |
| Git Bash | `$` | `type flutter` | `bash: line 1: flutter: command not found` |

相同点：三种终端背后是同一套机制（§3.3），读同一份 PATH，调同一个 SDK，所以 `flutter doctor` 在哪跑结果都一样。不同点：提示符长相、报错措辞、查路命令的名字。本课程作业默认在 PowerShell 里跑；另外两种认得出报错就行（原文见 §十.1）。

### 8.5 shell 在说话 vs dart 在说话

| | shell 在说话 | dart 在说话 |
|---|---|---|
| 长相 | 带着终端的口音（`无法将…识别为`、`不是内部或外部命令`、`command not found`） | 带着文件名、行号、列号（`xxx.dart:2:13: Error:`），或 dart 的固定句式（`Could not find file`） |
| 意思 | 命令本身没找到——你的程序一行都没被执行 | dart 已经启动，正在读你的文件或参数 |
| 去哪修 | 拼写、PATH、窗口（§十.1） | 目录、文件名、代码（§十.2） |

一句话：先看是谁在开口，再决定去哪一层找原因。

## 九、常见坑

### 9.1 PATH 改了，旧窗口不认

人话：每个终端窗口在「被打开的那一瞬间」抄了一份环境便签，之后系统里怎么改，它手里那份都不更新——想让它认新配置，关掉重开一个。

本机活例（采集 2026-12-17 09:53）：导师终端里 `python` 报的是 3.14.9；而按注册表 PATH，新开窗口第一个命中的 python 是 `C:\Users\win\AppData\Local\Programs\Python\Python313\python.exe`，报 3.13.17。同一台机器、同一条命令、两个答案——因为 agent 会话的 PATH 是启动时的快照，新窗口按注册表来。

另一条证据是 §十.1 的块 ③：导师在一个子进程窗口里临时摘掉了 PATH 里的 flutter 条目，那个窗口里 `flutter --version` 立刻「不认识」，而注册表里 `C:\app\flutter\bin` 一直好好的。

**为什么会踩**：「明明配好了，命令就是不认」的时候，人盯着配置反复检查，却忘了问「这个窗口是配置生效之前开的吗」。对策一句话：**凡是「配好了还不认」，先换一个新窗口重跑，再诊断**。

### 9.2 抄命令把提示符一起抄了

文档里的命令常写成 `$ flutter doctor` 或 `PS C:\> flutter doctor`——前面的 `$`、`PS C:\>` 是提示符（§四第 3 张卡），不是命令的一部分。把 `PS> flutter doctor` 整行粘进 PowerShell，首行报错如下（旧档，采集 2026-12-14；后面还跟着几行以「所在位置」开头的定位信息，此处略去）：

```
PS> : 无法将“PS>”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确，然后再试一次。
```

**为什么会踩**：复制网页代码块时全选拷贝，眼睛自动忽略「前面那段也是屏幕显示」；shell 却把 `PS>` 当成你要运行的东西。对策：粘完先看行首，把提示符删到只剩命令本身。

### 9.3 中文标点混进代码

字符串**里面**的中文随便用，但代码里的符号必须是半角：分号、引号、括号。全角分号病例 C1（`print("你好")；`，第 2 行，采集 2026-12-17 10:00）：

```
--- dart analyze ---
Analyzing e4_fullwidth_semicolon.dart...

  error - e4_fullwidth_semicolon.dart:2:13 - Expected to find ';'. - expected_token
  error - e4_fullwidth_semicolon.dart:2:14 - Expected to find ';'. - expected_token
  error - e4_fullwidth_semicolon.dart:2:14 - Illegal character '65307'. - illegal_character
  error - e4_fullwidth_semicolon.dart:2:14 - Undefined name '；'. Try correcting the name to one that is defined, or defining the name. - undefined_identifier

4 issues found.
--- dart run ---
e4_fullwidth_semicolon.dart:2:14: Error: The non-ASCII character '；' (U+FF1B) can't be used in identifiers, only in strings and comments.
Try using an US-ASCII letter, a digit, '_' (an underscore), or '$' (a dollar sign).
  print("你好")；
             ^
e4_fullwidth_semicolon.dart:2:13: Error: Expected ';' after this.
  print("你好")；
            ^
e4_fullwidth_semicolon.dart:2:14: Error: Expected ';' after this.
  print("你好")；
             ^
e4_fullwidth_semicolon.dart:2:14: Error: Undefined name '；'.
  print("你好")；
             ^
```

读法：一个全角分号，连坐出 4 条报错——其实只有一处错。全角引号病例 C2 见 §7.5。

**为什么会踩**：中文输入法下按分号键、引号键，出来的就是全角；两种符号在屏幕上几乎长一样。对策：写代码时切英文输入法，只在字符串**里面**打中文。

### 9.4 没存盘就跑

§6.1 实验 ② 的反面：改了文案没按保存，再跑一次，输出还是旧的，一句红字也没有。**为什么会踩**：日常软件自动保存惯坏了我们，而代码编辑器默认不自动保存。对策：养成「改完 → 保存 → 再跑」的动作；VS Code 标签页上的小圆点就是「你有没存的改动」的提示。这件事在报错归类里叫**行为错**（§十.3）。

### 9.5 站错目录 / 漏后缀

两者都是 §6.1 的「找不到」：站错目录和文件名打错报同一句 `Could not find file`；漏后缀报的是 `Found no pubspec.yaml`。**为什么会踩**：文件管理器里进过的目录不会传给终端；漏后缀的报错又完全不提扩展名。对策：跑之前先看提示符里显示的目录；看到 pubspec 红字先想「是不是少了 .dart」。

### 9.6 analyze 绿了，run 却报错（main 拼错）

C5 病例：`main` 写成 `mian`，analyze 回 `No issues found!`，run 回 `Invoked Dart programs must have a 'main' function defined:`。**为什么会踩**：把 analyze 当成了「能不能跑」的判据，改完只跑 analyze 不跑 run。对策：analyze 和 run 各跑一次，两次都过才算过；analyze 绿了之后 run 还报错，第一嫌疑就是入口名字（§十.2）。

### 9.7 把 `[!]` 当成「装坏了」

§6.2 样本 1 里的 `[!] Network resources` 不是环境坏了，是那一刻访问 github.com 超时。**为什么会踩**：看到感叹号就紧张，没读它下面那行病因。对策：先读 `X` 行，再问「这条警告拦不拦今天的活」；不拦就记欠账。

### 9.8 第一次跑 dart，先出一屏英文

首次运行 dart 命令时，程序输出上方先出现约 15 行英文（`The Dart CLI developer tool uses Google Analytics to report usage and diagnostic` 开头，Privacy Policy 网址结尾，实测 2026-12-17 11:00）。**为什么会踩**：零基础学员第一次跑就看到一屏英文，还没看到自己要的那行中文，容易当成「报错了」而回头乱改命令。对策：认出它是 dart 工具的一次性隐私告知——往下找，最后一行中文才是程序输出；只出现这一次，之后不再出现。

## 十、诊断视角

### 10.1 「命令不认识」两步定位法

人话：终端说「不认识某个命令」时，别急着重装——先看字打对没有，再问 PATH 里有没有它。

| 步 | 问什么 | 怎么问 | 结果判读 |
|---|---|---|---|
| 1 | 拼写对不对 | 把报错里重复的那个词逐字母和你想敲的命令对一遍（PowerShell 还会用波浪线 `~~~~~~` 把它标出来） | 打错了 → 改字重来；没错 → 第 2 步 |
| 2 | PATH 里有没有它 | CMD：`where flutter`；PowerShell：`Get-Command flutter`；Git Bash：`type flutter` | 列出了路径 → PATH 没问题，问题在这个窗口（§9.1：新开窗口重跑）；什么都没列出 → 这个窗口的 PATH 里确实没有它 → 记进欠账，找导师（配 PATH 今天不教） |

为什么要分两步：因为报错**不区分**「打错了」还是「没装 / 没配 PATH」——两种病因同一句报错。本机证据（采集 2026-12-17；三种终端各敲一次拼错的命令，再在临时摘掉 PATH 的窗口里敲一次没拼错的命令）：

PowerShell 5.1，`fluter --version`（打错）——块 ①：

```
fluter : 无法将“fluter”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确，
然后再试一次。
所在位置 行:1 字符: 1
+ fluter --version
+ ~~~~~~
    + CategoryInfo          : ObjectNotFound: (fluter:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
```

CMD，`fluter --version`（打错）——块 ②：

```
'fluter' 不是内部或外部命令，也不是可运行的程序
或批处理文件。
```

Git Bash，`fluter --version`（打错）：

```
bash: line 1: fluter: command not found
```

PowerShell，在临时摘掉 PATH 中 flutter 条目的子进程窗口里敲 `flutter --version`（没打错，但找不到）——块 ③，**与块 ① 一字不差只换了命令名**：

```
flutter : 无法将“flutter”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。请检查名称的拼写，如果包括路径，请确保路径正确
，然后再试一次。
所在位置 行:1 字符: 1
+ flutter --version
+ ~~~~~~~
    + CategoryInfo          : ObjectNotFound: (flutter:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
```

同款报错的另外几条（同一批采集）：PowerShell 里 `dat run hello.dart` 与块 ① 同款，把 fluter 换成 dat、波浪线变成 `~~~`；CMD 里 `dat run hello.dart` 报 `'dat' 不是内部或外部命令，也不是可运行的程序` / `或批处理文件。`；Git Bash 里 `dat run hello.dart` 报 `bash: line 1: dat: command not found`；摘掉 PATH 的 CMD 窗口里 `flutter doctor` 报 `'flutter' 不是内部或外部命令，也不是可运行的程序` / `或批处理文件。`；摘掉 PATH 的 Git Bash 窗口里 `flutter --version` 报 `bash: line 1: flutter: command not found`。

第 2 步「什么都没列出」长什么样（旧档，采集 2026-12-14）：PowerShell 里 `where.exe flutter` 回 `INFO: Could not find files for the given pattern(s).`；CMD 里 `where flutter` 回 `信息: 用提供的模式无法找到文件。`

### 10.2 代码报错读法：坐标、指针、连坐、分工

人话：dart 的报错先给你一个坐标，再画一个箭头指着出事的地方；一个错常连坐出好几条，先修第一条再重跑。

- **坐标 `文件:行:列`**：`e6_missing_semicolon.dart:2:13` = 这个文件第 2 行第 13 列。列号从 1 数起，把制表符和空格都算在内。
- **`^` 指向**：箭头指着 dart 发现问题的那个字符，不一定是你写错的那个字符。C4 病例（`print("你好";`，漏右括号，采集 2026-12-17 10:00）：

  ```
  --- dart analyze ---
  Analyzing e7_missing_paren.dart...
  
    error - e7_missing_paren.dart:2:13 - Expected to find ')'. - expected_token
  
  1 issue found.
  --- dart run ---
  e7_missing_paren.dart:2:8: Error: Can't find ')' to match '('.
    print("你好";
         ^
  ```

  读法：run 的箭头指的是第 8 列的 `(`——它说「这个左括号找不到配对的右括号」；真正要补的 `)` 在第 13 列，analyze 的坐标说的就是那里。**坐标告诉你在哪，人话告诉你要什么**（`Expected to find ')'`）。
- **连坐报错先修第一条**：C7 病例（`print("你好);`，字符串没闭合，采集 2026-12-17 10:00）一次报了 3 条：

  ```
  --- dart analyze ---
  Analyzing e10_string_not_closed.dart...
  
    error - e10_string_not_closed.dart:2:9 - Expected to find ';'. - expected_token
    error - e10_string_not_closed.dart:2:13 - Unterminated string literal. - unterminated_string_literal
    error - e10_string_not_closed.dart:3:1 - Expected to find ')'. - expected_token
  
  3 issues found.
  --- dart run ---
  e10_string_not_closed.dart:2:9: Error: String starting with " must end with ".
    print("你好);
          ^^^^^
  e10_string_not_closed.dart:2:8: Error: Can't find ')' to match '('.
    print("你好);
         ^
  e10_string_not_closed.dart:2:9: Error: Expected ';' after this.
    print("你好);
          ^^^^^
  ```

  读法：只有一处错（引号没闭合），却报了 3 条——第 1 条说缺分号，第 2 条才说到点子上（字符串没结束）。修好引号，三条一起消失。C1 一个全角分号报 4 条（§9.3）同理。**先修第一条，重跑，再看还剩几条**。
- **analyze 与 run 各管一段**：analyze 的行是「级别 - 坐标 - 人话 - 代号」四段（例：`error - e6_missing_semicolon.dart:2:13 - Expected to find ';'. - expected_token`，代号 `expected_token` 今天不用管）；run 的行是「坐标: Error: 人话」加一行原文和一个箭头。两者说同一件事时，用 analyze 的坐标定位、用 run 的人话理解；只有 run 报、analyze 不报的（C5 的 `mian`），是运行时才提的要求。

### 10.3 报错三分类，先分「环境层」还是「代码层」

人话：出了问题先问「我的代码被读到了吗」——没被读到，是环境层的事；被读到了还出错，才是代码层的事，代码层再分三类。

**第一刀：环境层还是代码层**（判据：dart 有没有开始读你的文件）

| 层 | 现象 | 今天的实例 | 去哪修 |
|---|---|---|---|
| 环境 / 操作层 | 命令不认识；或者 dart 启动了但找不到文件 | 块 ①②③ 的「不认识」；`Could not find file`；`Found no pubspec.yaml` | 拼写、PATH、窗口、目录、文件名（§十.1、§6.1） |
| 代码层 | dart 已经在读你的文件，报出 `文件:行:列` | C1–C5、C7 | 改代码（§十.2） |

**第二刀：代码层分三类**

| 类 | 定义 | 今天的实例 | 有没有红字 |
|---|---|---|---|
| 编译错 | 还没开始跑就被发现写法不对，根本跑不起来 | C3 漏分号 `Expected ';' after this.`；C5 入口名拼错（run 拒绝运行，虽然 analyze 没挑出来） | 有 |
| 运行错 | 跑起来了，中途炸掉 | B0 没有实例（B1 起学） | 有 |
| 行为错 | 从头跑到尾没红字，结果不是你要的 | 改了没存盘就跑，输出还是旧文案（§9.4） | **没有** |

行为错最隐蔽：没有任何提示，只能靠「核对输出是不是你要的」发现。所以每次跑完，看一眼输出，不要只看「有没有红字」。

**速查：红字长这样 → 第一嫌疑**

| 红字 | 谁在说 | 第一嫌疑 | 去哪看 |
|---|---|---|---|
| `无法将“…”项识别为 cmdlet…` / `'…' 不是内部或外部命令` / `command not found` | shell | 拼写，或 PATH 里没有，或窗口是旧的 | §十.1 |
| `Could not find file \`…\`` | dart | 站错目录 / 文件名打错 | §6.1 |
| `Found no \`pubspec.yaml\` file …` | dart | 漏了 `.dart` 后缀 | §6.1 |
| `Expected ';' after this.` / `Expected to find ';'.` | dart | 漏分号，或用了全角分号 | §7.4、§9.3 |
| `non-ASCII character … can't be used in identifiers` | dart | 中文标点混进代码 | §7.5、§9.3 |
| `Invoked Dart programs must have a 'main' function defined:` | dart | `main` 拼错 | §7.2、§9.6 |

## 十一、明确欠账（今天没讲透 / 没做的，写明，不装懂）

1. **`flutter run` / `flutter create` 没教**：今天只认 `flutter run` 的名字（§8.3），`flutter create` 一个字不提——B3 起才用。
2. **VS Code 的 Dart/Flutter 插件没装也没教**：本机 VS Code 已装（`code --version` 报 1.149.1，采集 2026-12-17），装不装 Dart/Flutter 插件由你决定；装了之后「在编辑器里点运行」的路线，用到那天再讲。
3. **镜像站原理没讲**：只知道本机设了 `storage.flutter-io.cn` 和 `pub.flutter-io.cn`，下载走它们；它怎么「替身」、什么时候该换，今天不展开。
4. **Android / Visual Studio 工具链各项含义留到用到的日子**：`-v` 里的 Android SDK、`ANDROID_HOME`、`JAVA_HOME`、licenses、Windows 10 SDK、Feature flags，一项都没解释。
5. **exit code 不讲**：命令结束时会留下一个数字，今天不教；只记一句——别拿「命令有没有正常结束」当判据，要读输出的那几行字。
6. **`flutter doctor -v` 没逐行讲**：只圈了 §6.2 的五行。
7. **`pubspec.yaml` 是什么**：§6.1 病例 3 的报错里露了脸，B3 讲。
8. **analyze 报出的每一条怎么逐条读、`expected_token` 这类代号是什么意思**：今天只认末行，B1 教。
9. **运行错没有任何实例**：三类里只有编译错和行为错在今天露了脸，运行错 B1 起学。
10. **`flutter.bat` 里面写了什么、`flutter-dev` / `internal` / `mingit` / `cache` 是什么**：今天只到「前台接待」这一层。
11. **路径含中文或空格会怎样**：本机一切实测都走英文路径，没触发过，不臆测。
12. **配 PATH 的操作没教**：今天只教验证（§6.4）；真机 PATH 里没有 flutter 条目时，找导师。
13. **help 的隐藏选项、`[vm-options]`、analytics 三项**：今天不碰。
14. **`type` 在 CMD 里是另一个意思**：只是常识提醒，本机未单独实测。

## 十二、当日自测

首日无历史作答——本节待导师在练习包交付后当场抽题，作答原文与批改记录回填于此。

## 十三、学后自查题（38 题 · 答案不内嵌）

> 答案册：`flutter-learning/shared/solutions/dayB0/selfcheck_answers.md`。先闭卷做题，再翻答案。C 带口述作答留档 `flutter-learning/shared/student-evidence/oral/dayB0.md`。
> 首日口径：没有前日可螺旋，螺旋带 = **当日跨节滚动**（把一节的现象拿到另一节的场景里用），题首标〔B0 §X〕。

**A 带 · 概念判断（24 题）**

1. 终端和 shell 是一回事吗？你敲下 `flutter doctor` 之后，「读懂这行字、找到程序、启动它」是谁干的？〔回看 §3.1〕
2. 提示符（比如 `PS C:\>`）是什么？把网页上连提示符一起复制的命令粘进终端，会发生什么？〔回看 §四、§9.2〕
3. 工作目录是什么？站在 `D:\` 根目录敲 `dart run hello.dart`，dart 去哪里找这个文件？〔回看 §四、§6.1〕
4. 环境变量存在哪里？一个已经开着的终端窗口，会知道你刚刚改了 PATH 吗？为什么？〔回看 §四、§9.1〕
5. 你只敲 `flutter` 一个词，shell 是怎么找到程序的？查找顺序由什么决定？〔回看 §四、§6.4〕
6. 本机 `C:\app\flutter\bin` 登记在 PATH 里，导师实查的证据是什么？说出两个来源。〔回看 §6.4〕
7. CMD 里 `where flutter` 列出两行，分别是什么？PowerShell 实际执行的是哪一个？PowerShell 用哪条命令查？〔回看 §6.4〕
8. `flutter` 和 `dart` 是两个独立安装的软件吗？用 bin 目录里的证据说明它们的关系，并说说 `flutter run` 今天为什么只认名字不实操。〔回看 §3.2、§6.4、§8.3〕
9. SDK 是什么？本机的 SDK 装在哪个文件夹？〔回看 §四、§6.4〕
10. `.bat` 是什么？为什么说 Windows 上 `flutter` 命令的真身是一个 .bat？〔回看 §四、§6.4〕
11. `dart run hello.dart` 跑的是「编辑器里那一版」还是「磁盘上那一版」？哪个实验证明了这一点？这条命令的三个词各是什么角色？〔回看 §6.1〕
12. `dart run hello`（漏了 .dart）报的是什么错？为什么说这个错「长得不像它的问题」？〔回看 §6.1、§7.7〕
13. `flutter doctor` 会帮你修环境吗？它的输出里哪些行是检查项、哪些行不是？〔回看 §6.2、§8.1〕
14. `[√]`、`[!]`、`[✗]` 各表示什么？缩进的 `X` 行是什么？末尾汇总行有哪两种长相？〔回看 §6.2〕
15. 同一台机器三分钟内两次 `flutter doctor`，一次 `[!] Network resources`、一次全绿。这说明 doctor 的输出是谁的「定论」？今天要不要修它？〔回看 §6.2、§十一〕
16. doctor 输出第一行 `Flutter assets will be downloaded from https://storage.flutter-io.cn...` 是报错吗？它在说什么？〔回看 §6.2〕
17. `flutter --version` 的四行各报什么？其中的 Dart 版本和 `dart --version`、`flutter doctor -v` 里的哪一行对得上？〔回看 §6.3、§8.1〕
18. 某次 `flutter --version` 顶部出现「A new version of Flutter is available」方框，你该怎么办？为什么？〔回看 §6.3〕
19. 忘了 `dart run` 的文件参数怎么写，该敲哪条命令查？help 输出里先看哪一行？〔回看 §6.5〕
20. 报错 `e6_missing_semicolon.dart:2:13: Error: Expected ';' after this.` 里的 `2:13` 是什么意思？下一行的 `^` 指向哪里？〔回看 §10.2、§7.4〕
21. 把 `main` 拼成 `mian`，`dart analyze` 说 `No issues found!`，`dart run` 却拒绝运行。这证明了 analyze 和 run 各管哪一段？〔回看 §7.2、§10.2、§8.2〕
22. 编译错、运行错、行为错各是怎么定义的？哪一类不会有任何红字？今天的哪个坑就是它的例子？〔回看 §10.3、§9.4〕
23. 终端说「不认识 flutter」，可能是哪两种病因？两步定位法先查什么、再查什么？为什么报错本身分不出病因？〔回看 §10.1〕
24. 全角分号病例（C1）一次报了几条错？该先修哪一条、修完怎么办？〔回看 §9.3、§10.2〕

**B 带 · 应用（5 题）**

25. 读输出：某次 `flutter doctor` 的末尾三行如下，请回答：(a) `[!]` 和 `X` 各表示什么？(b) 病因是什么？(c) 末行在说什么？(d) 今天要不要处理，为什么？〔回看 §6.2〕
    ```
    [!] Network resources
        X An HTTP error occurred while checking "https://github.com/": 信号灯超时时间已到
    
    ! Doctor found issues in 1 category.
    ```
26. 读输出：敲了一条命令，得到 ``Found no `pubspec.yaml` file in `D:\agent\learning\flutter\exercises\dayB0` or parent directories``——最可能错在哪？下一条该敲什么？这属于环境层还是代码层？〔回看 §6.1、§10.3〕
27. 改错：某行代码是 `print(“你好”);`，报错第一句是 `The non-ASCII character '“' (U+201C) can't be used in identifiers, only in strings and comments.`。指出错在哪，并写出修好的那一行（半角单引号、半角双引号各写一次）。〔回看 §7.5、§9.3〕
28. 写作：新建 `hello2.dart`，只用今天教过的构造：一个 main，两句 print，两句之间加一行 `//` 注释；第一句照 C6 原样 `print('你好');`，第二句自拟一句中文、用半角双引号包住。先写下你预测的两行输出，再 `dart analyze` 和 `dart run` 验证。〔回看 §七〕
29. 诊断：PowerShell 里敲 `flutter --version`，报 `flutter : 无法将“flutter”项识别为 cmdlet、函数、脚本文件或可运行程序的名称。...`，而注册表 PATH 里明明有 `C:\app\flutter\bin`。列出两种可能的病因，以及各自用来排除的那个动作。〔回看 §10.1、§9.1〕

**螺旋带 · 当日跨节（5 题，首日口径）**

30. 〔B0 §6.4 → §10.1〕`where flutter` 列出的无后缀 `C:\app\flutter\bin\flutter` 是给哪种终端用的？Git Bash 里 `type flutter` 的输出怎么印证这一点？这属于两步定位法的哪一步？
31. 〔B0 §6.1 → §10.3〕改文案重跑实验说明 `dart run` 只认磁盘版。那么「改了没存盘就跑」属于三类里的哪一类？它为什么没有红字？
32. 〔B0 §6.2 → §9.1〕doctor 首行的镜像站提示与 `[!] Network resources` 警告，哪一个是「环境配置的结果」、哪一个是「此刻网络的状态」？哪一个会随时间和窗口变？
33. 〔B0 §7.2 → §10.2〕C3（漏分号）和 C5（`mian`）两个病例，哪个 analyze 能抓到、哪个抓不到？由此说出 analyze 与 run 各管哪一段，以及「analyze 绿了」还要不要跑。
34. 〔B0 §6.5 → §6.1〕`dart run --help` 的输出里，哪一句回答了「文件该怎么写」？如果敲的是 `flutter version`（少了两个横杠），报错原文建议你用什么办法自助？

**C 带 · 能讲出来（4 题，留档 oral/dayB0.md）**

35. 给朋友讲清楚「电脑为什么需要 PATH 才认识 flutter」，讲到他能复述，并说出本机的两条证据。〔回看 §四、§6.4、§10.1〕
36. 从「你在编辑器里敲完 hello.dart」讲到「终端出现那行字」，四个节点一个不漏：存盘、目录、dart 入口、main 起跑。〔回看 §3.3、§6.1、§7.2〕
37. 用本机两份 doctor 输出给朋友讲「同一台机器三分钟两种结果」，并说清哪条警告今天可以记欠账、判断标准是什么。〔回看 §6.2、§十一〕
38. 讲「先分环境层还是代码层，再分三类报错」，每一类各举今天的一个真实报错原文。〔回看 §10.3〕

## 十四、自查清单（L3 自检单 · B0 版逐条）

> 以下是生成侧的结构自检；涉及运行类的验证（dart analyze / run、验收脚本）由导师复验，不在本清单里自述。

- [x] 0. 三路取料预检：题头清单表每块知识都有 ① 本机实测（含采集时刻）；② 官方页 URI 均为取料包里导师读过原文的页；③ 书章只标「借讲法」，没有已读章节的格如实标「—」。书未替代 ①②；全篇零 SDK 源码引用。
- [x] 1. 每个命令一句话本质：§6.1–§6.6 各有「一句话本质」行。
- [x] 2. 每个「为什么」能指到依据：B 段口径 = 本机实测输出（采集 2026-12-17）或官方原句，不引源码行号。
- [x] 3. 边界对比：§八 五组（doctor vs --version、analyze vs run、dart run vs flutter run、三终端与查路命令、shell 报错 vs dart 报错）。
- [x] 4. ≥3 个常见坑且写明为什么会踩：§6.x 每条命令各有坑；§九 七条汇总，每条带「为什么会踩」。
- [x] 5. 可复跑验证：§6.1 改文案实验、§6.2 两次 doctor、§6.4 查路、§十.1 两种病因，都给了复跑路径；练习里的验证动作在 `exercises/dayB0/`。
- [x] 6. 口述验收句：§五 三句均为人话句，依据指向实测节。
- [x] 7. 无答案泄漏：§十三、问题册、练习 README 不含答案；自查四区不含答案提示类措辞（一律改用「验收口径」「示例答案」「要点清单」）；答案只在 `solutions/dayB0/`。
- [x] 8. 学后自查题章节存在：§十三 四带 38 题（A24 / B5 / 螺旋5 / C4）≥25，答案外置。
- [x] 9. 贴码铁律（B 段口径）：零 SDK 源码、零 `文件:行号` 式源码引用；题头之后的输出 / 报错全部从取料包逐字复制并标采集时刻（旧档标 2026-12-14）。
- [x] 10. Dart 伴读：§七 讲透夹具用到的 7 个构造，每个带小例；写作题 Q28 练「能写」；未教构造（变量、函数参数、pubspec）全部挡在欠账里。
- [x] 11. 人话优先：§四 14 张术语卡三件套；每节结论先人话；单句代码标识符控制在 3 个以内；§七 零类比其他语言，§二 的两处类比均为环境概念的成对类比。
- [x] 12. 问题册 + 全覆盖：`dayB0_questions.md` 45 问，册首对账表（14 节逐个列名）；「知识点 → 题号」对账表在 `solutions/dayB0/selfcheck_answers.md` 文件头；写作题 Q28 的两行代码形态各有 2026-12-17 实测档案（C6、实验 ②），整个文件也已由导师于 2026-12-17 10:54 实跑（analyze `No issues found!`，run 恰好两行）。
- [x] 红线复查：正文只教白名单命令；`flutter run` 仅认名；`flutter upgrade` 明令不做；全部 ```dart 代码块只含注释、main、print、字符串与标点，零 Flutter API。
