# YiPex · 官网文章封面使用与预留台账

> 建立：2026-11-17｜适用规范：[官网文章 SOP V0.83](../YIPEX_WEBSITE_ARTICLE_PRODUCTION_SOP_V0.83_20261117.md)
>
> **历史覆盖状态：INCOMPLETE_BASELINE / HISTORICAL_BACKFILL_PENDING**。本表是未来文章的轻量增量占用记录，**绝不能**因为本表未列旧图便判定某图“未被使用”。每次新增仍须扫描既有文章资产 manifest、网站源码/实际 Hero/OG 和 `yipex-website/ASSET_SOURCES.md`；如有社媒已用图片，也一起核对。
>
> **责任**：每篇到视觉阶段时由 ChatGPT / 实施者检查并更新。自审草稿自动入库阶段还没选图，可暂不创建图像条目；但不得跳过最终“至少一张新的已落地封面”要求。

## 登记规则

| 字段 | 规则 |
|---|---|
| article_id | 日期 + slug，唯一，不复用 |
| image_source_id | 原始站点图片 ID/原始文件名，不以下载文件名为准 |
| source_page | 可追溯原始作品页面完整 URL |
| author_license | 作者/机构及准确的许可/限制链接 |
| content_match | 此图如何帮助解释文章，是否“示意” |
| image_sha256 / perceptual | 下载真实二进制后登记，裁剪/压缩不能规避相似比对 |
| status | `RESERVED_SOURCE` / `RIGHTS_VERIFIED` / `BINARY_VERIFIED` / `PUBLISHED` / `RETIRED` / `REJECTED_DUPLICATE` |
| location | 文章视觉 manifest、网站真实图片资产路径及线上 URL（如已有） |

## 已知已选来源 / 预留提醒（来自可核验历史交接，不是完整图库）

| 文章 | 原始素材 ID / 原页 | 当前边界 |
|---|---|---|
| 2026-11-10 加拿大稳定币监管 | Unsplash `VviFtDJakYk` · https://unsplash.com/photos/low-angle-photography-of-building-VviFtDJakYk | `RESERVED_SOURCE`；2026-11-10 handoff 记录选定，图片二进制当时未下载；请先查最新文章状态 |
| 2026-11-16 FSB Türkiye 监管 | Wikimedia Commons `Historical peninsula and modern skyline of Istanbul.jpg` · https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg | `RESERVED_SOURCE`；2026-11-16 handoff 记录选定并核对 CC0，图片二进制当时未下载；请先查最新状态 |

**注意**：`RESERVED_SOURCE` 也是防撞约束：另一篇不得重复使用该图片，除非原文章明确弃用并有版本记录。历史文章可能有更多已选/已发图片尚未登记。

## 每次新选图的必做校验

1. 在联网搜索前读取本表、该文章的视觉文件和官网已发布文章的资源索引；搜索/浏览旧素材来源 URL 与作品 ID。
2. 候选逐一比对源站 ID、规范化 URL、标题+作者；必要时比对图像 SHA-256、感知哈希和肉眼构图。不同大小、裁切、滤镜、文件名仍视为同图。
3. 新主封面确定后先记 `RESERVED_SOURCE`，附文章 manifest 的相应链接；下载/版权/视觉 QA 后更新状态，不虚构图片实际落地。
4. 不能完整访问历史、图片版权不明或重复判断有争议时，写 `DEDUP_NOT_FULLY_VERIFIED` 并停止 APPROVED。
5. 当文章真实上线、证据确认后再记 `PUBLISHED`，并保留版本引用；放弃也保留 `RETIRED` 历史条目。

固定 YiPex Logo/品牌图标因品牌识别需要可以在不同页面使用，但不能充当“全新封面图”满足 SOP。
