# 2026-11-16｜Circle CPN Stage 9 双语 SEO/GEO 与公开来源清洁交接

**任务**：负责人紧接 Stage 8 完成后明确“下一步”，依据 YiPex 内容 SOP V0.82 执行 Stage 9：ZH/EN 搜索表达与 SEO/GEO 发布准备。**不进入视觉制作、网站改动、部署或后台提交。**

**阶段状态**：`ZH_SOURCE_APPROVED / EN_LOCALIZED / BILINGUAL_CONTENT_QA_PASS / SEO_GEO_ZH_EN_PREPARED / PUBLIC_SOURCE_CLEANED / STATIC_QA_PASS_WITH_OPEN_ITEMS / VISUAL_NOT_STARTED / NOT_DEPLOYED`

## 1. 已完成

- 创建 [中文版 Stage9 SEO/GEO](../articles/2026-11-16-circle-cpn-last-mile/12_SEO_GEO_ZH.md)：中文用户意图、候选查询 H1/H2、独立 Title/H1/Description、可见 FAQ、Schema、内链、语言路由、CTA 与未验证边界。
- 创建 [英文版 Stage9 SEO/GEO](../articles/2026-11-16-circle-cpn-last-mile/13_SEO_GEO_EN.md)：独立英文关键词与自然用语、Title、145 字符 Meta、FAQ、Schema、内链、GEO 定义与技术规范，未机械翻译中文关键词。
- 创建 [中文公共清洁稿](../articles/2026-11-16-circle-cpn-last-mile/16_Public_Article_ZH_CLEAN.md) / [英文公共清洁稿](../articles/2026-11-16-circle-cpn-last-mile/17_Public_Article_EN_CLEAN.md)，去掉内部审批元信息与内部来源 [7] 的交接说明，改用官网已存在产品/指南页作 [7] 的公共来源；原作者批准的**正文六章逐字一致**。
- 创建 [Stage9 QA 与来源边界](../articles/2026-11-16-circle-cpn-last-mile/14_Stage9_Source_and_SEO_QA.md)，记载真实静态 QA、未取得的搜索数据、网站链接在线可达性待测及余下 Gate。
- 同步 [单篇 README](../articles/2026-11-16-circle-cpn-last-mile/README.md) 及 [总文章索引](../articles/README.md)。

## 2. 源头与工程上下文

- 冻结中英稿依次为 `08_Approved_Article_ZH.md`（Blob `3a5226cddbb906e859c562d840bd25452ab5d9fe`）与 `09_Approved_Article_EN.md`（Blob `97efcf16ae960420af7c2197a88b30058173049b`）。
- 已读取当前 `yipex-website/src/pages.mjs`、`scripts/build.mjs`、`src/content/resources.mjs` 和已有产品、Solutions、Insights 文章定义；采用既有 **EN 根、ZH /zh/** 方案，文章路径保持同 slug，类别为 blog。
- Google 官方 2026 规则确认 **FAQ rich results 于 5 月停用**，不应使用 FAQPage 做展示承诺；官网现有构建器 `p.faq` 会默认生成 FAQPage，新文章必须设置 `schemaFAQ:false`。可见 FAQ 仍有实际阅读价值。
- Google 官方还确认 AI Overviews/AI Mode 不需要特殊的 AI-only schema/llms.txt；正常可抓取正文、来源、内链及结构化数据一致性是基本条件。
- 目前无该选题真实 GSC/SEO Tool/CRM Query 数据；H1/H2 证据等级已分别记录，不虚构流量。

## 3. 发布候选与技术规定

- 共享 slug：`circle-cpn-58b-cross-border-payments-last-mile`
- 英文：`/resources/blog/circle-cpn-58b-cross-border-payments-last-mile/`
- 中文：`/zh/resources/blog/circle-cpn-58b-cross-border-payments-last-mile/`
- 语言各自 **self-canonical**、双向 `en` 与 `zh-CN` `hreflang`、`x-default` 沿用英文、sitemap 双语一致，`BlogPosting` + `BreadcrumbList`。
- SEO title 和 meta 独立于冻结原 H1；不把“580 亿年化”写成累计真实付款或 Circle 收入；不承诺与 Circle 合作、不加入未证实的 YiPex 国家/币种/通道/时效能力。
- OG/hero 图片 **尚未选择或获准**；`schemaImage`、OG image file path 必须待下一视觉 Gate 才能赋值。
- 官网站内路由在代码仓库可证，但在线 URL 读取曾遇 cache miss/unexpected status/inaccessible：**线上可达性未验收**。

## 4. 远端提交 / 证据

| 改动 | commit SHA | blob SHA |
| --- | --- | --- |
| 中文 SEO/GEO | `04cabbca92c536dff99e3b9e6d0b53f5c6ecce0b` | `00e781c0fe6ae933b497db9f0e003c546a37bec1` |
| 英文 SEO/GEO 初版 + 两轮 Meta 精简 | 当前最终 commit `be4edbfb682de6882868144c7ff5d3286f9a1df0` | 最终 `731ecb56fc543711ed316bcebe77955ee74b8ed9` |
| 中文公开清洁稿 | `e1cfbf3466d445dfe68f3dc77dad799cd8090932` | `c858ec467f34c7668d20c641d6a626688013b8dd` |
| 英文公开清洁稿 | `e2e0807b60acc9c540a184e55e8c709d94f9b027` | `a140a2614cee20a965289548ad2608914db9d056` |
| Stage9 QA | `5abcdaca09678e69bef8963021337a70cf52cbdd` | `7932719b67d34e4dde7a4d450f5e78911ffea288` |
| 单篇 README | `ce581d17430e136179656b2339d0bf65698d044a` | `f6a00ad8791c0f89dd1bc2f19185a9d212a17e90` |
| 总索引 | `b994b2a0f593c1e2fc6349865d8250dd0ff536d8` | `7ada48d28db8097e7f695da215446a9bf745eb50` |

**已验证**：GitHub 远端回读、ZH/EN 冻结正文 vs 清洁正文逐字比对（7296 / 24001 字符主干分别完全一致）、六个 H2 + [1]–[7]、禁用资产词 0 命中、公开清洁稿无内部注释、FAQPage 禁用配置存在、同 slug 双语规范 URL 存在。

**未验证**：在线 HTTP/真实 SEO SERP 排名/关键词工具指标、S3 构建、Schema 渲染、Chrome 浏览器、移动端 360/375/390/414、图片版权、CTA 到 CRM、GSC 和索引。没有改动官网代码和生产内容。

## 5. 下一步

**Stage 10 Visual Need & Routing**：明确图片真正的阅读任务，再先搜索可授权的真实商务素材或按需规划低复杂度支付机制图；含文字的图需确定独立 ZH/EN 与移动端规则。经视觉 Gate 通过后再走 Codex Implementation；不得因为本阶段“SEO 文档完成”就跳过视觉与 QA。

没有生产部署，本轮无需生产回滚；如需撤销仅通过普通 Git revert 反向恢复相关文本提交，不强推。
