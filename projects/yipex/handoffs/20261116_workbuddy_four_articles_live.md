# 2026-11-16｜四篇双语洞察官网实现并正式上线（WorkBuddy）

**状态**：`DEPLOYED / LIVE_VERIFIED`（负责人指令：四篇全部直接官网推上线）
**网站提交**：`4e23d23b4925107d17964c08c612c567692346ad`（`xuejh9-png/yipex-website` main）
**站点规模**：72 → 80 页 / 40 路由

## 上线地址

| 篇目 | EN | ZH |
| --- | --- | --- |
| Circle CPN 最后一公里 | `/resources/blog/circle-cpn-58b-cross-border-payments-last-mile/` | `/zh/...` |
| Circle×Tazapay | `/resources/blog/circle-tazapay-acquisition-local-payouts/` | `/zh/...` |
| FSB 土耳其监管 | `/resources/blog/fsb-turkiye-stablecoin-regulation-2026/` | `/zh/...` |
| SoFiUSD×Polygon | `/resources/blog/bank-issued-stablecoins-payment-orchestration-sofiusd-polygon/` | `/zh/...` |

正文逐字来自四篇已批准中英稿（机械转换，不改写）；内部口径说明与状态说明未进入公网页面。

## 需要负责人确认的两处素材替换

1. **FSB 封面**：原锁定 Wikimedia CC0 原图在本机网络不可达（commons / upload 域均超时），改用 Ahmet Polat / Pexels #17082213（伊斯坦布尔天际线），**许可由 CC0 变为 Pexels License**，署名已上图注。
2. **SoFiUSD 封面**：原锁定 Pexels #36652829 画面含 Maersk / Evergreen / Hapag-Lloyd 等清晰商标，按该篇素材规则改用 Pexels #13766333（俯拍集装箱堆场，无可见品牌文字）。

Tazapay 封面裁掉左侧 240px 以去掉可读船公司标记。七张成图与站内既有图片做过 SHA-256 查重。

## 工程记录

- `src/pages.mjs`：4 个模块、4 条路由、`ol` 有序列表、来源注释 Markdown 渲染。
- `scripts/build.mjs`：`assets/**/README.md` 不再随站点发布（含仓库路径与未上线状态）。
- `scripts/verify-v73.mjs`：页数/栏目计数更新；修复 2026-11-12 移除文末推广区块后遗留的过时 `.article-cta` 断言（4 处，属既有问题）。
- 验证：build 内容闸门 0 违规；`verify-v73` 80 页 0 error；`check-intake-health` 6 项通过；线上 8 URL 200、sitemap 80 条。
- 回滚：`.deploy-snapshots/dist-20261116-152549.tar.gz` + `deploy-s3.sh --rollback --yes`。

## 未决

- 两处封面替换待确认。
- SoFiUSD 路由落在现站公开分类 `resources/blog`，未新造 `resources/insights`。
- 本次未走工作台批准发布链路（D-071），按负责人「直接官网推上线」执行；两套流程的长期分工待定。
- 未做 X / LinkedIn / 微信的 OG 抓取实测。
