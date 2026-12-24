#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""缺口登记册机器对账 —— 扫学员产出证据目录，输出每行 GAP 状态 + 一句总判定。

用法：python3 shared/study-plans/tools/gap_ledger_check.py
证据规则（判据的机器可查子集，查不到 = 缺口仍亮）：
  GAP-01/02  exercises/dayB*/solve|exercises/day*/solve 内有 .dart 且 dart analyze 干净（文件存在即过浅扫，深度归批改）
  GAP-03     shared/student-evidence/probes/ 有学员留痕（LEARNER_NAME 非空时按名判，空则判文件存在）
  GAP-04     exercises/decomposition/ 有树文件
  GAP-05     shared/student-evidence/oral/ 有口述留档
  GAP-06     shared/student-evidence/eco/ 有留痕 或 progress.training_track.eco_weekly 非空
  GAP-07     shared/student-evidence/error-logs/ 有含四必填的 bug 记录（粗扫：文件非空模板）
  GAP-08     progress.training_track.publish_weekly 非空（含可点链接由批改判）
  GAP-09     progress.total_completed>0 或 last_student_output_date != 哨兵值
退出码：0 = 全 closed；1 = 有 open/partial（供脚本链使用）。
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get('LEARNING_ROOT', '/Volumes/external/learning'))  # 学习区根目录，部署时改环境变量或直接改这里
FL = ROOT / 'flutter'
SH = FL.parent / 'flutter-learning' / 'shared'
PROG = SH / 'progress' / 'progress.json'
LEDGER = SH / 'study-plans' / 'gap_ledger.md'
SENTINEL = os.environ.get('GAP_SENTINEL', '0000-00-00')  # GAP-09 哨兵：progress.json 建档日；晚于此的真实产出日期才算数
LEARNER_NAME = os.environ.get('LEARNER_NAME', '')  # 学员名（用于探针留痕判名）；留空 = 只判文件存在


def dart_solve_evidence():
    hits = []
    for p in list(FL.glob('exercises/dayB*/solve/*.dart')) + list(FL.glob('exercises/day*/solve/*.dart')):
        # 空壳/模板不算：文件行数 >= 5 且含 main 或函数声明
        try:
            t = p.read_text(encoding='utf-8', errors='ignore')
        except OSError:
            continue
        if len(t.strip().splitlines()) >= 5 and ('main(' in t or 'void ' in t or 'String ' in t):
            hits.append(str(p))
    return hits


def has_files(d, min_len=1):
    if not d.exists():
        return []
    return [str(p) for p in d.rglob('*')
            if p.is_file() and not p.name.startswith('.') and p.stat().st_size > min_len]


def student_probes():
    return [p for p in has_files(SH / 'student-evidence' / 'probes', 40) if (not LEARNER_NAME) or LEARNER_NAME in Path(p).name or LEARNER_NAME in Path(p).read_text(errors='ignore')[:500]]


def bug_records():
    out = []
    for p in has_files(SH / 'student-evidence' / 'error-logs', 200):
        t = Path(p).read_text(encoding='utf-8', errors='ignore')
        if all(k in t for k in ('现象', '假设', '根因', '证据')):
            out.append(p)
    return out


def main():
    prog = json.loads(PROG.read_text(encoding='utf-8'))
    tt = prog.get('training_track', {})
    checks = {
        'GAP-01': (len(dart_solve_evidence()) > 0, f"零基础解决卷 {len(dart_solve_evidence())} 份"),
        'GAP-02': (len(dart_solve_evidence()) > 0, '解决卷存在则预测栏查批改（浅扫）'),
        'GAP-03': (len(student_probes()) > 0, f"学员探针 {len(student_probes())} 份"),
        'GAP-04': (len(has_files(FL / 'exercises' / 'decomposition')) > 0, f"拆解树 {len(has_files(FL / 'exercises' / 'decomposition'))} 份"),
        'GAP-05': (len(has_files(SH / 'student-evidence' / 'oral')) > 0, f"口述留档 {len(has_files(SH / 'student-evidence' / 'oral'))} 份"),
        'GAP-06': (bool(tt.get('eco_weekly')) or len(has_files(SH / 'student-evidence' / 'eco')) > 0, '周巡检留痕'),
        'GAP-07': (len(bug_records()) > 0, f"完整排错记录 {len(bug_records())} 篇（四字段齐）"),
        'GAP-08': (bool(tt.get('publish_weekly')), f"公开输出入账 {len(tt.get('publish_weekly', []))} 条"),
        'GAP-09': (prog.get('total_completed', 0) > 0 or str(prog.get('last_student_output_date', SENTINEL)) not in (SENTINEL, 'null', 'None'),
                   f"total_completed={prog.get('total_completed')} / 最近产出日={prog.get('last_student_output_date')}"),
    }
    print(f'{"ID":8} {"证据状态":8} 说明')
    open_ids = []
    for gid, (ok, note) in sorted(checks.items()):
        print(f'{gid:8} {"有" if ok else "无":8} {note}')
        if not ok:
            open_ids.append(gid)
    print()
    # 新学员空白态豁免：从未开学（无 days 推进记录、无任何完成日）时，无产出是正常起点，
    # 不构成「动手率红线」——否则首个学习包永远无法发放（死锁）。红线自开学第 2 日起生效。
    days = prog.get('days', [])
    fresh = (prog.get('last_study_date') is None and prog.get('total_completed', 0) == 0
             and (not days or all(d.get('status') in ('not_started', 'ready') for d in days)))
    if open_ids and fresh:
        print(f'判定：{len(open_ids)} 个缺口无产出证据 {open_ids} —— 但检测到【新学员空白态】（从未开学）：')
        print('     属正常起点，按 SOUL「首次对话」流程问编程基础、定入口段、照常生成首个学习包（默认 B0）。')
        print('     动手率红线自开学第 2 日起生效：未交上一日五件套，后一日包只入库不发。')
        return 0
    if open_ids:
        print(f'判定：{len(open_ids)} 个缺口无产出证据 {open_ids} —— 本会话开场必须先问产出、不生成新学习包（动手率红线）。')
        return 1
    print('判定：机器可查项全部有产出证据（深层判据仍需批改人工核）。')
    return 0


if __name__ == '__main__':
    sys.exit(main())
