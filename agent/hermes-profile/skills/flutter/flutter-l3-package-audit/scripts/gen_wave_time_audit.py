#!/usr/bin/env python3
"""批量生成子代理的耗时归因：解析 live transcript，拆「模型推理侧」vs「工具等待侧」。

用法：python3 gen_wave_time_audit.py /path/to/deleg_*/task-0.log [task-1.log ...]
日志行格式（browser/delegation live transcript 通用）：
  HH:MM:SS tool|result|think|assistant|final | ...   或   HH:MM:SS final | status=failed ...
"""
import re
import sys
import collections

MARK = re.compile(r'^(\d{2}):(\d{2}):(\d{2})\s+(tool|result|think|assistant|final)\s*\|')
CALL = re.compile(r'-> (\w+)\(')
MAX_GAP = 900  # 超过视为空档（等待/限流），不计入


def audit(path):
    ts, kinds, calls = [], [], collections.Counter()
    try:
        raw = open(path, encoding='utf-8', errors='replace').read().split('\n')
    except OSError as e:
        print(f"!! {path}: {e}")
        return
    for ln in raw:
        m = MARK.match(ln)
        if m:
            h, mi, s, kind = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
            ts.append(h * 3600 + mi * 60 + s)
            kinds.append(kind)
        calls.update(CALL.findall(ln))
    if len(ts) < 3:
        print(f"!! {path}: 可解析事件不足（{len(ts)}）")
        return
    model_t = tool_t = 0
    for i in range(1, len(ts)):
        d = ts[i] - ts[i - 1]
        if d < 0 or d > MAX_GAP:
            continue
        # 到达下一个 tool 之前 = 模型在读结果+想+生成内容；其余算工具等待
        if kinds[i] == 'tool':
            model_t += d
        else:
            tool_t += d
    span = ts[-1] - ts[0]
    print(f"--- {path.split('/delegation/live/')[-1]}")
    print(f"    总时长 {span}s ({span / 60:.1f}min) | 事件 {len(ts)} | 工具调用 {sum(calls.values())}")
    print(f"    模型推理侧 ≈ {model_t}s ({model_t / max(1, span) * 100:.0f}%) | 工具等待侧 ≈ {tool_t}s ({tool_t / max(1, span) * 100:.0f}%)")
    print(f"    调用构成: {dict(calls.most_common(8))}")
    print(f"    → 单次工具往返均摊 ≈ {tool_t / max(1, sum(calls.values())):.1f}s（大头若是 flutter create/analyze，提速靠并行不靠砍验证）")


if __name__ == '__main__':
    for p in sys.argv[1:] or ['-']:
        audit(p)
