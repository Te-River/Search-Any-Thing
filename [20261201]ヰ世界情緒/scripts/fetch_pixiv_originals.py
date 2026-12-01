#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 用途：按 pixiv illust id 列表下载作品原图（全部页数）。
# 用法：python3 fetch_pixiv_originals.py <ids.txt> <输出目录> [cookie文件]
#       ids.txt 每行一个 illust id（也接受完整 URL，自动提取）。
# 依赖：Python3 标准库。需要本机能访问 www.pixiv.net 与 i.pximg.net。
# 适用：任何公开 pixiv 作品。R-18 作品需要登录 cookie（第 3 参数，Netscape 格式或
#       直接一行 "PHPSESSID=xxx"）。
# 要点：下载 i.pximg.net 原图必须带 Referer: https://www.pixiv.net/，否则 403。

import json
import os
import re
import sys
import time
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0"}
REFERER = {"Referer": "https://www.pixiv.net/"}


def load_cookie(path):
    if not path or not os.path.exists(path):
        return ""
    txt = open(path, encoding="utf-8").read().strip()
    if "PHPSESSID" in txt and "\n" not in txt and "=" in txt:
        return txt  # 直接给的 cookie 串
    # Netscape 格式 cookie 文件
    pairs = []
    for line in txt.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) >= 7:
            pairs.append(f"{parts[5]}={parts[6]}")
    return "; ".join(pairs)


def illust_meta(illust_id, cookie):
    url = f"https://www.pixiv.net/ajax/illust/{illust_id}"
    headers = dict(UA)
    headers.update(REFERER)
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers)
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if d.get("error"):
        raise RuntimeError(d.get("message", "ajax error"))
    return d["body"]


def download(url, out_path, cookie):
    headers = dict(UA)
    headers.update(REFERER)
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers)
    data = urllib.request.urlopen(req, timeout=60).read()
    with open(out_path, "wb") as f:
        f.write(data)
    return len(data)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    ids_file, outdir = sys.argv[1], sys.argv[2]
    cookie = load_cookie(sys.argv[3] if len(sys.argv) > 3 else "")
    os.makedirs(outdir, exist_ok=True)

    ids = []
    for line in open(ids_file, encoding="utf-8"):
        m = re.search(r"(?:artworks/|^)(\d{5,12})\s*$", line.strip())
        if m:
            ids.append(m.group(1))

    for illust_id in ids:
        try:
            body = illust_meta(illust_id, cookie)
        except Exception as e:
            print(f"FAIL meta {illust_id}: {e}")
            continue
        title = re.sub(r'[\\/:*?"<>|]', "_", body.get("title", illust_id))[:60]
        author = body.get("userName", "unknown")
        pages = body.get("urls", {}).get("original")
        n = int(body.get("pageCount", 1))
        base = pages.rsplit("_p", 1)[0] if pages else None
        if not base:
            print(f"FAIL no-original {illust_id}")
            continue
        for p in range(n):
            ext = os.path.splitext(base)[1] or ".jpg"
            out_path = os.path.join(outdir, f"{illust_id}_p{p}_{title}{ext}")
            if os.path.exists(out_path):
                continue
            try:
                size = download(f"{base}_p{p}", out_path, cookie)
                print(f"OK {illust_id} p{p} [{author}] {size}B")
            except Exception as e:
                print(f"FAIL {illust_id} p{p}: {e}")
            time.sleep(1.0)  # 串行限速，尊重来源
    print("完成")


if __name__ == "__main__":
    main()
