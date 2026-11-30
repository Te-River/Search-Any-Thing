#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_catalog.py — 異世界情緒任务 · 清单生成器

用途
    把下载流水整理成两种可查询形态：
      1. sources.csv —— **已落盘**图片逐张一行（本仓库的主索引格式，
         UTF-8 with BOM，Excel 可直接打开）：本地路径 / 来源站 / 原始 URL /
         宽 / 高 / 字节数 / 抓取日期 / 备注。
      2. index_all.jsonl —— 检索阶段命中的**全部**候选（含未下载的），
         记录原图直链与出处，供日后按需补抓。

用法
    python3 build_catalog.py

依赖
    标准库
"""
import csv
import json
import os

TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(TASK, "download_log.jsonl")
META = os.path.join(TASK, ".tmp", "meta")
CSV_OUT = os.path.join(TASK, "sources.csv")
IDX_OUT = os.path.join(TASK, "index_all.jsonl")

FIELDS = ["local_path", "source_site", "original_url", "width", "height",
          "bytes", "fetch_date", "note"]


def load_log():
    rows = []
    if not os.path.exists(LOG):
        return rows
    with open(LOG, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except Exception:  # noqa: BLE001
                continue
    return rows


def main():
    rows = [r for r in load_log() if r.get("status") == "ok" and r.get("path")]
    dedup = {}
    for r in rows:
        dedup[r["path"]] = r
    rows = list(dedup.values())
    rows.sort(key=lambda r: r.get("path", ""))

    exist = os.path.exists(CSV_OUT)
    with open(CSV_OUT, "a", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        if not exist:
            w.writeheader()
        for r in rows:
            bits = []
            if r.get("artist"):
                bits.append(f"画师={r['artist']}")
            if r.get("source_url"):
                bits.append(f"发布地={r['source_url']}")
            if r.get("tags"):
                bits.append("标签=" + r["tags"][:160])
            bits.append("Danbooru原图直链")
            w.writerow({
                "local_path": r["path"],
                "source_site": "Danbooru 镜像 (safebooru.org)",
                "original_url": r.get("original_url", ""),
                "width": r.get("width", ""), "height": r.get("height", ""),
                "bytes": r.get("bytes", ""), "fetch_date": "2026-12-01",
                "note": "；".join(bits),
            })
    total = sum(int(r.get("bytes") or 0) for r in rows)
    print(f"sources.csv：追加 {len(rows)} 条 / {total/1024/1024:.1f}MB")

    if os.path.isdir(META):
        cfg = json.load(open(os.path.join(TASK, "partitions.json"), encoding="utf-8"))
        names = {p["name"]: p["name"] for p in cfg["partitions"]}
        got, n = set(), 0
        with open(IDX_OUT, "w", encoding="utf-8") as f:
            for pid in names:
                p = os.path.join(META, f"{pid}.json")
                if not os.path.exists(p):
                    continue
                for post in json.load(open(p, encoding="utf-8")):
                    key = (pid, post["id"])
                    if key in got:
                        continue
                    got.add(key)
                    f.write(json.dumps({
                        "partition": pid, "id": post["id"],
                        "width": post.get("width"), "height": post.get("height"),
                        "original_url": post.get("file_url"),
                        "source_url": post.get("source"),
                        "rating": post.get("rating"), "tags": post.get("tags"),
                    }, ensure_ascii=False) + "\n")
                    n += 1
        print(f"index_all.jsonl：{n} 条候选（含未下载）")


if __name__ == "__main__":
    main()
