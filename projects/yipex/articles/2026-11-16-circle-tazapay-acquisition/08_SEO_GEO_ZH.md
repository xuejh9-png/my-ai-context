# Stage 9｜中文 SEO / GEO 发布包（仅元数据与实现规则）

> 基于已批准的 `05_Approved_Article_ZH.md`，事实截点 2026-11-16。**不新增或改写正文**。SEO 字段属于提案与发布准备；后续实际地址以现有官网构建器的文章路由逻辑为准。

## 1. Intent 与研究证据

- **主要读者**：跨境支付 PSP、金融科技企业与机构、出海企业的支付/财务负责人，以及研究稳定币支付基础设施的行业读者。
- **搜索意图**：事件研究 + 商业解释（Information / Analysis）为主；在第六章衔接 YiPex 的企业付款解决方案（Consideration）而非直接成交页。
- **主查询方向**：`Circle 拟收购 Tazapay`、`Circle Tazapay 4 亿美元`。
- **长尾查询候选**：`Tazapay 本地付款网络`、`CPN 稳定币跨境支付 最后一公里`、`稳定币结算和法币到账有什么区别`。
- **证据等级**：这些是根据公开搜索结果标题/页面主题提出的 **H2 SERP 主题匹配**，不是经过关键词工具量化的搜索需求。没有 Search Console、搜索量、KD、CPC 或真实客户提问的证据，不得标 H3/H4/H5，也不声称高流量。
- **SERP 参考**：Circle 2026-09-08 公告 https://investor.circle.com/news/news-details/2026/Circle-Expands-Global-Payments-Infrastructure-with-Agreement-to-Acquire-Singapore-Based-Cross-Border-Payments-Platform-Tazapay/ ; 移动支付网 2026-09-09 https://m.mpaypass.com.cn/news/202609/09091311.html ; Stripe 中文稳定币跨境支付科普 https://stripe.com/cn/resources/more/stablecoin-cross-border-payments （仅证明相关搜索结果存在，不证明具体词量）。

## 2. 中文搜索字段

- **H1（正文保持原样）**：Circle 拟收购 Tazapay：稳定币支付的下一场竞争，不只在链上
- **HTML Title 建议**：Circle 拟收购 Tazapay：4亿美元背后的稳定币支付竞争 | YiPex
- **Meta Description 建议**：Circle 拟以约4亿美元股票对价收购 Tazapay。本文解读其本地付款网络、CPN 年化支付规模，以及稳定币如何连接真实的企业跨境付款。交易仍待监管批准。
- **Article 摘要（列表卡可用）**：从 Circle 拟收购 Tazapay 的交易结构出发，分析本地支付网络、支付执行能力与稳定币结算之间的关系。
- **类型**：行业洞察 / Industry Insights。不得硬套产品指南分类而产生与读者意图不符的标签。
- **URL slug（建议，不是已存在路由）**：`circle-tazapay-acquisition-local-payouts`。沿用当前站点的文章类别路径及语言路由；不得新造平行路由。
- **DatePublished**：以真实上线日期为准，不用草稿创建日伪造已发布；**DateModified** 以真实修改时间为准。
- **主要实体**：Circle Internet Group、Tazapay、Circle Payments Network（CPN）、USDC、YiPex、SEC Form 8-K、Visa、Thunes、Coinbase、Stripe。
- **核心事实锚**：2026-09-04 签署、09-08 宣布、2027 预计交割、约4亿美元股票对价；Tazapay 三项业务数据截至 2026-07-31；CPN 230/413/580 亿美元为不同日期年化运行规模快照。不得由 SEO 文案制造“已收购”“营收 250 亿美元”等错误。

## 3. Heading / FAQ / GEO

- 正文六个 H2 与十五个 H3 全部来自已批准中文稿，保持原序列。
- 使用 `Article` / `BlogPosting` 结构化数据，设置真实作者组织、发布时间、正文主标题、语言和有来源的封面图。
- **本稿未批准独立 FAQ 问答。** 不得为了 FAQ Rich Results 从正文推演新问答并自行作为批准正文插入。当前不输出 `FAQPage` schema；若后续用户明确批准增补 FAQ，再使用站内既有折叠组件，保证可见问答与 schema 一致。
- 便于 GEO 引用的关键段落：第一章三期 CP N 年化数字口径与时间；第三章的链上确认 vs 最终到账；第五章的并购推断与限制。保留段落上下文与 [1]–[8] 引用。
- 正文中已有的比较、假设与评价维度是机制分析，不能写成 YiPex CRM 验证的客户事实。

## 4. 内链、CTA、技术 QA

- **主要 CTA**：`预约沟通 / 获取支付方案`，承接站内现有 `/zh/contact/`；保留 `source_type=blog`、`source_slug` 等来源字段，严格复用 `articleLeadCta`，不改后端字段或 `leadEndpoint`。
- **候选内部链接**：`/zh/solutions/import-export/`、`/zh/resources/faq/`、对应已发布的稳定币收兑付指南。**但公开检索结果中旧页面仍含被 D-074 禁止的币种信息**，因此须先实测目标页面和当前构建产物；不通过则不加这些内链，保留联系页即可。
- URL、canonical、hreflang zh-CN/en 的对应关系必须由官网真实路由生成，不硬编码错误目标；英文页不能 canonical 到中文页。
- 检查双语 H1、Meta、OG、结构化数据、日期、内链，避免“Circle 已收购完成”“YiPex 与 Circle 合作”等误导。
- 发布前必须对最终公开构建扫描 D-074 禁用项。静态 Markdown 的零命中不等于网站最终 HTML 通过。
- 来源文本和引用链接应可见且有 `rel=noopener noreferrer`（如新标签页）或遵守当前站点的外链安全策略。

**状态**：SEO/GEO 中文候选已准备，真正网页 QA / 发布未执行。
