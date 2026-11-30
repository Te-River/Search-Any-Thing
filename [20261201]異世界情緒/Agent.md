# 異世界情緒（异世界情绪）

## 运行状态
- 状态：已完成（首轮全量归档）
- 当前步骤：Step 7 收尾完成
- 最近更新：20261201
- **下一步动作**：按「增量更新方法」补 02d/02e 两个分区的剩余候选（见「待补项」1）；若需扩量，调大 `partitions.json` 的 `budget_mb` 后重跑 `scripts/fetch_originals.py`
- 中断位置：无

## 基本信息
- 名称：異世界情緒（中文常写「异世界情绪」；英文 isekai mood）
- 身份：**一种美学**，不是一位创作者 —— 与 `[20261130]ヰ世界情緒/` 的虚拟歌手同源但不同物
- 概念界定：「站在异世界门口回头看故乡」的乡愁感。视觉母题 = 褪色 / 怀旧 / 逆光黄昏 / 空教室 / 无人车站 / 胶片颗粒 / 空旷异境
- 与 `ヰ世界情緒` 的关系：后者是 KAMITSUBAKI STUDIO 的虚拟暗黑歌者，其官方视觉与 MV 大量采用这套美学；本任务收录的是**该美学本身**的图（含大量非该歌手的原创投稿）
- 官方表记：日文写作「異世界情緒」，也常用「异世界气氛」；搜索时英文对应 isekai / otherworld / fantasy

## 来源清单（2026-12-01 实测）

| 来源 | URL | 可达性 | 原图取法 | 结果 |
|---|---|---|---|---|
| Danbooru 镜像 | safebooru.org/index.php?page=dapi&s=post&q=index&json=1&tags=… | ✅ | 元数据 `file_url` = **原图直链**，直接下载 | 已入库 457 张 / 1.9GB |
| 官方网站 | isekaijoucho.kamitsubaki.jp | ✅ | 同门 MV 视觉 | 见 `[20261130]ヰ世界情緒/`（官方线统一在那里归档） |
| Pixiv | pixiv.net / i.pximg.net | ❌ TLS 阻断（沙箱出口） | AGENTS §4.5 | 待补 |
| X / Twitter | x.com / pbs.twimg.com | ❌ TLS 阻断 | AGENTS §4.6 | 待补 |
| Danbooru 官方 | danbooru.donmai.us | ❌ 连接超时 | — | 镜像已覆盖大部分元数据 |
| Bing 图搜 | bing.com/images | ✅ 但结果为 JS 渲染 | 仅用于发现 | 静态 HTML 无 `murl`，本轮未用 |

**图源补充说明**：safebooru.org 是 Danbooru 的镜像站，**原图直链与官方站同源**（同一 md5 文件），只是绕开了官方站对本机 IP 的封锁。拿到 `file_url` 后下载到的就是作者上传的原始文件，不是缩略图。

## 已归档内容（457 张，约 1.9 GB）

来源目录 `danbooru/`，按**美学母题**分子目录（同一来源站下的主题细分，文件仍属同一来源）：

| 子目录 | 张数 | 体积 | 检索式 | 最大像素 |
|---|---|---|---|---|
| `异境幻境/` | 195 | 527MB | `portal` / `another_world` / `reincarnation` / `magic_circle ruins` / `slime` / `isekai` | 6558×8814 |
| `乡野车站/` | 94 | 546MB | `rural train` / `train sunset` / `torii sunset` / `shrine night` / `ruins fog` / `station` / `rural` | 9898×6535 |
| `校园走廊/` | 76 | 434MB | `liminal_space` / `liminal_space school_uniform` / `dusk classroom` / `classroom` / `corridor` | 14999×7055 |
| `黄昏暮色/` | 52 | 321MB | `sunset window` / `sunset` / `sunrise` / `dusk` / `dawn` / `light_rays` | 10200×14036 |
| `褪色怀旧/` | 40 | 87MB | `sepia` / `muted_colors` / `film_grain` / `retro` / `1990s` / `pastel` / `vhs` / `grain` / `nostalgic` | 12610×6697 |

亮点文件：
- `danbooru/校园走廊/5950428_5890x8497.png`（**93.1MB / 5890×8497 PNG**，全库最大单文件）
- `danbooru/异境幻境/3031499_6558x8814.jpg`（35.1MB）
- `danbooru/校园走廊/6707593_14999x7055.jpg`（最长边 14999px）

## 文件命名说明（批量来源例外）

本任务来源是**批量图源**（单个 post 一个文件，动辄上千张），沿用 §2.4 的「3 位补零序号」会既无意义又不可行，故采用：

```
<6位补零post号>_<宽>x<高>.<扩展名>
```

- `post号` = Danbooru post id，**原站唯一标识**，补零后天然可排序、可直接回查原图
- `宽x高` = 实际像素，任何人不用打开文件就能判断画质
- 例：`3031499_6558x8814.jpg`

## 待补项

| # | 内容 | 被什么挡住 | 线索 | 建议动作 |
|---|---|---|---|---|
| 1 | `黄昏暮色` / `褪色怀旧` 两个分区的剩余候选 | 字节预算收手（本轮 `budget_mb` 55 / 50） | `index_all.jsonl` 里保留了全部候选的 `original_url` | 调大 `partitions.json` 的 `budget_mb` 后重跑 `scripts/fetch_originals.py`，已存在的自动跳过 |
| 2 | pixiv 上的同类投稿原图 | 沙箱 TLS 阻断 | pixiv 作品页需站内 API 反查 | 用户环境按 AGENTS §4.5 + `[20261130]ヰ世界情緒/scripts/fetch_pixiv_originals.py` |
| 3 | X 上投稿图原图 | 沙箱 TLS 阻断 | `pbs.twimg.com/media/<id>?name=orig` | 用户环境按 AGENTS §4.6 |
| 4 | 官方 MV / 演唱会现场的画面素材 | 官方线已单列在 `[20261130]ヰ世界情緒/` | 见该任务「待补项」 | 与该任务合并追更，不在本任务重复 |

## 保留的脚本

| 脚本 | 用途 | 用法 | 依赖 |
|---|---|---|---|
| scripts/booru_search.py | 元数据检索器（AND 检索 / id 区间翻页 / 命中计数） | `python3 booru_search.py --tags "sepia scenery" --out x.json` | Python3 标准库 |
| scripts/harvest.py | 按 `partitions.json` 批量抓元数据到 `.tmp/meta/` | `python3 harvest.py --all` | 标准库 + booru_search.py |
| scripts/fetch_originals.py | 原图下载器（分辨率优先 + 双池配额 + 逐张校验 + 全库去重） | `python3 fetch_originals.py --all --workers 6` | 标准库 + Pillow |
| scripts/build_catalog.py | 生成 `sources.csv`（主索引）与 `index_all.jsonl`（全量候选） | `python3 build_catalog.py` | Python3 标准库 |
| scripts/verify_images.py | 全量解码校验 + 尺寸清单（CSV） | `python3 verify_images.py <任务目录>` | Python3 标准库 |

## 上次更新
- 运行结束日期：20261201
- 本次动作：全量首次归档（新增任务）
- 新增：457 张 / 1.9GB；来源 `danbooru/`；全量候选索引 2.1 万条
- 结果：全部通过解码与像素一致性校验（0 失败 / 0 拒收）
- 下次建议：先清待补项 1（扩量），再在用户环境补 pixiv / X

## 增量更新方法
- 判新方式：
  1. `booru_search.py --tags "<本分区检索式>"` 的命中数比 `index_all.jsonl` 里的记录多
  2. Danbooru 上新增了以「異世界情緒」为主题的投稿
- 抓取入口：`scripts/harvest.py --partition <子目录名>` → `scripts/fetch_originals.py --partition <子目录名>`
- 新图落盘：子目录内按 `<post号>_<宽>x<高>` 命名；`sources.csv` 追加行
- 注意事项：danbooru 的 `page` 参数在本镜像会被 302，脚本已改用 id 区间切片；单文件大小不设上限，预算只决定何时收手

## 未知项
- 大量条目的作者不可考（本镜像该批次数据未给出 `artist:` 标签，只能从 `source` 字段反推 X / LOFTER / 微博 / B 站账号名）；反推不出的 309 张归入「未署名」，原始发布链接保留在 `sources.csv` 的 note 列
- 「異世界情緒」这一美学词在 Danbooru 上**没有对应单标签**，本任务的检索式是按母题组合拼出来的；后续可能有新的组合词

## 版权
本任务收录的均为公开投稿图，版权归各原作者与权利人所有，仅作个人收藏 / 研究用途，请勿二次分发。出处逐条记录在 `sources.csv`。
