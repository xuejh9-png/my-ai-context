# 中文 SEO / GEO 发布包（2026-11-11）

- 文章类型：洞察文章（Insights / blog）
- 中文源正文：`07_Approved_Article_ZH.md`（负责人已于 2026-11-11 明确批准）
- 对应英文：`08_Approved_Article_EN.md`
- 搜索需求级别：**H1 / 假设**。无 Search Console、真实 SERP 抽样、关键词量或 CRM H4/H5 证据，不得伪称已验证。

## 发行数据

| 项 | 锁定值 |
| --- | --- |
| H1 | AI 模型的地下代理生意，为什么开始使用稳定币？ |
| SEO title | AI 模型代理为何接受稳定币？从第三方代收到支付风险｜YiPex |
| Meta description | Chainalysis 调查 100 家 AI 模型代理，40 家接受以稳定币为主的加密支付。分析第三方托管代收、链上资金身份识别与实际支付成本。 |
| Path | `/zh/resources/blog/ai-model-proxy-stablecoin-payments/` |
| Slug | `ai-model-proxy-stablecoin-payments` |
| Category | `blog`（洞察文章） |
| Published / modified | 2026-11-11 / 2026-11-11（实际首次上线如跨日，应由工程层用真实时间校正） |
| Hero / OG image | `ai-model-proxy-stablecoin-payments/server-racks-hero.jpg`（见视觉资源清单；实施前需下载） |
| OG title | AI 模型代理为何接受稳定币？从第三方代收到支付风险 |
| OG description | 为什么有法币支付还要增加稳定币？从 Chainalysis 调查理解支付路径、第三方托管和业务身份核验。 |

## 搜索意图与查询假设

- 主要：资讯/机制解释。假设读者提问“AI 模型代理为什么使用稳定币”“AI API 代理稳定币支付”“第三方支付收款能否识别付款人”。
- 次要：稳定币第三方代收合规风险、链上交易与付款人身份识别。
- 不承诺“稳定币代理商数量快速增长”或“代理商付款必定是违规行为”。
- 不以虚构搜索量、难度、CTR 或 SERP 结构作为结论。

## 正文结构 / FAQ / Schema

- 维持批准的 7 个 H2，不为了塞关键词改变正文或添加大段 FAQ。
- 结构化数据：`BlogPosting`（是 `Article` 子类型）与 `BreadcrumbList`，依照现有站点实现；`author/publisher` 与站点统一，`datePublished/dateModified` 使用真实日期。
- **没有正文可见的 Q&A 型 FAQ，故不得额外输出 `FAQPage`**，也不生成内容与正文不一致的问答。
- 核心可引用事实：（1）100 家中的 40 家接受加密资产付款（非付款人占比）；（2）接受加密付款的商家中多数用托管型支付处理商；（3）链上转账不等于实名；（4）BIS 的样本与成本比较须标明不同渠道。
- 将引文 [1]–[3] 放在对应语句旁并保留文章底部“参考资料”，外链按 `rel=noopener noreferrer`。

## 内链 / 双语

- 中文路径：`/zh/resources/blog/ai-model-proxy-stablecoin-payments/`；英文对应 `/resources/blog/ai-model-proxy-stablecoin-payments/`；双方互设 `hreflang=zh-CN/en`。
- 中文 canonical 指向中文本页，英文 canonical 指向英文页；不要把中文 canonical 指向英文。
- CTA 复用既有 `/zh/contact/` 路由及现有 content-source 埋点链路，`content_slug` 等从现有代码构建，不由模型任意拼新字段。
- 如需推荐关联文章，优先选择官网已存在且经实测可点击的合规/风险/成本相关文章，不在锁定正文中强行加促销段。
- 全文对外只涉及 YiPex 可用的 USDC 咨询，不新增承诺、地区、时效或支持币种。

## 未验证

真实 Google/Bing SERP、点击数据、排名、线上 canonical/hreflang、实际资源目录链接与 sitemap 输出，均需构建/线上验证；本包不是搜索表现证明。