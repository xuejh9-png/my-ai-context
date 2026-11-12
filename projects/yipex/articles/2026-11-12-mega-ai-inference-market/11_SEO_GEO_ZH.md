# Stage 9｜中文 SEO/GEO 发布准备｜MEGA AI 推理容量交易

> **状态**：`ZH_SOURCE_APPROVED / BILINGUAL_CONTENT_QA_PASSED / SEO_GEO_ZH_PREPARED / NOT_IMPLEMENTED / NOT_DEPLOYED`。
>
> 依据：冻结中文源 `06_Article_ZH_V1.1_REVIEW_RESOLVED.md`（blob `b7133fa15c2e42429916c89a0bda58d7f8cf04ca`）；英文源 `09_Article_EN_V1_LOCALIZED.md`；双语 QA `10_Bilingual_Content_QA_and_Glossary.md`。截至 2026-11-12。**此文件是待工程执行的元数据方案，不能修改已批准正文**。

## 一、搜索意图与选题价值

- **唯一核心意图**：信息型／商业机制解释型，回答“MEGA 新推理市场是什么，为什么要预订、转让未来的 AI 推理容量？这种交易能否成立？”。
- **目标人群**：关注 AI API、模型服务商、Web3 基础设施及新型算力市场的科技行业读者，尤其采购负责人、推理供应商、AI 产品经营者。**不是** YiPex 稳定币支付有效 Lead 的直接转化页。
- **内容定位**：对 MegaETH Foundation 更名、3,000 万美元新产品承诺的新闻回应，再讨论按需调用 / 预留吞吐量 / 可转让远期合同的**不同证据级别**。
- **差异化可引用观点**：“AI 推理服务的预留需求已有商业案例，但预留权可二级交易不等于已形成有流动性的市场”；“权益记录可信，不等于链下服务履约自动可信”。
- **公开搜索核查（2026-11-12，非准确排名审计）**：用一般网页搜索可找到 TechFlow 的 MEGA 中文报道及多站转载，也可找到 The Block 的团队采访；主题存在公开新闻竞争。**没有**获取按地区和时间筛选的 Google Search Console impressions、月搜索量、CPC、KD、真实 Autocomplete/PAA、可归因转化，不能称所列候选关键词“高热度”或“已验证需求”。[R1][R2]
- **选择理由**：短期热点词可能较窄；解释型长尾更有文章独特价值。此篇将作为专业内容资产，**不用点击量代替有效线索或收入**。

## 二、候选关键词（假设，不是实测搜索量）

| 角色 | 中文候选查询 | 搜索者的实际问题 | 文章承接位置 |
| --- | --- | --- | --- |
| 新闻核心 | MEGA AI 推理市场 | MEGA 宣布了什么 | 开篇 + 第一节 |
| 新闻关联 | MegaETH 3000万美元 AI 推理 | 资金承诺性质、时间 | 开篇 + 第一节 |
| 核心机制 | AI 推理容量预订 | 提前预留的对象是什么 | 第二节 |
| 核心差异 | AI 算力转手交易 / 远期推理合约 | 未使用的合同权益能否转让 | 第二、四节 |
| 验证 / 可行性 | AI 推理服务履约验证 | 交易怎样保证实际交付 | 第四节 |
| 需求比较 | AWS 预置吞吐量 / AI 算力预留 | 已有商业采购方式 | 第三节 |
| 支撑语义 | 模型指纹、推理成本、AI 算力流动性 | 模型替换、价格、买卖双方问题 | 第四、五节 |

不要把“MEGA 币价”“购买 MEGA 代币”“GPU 挖矿收益”“链上 TVL 暴跌”作为目标关键词：它们不符合已批准文章目标与证据范围，也不应在 Title/Meta 承诺交易已经开放。

## 三、页面元数据（建议值，不代表正式上线）

- **锁定中文 H1（不得修改）**：`AI 算力也能提前预订、转手交易？MEGA 想做一门新生意`
- **建议 HTML Title**：`MEGA AI推理市场：算力预订与转手交易难在哪？｜YiPex`
- **建议 Meta Description**：`MEGA宣布投入3000万美元开发新产品，计划推出AI推理市场。AI推理容量可以提前预留，未来使用权还能转让吗？对比AWS与OpenRouter，分析实际需求、履约验证和二级市场流动性。`
- **建议 OG Title**：`MEGA想把未来AI算力变成可交易的商品，难点在哪？`
- **建议 OG Description**：`提前预订已有商业案例，可转让的推理容量市场仍待验证。从真实采购需求到模型履约与流动性，拆解MEGA的下一门生意。`
- **站点作者署名**：复用现有站点可见的 YiPex 署名，不凭空制造个人专家作者或官方 MEGA 背书。
- **栏目**：`resources/blog`（洞察文章 / Insights），不是支付方案页、案例页，也不是项目官方公告。
- **共享 slug（待工程验证）**：`mega-ai-inference-capacity-market`。
- **拟议 ZH 路由**：`/zh/resources/blog/mega-ai-inference-capacity-market/`。
- **拟议自指 Canonical**：`https://yipex.tech/zh/resources/blog/mega-ai-inference-capacity-market/`。
- **拟议 hreflang**：`zh-CN` → 上述中文网址；`en` 与 `x-default` → `https://yipex.tech/resources/blog/mega-ai-inference-capacity-market/`。中英 reciprocal + self-canonical；具体发布时先确认页面构建和可抓取性。
- **OG image**：**待 Visual Gate**。不得在目前的 schema、OG 中使用虚构素材路径；允许沿用站点已批准的默认图（如现行规则支持），但不能假称已选定本文封面。
- **时间属性**：`datePublished` 只用实际正式发布日，`dateModified` 只用真实内容更新日；**文章研究截止日期 2026-11-12 不等于发布日期**。

## 四、H2/H3 与正文锁定结构

SEO 不改变内容源 H1/H2/H3；当前中文 H2 的顺序与层级：

1. 一、从追求最快的链，到寻找有人愿意购买的服务
2. 二、今天买算力，明天不用了，还能卖给别人？
3. 三、提前锁定推理容量，企业真的有需求吗？
4. 四、把推理能力变成交易市场，为什么这么难？
   - 第一关：模型和价格变化得太快，谁愿意锁定未来？
   - 第二关：链上能记账，却不能自动证明 AI 服务真正交付
   - 第三关：能够转手，不代表真的卖得出去
5. 五、这门新生意的竞争对手，可能不是另一条区块链
6. 结语：卖的可能不是更便宜的算力，而是可兑现的确定性

参考资料是来源区，不应为 SEO 把它伪装成额外的核心论证章节。**不要为“关键词密度”重写已批准正文、硬加“算力期货”、扩写新的商业事实。** 当前页面模板若在渲染中需要给来源区设置语义标题，可以使用来源容器而不改变正文文本。

## 五、FAQ 意图候选（编辑研究，不是已批准可见正文）

**当前确定：不新增可见 FAQ；不输出 `FAQPage` schema。** 已批准中文 V1.1 没有单列问答条目。本节只记录读者可能提出的问题及原文证据映射；如果后续要上 FAQ，须先明确批准展示内容并让问答文本与结构化数据完全一致。Google 对普通网站的 FAQ rich result 已大幅限制，不应把 FAQ Schema 当作流量捷径。[G2]

| 潜在问题 | 文章已提供的答案边界 | 章节 |
| --- | --- | --- |
| MEGA 的 AI 推理市场已经上线了吗？ | 截至 2026-11-12，计划 12 月推出；合同交易仍是设想 | 开篇、第一节 |
| 什么是可以转让的 AI 推理容量？ | 指未来时间窗口内可获得服务的合同权益，不是已经消耗的 Token，也不等于 GPU 小时 | 第二节 |
| AWS 的预留吞吐量能在二级市场出售吗？ | AWS 文档证明已有预置吞吐量产品，**不能据此证明**可以自由转售；不要断言绝对禁止 | 第二、三节 |
| 为什么链上交易不能直接证明 AI 推理履约？ | 链上可登记权利，但模型真实性、响应、延迟与争议仍依赖链下验证 | 第四节 |

## 六、Schema 建议（实现前置条件）

- **首选**：`BlogPosting`（或符合站点当前 article 模板的 `Article`）+ `BreadcrumbList`（**仅在页面实际显示面包屑且顺序一致时**）。Google 的 Article 结构化数据可标识文章标题、作者、日期和真实图片，但不会保证搜索展示。[G1]
- Article：`headline` 使用网页可见 H1（不以 SEO Title 代替）；`inLanguage: zh-CN`；`mainEntityOfPage/@id` 对应 ZH canonical；`author` / `publisher` 与页面公开署名一致；发布后补真实 `datePublished` / `dateModified`，图片在授权且可访问后再填。
- Breadcrumb 如存在：`首页 / 资源中心 / 洞察文章 / 本文`，对应已实现的同语言真实 URL，绝不混到英文站。
- **不采用**：`FAQPage`（无批准的可见 FAQ）；`Product` / `FinancialProduct`（行业解读非 YiPex 产品）；`HowTo`（非可操作步骤指南）；虚构 `Review` / rating / `Speakable`；“专供 AI 搜索”的魔法 Schema。Google 官方明确 AI Overviews/AI Mode 无特殊 markup 要求。[G3]
- **不生成**虚假的发布日期、图片 URL、原始研究机构/专家个人、MEGA 合作方或市场产品价格。

## 七、内链策略（以代码为准，部署时复核）

已从 `yipex-website/src/pages.mjs`、`src/content/resources.mjs` 确认当前正式路由由 `resources/blog` 与同一 slug 的中英双语条目生成。以下为路径建议，**不是已经线上实测 200**（本轮网页抓取失败）。

| 优先级 | 目标 | 候选路径 / 处理 |
| --- | --- | --- |
| 必须 | 洞察文章列表 | `/zh/resources/blog/`：面包屑及列表卡入口；不属于“正文新增” |
| 条件可选 | 与 AI 可信度相关的相关文章 | `/zh/resources/blog/ai-code-trust-stablecoin-payment-moats/`：只有作为“更多 AI 与金融基础设施观察”关联阅读且不歪曲对方主题才使用 |
| 条件可选 | AI API 第三方分发的相关文章 | `/zh/resources/blog/ai-model-proxy-stablecoin-payments/`：仅作主题拓展；不能把 MEGA 描述成地下代理服务 |
| 不建议 | USDC 支付产品/表单 | 本文与 YiPex 收兑付业务弱关联，不强行插入商业 CTA，不把 Awareness 阅读计为 Valid Lead |

反向内链可在编辑许可下由洞察列表卡呈现；**不要改已冻结的其它文章正文**。正式 URL 在构建后应查 robots / sitemap / 404、语言正确性与 noindex；在此之前标记 `ROUTE_PROPOSED / LIVE_NOT_VERIFIED`。

## 八、GEO / 可引用知识块映射（正文已存在，不新增事实）

- **一句话的事实回答**（开篇和第一节）：MEGA 基金会承诺投入总计 3,000 万美元开发多个新产品，首个推理市场计划 2026 年 12 月推出；不是已经上线。
- **机制解释**（第二节）：按需 API vs 容量预留 vs 可转让远期使用权；明确“未来服务合同权益 ≠ 已消耗 Token”。
- **可信的市场证据**（第三节）：AWS Provisioned Throughput 是预留案例；OpenRouter 是即时路由与供应商竞争；两者都**不是**已成交远期二级市场的证据。
- **反证 / 不确定性**（第四节）：Epoch AI 的 47% 属于同等能力水平的跨模型成本测算；不能外推单模型 API 价格。
- **履约断点**（第四节）：链上登记与链下模型真实性、延迟、赔偿责任必须分离；对 MEGA 隐私机制只谈构想。
- **竞争判断**（第五节与结语）：平台能否持续赚钱取决于明确合同、服务商、买家、实际交付和流动性；没有交易数据。
- **信息出处**：正文 [1]–[7] 对应同一可点击原始 URL；TechFlow 是新闻线索、Bankless 是白皮书二手报道、The Block 为团队采访。把发布时间 / 截止时间与作者判读明确区分。
- **不承诺 GEO 效果**：不存在通过增加 FAQ/schema 就能保证 AI 生成回答引用的机制；Google 说明 AI 搜索以可抓取的真实文本、链接和常规质量系统为基础。[G3]

## 九、发布前 SEO 技术检查（非本阶段已执行）

1. 用现行 `src/pages.mjs` 新增一组共享 slug 的双语页面路由，先查重复 slug 和是否已有同名页面；**此阶段尚未注册**。
2. 中英各自唯一 H1、title、meta、lang；canonical 自指且互指 hreflang（en/zh-CN/x-default）；OG 与文章 Schema 一致。
3. 页内来源 [1]–[7] 是真实可点击链接；不要把 Markdown 的审稿状态（“待批准”“已批准”等）渲染为对外正文。
4. 图片必须等 Visual Gate 选定可用资产；正式上线前测试 OG image / robots / sitemap / 图像可抓取。
5. 仅在实际可见问答获批准后才考虑 UI 折叠 FAQ；本轮不加 FAQ 或 FAQPage。
6. 以真实静态构建、14xx 桌面和 360/375/390/414px 中英浏览器核对长标题、目录与链接；不对 Lead API 进行与本轮无关的修改。
7. 真实 Search Console/Bing 验证与自然流量、query impressions、有效线索、归因和引用应在上线后观察；**网站构建/收录/GEO 引用均未验证**。

## 参考链接（本轮研究/标准）

- [R1] TechFlow 中文新闻（新闻发现），2026-11-12：https://www.techflowpost.com/article/35307
- [R2] The Block 采访，2026-11-10：https://www.theblock.co/news/ecosystems/2026-11-10-megaeth-rebrand-30-million-new-products-ai-inference-437249
- [G1] Google Article Schema：https://developers.google.com/search/docs/appearance/structured-data/article
- [G2] Google FAQ rich result 限制：https://developers.google.com/search/blog/2023/08/howto-faq-changes
- [G3] Google AI features 与 SEO：https://developers.google.com/search/docs/appearance/ai-features
- [G4] Google title links 指南：https://developers.google.com/search/docs/appearance/title-link
- [G5] Google snippets/Meta：https://developers.google.com/search/docs/appearance/snippet
