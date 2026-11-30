#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 用途：按艺人名从 iTunes Search API 抓取全部配信发行的封面原图（最大 3000x3000）。
# 用法：python3 fetch_itunes_covers.py "<艺人名>" <输出目录> [country=JP]
# 依赖：Python3 标准库（urllib）。无需鉴权。
# 适用：任何上架 Apple Music 的艺人。实体限定盘封面不在配信，需另走官网/商店。
# 原理：search API 返回 artworkUrl100，把 100x100bb.jpg 替换为 3000x3000bb.jpg 即配信源原图；
#       3000 版 404 时回落到 2000x2000bb.jpg。

import json
import os
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0"}


def search(term, country="JP", entity="album", limit=50):
    q = urllib.parse.quote(term)
    url = f"https://itunes.apple.com/search?term={q}&country={country}&entity={entity}&limit={limit}"
    req = urllib.request.Request(url, headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=30)).get("results", [])


def download(art100, out_path):
    base = art100.replace("100x100bb.jpg", "")
    for size in ("3000x3000bb.jpg", "2000x2000bb.jpg", "1200x1200bb.jpg"):
        try:
            req = urllib.request.Request(base + size, headers=UA)
            data = urllib.request.urlopen(req, timeout=30).read()
            with open(out_path, "wb") as f:
                f.write(data)
            return size
        except Exception:
            continue
    return None


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    term, outdir = sys.argv[1], sys.argv[2]
    country = sys.argv[3] if len(sys.argv) > 3 else "JP"
    os.makedirs(outdir, exist_ok=True)

    results = search(term, country)
    print(f"找到 {len(results)} 个发行")
    ok = 0
    for r in results:
        art = r.get("artworkUrl100")
        if not art:
            continue
        date = (r.get("releaseDate") or "")[:10]
        name = (r.get("collectionName") or "untitled").replace("/", "_")
        out_path = os.path.join(outdir, f"{date}_{name}.jpg")
        if os.path.exists(out_path):
            print("跳过(已存在):", out_path)
            ok += 1
            continue
        size = download(art, out_path)
        if size:
            ok += 1
            print(f"OK [{size}] {out_path}")
        else:
            print("FAIL:", out_path)
        time.sleep(0.3)
    print(f"完成：{ok}/{len(results)}")


if __name__ == "__main__":
    main()
