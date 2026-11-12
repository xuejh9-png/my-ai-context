# Stage 9 QA｜德意志银行数字资产托管双语 SEO/GEO 审查

> 日期：2026-11-12
> 审查对象：08_SEO_GEO_ZH.md / 09_SEO_GEO_EN.md
> 状态：SEO_GEO_PACK_QA_PASSED / NOT_IMPLEMENTED / NOT_DEPLOYED

## 1. 完成了什么

- 读取已批准中文 01_Approved_Article_ZH.md 和已通过双语内容 QA 的英文 02_Article_EN_V1_LOCALIZED.md，没有编辑正文或历史审稿记录。
- 按两种语言分别建立查询意图、SEO Title、Meta、OG、GEO 答案定位、行业信息源、术语/业务边界、内链候选和 SEO 工程验收规则。
- 对实际被检索的 Google Search Central 文档进行规则校正。**2026-05-07 FAQ 富媒体结果已停止展示、2026-06 相关文档已移除**，不能再依赖旧“仅权威政府及医疗网站可展示 FAQ 富媒体”说法。
- 不创建网页代码、结构化数据实体、网页地址、视觉图片；建议 URL 必须在工程端验证后才能当实际页面使用。
- 只覆盖专业研究与发布配置准备，不批准 YiPex 任何新的资金安全、托管、银行合作、币种/地区或牌照 Claim。

## 2. 真实静态验证

| 检查 | 实际结果 | 状态 |
| --- | --- | --- |
| 中文 SEO 建议 H1 = 中文已批准标题 | 字符串精确一致 | PASS |
| 英文 SEO 建议 H1 = 英文已验收标题 | 字符串精确一致 | PASS |
| 中文 6 个 H2 保留 | 6/6 均与批准稿完全一致 | PASS |
| 英文 6 个 H2 保留 | 6/6 均与英文正式本地化一致 | PASS |
| 建议 slug 在两个文件一致 | deutsche-bank-digital-asset-custody-stablecoin | PASS |
| 源文章 5 条编号来源 | 中文及英文来源 URL 逐号一致 | PASS |
| 元数据禁用公开术语（USDT、Tether、泰达、CNY、HKD） | 两种 Title 和 Meta 0 命中（审稿自检清单中列明禁用词不视为对外网页内容） | PASS |
| 真实发布时间与新闻日期分开 | ZH、EN 配置均明确不可混同 | PASS |
| 未批准的 FAQ 不被写入正文 | ZH、EN 仅有搜索问题与批准段落映射 | PASS |
| FAQ 富媒体规则更新 | 两份文件均注明 2026-05/06 的退役事实 | PASS |
| 不会误报部署 | 两份文件均为 NOT_IMPLEMENTED / NOT_DEPLOYED | PASS |

文本检查通过不等于网站已经上线，不等于 Google 已索引或内容已获 AI Search 引用。

**静态格式测量**：ZH Title 31 字符、ZH Meta 65 字符、EN Title 56 字符；EN Meta 初版 171 字符，出于片段可读性调整到 **145 字符**，没有改变事实范围。Google 对 Title/Meta 无固定字符上限，长度只是编辑检查，不是排名保证。

## 3. 来源与新规审查

- Google Article 结构化数据可以帮助理解文章实体、标题和日期，但不能保证富媒体结果。作者、发布日期、图片和真实 URL 只能来自实际页面事实。
- Google hreflang：中英文版需各自自指、互指，并保留各自 canonical；二者不能只 canonical 至英文。
- Google Title/Meta：独特、准确、与可见正文同语言；搜索结果标题/摘要可能由系统另行选择。
- Google 2026 AI Search 指导：抓取/索引基础、真正有价值的独立分析与可核对来源优先，不要求不必要的 llms.txt、“AI 切块”或欺骗性引文。
- Google 官方 2026 年五月/六月更改：停止 FAQ 富媒体结果功能。两份方案已按照新规则，而不是历史 SOP 的旧版本写入。

参考：
https://developers.google.com/search/docs/appearance/structured-data/article
https://developers.google.com/search/docs/specialty/international/localized-versions
https://developers.google.com/search/docs/appearance/title-link
https://developers.google.com/search/docs/appearance/snippet
https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
https://developers.google.com/search/updates#removing-faq-rich-result

## 4. 未完成 / 未验证

- **未执行工程**：未改动 yipex-website 正式源码，未新增实际页面，未注册 slug，未插入 Article/BreadcrumbList JSON-LD、hreflang、OG 或 sitemap。
- **未执行预览**：未跑构建、浏览器/移动端、真实响应 200、链接、SEO 标签或 Rich Results Test。
- **未执行 SEO 数据验收**：没有连接 Search Console 查询、搜索量、排名或流量归因数据，不能报告真实曝光或获客效果。
- **未选择封面**：素材和授权仍待 Stage 10 Visual。
- **外部事实未解决**：具体付费客户数、托管规模、合约法律权利、亚洲真实监管准入；这些不应由 SEO 提案补造。
- **正式上线**：NOT_DEPLOYED；无需生产回滚。

## 5. 下一阶段

按现行 YiPex 内容 SOP：Visual Need & Routing → 真实素材检索、版权与 VI 适配 → 英中资产对齐 → 工程实施 / 浏览器 QA / 发布审批。视觉不能暗示 Deutsche Bank 与 YiPex 有合作，也不能使用未经许可的银行 Logo 或官方营销素材。

**Gate 判定**：Stage 9 编辑准备 PASS；工程部署 NOT VERIFIED。
