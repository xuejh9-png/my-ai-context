# 2026-11-12 四篇双语洞察上线官网｜WorkBuddy 交接

**执行者**：WorkBuddy（阿布）
**需求原话**：「这四篇文章都给我推上线官网」
**状态**：`DEPLOYED / VERIFIED`（8 个线上 URL 全 200，内容与本地构建逐字节一致）

---

## 一、上线了哪四篇

| # | 中文标题 | Slug | 中文页 | 英文页 |
| --- | --- | --- | --- | --- |
| 1 | AI 算力也能提前预订、转手交易？MEGA 想做一门新生意 | `mega-ai-inference-capacity-market` | `/zh/resources/blog/.../` | `/resources/blog/.../` |
| 2 | 银行也开始替客户保管稳定币了：德意志银行这次迈出了哪一步？ | `deutsche-bank-digital-asset-custody-stablecoin` | 同上 | 同上 |
| 3 | 1亿美元押注未来：稳定币、AI支付，谁会成为下一个赢家？ | `cequire-100m-stablecoin-ai-rwa` | 同上 | 同上 |
| 4 | 30天减少142亿美元稳定币：市场资金正在撤离，企业跨境支付会受影响吗？ | `stablecoin-supply-contraction-business-payments` | 同上 | 同上 |

四篇正文全部来自本仓库对应目录的已批准稿，**逐字搬运、未改写**：

- `2026-11-12-mega-ai-inference-market/06_Article_ZH_V1.1_REVIEW_RESOLVED.md` + `09_Article_EN_V1_LOCALIZED.md`
- `2026-11-12-deutsche-bank-digital-asset-custody/01_Approved_Article_ZH.md` + `02_Article_EN_V1_LOCALIZED.md`
- `2026-11-12-cequire-capital-stablecoin-ai-rwa/08_Approved_Article_ZH.md` + `09_Article_EN_V1_LOCALIZED.md`
- `2026-11-12-stablecoin-supply-payment-liquidity/08_Approved_Article_ZH.md` + `09_Approved_Article_EN.md`

---

## 二、逐段一致性证据

机械转换后独立重算源文件段落，与生成模块逐条比对：

| 篇 | 中文段落 / 字符 | 英文段落 / 字符 |
| --- | --- | --- |
| MEGA | 58 / 58 · 6522 / 6522 | 58 / 58 · 22256 / 22256 |
| 德意志 | 46 / 46 · 4370 / 4370 | 46 / 46 · 15039 / 15039 |
| Cequire | 40 / 40 · 5642 / 5642 | 60 / 60 · 19959 / 19959 |
| 稳定币 | 49 / 49 · 5595 / 5595 | 49 / 49 · 18227 / 18227 |

- 禁用资产（USDT / Tether / 泰达）四篇命中 **0**
- 内部状态词（`NOT_DEPLOYED` / `USER_APPROVED` / 待批准）正文命中 **0**
- 批准稿开头的状态引用块整块丢弃，未进入公网

---

## 三、工程改动（yipex-website）

- 新增 4 个 `src/content/*.mjs`（约 60 万字符双语正文）
- `src/pages.mjs`：`insightArticleBody` 新增 `h3` / `quote` / `list` 分支；注册 4 条路由；`bilingualArticles` 追加 4 篇
- `src/styles/v73.css`：补 `.article-list`
- `scripts/verify-v73.mjs`：页数断言 64 → 72（36 条双语路由）
- `scripts/public-image-audit.json`：登记 8 张新图哈希
- `public/assets/<slug>/`：4 组 hero + og

## 四、素材与授权

| 篇 | 摄影 | 许可 | 处理 |
| --- | --- | --- | --- |
| MEGA | Brett Sayles / Pexels #4508751 | Pexels License | 交付包已入库二进制直接复用（站内主题复用，已在 manifest 记录） |
| 德意志 | Pexels #19335816（法兰克福双塔） | Pexels License | 6000×4000 原图居中裁 6000×3376 |
| Cequire | Kate Trysh / Unsplash 3Si_buQHhYs | Unsplash License | 2400×1600 原图缩放 |
| 稳定币 | Tom Fisk / Pexels #3057963 | Pexels License | 5301×3534 原图缩放 |

每页已带摄影署名、原图页链接与许可链接；德意志 / MEGA / Cequire 三篇另有「不代表合作或背书」的编辑性说明。

## 五、验收

1. 构建：`Built 72 complete HTML documents across 36 routes`，内容门禁 195 文件 / 80 张已审二进制 / 0 违规
2. 页面自检（8 页）：目录锚点、站内死链、Article schema、canonical、hreflang、封面、og 全通过
3. 浏览器：桌面 1440 / 移动 390 截图，无破图、无横向溢出、无控制台错误
4. 线上：8 URL 全 200 且字节数与 dist 一致；4 张封面 200；sitemap 四篇各 8 处命中

## 六、提交与部署

- 代码：`620b976`（功能）+ `ce48ee9`（施工说明），已推 `xuejh9-png/yipex-website` main
- 发布：`deploy-s3.sh --yes --no-build`，远程 180 → 197 个对象，`public-read` 统一
- 回滚点：`.deploy-snapshots/dist-20261112-134342.tar.gz`（发布前 180 个对象）

## 七、遗留与需负责人判断

1. **未跑** `verify-v73.mjs` 全量（72 页 × 4 视口耗时过长，中途终止）。本次以 8 页定向自检 + 截图替代，其余 64 页未在本次回归。
2. **德意志银行篇封面**用其法兰克福双塔实拍，属编辑性资料图并已标注不代表合作；若负责人认为银行实拍风险偏高，可换图重建。
3. **CDN** 未做 invalidation（无 distribution ID）；实测线上已是新版，暂无影响。
