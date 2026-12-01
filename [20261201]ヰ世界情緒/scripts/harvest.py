#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
harvest.py — 異世界情緒任务 · 分区元数据批量抓取

用途
    按本任务目录下 partitions.json 定义的分区，批量抓取全部命中的元数据，
    写入 <任务目录>/.tmp/meta/<分区id>.json。本脚本**不下载图片**。
    元数据同时用于生成 index_all.jsonl（全量候选索引，供日后增量补抓）。

用法
    python3 harvest.py --all
    python3 harvest.py --partition 黄昏暮色
    python3 harvest.py --list
    python3 harvest.py --count-only

依赖
    标准库 + 同目录 booru_search.py
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from booru_search import count, fetch  # noqa: E402

TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = os.path.join(TASK, ".tmp", "meta")
CFG = os.path.join(TASK, "partitions.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--partition", default=None)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--count-only", action="store_true")
    args = ap.parse_args()

    cfg = json.load(open(CFG, encoding="utf-8"))
    if args.list:
        for p in cfg["partitions"]:
            print(f"{p['name']:<8} budget={p['budget_mb']:>4}MB  "
                  f"queries={len(p['queries'])}  {p['desc']}")
        return

    targets = cfg["partitions"]
    if args.partition:
        targets = [p for p in targets if p["name"] == args.partition]
        if not targets:
            print("未知分区", args.partition, file=sys.stderr)
            sys.exit(1)

    os.makedirs(META, exist_ok=True)
    for p in targets:
        out = os.path.join(META, f"{p['name']}.json")
        if os.path.exists(out):
            print(f"· 跳过已存在 {p['name']}.json")
            continue
        if args.count_only:
            for q in p["queries"]:
                print(f"  {q:<34} {count(q)}")
            continue
        merged, seen = [], set()
        for q in p["queries"]:
            posts = fetch(q, limit=p.get("fetch_cap", 4000))
            new = [x for x in posts if x["id"] not in seen]
            for x in new:
                seen.add(x["id"])
            merged.extend(new)
            print(f"  {p['name']} <- {q:<34} +{len(new)} (累计 {len(merged)})", flush=True)
        merged.sort(key=lambda x: x["id"])
        json.dump(merged, open(out, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"✓ {p['name']} -> {out} ({len(merged)} 条)", flush=True)


if __name__ == "__main__":
    main()
