# FSB Türkiye｜中英文内容一致性 QA 与术语表

- 日期：2026-11-16
- 中文批准稿：[`04_Article_ZH_V2_EDITORIAL.md`](./04_Article_ZH_V2_EDITORIAL.md)，**blob SHA `61d71c4f8e91a3718cbe28e7b511874e52397775`**；负责人本轮明确「通过下一步」，批准已记录在[`07_ZH_Source_Approval_Record.md`](./07_ZH_Source_Approval_Record.md)。
- 英文本地化：[`08_Article_EN_V1_LOCALIZED.md`](./08_Article_EN_V1_LOCALIZED.md)，**blob SHA `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`**。
- 结论：**`BILINGUAL_CONTENT_QA_PASS`（文本和源证据一致性层面）**，可进入分别进行 ZH/EN Query/SEO/GEO 研究的下一 Gate。
- 仍未完成：独立土耳其法律意见、实际搜索需求/CRM有效Lead数据验证、SEO/GEO、视觉素材、官网工程、Browser/Mobile QA、线上发布。**`NOT_DEPLOYED`**。

## 1. Content Parity 检查（按照已批准中文原文）

| 检查重点 | 中文源正文 | 英文本地化 | 结果 |
| --- | --- | --- | --- |
| 标题和中心论点 | 平台许可在过渡 ≠ 发行方监管完善 ≠ 支付合法 | Licensing regime, issuer obligations and permitted payment uses explicitly separated | PASS |
| FSB评估日期与资料时点 | 2026-11-11发布；改革信息主要截至2026-08 | 11 November 2026 / as of August 2026 differentiated | PASS |
| 市场量级 | 2025年近2000亿美元是**总体加密资产**年度交易额；710万账户、约530万主体 | US$200bn overall crypto-asset market; 7.1m accounts vs 5.3m entities; explicitly **not** stablecoin payment market | PASS |
| 2024/2025法律进度 | 2024-07资本市场法律修订；2025-03-13两份CASP规章 | Same dates and institution, no claim every CASP already licensed | PASS |
| CMB名单状态 | 临时经营名单不等于正式授权 | Interim operating list does not constitute formal authorization | PASS |
| 发行风险四层 | 价值稳定机制、储备、赎回、发行方监管 | Stabilization mechanism, reserves, redemption, issuer supervision | PASS |
| 发行方/平台责任 | 部分上市/交易/托管受到CASP监管；发行专门制度有缺口 | Issuer-specific listing gap, CASP compliance assessment and no reserve guarantee | PASS |
| 2021支付约束 | 2021-04-30生效；电子货币被排除在本规则crypto-asset定义之外 | Effective date and electronic-money definition exclusion preserved | PASS |
| 潜在电子货币通道 | **部分**法币锚定稳定币可能属于电子货币；实施细则未决；**绝非解禁** | “may allow certain ...”, “potential route”, “further ... needed”, “not a general lifting” | PASS |
| 外币稳定币防护 | FSB要求继续保留境内支付适当防护 | Recommendation explicitly maintains domestic-payment safeguards | PASS |
| 境外发行与数字美元化 | 跨境监管协作和潜在风险；零售商户广泛使用证据有限 | Potential digital dollarisation, limited evidence of widespread merchant payments | PASS |
| 企业核验五问 | 主体、资金环节、资产限制、国家/用途、异常处理 | All five questions in English §5, no new YiPex promises | PASS |
| YiPex公开事实 | 不宣称土耳其当地牌照、当地具体通道或能力 | Explicit equivalent disclaimer | PASS |
| FSB效力 | 建议不等于土耳其已生效法规 | Peer review recommendations not Turkish law | PASS |
| FAQ与引用 | 4个FAQ；[1]—[5]及来源边界 | 4 FAQs; same five primary URLs, dates and reference distinctions | PASS |

### 本地化修正记录

- 第一轮英文稿出现“5.3 million account holders or entities”。原中文是「约530万个主体」，不支持添加「account holders」字面类型。本轮**定点修订**为“approximately 5.3 million entities”，保留计量单位和来源口径，不暗示账户数等于独立自然人数。
- 英文标题采用问题式专业本地化，核心结论与中文保持一致；并未机械翻译中文的疑问和修辞。
- “法币锚定稳定币”在该法规语境用 `fiat-referenced stablecoins`， “外币计价稳定币”用 `foreign-currency-denominated stablecoins`，两者不互换。
- 正文中“digital dollarisation”仅呈现**潜在**金融稳定风险，不作为土耳其商户普遍使用稳定币的既成事实。

## 2. Terminology Glossary（本篇冻结）

| 中文术语 | 英文正式用法 | 风险边界 |
| --- | --- | --- |
| 金融稳定理事会 | Financial Stability Board (FSB) | 国际同行评估者，非土耳其法律制定机关 |
| 土耳其 | Türkiye | 使用机构通行英文名称 |
| 土耳其资本市场委员会 | Capital Markets Board (CMB) | 与央行职权不混 |
| 土耳其共和国中央银行 | Central Bank of the Republic of Türkiye | 支付规则来源，与CMB区分 |
| 加密资产服务商 | crypto-asset service provider (CASP) | 机构/服务监管，不等于资产发行方 |
| 稳定币发行方 | stablecoin issuer | 与CASP平台区分 |
| 正式许可/临时登记 | full licensing / interim registration | 不把列名当成正式授权 |
| 稳定机制 | stabilization mechanism | 不承诺始终能1:1成交 |
| 资产储备 | reserve assets | 不等于二级市场深度 |
| 赎回权利 | redemption rights | 不等于随时可在二级市场卖出 |
| 电子货币 | electronic money (e-money) | 法律分类可能影响特定禁令文本适用，不自动有支付许可 |
| 法币锚定稳定币 | fiat-referenced stablecoin | 不与foreign-currency-denominated混称 |
| 外币计价稳定币 | foreign-currency-denominated stablecoin | 涉境内支付防护与境外发行 |
| 数字美元化 | digital dollarisation | 潜在风险，不宣称零售支付已广泛发生 |
| 监管准入/用途获准 | authorization / permitted payment use | 平台监管与支付目的合法性必须分别核验 |
| 链上转账成功 | on-chain transfer confirmation | 不意味着银行入账或业务获准 |
| 专项发行制度 | dedicated issuer framework | 当前FSB指出缺口，非完全无监管 |

## 3. 实际验证证据

- 使用已提交GitHub的中文原稿、英文修订稿、批准记录作为固定输入，逐节核对源事实/数字/限制/段落目的/FAQ/CTA与参考链接。
- GitHub回读文件后执行**17项文本和边界核验：17/17 PASS**，覆盖：SHA溯源、8个H2、2025市场规模与分母、两套账户数量、2021/2024/2025/2026日期、CASP/issuer、电子货币分类、支付禁令限定、FSB防护建议、企业五问、公司不宣称、5个来源链接、禁词、未定义17%和未部署状态。
- **不能把文本核验视为法律意见**；原DeepSeek独立审稿已检查五份一手来源，本轮只就本地化的新增失真风险及中文批准事实进行核对，没有声称独立重新完成全部土耳其法律审查。
- **Search Intent/SEO/GEO**：尚无本轮中文与英文各自真实Query证据、SERP证据、Search Console/CRM数据；它们是**下一阶段**的研究任务，不被本次语言校验冒充为完成。
- 英文的“官方材料”链接与中文一致，实际部署时必须删除私有稿状态/源码 SHA 等编辑元数据，只展示已批准的公众正文、正确的引用和免责声明。

## 4. 结论与下一阶段 Gate

内容层面具备两种语言的正式来源稿：**`ZH_SOURCE_APPROVED + EN_LOCALIZED + BILINGUAL_CONTENT_QA_PASS`**，足以进入**中英文分别做 Query / SEO / GEO**的研究与发布包制作；**不代表该文章已进入官网、完成SEO或上线**。后续如果SEO建议要求修改产品/合规Claim，必须回到源正文审批，不得自行扩展。