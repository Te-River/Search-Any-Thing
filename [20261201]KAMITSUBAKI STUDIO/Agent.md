# KAMITSUBAKI STUDIO

## 运行状态
- 状态：已完成（首轮全量归档）
- 当前步骤：Step 7 收尾完成
- 最近更新：20261201
- **下一步动作**：按「增量更新方法」扩量（调大 `partitions.json` 的 `budget_mb` 后重跑脚本）；需要像素级对照时用 `[20261201]異世界情緒/` 与 `[20261130]ヰ世界情緒/` 的同门图比对
- 中断位置：无

## 基本信息
- 名称：KAMITSUBAKI STUDIO（株式会社神椿市 prototyping / PHENOMENON RECORD）
- 身份：**音乐企划 / 厂牌**
- 组合：V.W.P（花譜 / 理芽 / 春猿火 / ヰ世界情緒 / 幸祜）
- 收录目的：同门画风的横向比对 —— 用同一批投稿图对照「ヰ世界情緒」专属视觉与厂牌整体美术取向
- 官方渠道：https://kamitsubaki.jp/ · 百科 kamitsubaki-wiki.net

## 来源清单（2026-12-01 实测）

| 来源 | URL | 可达性 | 原图取法 | 结果 |
|---|---|---|---|---|
| Danbooru 镜像 | safebooru.org/index.php?page=dapi&s=post&q=index&json=1&tags=kamitsubaki_studio | ✅ | 元数据 `file_url` = 原图直链 | 已入库 60 张 / 143MB |
| 厂牌官网 | kamitsubaki.jp | ✅ | WP 去后缀原档 | 见 `[20261130]ヰ世界情緒/kamitsubaki/` |
| Pixiv / X | pixiv.net · x.com | ❌ TLS 阻断（沙箱出口） | AGENTS §4.5 / §4.6 | 待补 |

## 已归档内容（60 张，约 143 MB）

- 来源目录 `danbooru/`（扁平，不按画师细分 —— 本任务用作画风比对，画师维度在 `sources.csv` 的 note 列）
- 检索式：`kamitsubaki_studio`（该标签覆盖厂牌全体歌手的投稿图）
- 最大像素：11750×5000（12.6MB）
- 画师 top：`girls_rev_pj` 7 张 / `y_atenaba` 5 张 / `faoru_ofuton` 4 张 / `youmkz` 3 张

## 文件命名说明（批量来源例外）

```
<6位补零post号>_<宽>x<高>.<扩展名>
```

post 号为 Danbooru 原站唯一标识，补零后天然可排序、可直接回查原图。

## 待补项

| # | 内容 | 被什么挡住 | 线索 | 建议动作 |
|---|---|---|---|---|
| 1 | 本任务剩余候选（该标签在镜像上共 4000 条命中） | 字节预算收手（`budget_mb` 95） | `index_all.jsonl` 保留全部 `original_url` | 调大预算后重跑 `scripts/fetch_originals.py` |
| 2 | 花譜 / 理芽 / 春猿火 / 幸祜 各自的专属任务目录 | 本轮只做了厂牌整体层面的比对 | 检索式 `kamitsubaki_studio` 可按 `character:` 进一步拆分 | 需要时按同一流程各建一个任务目录 |

## 保留的脚本

| 脚本 | 用途 | 用法 | 依赖 |
|---|---|---|---|
| scripts/booru_search.py | 元数据检索器 | `python3 booru_search.py --tags "kamitsubaki_studio" --out x.json` | Python3 标准库 |
| scripts/verify_images.py | 全量解码校验 + 尺寸清单 | `python3 verify_images.py <任务目录>` | Python3 标准库 |

> 抓取与清单脚本与 `[20261201]異世界情緒/scripts/` 同源（同一套 booru 流程），改一处即可两处复用。

## 上次更新
- 运行结束日期：20261201
- 本次动作：全量首次归档（新增任务）
- 新增：60 张 / 143MB
- 结果：全部通过解码与像素一致性校验
- 下次建议：扩量；如需像素级画风对照，用本任务与「異世界情緒」任务的同标签图做对比

## 增量更新方法
- 判新方式：`booru_search.py --tags "kamitsubaki_studio"` 命中数增加
- 抓取入口：同「異世界情緒」任务的 `harvest.py` + `fetch_originals.py`
- 注意事项：单文件大小不设上限；预算只决定何时收手

## 未知项
- 企划整体官方视觉（各歌手 KV 集合）分散在各歌手的官网 / 厂牌站，本任务只覆盖投稿图

## 版权
收录的均为公开投稿图，版权归各原作者与权利人所有，仅作个人收藏 / 研究用途。出处逐条记录在 `sources.csv`。
