# Stage 9｜中英文 SEO/GEO 独立准备 QA

**日期**：2026-11-12；**状态**：SEO_GEO_ZH_EN_PREPARED / STAGE9_STATIC_QA_PASS / VISUAL_GATE_PENDING / NOT_DEPLOYED。

## 输入与本轮范围

- 已批准中文源稿（未改）：`08_Approved_Article_ZH.md`；读取 blob `5b27f0b3b8feb4515b744932c55a56db0e13b2b8`。
- 英文本地化且双语内容QA通过稿（未改）：`09_Article_EN_V1_LOCALIZED.md`；读取 blob `0f1a31ed410c9ebf516c7e716f10efb27f906323`。
- 中文SEO/GEO文档：`12_SEO_GEO_ZH.md`；读取 blob `bfa264a18d8f3598beb9dff16f3da6c0db2faac1`。
- 英文SEO/GEO文档：`13_SEO_GEO_EN.md`；读取 blob `8bcf984c1f29ce5b45285f8746761d4dbf02f863`。
- 本轮只写私有文档，不改网站源代码、不创建生产路由、不碰现有正文、不上传图片、不部署。

## 确定性检查

| 检查项 | 结果 |
| --- | --- |
| ZH H1 unchanged | PASS |
| EN H1 unchanged | PASS |
| ZH title meta present | PASS |
| EN title meta present (escaped separator) | PASS |
| ZH description present | PASS |
| EN description present | PASS |
| Same planned language-neutral slug | PASS |
| ZH URL directory path | PASS |
| EN URL directory path | PASS |
| Schema FAQ explicitly omitted | PASS |
| OG image deferred | PASS |
| Real publication time deferred | PASS |
| Sources preserved | PASS |
| Search volume not invented | PASS |
| Canonical per-language explicit | PASS |
| No separate new FAQ | PASS |
| Attribution non-fictitious | PASS |
| No hidden SEO keyword blocks | PASS |

**合计：18/18 PASS。**

## Meta 及源稿对照

| 字段 | 中文 | English |
| --- | --- | --- |
| SEO Title字符 | 37 Unicode字符 | 59字符 |
| Description字符 | 78 Unicode字符 | 156字符 |
| 可见H1 | 已批准原样，无SEO改写 | Approved original, unchanged |
| H2数量 | 7 | 7 |
| FAQPage | 无（源稿没有独立可见FAQ） | None |
| 对外禁止币种词在Meta/H1组合中 | 0 | 0 |
| Canonical | 自指中文规划路由 | Self-canonical English planned route |
| hreflang | 与英文双向互指 | Reciprocal with Chinese |
| Schema image | 待合法封面且实际路径确认 | Pending approved asset |
| publish/modify日期 | 实际首次发布/修改时再确定 | Not the research approval date |
| SEO指标 | 未做GSC、Search Volume、KD或CTR验证 | Unmeasured query demand |

## 网站工程依据与未完成的真实验证

- 官网代码入口：`xuejh9-png/yipex-website/src/pages.mjs` blob `b60b54686fbaccb75b680b0950074ba6f84dd118`；已确认 `blog` 分类与现有三条可参考文章路由，Cequire slug在开工时的页面注册数组里没有出现。
- 构建入口：`scripts/build.mjs`；已确认现有系统生成 canonical、hreflang、OG、JSON-LD、sitemap。**仅静态读代码，未运行构建。**
- 现有文章用 `BlogPosting` 时，源码使用 `schemaImage` 生成image URL。若未通过后续Visual Asset Gate，不可让工程产出无效`undefined`图片地址或套用无关图片。
- 目标路径两语言均只是**规划路径，不能当成已上线URL**，正式publish date尚未确定。
- 没有抓取登录态GSC/Search Console数据或完整地区SERP，关键词只是H1编辑研究假设，**不是已验证的搜索需求**。
- 外部来源Cequire/Zawya先前曾有直接访问404的审稿记录；正式上线前需真实可达性QA。本文仍保留原有旁证链接，不能绕开已批准脚注。
- Google权威依据：Article Schema https://developers.google.com/search/docs/appearance/structured-data/article ；多语言 https://developers.google.com/search/docs/specialty/international/localized-versions ；AI搜索 https://developers.google.com/search/docs/appearance/ai-features ；Title https://developers.google.com/search/docs/appearance/title-link ；Snippet https://developers.google.com/search/docs/appearance/snippet 。

## 风险与下一 Gate

**Stage 9静态文档准备：PASS。** 此结论只证明双语发布规格可供Stage 10使用；不代表获得索引、搜索排名、AI搜索引用或任何增长结果。

尚未执行：Visual Need & Routing、图片版权/质量审查、正式素材路径、Codex实现、真实桌面和移动端页面、源码构建、production deployment、Search Console/Bing验证。均保留 `NOT_STARTED / NOT_VERIFIED / NOT_DEPLOYED`。

**下一步按SOP仅进入 Stage 10：Visual Need & Routing Gate**，先决定是否需要图及其阅读目的，不因SEO添加装饰图。