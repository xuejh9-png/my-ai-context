# Circle CPN｜Stage 9 SEO/GEO、公共来源与静态 QA

**日期**：2026-11-16  
**阶段结果**：`SEO_GEO_ZH_EN_PREPARED / PUBLIC_SOURCE_CLEANED / SOURCE_BODY_PARITY_PASS / STATIC_QA_PASS_WITH_OPEN_ITEMS / VISUAL_NOT_STARTED / NOT_DEPLOYED`。

## 1. 已完成产物

- [12_SEO_GEO_ZH.md](12_SEO_GEO_ZH.md)：中文受众/意图、候选 Query 与 H1/H2 证据级别、Title/H1、Description、FAQ、站内链接、CTA、canonical/hreflang/BlogPosting/GEO。
- [13_SEO_GEO_EN.md](13_SEO_GEO_EN.md)：独立英文 Query Research、专业英文 SEO metadata、可见 FAQ、Schema 与链接，不将中文词机械翻译。
- [16_Public_Article_ZH_CLEAN.md](16_Public_Article_ZH_CLEAN.md)：去掉内部编辑状态、内部 Deck 的 [7] 说明与未引用的 TechFlow 选题线索；[7] 换成现有 YiPex 官网公开产品和指南链接，非新产品声明。
- [17_Public_Article_EN_CLEAN.md](17_Public_Article_EN_CLEAN.md)：同上，保持完整英文专业本地化正文不变。
- [08 中文批准源](08_Approved_Article_ZH.md) 与 [09 英文完整稿](09_Approved_Article_EN.md) **不修改**。

## 2. GitHub 远端文件回读与静态测试

在此阶段写入 GitHub 后重新通过连接器读取以上六份文档，比较批准源与公开清洁版中六个主体章节（从导语首句至「参考来源」前的分隔线）：

| 检查 | 结果 | 证据 |
| --- | --- | --- |
| 中文正文主干与批准稿逐字一致 | **PASS** | 7296 字符对比完全一致 |
| 英文正文主干与批准稿逐字一致 | **PASS** | 24001 字符对比完全一致 |
| 六章结构：中文 / 英文 | **PASS** | 各 6 个独立正文 H2 |
| 引用编号 [1]–[7] 保留 | **PASS** | 两语正文均存在 |
| 公开清洁文本内部来源/任务状态标签 | **PASS** | 未发现 `my-ai-context`、`TechFlow` 选题交接、内部审批句或私有源说明 |
| 官网禁止资产/品牌词检查 | **PASS** | 公开双语文本正则扫描 0 命中 |
| ZH/EN 预定完整规范 URL | **PASS（配置存在）** | SEO 文档均指定同一 slug 的不同语言路径；**未验证线上可用** |
| 2026 FAQ Schema 现行规则 | **PASS（配置存在）** | 两语文档均明确 `schemaFAQ:false`，不以已弃用的 `FAQPage` 换取 Google 富结果 |
| 当前上线状态 | **NOT_DEPLOYED** | 未修改 `yipex-website` 或任何生产部署 |
| 真实浏览器、固定宽度 mobile QA | **NOT_RUN** | 无实现网页供测试 |

本次只执行了**静态文本、引用编号、禁用词、英文/中文正文内容奇偶性和配置完整性**检查。没有运行 Node 构建、Google Rich Results Test、Search Console URL Inspection、浏览器验收或 SEO Tool API。

## 3. 搜索研究证据的透明度

**直接取得的外部信息：**
- Circle 2026 Q3 财报、投资者材料与机构支付相关索引内容足以作为行业主题和已披露实体的证据。
- BIS WP 1385 作为资金流、汇款成本与资本管制机制的文章内容证据。
- Google 2026 SEO 文档确认 2026-05-07 FAQ 富结果停止出现、2026-06 删除 FAQ 说明文档；保留可见 FAQ 不是为了获得已下线的富结果。
- Google Search Central AI Features：没有额外独立的 GEO Schema、`llms.txt` 或“保证进入 AI Overview”的配置要求。实际可索引性、可见正文、页面结构和清晰来源更重要。
- `yipex-website` 当前 `src/pages.mjs` 与 `scripts/build.mjs` 支持英文根、中文 `/zh/`、双语 alternate、self-canonical、`BlogPosting` 和 `BreadcrumbList`。新增配置应沿用，不重新搭架构。

**不能宣称的搜索证据：**
- 目前无原始 GSC 本篇 Search Query、竞争 SERP 排名、Autocomplete/PAA 原样采集、SEO Tool 月搜量/CPC/KD、CRM 真正客户提问或有效线索归因。
- 中文/英文建议关键词的具体写法主要仍是 **H1 编辑假设**；部分相关行业主题和官方页面具有 H2 SERP 主题证据，不能据此替换为“H3 工具验证”。
- 不预测该篇自然搜索流量、AI Overview 引用次数和转化成果。

外部官方依据：
- https://developers.google.com/search/updates#removing-faq-rich-result
- https://developers.google.com/search/docs/appearance/ai-features
- https://developers.google.com/search/docs/appearance/structured-data/article
- https://developers.google.com/search/docs/specialty/international/localized-versions

## 4. 网站现有架构核验与兼容性

实际读取：`yipex-website/src/pages.mjs`、`src/content/resources.mjs`、`src/content/stablecoin-supply-contraction-business-payments-article.mjs`、`src/content/solutions.mjs`、`scripts/build.mjs`。

- 新稿归入 `category: 'blog'`，共享 slug `circle-cpn-58b-cross-border-payments-last-mile`。
- 预定 EN：`/resources/blog/circle-cpn-58b-cross-border-payments-last-mile/`，ZH：`/zh/resources/blog/circle-cpn-58b-cross-border-payments-last-mile/`。
- 已确认存在的产品/解决方案路由可作为语义上合理的内部链接，需在 Stage 12 之后逐条真实 HTTP 与语言 QA。
- **本轮尝试公开读取线上产品/指南链接失败**（网页获取工具返回 cache miss / unexpected status / inaccessible）。这些结果不能证明页面真实不存在，也不能将其标为线上已通；发布前必须用实际可用的 HTTP 或浏览器测试确认。不能把 repo 路由存在冒充线上 200。
- 新稿应显式 `schemaFAQ:false`：当前构建代码有在 `p.faq` 存在时自动添加 FAQPage 的行为，若不关闭就会生成对 Google 已失效且没有需求的 Schema。
- `schemaImage` / Hero / OG 图须等 Stage 10–11 的真实 asset manifest 后填入，不能用虚构图片 URL 或沿用其他文章未授权素材。
- 双语文档对同一产品名词、实体和责任分工保持对应，不把 YiPex 描述为 Circle 的已确认合作方。

## 5. 剩余风险与下一 Gate

**Stage 9 文档层已完成**；网站层尚未执行：

1. **Stage 10 Visual Need & Routing**：先判断信息图 / Hero 是否真正有阅读作用；涉及真实商务素材先搜索来源和许可，不在此阶段擅自生成封面或承诺图片可用。
2. Stage 11 Approved Visual QA：如需信息图，必须提供 ZH / EN 双语版本与 mobile reflow 方案；Hero/OG 有真实文件与使用权依据。
3. Stage 12 Codex Implementation：输入为批准中英正文、Stage 9 SEO/GEO、批准视觉、现有网站组件。Codex 不翻译、不重写正文或猜测图片。
4. **后续真实 QA**：Node 构建和静态测试；语言首页/各文章链接；canonical/hreflang/sitemap/schema；桌面和 ZH/EN 360、375、390、414 px 浏览器 QA；CTA→联系页→实际表单数据链路；线上真实发布日期、文章状态和来源链接。
5. 发布前复核 2026-11-16 后的 Circle/Tazapay 最新收购状态和披露变动，不允许默认过时稿依然实时准确。

**明确没有做**：`yipex-website` 修改、视觉资产、图片版权核验、SEO 工具实测、发布、IndexNow/GSC 提交、CRM 变更。此文件不构成发布批准。
