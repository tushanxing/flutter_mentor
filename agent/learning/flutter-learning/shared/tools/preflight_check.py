#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""preflight_check.py — 开课前置环境自检（会话零 · 首次会话必跑）

扫描四件事：①学习区目录结构 ②Flutter/Dart SDK ③OpenViking 知识库与书索引 ④progress.json 状态
输出 A/B/C 三档判定与下一步指引：
  A 档 = SDK 就绪 + 知识库就绪 + 书 ≥10/11（主教材必须在）→ 完整复现（多书对照视角可用）
  B 档 = SDK 就绪、书不全/无知识库 → 按 NO-BOOKS-FALLBACK.md B 档降级开课，并给出缺书清单与挂载指引
  C 档 = SDK 缺失或目录结构不完整 → 不开课，先按指引补环境

用法：python3 preflight_check.py            （学习区根自动推断：本脚本位于 <root>/flutter-learning/shared/tools/）
     LEARNING_ROOT=/path python3 preflight_check.py   （显式指定学习区根）
     VIKING_DATA=~/.openviking/data/viking            （OpenViking 数据根，默认即此）
     OV_USER=flutter_mentor                           （本课 agent 的 user 分区名，用于定位私有书库）
退出码：0=A 档；2=B 档（可降级开课）；1=C 档（不可开课）。
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get('LEARNING_ROOT') or Path(__file__).resolve().parents[3])
VIKING_DATA = Path(os.environ.get('VIKING_DATA') or Path.home() / '.openviking/data/viking')
OV_USER = os.environ.get('OV_USER') or 'flutter_mentor'
OV_HEALTH = os.environ.get('OV_HEALTH_URL', 'http://127.0.0.1:1933/health')

# 11 本书清单（宽松匹配索引目录名或文件名；编号与角色以 study-plans/books_resource_map.md 为准）
BOOKS = [
    ('Learn Google Flutter Fast（主教材·65 示例）', ['learn_google_flutter_fast', '65_example']),
    ('Flutter for Beginners（正典 Dart/原理）',     ['flutter_for_beginners']),
    ('Flutter Essence（cheat sheet）',              ['flutter_essence']),
    ('Mastering Flutter & Dart（广度）',            ['mastering_flutter']),
    ('Flutter Engineering（工程化）',               ['flutter_engineering']),
    ('Flutter Design Patterns（架构/状态）',        ['design_patterns']),
    ('从零基础到精通Flutter开发（中文纵贯线）',      ['从零基础', 'zero_foundation']),
    ('Flutter组件详解与实战（中文 Widget 字典）',    ['组件详解']),
    ('Flutter内核源码剖析（中文源码级）',            ['内核源码']),
    ('Flutter Cookbook（菜谱式实战）',              ['cookbook']),
    ('Cross-Platform UIs（项目实战/三棵树）',       ['cross-platform', 'cross_platform']),
]

ok = lambda b: '✓' if b else '✗'
results = []   # (组, 条目, bool, 说明)


def add(group, item, passed, note=''):
    results.append((group, item, bool(passed), note))


def run(cmd, timeout=90):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or r.stderr).strip()
    except Exception as e:  # noqa: BLE001
        return -1, str(e)


# ---- ① 目录结构 ----
need_dirs = ['flutter', 'flutter/exercises', 'flutter-learning/shared',
             'flutter-learning/shared/study-plans', 'flutter-learning/shared/progress',
             'flutter-learning/shared/solutions', 'flutter-learning/shared/student-evidence']
for d in need_dirs:
    add('目录结构', d, (ROOT / d).is_dir())
need_files = ['flutter-learning/shared/study-plans/flutter_roadmap_full.md',
              'flutter-learning/shared/study-plans/l3-output-standard.md',
              'flutter-learning/shared/study-plans/zerobasis_track_plan.md',
              'flutter-learning/shared/study-plans/books_resource_map.md',
              'flutter-learning/shared/progress/progress.json']
for f in need_files:
    add('规划文件', f.split('/')[-1], (ROOT / f).is_file())

# ---- ② progress.json ----
# 全新进度不算缺环境：days 数组由首次会话生成（README-shared.md 第五节步骤 2），
# 所以 0 项只提示、不降档；已有 days 时才校验总数。
prog_ok, days_n, prog_state = True, 0, '读取失败'
try:
    prog = json.loads((ROOT / 'flutter-learning/shared/progress/progress.json').read_text(encoding='utf-8'))
    days_n = len(prog.get('days', []))
    if days_n == 0:
        prog_state = '全新进度（days 数组待首次会话生成）'
    elif days_n == 61:
        prog_state = 'B13 + D38 + C10'
    else:
        prog_ok, prog_state = False, '应为 61 项'
except Exception:
    prog_ok = False
add('进度文件', 'progress.json days', prog_ok, f'{days_n} 项 · {prog_state}')

# ---- ③ Flutter / Dart SDK ----
# 2026-12-08 修（Windows 部署实测）：原写法 `bash -lc 'command -v flutter && ... || flutter --version 2>&1 | head -2'`
# 在没装 SDK 的机器上也会判 ✓——管道尾的 head 恒返回 0，而「command not found」文本里就含 "flutter"。
# 改成 shutil.which 找可执行 + 直接跑，跨 Windows/macOS/Linux 一致。
import shutil


def tool_probe(name, args=('--version',)):
    exe = shutil.which(name)
    if not exe:
        return False, '未找到（安装：https://docs.flutter.dev/get-started/install）' if name == 'flutter' else '未找到'
    rc, out = run([exe, *args])
    first = (out.splitlines() or [''])[0].strip()
    return rc == 0 and 'not found' not in out.lower(), first


found, first = tool_probe('flutter', ('--version',))
ver = re.search(r'(\d+\.\d+\.\d+)', first)
add('SDK', 'flutter 可执行', found, ver.group(1) if ver else first)
dart_found, dart_first = tool_probe('dart', ('--version',))
add('SDK', 'dart 可执行', dart_found, dart_first)
if sys.platform == 'darwin':
    rc, out = run(['bash', '-lc', 'xcodebuild -version 2>/dev/null | head -1'])
    add('SDK', 'Xcode（macOS 构建需要）', rc == 0, out or '未装/未选命令行工具')

# ---- ④ OpenViking 知识库 ----
ov_service = False
try:
    with urllib.request.urlopen(OV_HEALTH, timeout=3) as resp:
        ov_service = json.loads(resp.read()).get('status') == 'ok'
except Exception:
    pass
add('知识库', 'OpenViking 服务 health', ov_service, OV_HEALTH if ov_service else '未响应（部署：https://github.com/OpenViking）')

# 书索引计数（文件系统口径：兼容三种布局，优先本课 agent 的 user 私有书库）
#   2026-12-16 起 auth_mode=api_key：<data>/<account>/user/<user>/resources/flutter/
#   此前 account 级布局：<data>/<account>/resources/books/flutter/、<data>/resources/books/flutter/
BOOK_GLOBS = [
    f'*/user/{OV_USER}/resources/flutter',
    '*/user/*/resources/flutter',
    '*/resources/books/flutter',
    'resources/books/flutter',
]
book_dirs, book_root = [], None
for _pat in BOOK_GLOBS:
    _hits = [h for h in sorted(VIKING_DATA.glob(_pat)) if h.is_dir()]
    if _hits:
        book_root = _hits[0]
        book_dirs = [p.name.lower() for p in book_root.iterdir() if p.is_dir()]
        break
have, missing = [], []
for name, keys in BOOKS:
    hit = any(any(k in d for k in keys) for d in book_dirs)
    (have if hit else missing).append(name)
add('知识库', f'书索引 {len(have)}/11', len(have) >= 10 and any('主教材' in h for h in have),
    ('缺：' + '；'.join(missing) if missing else '全齐')
    + (f'  [{book_root}]' if book_root else f'  [未找到书库，已试 {len(BOOK_GLOBS)} 种布局]'))
SRC_GLOBS = [
    f'*/user/{OV_USER}/resources/flutter-framework',
    '*/user/*/resources/flutter-framework',
    '*/resources/source/flutter-framework',
    'resources/source/flutter-framework',
]
src_root = next((h for _p in SRC_GLOBS for h in sorted(VIKING_DATA.glob(_p)) if h.is_dir()), None)
add('知识库', 'Flutter SDK 源码索引', bool(src_root),
    f'[{src_root}]' if src_root else '可选：把 <flutter-sdk>/packages/flutter 导入本课私有资源区')

# ---- 输出 ----
print(f'学习区根：{ROOT}')
print(f'{"组":<6} {"检查项":<34} 结果  说明')
print('-' * 88)
cur = None
for g, item, passed, note in results:
    if g != cur:
        cur = g
    print(f'{g:<6} {item:<34} {ok(passed):<4}  {note}')

struct_ok = all(p for g, _, p, _ in results if g in ('目录结构', '规划文件', '进度文件'))
sdk_ok = all(p for g, i, p, _ in results if g == 'SDK')   # macOS 上 Xcode 缺失同样判 C 档
kb_books = next((p for g, i, p, _ in results if i.startswith('书索引')), False)
kb_ok = ov_service and kb_books

print()
if not struct_ok:
    print('【C 档 · 不可开课】学习区目录/规划文件不完整——先按 README-shared.md 完成部署与路径替换。')
    sys.exit(1)
if not sdk_ok:
    print('【C 档 · 不可开课】Flutter/Dart SDK 未就绪——按上方说明安装后重跑本脚本；')
    print('  macOS + Xcode 27 新建项目记得跑 shared/tools/fix_macos_deploy_target.sh。')
    sys.exit(1)
if kb_ok:
    print('【A 档 · 完整复现】SDK + 知识库 + 书索引就绪：按标准流程开课（多书对照视角可用，')
    print('  生成前执行 l3-output-standard「读原文预检」：viking_read 完整读原文后方可引用）。')
    sys.exit(0)
print('【B 档 · 降级开课】SDK 就绪，但书索引不全或知识库未部署。')
if missing:
    print('  缺书清单（编号/角色对照 study-plans/books_resource_map.md，请自行购齐）：')
    for m in missing:
        print(f'    - {m}')
print(f'  书齐后挂载：导入到本课私有资源区 viking://user/{OV_USER}/resources/，重跑本脚本确认转 A 档。')
print('  ⚠️ 裸 ov CLI 的身份来自 ~/.openviking/ovcli.conf，未必等于本课分区；用 ov add 前先确认，')
print('     否则会导进别的 account。agent 侧检索/读原文用 viking_search / viking_read / viking_browse。')
print('  现在开课则按 NO-BOOKS-FALLBACK.md「B 档降级生成规范」执行：机制权威 = SDK 源码 + 探针实测，')
print('  书章节仅作延伸阅读指针，禁止凭模型记忆编造书引。')
sys.exit(2)
