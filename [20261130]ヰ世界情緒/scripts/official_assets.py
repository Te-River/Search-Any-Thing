#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
official_assets.py — ヰ世界情緒任务 · 官方站素材抓取器

用途
    抓取 ヰ世界情緒 官方网站（https://isekaijoucho.kamitsubaki.jp/）上的
    官方视觉素材：Key Visual / 艺人照 / 官方相册封面 / MV 缩略图 / 官方横幅。
    这些是**官方一手图**，分辨率普遍高于同人站转载。

画质策略
    官网同一张图会同时挂出 small_ / medium_ / 原图 三个尺寸。
    本脚本对每个资源依次探测候选尺寸，取**能访问到的最大字节数**那份。
    探测顺序：原图 → large → medium → small。
    注意：`uploads/photo/image/.../medium_photo_*` 是**中档缩略**，
    真原图在粉丝俱乐部登录墙后 —— 按 AGENTS.md §5.2 **不入库**，
    本脚本只把这类资源列入「待补」报告。

用法
    python3 official_assets.py --probe        # 只探测并打印尺寸阶梯
    python3 official_assets.py --download     # 下载并落盘到 official-site/

依赖
    标准库 + Pillow（校验用）
"""
import argparse
import io
import json
import os
import re
import time
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
SITE = "https://isekaijoucho.kamitsubaki.jp"
TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(TASK, "official-site")
LOG = os.path.join(TASK, "download_log.jsonl")

PAGES = ["/", "/profiles", "/discography", "/group/wallpaper", "/group/gallery",
         "/movies/categories/movie", "/movies/categories/video", "/products",
         "/contents/news", "/contents/schedule"]

SIZE_WORDS = ("small", "medium", "large", "original", "raw", "origin")


def get(url, timeout=40):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return ""


def head_size(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD")
        r = urllib.request.urlopen(req, timeout=12)
        return int(r.headers.get("Content-Length") or 0)
    except Exception:  # noqa: BLE001
        return -1


def variants(url):
    """把 URL 里的小尺寸词替换成候选尺寸词，生成候选清单。"""
    head, tail = url.rsplit("/", 1)
    stem, ext = tail.rsplit(".", 1)
    m = re.match(r"^(small|medium|large|original|raw|origin)_(.+)$", stem)
    if m:
        base = m.group(2)
        return [f"{head}/{w}_{base}.{ext}" for w in ("original", "large", "medium", "small")]
    return [f"{head}/{w}_{stem}.{ext}" for w in ("original", "large", "medium", "small", "")] + \
           [f"{head}/{stem}.{ext}"]


def best_url(url):
    best, best_n = None, -1
    for v in variants(url):
        n = head_size(v)
        if n > best_n:
            best, best_n = v, n
        if n > 0:
            time.sleep(0.05)
    return best, best_n


def safe(s):
    s = re.sub(r"[\\/:*?\"<>|]", "_", s or "")
    return s.strip(" .") or "未命名"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", action="store_true", help="只探测，不落盘")
    ap.add_argument("--download", action="store_true", help="下载并落盘")
    args = ap.parse_args()
    if not (args.probe or args.download):
        args.probe = True

    seen, found = set(), []
    for p in PAGES:
        html = get(SITE + p)
        urls = set(re.findall(r'https?://[^\s"\'<>)]+?\.(?:jpg|jpeg|png|webp|avif)', html))
        urls |= set(re.findall(r'/s3/skiyaki/uploads/[^\s"\'<>)]+?\.(?:jpg|jpeg|png|webp|avif)', html))
        for u in urls:
            if any(k in u.lower() for k in ("apple-touch-icon", "/ogp", "logo", "favicon")):
                continue
            if u.startswith("/"):
                u = SITE + u
            u = urllib.parse.urljoin(SITE, u)
            if u in seen:
                continue
            seen.add(u)
            found.append((p, u))
        time.sleep(0.3)

    print(f"候选素材 {len(found)} 条，逐个探测最大尺寸…", flush=True)
    rows = []
    for page, u in found:
        best, n = best_url(u)
        if not best or n <= 0:
            print(f"  × 不可达 {u}", flush=True)
            continue
        blocked = "/photo/image/" in u
        rows.append({"page": page, "url": best, "bytes": n, "blocked": blocked})
        flag = "  [登录墙后原图待补]" if blocked else ""
        print(f"  ✓ {n/1024:8.0f}KB  {best.split('/uploads/')[-1][:80]}{flag}", flush=True)
        time.sleep(0.1)

    if args.probe or not rows:
        return

    from PIL import Image
    os.makedirs(OUT_DIR, exist_ok=True)
    seq = 0
    for f in sorted(os.listdir(OUT_DIR)):
        m = re.match(r"^(\d{3})_", f)
        if m:
            seq = max(seq, int(m.group(1)))
    for r in rows:
        if r["blocked"]:
            continue  # 按 AGENTS.md §5.2：缩略/中档不入库
        name = r["url"].rsplit("/", 1)[-1]
        name = re.sub(r"^(small_|medium_|large_|original_)", "", name)
        stem = name.rsplit(".", 1)[0]
        ext = name.rsplit(".", 1)[-1]
        if "artist_photo" in r["url"]:
            sem = "artist-photo" if "kv" in stem else "profile"
        elif "display_item_group" in r["url"]:
            sem = "group-visual"
        elif "/image/file/" in r["url"]:
            sem = "jacket_" + re.sub(r"[^0-9A-Za-z一-鿿]+", "_", stem)[:24]
        elif "/link/image/" in r["url"]:
            sem = "banner_" + re.sub(r"[^0-9A-Za-z一-鿿]+", "_",
                                     re.sub(r"^banner_", "", stem))[:24]
        elif "Thumbnails" in r["url"]:
            sem = "MV-thumb_" + r["url"].rsplit("/", 1)[-1][:8]
        else:
            sem = re.sub(r"[^0-9A-Za-z一-鿿]+", "_", stem)[:24]
        seq += 1
        path = os.path.join(OUT_DIR, f"{seq:03d}_{sem}.{ext}")
        try:
            req = urllib.request.Request(r["url"], headers={"User-Agent": UA, "Referer": SITE})
            data = urllib.request.urlopen(req, timeout=120).read()
            with Image.open(io.BytesIO(data)) as im:
                w, h = im.size
                im.verify()
        except Exception as e:  # noqa: BLE001
            print(f"  ! 失败 {name}: {e}")
            continue
        with open(path, "wb") as f:
            f.write(data)
        rec = {"status": "ok", "partition": "official-site", "path": f"official-site/{os.path.basename(path)}",
               "original_url": r["url"], "source_url": SITE + r["page"],
               "width": w, "height": h, "bytes": len(data)}
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"  → {rec['path']}  {w}x{h}", flush=True)


if __name__ == "__main__":
    main()
