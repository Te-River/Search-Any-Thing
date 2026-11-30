#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 用途：遍历任务目录内所有图片，校验可解码性并输出尺寸清单（CSV）。
# 用法：python3 verify_images.py <任务目录> [输出report.csv]
# 依赖：Python3 标准库。不依赖 PIL。
# 适用：PNG / JPEG / WEBP / GIF。坏文件（0 字节 / 截断 / 无法解析尺寸）会列出并返回非零退出码。

import csv
import os
import struct
import sys


def jpeg_size(d):
    i = 2
    while i < len(d):
        if d[i] != 0xFF:
            i += 1
            continue
        m = d[i + 1]
        if m in (0xC0, 0xC1, 0xC2, 0xC3):
            h, w = struct.unpack(">HH", d[i + 5 : i + 9])
            return w, h
        elif m == 0xD8 or m == 0x01 or 0xD0 <= m <= 0xD7:
            i += 2
        else:
            i += 2 + struct.unpack(">H", d[i + 2 : i + 4])[0]
    raise ValueError("no SOF marker")


def png_size(d):
    if d[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bad png sig")
    w, h = struct.unpack(">II", d[16:24])
    return w, h


def webp_size(d):
    if d[:4] != b"RIFF" or d[8:12] != b"WEBP":
        raise ValueError("bad webp sig")
    if d[12:16] == b"VP8 ":
        w, h = struct.unpack("<HH", d[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if d[12:16] == b"VP8L":
        v = int.from_bytes(d[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    if d[12:16] == b"VP8X":
        w = int.from_bytes(d[24:27], "little") + 1
        h = int.from_bytes(d[27:30], "little") + 1
        return w, h
    raise ValueError("unknown webp chunk")


def gif_size(d):
    if d[:6] not in (b"GIF87a", b"GIF89a"):
        raise ValueError("bad gif sig")
    w, h = struct.unpack("<HH", d[6:10])
    return w, h


def check(path):
    with open(path, "rb") as f:
        head = f.read(4096)
    if len(head) < 16:
        raise ValueError("too small / truncated")
    if head[:3] == b"\xff\xd8\xff":
        with open(path, "rb") as f:
            return jpeg_size(f.read())
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        return png_size(head)
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return webp_size(head)
    if head[:6] in (b"GIF87a", b"GIF89a"):
        return gif_size(head)
    raise ValueError("unknown format")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    root = sys.argv[1]
    report = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, "verify_report.csv")
    exts = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    rows, bad = [], []
    for dirpath, _, files in os.walk(root):
        for fn in sorted(files):
            if os.path.splitext(fn)[1].lower() not in exts:
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root)
            try:
                w, h = check(p)
                rows.append((rel, w, h, os.path.getsize(p), "OK"))
            except Exception as e:
                bad.append(rel)
                rows.append((rel, "", "", os.path.getsize(p), f"BAD: {e}"))
    with open(report, "w", newline="", encoding="utf-8-sig") as f:
        wtr = csv.writer(f)
        wtr.writerow(["file", "width", "height", "bytes", "status"])
        wtr.writerows(rows)
    print(f"共 {len(rows)} 张，坏文件 {len(bad)} 个")
    for b in bad:
        print(" BAD:", b)
    print("报告:", report)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
