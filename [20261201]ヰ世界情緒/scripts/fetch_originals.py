#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_originals.py — 異世界情緒任务 · 原图下载器

用途
    读取 <任务目录>/.tmp/meta/<分区>.json 的元数据，按「分辨率优先 + 双池配额 +
    字节预算」策略，把 Danbooru 镜像的**原图直链**（file_url）下载到任务目录下
    对应的来源目录，并把落盘信息追加到 <任务目录>/download_log.jsonl。

画质策略（硬性）
    1. 只用 file_url —— 那是原图本体，不是 sample / thumbnail。
    2. 候选按像素面积从大到小排序，**先下最大的**。
    3. 预算按「大件组 / 常规组」双池对半分配：大件组收最大的原图（单文件大小不设限），
       常规组收同主题下大量清晰原图，保证图库覆盖面。
    4. 下载后逐张校验：能否解码、实际像素是否与元数据一致。校验不过即删除并记账。

用法
    python3 fetch_originals.py --partition 黄昏暮色 --workers 6
    python3 fetch_originals.py --all --workers 6
    python3 fetch_originals.py --partition 黄昏暮色 --dry-run

依赖
    标准库 + Pillow（仅用于解码校验；缺失时自动跳过像素校验但仍记录字节数）
"""
import argparse
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META_DIR = os.path.join(TASK, ".tmp", "meta")
LOG = os.path.join(TASK, "download_log.jsonl")

try:
    from PIL import Image
    HAS_PIL = True
except Exception:  # noqa: BLE001
    HAS_PIL = False

_lock = threading.Lock()


def artist_of(post):
    """从 source 字段反推作者/画师；无法判定时返回 None。"""
    src = post.get("source") or ""
    m = re.match(r"https?://(?:www\.|m\.|mobile\.)?(?:twitter|x)\.com/([A-Za-z0-9_]+)/status", src)
    if m:
        return m.group(1)
    m = re.match(r"https?://([A-Za-z0-9_.-]+)\.lofter\.com/", src)
    if m:
        return m.group(1)
    m = re.match(r"https?://(?:www\.|t\.)?bilibili\.com/(\d+)", src)
    if m:
        return "bilibili_" + m.group(1)
    m = re.match(r"https?://(?:www\.)?weibo\.com/(\d+)", src)
    if m:
        return "weibo_" + m.group(1)
    m = re.match(r"https?://([A-Za-z0-9_.-]+)\.tumblr\.com/", src)
    if m:
        return m.group(1)
    return None


def safe(s):
    s = re.sub(r"[\\/:*?\"<>|]", "_", s or "")
    return s.strip(" .") or "未署名"


def target_dir(partition, post):
    """落盘目录：<任务目录>/<来源目录>/<主题子目录>[/<画师>]"""
    pdir = os.path.join(TASK, partition["path"])
    if partition.get("nest_artist"):
        pdir = os.path.join(pdir, safe(artist_of(post) or "未署名"))
    return pdir


def filename(post):
    w, h = post.get("width") or 0, post.get("height") or 0
    return f"{post['id']:06d}_{w}x{h}.{post['file_url'].rsplit('.', 1)[-1].lower()}"


def head_size(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD")
        r = urllib.request.urlopen(req, timeout=15)
        return int(r.headers.get("Content-Length") or 0)
    except Exception:  # noqa: BLE001
        return -1


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                              "Referer": "https://safebooru.org/"})
    with urllib.request.urlopen(req, timeout=45) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk:
                break
            f.write(chunk)
    return os.path.getsize(dest)


def verify(dest, meta_w, meta_h):
    """返回 (ok, w, h, note)"""
    size = os.path.getsize(dest)
    if size == 0:
        return False, 0, 0, "空文件"
    if not HAS_PIL:
        return True, meta_w, meta_h, "未安装Pillow，跳过像素校验"
    try:
        with Image.open(dest) as im:
            w, h = im.size
            im.verify()
    except Exception as e:  # noqa: BLE001
        return False, 0, 0, f"解码失败: {str(e)[:60]}"
    if meta_w and meta_h and (w != meta_w or h != meta_h):
        return False, w, h, f"尺寸不符 元数据{meta_w}x{meta_h} 实际{w}x{h}"
    return True, w, h, ""


def load_done_ids():
    """全库去重：已下载过的 post id（含其它分区），不再重复落盘。"""
    ids = set()
    if os.path.exists(LOG):
        with open(LOG, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except Exception:  # noqa: BLE001
                    continue
                if r.get("status") == "ok" and r.get("id") is not None:
                    ids.add(r["id"])
    return ids


def run(partition, workers=4, dry=False, min_side=None):
    meta_path = os.path.join(META_DIR, f"{partition['name']}.json")
    posts = json.load(open(meta_path, encoding="utf-8"))
    done_ids = load_done_ids()
    before = len(posts)
    posts = [p for p in posts if p["id"] not in done_ids]
    if before != len(posts):
        print(f"· 全库去重：跳过 {before - len(posts)} 条（其它分区已收录）")
    if min_side is None:
        min_side = partition.get("min_side", 0)
    if min_side:
        posts = [p for p in posts
                 if max(p.get("width") or 0, p.get("height") or 0) >= min_side]
        print(f"· 画质门槛：长边 ≥ {min_side}px（更小的候选仍保留在 index_all.jsonl 里）")
    posts.sort(key=lambda p: (-(p["width"] * p["height"]), p["id"]))

    budget = int(partition["budget_mb"] * 1024 * 1024)
    areas = [p["width"] * p["height"] for p in posts]
    med = areas[len(areas) // 2] if areas else 0
    pools = {
        "大件组": [p for p in posts if p["width"] * p["height"] > med],
        "常规组": [p for p in posts if p["width"] * p["height"] <= med],
    }
    pool_budget = {k: budget // 2 for k in pools}
    pool_spent = {k: 0 for k in pools}

    spent, done, skipped, failed = 0, 0, 0, 0

    def one(post, pool):
        nonlocal spent, done, skipped, failed
        url = post["file_url"]
        d = target_dir(partition, post)
        fn = filename(post)
        path = os.path.join(d, fn)
        if os.path.exists(path) and os.path.getsize(path) > 0:
            with _lock:
                spent += os.path.getsize(path)
                pool_spent[pool] += os.path.getsize(path)
                skipped += 1
            return None
        with _lock:
            # 单文件大小无上限：预算决定「何时收手」，不决定「单文件能多大」。
            if pool_spent[pool] >= pool_budget[pool]:
                skipped += 1
                return None
        n = head_size(url)
        if n <= 0:
            n = 0
        if dry:
            with _lock:
                spent += n
                pool_spent[pool] += n
                done += 1
            return None
        os.makedirs(d, exist_ok=True)
        tmp = path + ".part"
        try:
            got = download(url, tmp)
        except Exception as e:  # noqa: BLE001
            with _lock:
                failed += 1
            if os.path.exists(tmp):
                os.remove(tmp)
            return {"id": post["id"], "status": "failed", "error": str(e)[:120],
                    "url": url, "partition": partition["name"]}
        ok, w, h, note = verify(tmp, post.get("width"), post.get("height"))
        if not ok:
            os.remove(tmp)
            with _lock:
                failed += 1
            return {"id": post["id"], "status": "rejected", "error": note, "url": url,
                    "partition": partition["name"]}
        os.replace(tmp, path)
        with _lock:
            spent += got
            pool_spent[pool] += got
            done += 1
        return {"id": post["id"], "status": "ok", "partition": partition["name"],
                "artist": artist_of(post), "pool": pool,
                "path": os.path.relpath(path, TASK).replace(os.sep, "/"),
                "original_url": url, "source_url": post.get("source"),
                "width": w, "height": h, "bytes": got,
                "md5": hashlib.md5(open(path, "rb").read(1 << 20)).hexdigest(),
                "tags": post.get("tags")}

    for pool, items in pools.items():
        if not items:
            continue
        print(f"· {pool}：候选 {len(items)} 张，池预算 {pool_budget[pool]/1024/1024:.0f}MB", flush=True)
        with ThreadPoolExecutor(max_workers=workers) as ex:
            for r in ex.map(lambda p: one(p, pool), items):
                if r:
                    with open(LOG, "a", encoding="utf-8") as f:
                        f.write(json.dumps(r, ensure_ascii=False) + "\n")
                time.sleep(0.1)

    print(f"[{partition['name']}] 成功 {done} · 跳过 {skipped} · 失败 {failed}"
          f" · 用量 {spent/1024/1024:.1f}MB / 预算 {partition['budget_mb']}MB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--partition", default=None)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--min-side", type=int, default=None)
    args = ap.parse_args()

    cfg = json.load(open(os.path.join(TASK, "partitions.json"), encoding="utf-8"))
    targets = cfg["partitions"]
    if args.partition:
        targets = [p for p in targets if p["name"] == args.partition]
        if not targets:
            print("未知分区", args.partition, file=sys.stderr)
            sys.exit(1)
    for p in targets:
        if not os.path.exists(os.path.join(META_DIR, f"{p['name']}.json")):
            print(f"· 跳过 {p['name']}（尚无元数据，先跑 harvest.py）")
            continue
        run(p, workers=args.workers, dry=args.dry_run, min_side=args.min_side)


if __name__ == "__main__":
    main()
