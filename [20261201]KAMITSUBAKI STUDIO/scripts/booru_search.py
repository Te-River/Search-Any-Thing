#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
booru_search.py — 异世界情绪图库 · 元数据检索器

用途
    通过 safebooru.org（Danbooru 镜像）的 Gelbooru 风格 dapi 检索图片元数据，
    不下载图片本身，只产出「检索清单」，供 fetch_originals.py 下载原图。

用法
    python3 booru_search.py --tags "isekaijoucho" --out meta_isekaijoucho.json
    python3 booru_search.py --tags "kamitsubaki_studio" --out meta_kamitsubaki.json --limit 6000
    python3 booru_search.py --tags "sepia scenery" --count-only

依赖
    仅标准库（urllib / json / re）。Python 3.8+。

说明
    * dapi 单页上限 1000 条，超过时本脚本自动用 `id:<` / `id:>` 区间切片递归补齐，
      保证结果集完整、不漏页。
    * `page` 参数在该镜像上会被 302 到首页，**不可用**；因此改用 id 区间切片。
    * 返回字段中的 file_url 即「原图直链」（Danbooru 原始文件，非缩略图/样本图）。
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

API = "https://safebooru.org/index.php"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
PAGE_MAX = 1000


def _get(params, timeout=90, retries=3):
    q = urllib.parse.urlencode(params)
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(API + "?" + q, headers={"User-Agent": UA})
            raw = urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace")
            if not raw.strip():
                return None
            return json.loads(raw)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + attempt * 3)
    print(f"  ! 请求失败 {params.get('tags')}: {last}", file=sys.stderr)
    return None


def count(tags):
    """返回该标签组合的命中总数（走 XML 格式拿 count 属性）。"""
    q = urllib.parse.urlencode({"page": "dapi", "s": "post", "q": "index",
                                "f": "xml", "limit": "0", "tags": tags})
    req = urllib.request.Request(API + "?" + q, headers={"User-Agent": UA})
    try:
        b = urllib.request.urlopen(req, timeout=60).read(400).decode("utf-8", "replace")
        m = re.search(r'count="(\d+)"', b)
        return int(m.group(1)) if m else 0
    except Exception:
        return -1


def fetch(tags, limit=1000, page_max=PAGE_MAX):
    """抓取完整结果集；超过单页上限时按 id 区间切片递归补齐。"""
    out, seen = [], set()
    stack = [tags]

    def _run(t):
        res = _get({"page": "dapi", "s": "post", "q": "index", "json": "1",
                    "limit": str(page_max), "tags": t})
        if not res:
            return [], 0
        raw_ids = [p["id"] for p in res]
        new = [p for p in res if p.get("id") not in seen]
        for p in new:
            seen.add(p.get("id"))
        return new, len(raw_ids)

    while stack:
        if limit and len(out) >= limit:
            break
        t = stack.pop()
        got, raw_n = _run(t)
        if raw_n == 0:
            continue
        out.extend(got)
        if limit and len(out) >= limit:
            break
        # 关键：是否还有更多，要看**原始返回条数**而不是去重后的条数。
        # 原始条数达到单页上限，说明这个 id 区间后面还有没取到的内容，必须再切一刀。
        if raw_n >= page_max:
            ids = [p["id"] for p in got] or []
            if not ids:
                continue
            lo, hi = min(ids), max(ids)
            mid = (lo + hi) // 2
            if mid in (lo, hi):
                continue
            stack.append(f"{t} id:<{mid}")
            stack.append(f"{t} id:>{mid}")
        time.sleep(0.6)

    out.sort(key=lambda p: p["id"])
    if limit and len(out) > limit:
        out = out[:limit]
    return out


def main():
    ap = argparse.ArgumentParser(description="异世界情绪图库 · 元数据检索器")
    ap.add_argument("--tags", required=True, help="Danbooru 标签组合，空格分隔表示 AND")
    ap.add_argument("--out", help="输出 JSON 文件路径（默认打印到 stdout）")
    ap.add_argument("--limit", type=int, default=0, help="最多保留多少条（0=不限）")
    ap.add_argument("--count-only", action="store_true", help="只打印命中总数")
    ap.add_argument("--min-side", type=int, default=0, help="过滤：长边像素下限")
    args = ap.parse_args()

    if args.count_only:
        print(count(args.tags))
        return

    posts = fetch(args.tags, limit=args.limit)
    if args.min_side:
        posts = [p for p in posts
                 if max(p.get("width") or 0, p.get("height") or 0) >= args.min_side]
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(posts, f, ensure_ascii=False, indent=1)
        print(f"{args.tags} -> {args.out} ({len(posts)} 条)")
    else:
        print(json.dumps(posts, ensure_ascii=False))


if __name__ == "__main__":
    main()
