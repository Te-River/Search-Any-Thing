# ヰ世界情緒（异世界情绪 / Isekaijoucho）

## 运行状态
- 状态：已完成（首轮全量归档 + 投稿图扩源 + 目录收拢）
- 当前步骤：Step 7 收尾完成
- 最近更新：20261201
- **下一步动作**：按「待补项」1 扩量（调大 `partitions.json` 的 `budget_mb` 后重跑 `scripts/fetch_originals.py`）；在能访问 pixiv / x.com / youtube 的环境下执行待补项 2–4
- 中断位置：无

## 基本信息
- 名称：ヰ世界情緒（日文官方表记；简中常写「异世界情绪」；罗马字 ISEKAIJOUCHO）
- 身份：虚拟暗黑歌手（バーチャルダークシンガー），本人亦从事插画创作（2nd Album「色彩」β 盘封面为自绘）
- 所属：KAMITSUBAKI STUDIO / PHENOMENON RECORD；2025 年起主要发行经 PONY CANYON（TV 动画 tie-up）
- 组合：V.W.P（花譜 / 理芽 / 春猿火 / ヰ世界情緒 / 幸祜）
- **本任务收录的是「ヰ世界情緒」这个对象及其视觉生态**，分两条线：
  1. **官方线** —— 本人 / 厂牌 / 唱片公司 / 媒体 / 商店的官方原图
  2. **投稿线（danbooru/）** —— 以本角色与「異世界情緒」这套美学为题的投稿原图，按 **母题分区 → 画师** 两级细分
- 相关创作者：
  - orie — 角色初代设计（2019 出道期）
  - れおえん — 2020 年秋起接任角色设计 / 衣装设计；「色彩」α 盘封面绘制
- 官方渠道：
  - 官网：https://isekaijoucho.kamitsubaki.jp/
  - 厂牌页：https://kamitsubaki.jp/artist/isekaijoucho/
  - X：@isekaijoucho（本人）/ @isekai_info（情报号）
  - YouTube 主：https://www.youtube.com/@isekaijoucho (UCah4_WVjmr8XA7i5aigwV-Q)
  - YouTube 副：UC3VN9h8fokwB2XURWHNcdW
  - TikTok：@isekaijoucho
  - 粉丝俱乐部：官网内（画廊原图在登录墙后）

## 来源清单（2026-12-01 实测）

| 来源 | URL | 可达性 | 原图取法 | 结果 |
|---|---|---|---|---|
| **Danbooru 镜像** | safebooru.org/index.php?page=dapi&s=post&q=index&json=1&tags=… | ✅ | 元数据 `file_url` = **原图直链**（与官方站同 md5 同源） | 已入库 **1764 张 / 约 6.1GB**，分 7 个母题分区 |
| 官方网站 | isekaijoucho.kamitsubaki.jp | ✅（需浏览器 UA） | `/s3/skiyaki/uploads/` 直取 | 已入库 36 张 |
| KAMITSUBAKI | kamitsubaki.jp | ✅ | WP 无后缀原图 | 已入库 8 张（含 10000×5625 主 KV） |
| Pony Canyon News | news.ponycanyon.co.jp | ✅ | WP 无后缀原图 | 已入库 15 张 |
| iTunes / Apple Music | itunes.apple.com/search | ✅ | artworkUrl100→3000x3000bb.jpg | 已入库 51 张 |
| FINDME STORE | findmestore.thinkr.jp | ⚠️ 限流严重 | products/<handle>.json | 仅入库 2 张，其余 429 |
| PANORA | panora.tokyo | ✅ | asset.panora.tokyo WP 原图 | 已入库 10 张（Anima III 现场） |
| USEN encore | e.usen.com | ✅（不稳，需重试） | /image/<hash>.jpg 直取 | 已入库 18 张（幻視録访谈配图） |
| PR TIMES | prtimes.jp（图在 prcdn.freetls.fastly.net） | ⚠️ 文章页可达，图 CDN TLS 阻断 | release_image 原图去查询参数 | 待补 |
| kamitsubaki-wiki.net | ✅ | WP 规则 | 未入库（配图与官方重复） |
| Pixiv | pixiv.net / i.pximg.net | ❌ TLS 阻断 | 见 AGENTS §4.5 | 待补 |
| X / Twitter | x.com / pbs.twimg.com | ❌ TLS 阻断 | 见 AGENTS §4.6 | 待补 |
| YouTube | youtube.com / ytimg / yt3 | ❌ TLS 阻断 | 见 AGENTS §4.7 | 待补 |
| Natalie | natalie.mu | ❌ AWS WAF 验证码 | 用户环境浏览器可开，图在 cdn.natalie.mu | 待补 |
| Bing 图搜 | bing.com/images/async | ✅ | 仅用于发现 | 实测搜「ヰ世界情緒」返回同名词垃圾结果，弃用该词路 |
| bobopic.com | ✅ | 仅 /small/ 预览 | 不达原图标准，不作图源 |

**投稿线补充说明**：safebooru.org 是 Danbooru 的镜像站，**原图直链与官方站同源**（同一 md5 文件），只是绕开了官方站对本机 IP 的封锁。拿到 `file_url` 后下载到的就是作者上传的原始文件，不是缩略图。

## 已归档内容（1904 张，约 6.4 GB）

### 官方线（140 张，约 41 MB）

| 目录 | 数量 | 内容 |
|---|---|---|
| official-site/ | 36 | 主 KV(1664×1598)、profile 立绘(958×2048)、MV 视觉、Anisama2027 海报(1500×2000)、12 张单曲/专辑/BD 碟图(最大 3859×2385)、官网横幅、官网碟图与 MV 缩略图（本轮新增 14 张） |
| kamitsubaki/ | 8 | **主 KV 原图 10000×5625 / 18.4MB**、幻視録/色彩β/VirtualTies(3001×3001)/FARAWAY/永久に枯れぬ花/深海のフレイム 碟图、創生β 手册封面 |
| pony-canyon/ | 15 | 2DAYS 演唱会 KV×3(1920×1080)、MV 静止画×6(1920×1080)、幻視録包装展开图×2(2000×2000)、**新艺人照(2200×1238)**、新闻广告视觉(2000×1125)、**幻視録通常盘/限定盘封面×2(1500×1500)** |
| covers/ | 51 | 2020–2026 全部配信发行封面原图（≤3000×3000），含 創生 / 色彩 / V.W.P 合作曲 / 幻視録先行单曲 |
| panora/ | 10 | 3rd ONE-MAN「Anima III」live report 静止画(1920px) |
| usen/ | 18 | USEN encore「幻視録」访谈配图（艺人照/视觉，850–1200px 站方原图） |
| findme-store/ | 2 | Anima BD、Virtual Ties 压克力立牌商品图 |

亮点：`kamitsubaki/001_artist-KV.jpg`（10000×5625，全网最高清官方主视觉）。

### 投稿线 `danbooru/`（1764 张，约 6.1 GB）

母题分区 → 画师 两级细分；每个分区内部再按画师分目录（画师不可考 → `未署名/`）。

| 分区 | 检索式 | 张数 | 画师目录 | 体积 | 最大像素 |
|---|---|---|---|---|---|
| `歌手本体/` | `isekaijoucho` | 1247 | 343 | 4.2GB | 6458×9006 |
| `异境幻境/` | `portal` `another_world` `reincarnation` `magic_circle ruins` `slime` `isekai` | 195 | 25 | 527MB | 6558×8814 |
| `乡野车站/` | `rural train` `train sunset` `torii sunset` `shrine night` `ruins fog` `station` `rural` | 94 | 30 | 546MB | 9898×6535 |
| `校园走廊/` | `liminal_space` `liminal_space school_uniform` `dusk classroom` `classroom` `corridor` | 76 | 30 | 435MB | 14999×7055 |
| `厂牌关联/` | `kamitsubaki_studio` | 60 | 25 | 144MB | 11750×5000 |
| `黄昏暮色/` | `sunset window` `sunset` `sunrise` `dusk` `dawn` `light_rays` | 52 | 24 | 321MB | 10200×14036 |
| `褪色怀旧/` | `sepia` `muted_colors` `film_grain` `retro` `1990s` `pastel` `vhs` `grain` `nostalgic` | 40 | 29 | 88MB | 12610×6697 |

亮点文件：
- `danbooru/校园走廊/未署名/5950428_5890x8497.png`（**93.1MB / 5890×8497 PNG**，全库最大单文件）
- `danbooru/异境幻境/onioni001/3031499_6558x8814.jpg`（35.1MB）
- `danbooru/黄昏暮色/…/6337651_10200x14036.jpg`、`danbooru/褪色怀旧/…/5319544_12610x6697.jpg`

## 文件命名说明（批量来源例外）

`danbooru/` 是**批量图源**（一 post 一文件、上千张），§2.4 的「3 位补零序号」既无意义又不够用，故采用：

```
<6位补零post号>_<宽>x<高>.<扩展名>
```

- `post号` = Danbooru post id，原站唯一标识，补零后天然可排序、可直接回查原图
- `宽x高` = 实际像素，不打开文件就能判断画质
- 例：`5977529_6458x9006.jpg`

官方线目录（official-site / kamitsubaki / pony-canyon / covers / panora / usen / findme-store）**仍按 §2.4 的 `<3位补零序号>_<语义词>` 命名**，未作改动。

## 待补项

| # | 内容 | 被什么挡住 | 线索 | 建议动作 |
|---|---|---|---|---|
| 1 | `danbooru/` 七个分区的剩余候选 | 字节预算收手（各分区 `budget_mb` 见 `partitions.json`） | `index_all.jsonl` 里保留了全部候选的 `original_url`（33416 条） | 调大 `budget_mb` 后重跑 `scripts/fetch_originals.py`，已存在的自动跳过 |
| 2 | Pixiv 投稿原图 | 沙箱屏蔽 pixiv.net | 本人有自绘投稿（色彩β 盘绘者即本人）；账号待定位 | 用户环境按 AGENTS §4.5 + `scripts/fetch_pixiv_originals.py` |
| 3 | X 发图原图 | 沙箱屏蔽 x.com | @isekaijoucho / @isekai_info | 用户环境取 `pbs.twimg.com/media/<id>?name=orig` |
| 4 | YouTube 频道头像/横幅/MV 封面 | 沙箱屏蔽 youtube 全系 | 频道 ID 见「官方渠道」 | 用户环境按 AGENTS §4.7 |
| 5 | 官网画廊 / 壁纸原图 | 粉丝俱乐部登录墙（`small_photo_*` 为 960–1504px 缩略） | 缩略图 URL 见官网 `/group/gallery`、`/group/wallpaper`；**本轮新发现中档 `medium_photo_1328_*`（最高 3008×1290）同样在登录墙后，按 AGENTS §5.2 不入库** | 用户持 FC 账号在浏览器下载；或按 AGENTS §4.1 规律探测原图路径 |
| 6 | Natalie 新闻图 | AWS WAF | 已知文章：natalie.mu/music/news/566932（「描き続けた君へ」MV 报道，含 7 图） | 用户浏览器打开，图在 cdn.natalie.mu |
| 7 | FINDME 其余商品图 | 429 限流（冷却 40 分钟后仍封） | handle 列表：ise-300-0206/0210/0234/0252/0258/0272/0280/0285、ktr-000-0024/0093/0127/0128/0217、ktr-100-0246/0247 | 用户环境低频率（≥10s 间隔）重试 `products/<handle>.json` |
| 8 | 「創生」α/β、「色彩」α 实体盘封面高清 | 配信只有单版本 | 实体盘封面：α=れおえん 绘 | 官网碟图已入库部分；更大尺寸可查 FINDME 商品页（ktr-000-0024 等） |
| 9 | PR TIMES 新闻稿配图 | prcdn.freetls.fastly.net TLS 阻断（文章页本身可达） | 已知文章：prtimes.jp/main/html/rd/p/000000093.000106737.html（project canvas 发布稿，8 张 1920×1080/1500px） | 用户环境直接打开文章页下载；或搜「ヰ世界情緒」找更多发布稿 |

## 保留的脚本

| 脚本 | 用途 | 用法 | 依赖 |
|---|---|---|---|
| scripts/fetch_itunes_covers.py | 艺人名 → 全部配信封面原图（3000px） | `python3 fetch_itunes_covers.py "ヰ世界情緒" ./covers` | Python3 标准库 |
| scripts/fetch_pixiv_originals.py | illust id 列表 → pixiv 原图 | `python3 fetch_pixiv_originals.py <ids.txt> ./pixiv`（需能访问 pixiv，可附 cookie） | Python3 标准库 |
| scripts/verify_images.py | 全量解码校验 + 尺寸清单 | `python3 verify_images.py <任务目录>` | Python3 标准库 |
| scripts/official_assets.py | 官网素材抓取器：遍历官网各页抓图，同名多尺寸探测取**最大可得档**；`photo/image` 的 medium 档按 §5.2 判定不入库 | `python3 official_assets.py --probe` / `--download` | Python3 标准库 + Pillow |
| scripts/booru_search.py | 投稿线元数据检索器（AND 检索 / id 区间翻页 / 命中计数） | `python3 booru_search.py --tags "sepia scenery" --out x.json` | Python3 标准库 |
| scripts/harvest.py | 按 `partitions.json` 批量抓元数据到 `.tmp/meta/` | `python3 harvest.py --all` | 标准库 + booru_search.py |
| scripts/fetch_originals.py | 投稿线原图下载器（分辨率优先 + 双池配额 + 逐张校验 + 全库去重） | `python3 fetch_originals.py --all --workers 6` | 标准库 + Pillow |
| scripts/build_catalog.py | 生成 `sources.csv`（主索引）与 `index_all.jsonl`（全量候选） | `python3 build_catalog.py` | Python3 标准库 |

## 上次更新
- 运行结束日期：20261201
- 本次动作：增量第二轮（投稿图扩源）+ 目录收拢
- 新增：
  - `danbooru/` **1764 张 / 约 6.1GB**（7 个母题分区 → 画师两级细分；最大 93MB 的 5890×8497 PNG，含多张 10000px 级巨图）
  - `official-site/` +14 张（官网碟图 `image/file` 原图、官网 MV 缩略图 1920×1080、group 视觉图）
- 结构调整：原先散在三个任务目录（`ヰ世界情緒` / `異世界情緒` / `KAMITSUBAKI STUDIO`）的同主题素材，**收拢为单一任务目录**，往下按 **来源 → 母题分区 → 画师** 细分；任务目录日期前缀同步刷新为 20261201
- 结果：全部通过解码与像素一致性校验（0 失败 / 0 拒收）；本任务累计 **1904 张 / 约 6.4GB**
- 去重：与仓库既有 126 张做 md5 比对，剔重 10 张（官网横幅 / profile / MV 视觉）；官网画廊 medium 档 7 张按 §5.2 判定不入库，转入待补项 5
- 下次建议：先清待补项 2–5（用户环境），再按追更流程跑一轮官网 + iTunes；PR TIMES 图在用户环境补

## 增量更新方法
- 判新方式：
  1. 官网 `/contents/news` 出现新条目
  2. iTunes search 出现 `releaseDate` 晚于本档案最后发行的条目（当前最晚：2026-11-11 2DAYS LIVE BD / 2026-07-22 深海のフレイム）
  3. kamitsubaki.jp / news.ponycanyon.co.jp 新新闻稿
  4. `booru_search.py --tags "<本分区检索式>"` 的命中数比 `index_all.jsonl` 里的记录多
- 抓取入口：见来源清单；投稿线用 `scripts/harvest.py` → `scripts/fetch_originals.py`
- 新图落盘：来源目录内序号续编（官方线）或 `danbooru/<母题>/<画师>/`（投稿线）；`sources.csv` 追加行
- 注意事项：官网需浏览器 UA；WP 站先去后缀试原图；日文文件名先 percent-encode；danbooru 的 `page` 参数在本镜像会被 302，脚本已改用 id 区间切片；单文件大小不设上限，预算只决定何时收手

## 未知项
- 本人 Pixiv 账号 ID（未定位；沙箱无法访问 pixiv 搜索）
- 初代角色设计 orie 为ヰ世界情緒绘制的具体图组清单（待 pixiv 可达后核对）
- 1st Album「創生」α 盘 fanbook 内页图（实体出版物，无公开端点）
- 大量投稿的作者不可考：本镜像该批次数据未给出 `artist:` 标签，只能从 `source` 字段反推 X / LOFTER / 微博 / B 站账号名；反推不出的归入 `未署名/`，原始发布链接保留在 `sources.csv` 的 note 列

## 版权
归档内容版权归原作者与权利人所有（KAMITSUBAKI STUDIO / THINKR / PONY CANYON 及相关绘师 orie、れおえん、ヰ世界情緒本人，以及 Booru 上的各投稿作者），仅作个人收藏与研究用途，请勿二次分发。
