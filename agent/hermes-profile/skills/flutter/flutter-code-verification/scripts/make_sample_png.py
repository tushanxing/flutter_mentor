#!/usr/bin/env python3
"""生成练习用的占位图（纯 stdlib，无需 PIL）。

用法:
  python3 make_sample_png.py [输出路径] [宽] [高]

默认输出 /tmp/sample.png，120x80，左蓝右橙水平渐变。
用途：Image 练习（Day6 及以后）的 assets 占位图、widget test 的本地图 fixture。
"""
import struct
import sys
import zlib


def chunk(tag: bytes, data: bytes) -> bytes:
    c = tag + data
    return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xFFFFFFFF)


def make_png(path: str, w: int, h: int) -> None:
    rows = b''
    for _y in range(h):
        row = b'\x00'  # filter: none
        for x in range(w):
            r = int(255 * x / w)        # 左→右 红渐强
            b = int(255 * (1 - x / w))  # 左→右 蓝渐弱
            row += bytes([r, 120, b])
        rows += row
    png = (
        b'\x89PNG\r\n\x1a\n'
        + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
        + chunk(b'IDAT', zlib.compress(rows))
        + chunk(b'IEND', b'')
    )
    with open(path, 'wb') as f:
        f.write(png)
    print(f'{path}: {len(png)} bytes ({w}x{h})')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sample.png'
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    height = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    make_png(out, width, height)
