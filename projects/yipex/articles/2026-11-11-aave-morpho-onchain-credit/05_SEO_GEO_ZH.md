# Stage 9 — ZH SEO/GEO 发布准备｜链上信贷 / 银行授信

**状态**：CONTENT_FROZEN / SEO_PROPOSAL_READY / NOT_IMPLEMENTED / NOT_DEPLOYED  
**文章事实源**：`yipex-website/docs/editorial/2026-11-11-aave-morpho-onchain-credit.zh.md`（用户批准的中文 V1.1）。  
**日期**：2026-11-11。

## 商业目标与搜索意图

- 目标人群：B2B 稳定币支付机构、Fintech 创业公司、支付产品负责人、Treasury/CFO、机构金融研究人员。
- 目标业务问题：如何区分链上借款、承诺授信、备付金与结算融资，评估资金可得性及风险责任。
- 获客阶段：Awareness → Interest；不是 YiPex 贷款产品页，不将贷款咨询作为合格 Lead。
- 搜索意图：以信息型、机制比较型为主；主观内容关键词并非自动等于真实搜索量。
- 主关键词候选（H1 假设）：“链上信贷 银行授信 区别”；“Aave Morpho 固定利率借贷”；“稳定币支付 营运资金 融资”。
- 补充问题（H1/H2）：Aave V4 credit line 与银行授信一样吗？Morpho 固定利率如何定价？企业稳定币支付为什么需要备付资金？支付机构周末结算资金从哪里来？
- 已见公开结果：Visa 的稳定币卡结算融资公开案例与 Morpho 的固定期限产品公告说明主题存在公开资料和专业讨论，并**不等于已有搜索量、Autocomplete 或 PAA 证据**。参考：
  - https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-onchain-lending-creditcoop.html
  - https://www.visa.com/en-us/thought-leadership/innovation/onchain-settlement-financing
  - https://morpho.org/blog/now-live-morpho-midnight
  - https://www.techflowpost.com/article/35287
- 数据缺口：没有 Google Search Console impressions/clicks、准确地区/语言下的月搜索量、CPC/KD；禁止将候选词写成已验证获客词。

## 中文 SEO 元数据

- **Title tag（拟用）**：`Aave与Morpho：链上信贷距离银行授信还差什么？｜YiPex`
- **H1（已批准，不可自改）**：`从Aave到Morpho，链上信贷正在补上传统银行的哪块拼图？`
- **Meta Description（拟用）**：`链上能借到资金，为什么还不等于银行承诺授信？从Aave V4、Morpho Midnight到Visa结算融资案例，分析固定利率、提款承诺、流动性和信用风险的区别。`
- **SEO slug（建议，待检查冲突）**：`aave-morpho-onchain-credit-committed-liquidity`
- **预期路由（建议，未注册）**：`/zh/resources/blog/aave-morpho-onchain-credit-committed-liquidity/`
- **Canonical（若路由确认）**：`https://yipex.tech/zh/resources/blog/aave-morpho-onchain-credit-committed-liquidity/`
- **Alternates（若路由确认）**：`zh-CN` → 上述中文版；`en`、`x-default` → `https://yipex.tech/resources/blog/aave-morpho-onchain-credit-committed-liquidity/`。
- **文章类型**：行业机制洞察 / institutional thought leadership；`BlogPosting` + `BreadcrumbList`，**不自动生成 FAQPage**。
- **OG 标题**：`链上借贷越来越成熟，为什么企业还需要银行授信？`
- **OG 摘要**：`Aave、Morpho 与真实支付融资案例揭示了市场流动性和企业资金保障之间的差别。`
- **图片**：共享无字封面，源文件和裁切尚需 Visual QA；不填造图片 URL。

## GEO 可引用性

- 首页首段直接回答：稳定币结算提速不等于企业获得可用的营运资金额度。
- 独立可引用定义：Aave V4 Spoke credit line 是协议内部的额度限制；不是面对公司的合同授信。
- 核心事实对应官方引用：Liquidity/MUFG [1]、Aave [2][3][8]、Morpho [4][9]、BIS [5]、Visa [6][10]、Galaxy [7]。
- 重要反例：巴塞尔 LCR 的 10% 不意味着银行冻结等额现金；Morpho 初始上线范围不能当作截至11月的全面能力；三类市场数据不同口径不可计算市占率。
- FAQ 意图可在元描述、页内 H2 或站内相关页面承接；本次正文没有批准可见 FAQ，因此不做 FAQPage schema。
- 内链候选：现有 USDC 收付款方案/企业支付产品页；必须在工程阶段确认真实现行 URL、同语言目标、语义匹配，不得杜撰链接。
- CTA：沿用批准文章原文“适用法域内 USDC 收付款”“业务审核和通道确认”，不改成“申请贷款/授信”。

## 工程与 QA 约束

- 不能改变 Approved ZH Article 的主张、数字、引用、CTA。
- 先核对现有 `src/pages.mjs`、`resources/blog` 路由及 sitemap 生成约定；路由仅为建议值。
- 进行 Title/Meta 长度、链接、canonical/hreflang、Schema 与可见正文一致性检查；最终浏览器在 1440、360、375、390、414px 下检查目录、分享图、CTA 和长标题。
- 表单及来源上下文随实际现行入口，不替换既有 lead API 契约。
- 当前阶段未跑任何构建、预览或线上部署测试。
