# Circle CPN｜Stage 7 二审逐项裁决、证据补强与 V1.1 定向回归

- 执行日期：2026-11-16
- 原稿：`01_Article_ZH_V1_SELF_REVIEWED.md`（原始 Blob SHA `1fe3702913c2aab79b7531d84ab43d345260664b`）
- 独立审稿：`05_DeepSeek_Independent_Review_ZH_V1.md`（Blob SHA `465ec71801f3ca69574bc7d00e2972cd619c821d`）
- 修订候选：[`07_Article_ZH_V1.1_REVISED_CANDIDATE.md`](07_Article_ZH_V1.1_REVISED_CANDIDATE.md)
- 状态：**STAGE7_ADJUDICATED / ZH_V1.1_EDITORIAL_REVISED / TARGETED_STATIC_QA_PASS / USER_SOURCE_APPROVAL_PENDING / NOT_DEPLOYED**。
- 当前授权理解：负责人同意按已提方案继续**二审裁决及中文修订**，不等同于对修订后具体正文、所有 YiPex 对外 Claims 或官网生产发布的独立批准。

## 一、逐项裁决

| 编号 | 独立二审问题 | 裁决 | V1.1 实际动作 |
| --- | --- | --- | --- |
| P1-1 | YiPex “资金管理”与证据包 F08 “分账”不同 | **部分接受** | 末段改为“USDC 收款、兑换、出金、本地付款与分账”并保留国家/时效/费用限制。原 Deck 在其他段落也提资金管理，故二审不能断言“资金管理”绝对错误；采用证据包 F08 更窄、适合本篇的枚举，正式公开仍需核对现行产品口径。 |
| P1-2 | BIS 将部分走廊价格优势归于资本管制扭曲的结论被弱化 | **接受** | 明确写出“不是区块链技术本身令兑换更便宜”，并加入市场深度/波动性限制。 |
| P1-3 | 成本只对比银行，忽略 fintech MTO | **接受** | 增加金融科技汇款机构作为真实对照。补 BIS 美国汇出 1 万美元到部分发达市场币种组的 40–60 美元中位成本，同时突出**汇款样本不等于企业大额贸易付款**。 |
| P1-4 | “重新定价”缺少 4 亿美元价格锚 | **接受，限制推论** | 第四章及结尾补“拟议交易对价基准为 4 亿美元 Circle A 类普通股”；只当作资本配置/战略意图信号，不写成已支付、不将其类比最后一公里市场估值。 |
| P1-5 | “通道不是壁垒、履约才是壁垒”二分法不成立 | **接受** | 明确履约依赖本地通道、当地资金和合规主体，独立服务商差异化需要在复杂走廊与场景中验证。 |
| P2-1 | Tazapay 指标缺 2026-07-31 截止日 | **接受，但区分脚注范围** | 三项网络/交易规模指标写明截至日；“约六成涉及稳定币”仍归属 Circle 披露，不武断把公告各脚注和全部不同口径同日化。 |
| P2-2a | 205 的“累计注册”易误当历史退出/活跃合并口径 | **部分接受** | 使用截至 9/30 的“已加入相关产品体系”，明确注册/参与 ≠ 活跃。 |
| P2-2b | 二审称 205 所覆盖的产品类别无公开依据 | **拒绝该子判断** | Circle Q3 2026 Earnings Presentation，第 7 页脚注直接列出 Stablecoin Payouts、Stablecoin Payins、Managed Payments、Treasury Management、Fiat Payouts **五类**，来源充足，予以完整保留。 |
| P2-3 | Arc 缺位 | **接受，范围限定** | 补充 CPN 已部署 Arc 主网并定位其为**首选**结算层；未声称全网交易已迁移。 |
| P2-4 | “开始收费”易被理解成以前免费 | **接受** | 改为“支付流量商业化”；CPN 2025 年参与指南已明示网络基点费、BFI 费用与 gas，不虚构首次收费日期。 |
| P2-5 | 第六章重复 | **接受** | 收束为角色直答、股票对价的含义及企业评估判断，不再复述前三期 TPV。 |
| P2-6 | 标题设问无直答 | **接受** | 以“谁完成最后一公里”起句：典型机构互联模式由 BFI 承担本地交付；Circle 拟整合更多本地能力，尚未完成。 |
| P2-7 | 建议列出 CPN 费率结构 | **部分接受** | 解释 BFIs 的本地出金/汇差、CPN 网络费和 gas 的构成，但不列具体费率数值或假定所有付款采用相同费表。 |

## 二、对外资料的直接核验与边界

1. **Circle 2026-11-04 业绩电话会（官方）**：2026-07-31 约 230 亿美元、2026-09-30 413 亿美元、2026-10-30 超 580 亿美元，指标是最近 30 天支付量年化；205 家机构 enrolled；Circle 公布 CPN 在 Arc 上、Arc 为 preferred settlement layer；Tazapay 的 4 亿美元 Class A common stock consideration。
   - https://s206.q4cdn.com/265218871/files/doc_earnings/2026/q3/transcript/Q326-Earnings-Transcript.pdf
2. **Circle Q3 2026 Earnings Presentation，第 7–8 页**：第 7 页的 205 家机构/五类产品/截至日期脚注及 Arc；第 8 页 4 亿美元股票对价、Tazapay 本地能力与相关指标截止时点。
   - https://s206.q4cdn.com/265218871/files/doc_earnings/2026/q3/presentation/3Q26-Earnings-Presentation.pdf
   - 本轮网页可读文本核对成功；截图工具对该 PDF 返回 cache miss，因此不将“截图视觉页验收”标记 PASS。
3. **BIS Working Paper 1385（2026-10-19）官方网页版**：三组 Findings 明确给出金融科技汇款成本、稳定币换汇/提现摩擦及资本管制造成的报价扭曲；不是对 YiPex 或特定产品的认证。
   - https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins
4. **Circle 2025-11-07 CPN 参与指南**：网络费按国家组收取可变基点费用，另有 BFI 法币出金、外汇价差与链上 gas；CTS 技术网络角色不应被套用至所有 Managed Payments 交易。
   - https://www.circle.com/blog/circle-payments-network-cpn-a-concise-field-guide-for-prospective-network-participants
5. **Circle 2026-09-08 Tazapay 拟议收购公告**：交易预计 2027 年完成，受包括 MAS 在内的监管批准与惯常交割条件限制；Tazapay 独立指标不与 CPN TPV 累加。
   - https://investor.circle.com/news/news-details/2026/Circle-Expands-Global-Payments-Infrastructure-with-Agreement-to-Acquire-Singapore-Based-Cross-Border-Payments-Platform-Tazapay/

## 三、两篇文章的编辑分工

- **CPN 篇（本稿）**：支付网络量级与真实商业化、OFI/BFI/Managed Payments 的工作机制、链上与当地可用资金之间的断点、企业如何评估端到端成本与交付。
- **Tazapay 篇**：并购协议和股票支付结构、为什么值得收购本地银行连接与付款网络、发行方/支付网络/本地交付服务商的商业竞争格局。其 V1.2 已独立完成对“采购四问”的去重；本轮只读复核，不重复覆盖该文件。
- **先后顺序仅为编辑建议**：CPN 篇先、Tazapay 篇后可降低读者重复体验；**不替负责人确定发布日期或执行发布**。

## 四、静态回归与未完成

- 输入 V1 → 候选 V1.1 共 **12 个定向替换点**；六章结构保留：6/6。
- 数字口径：230/413/580 亿、205、4 亿美元、250 亿/60+/100+均保留限定。
- D-074 禁止展示项（`USDT`/`Tether`/`泰达`/`CNY`/`HKD`/`人民币`/`港币`/`OUSD`/`EURC`）对候选正文全文静态检查：**0 命中**。
- 这次只完成来源检查、文本修订与结构静态 QA。**未做**新增 DeepSeek 第三审、最新 YiPex 产品/合规签字、中文源正文最终批准、英文、本地化、双语 SEO/GEO、视觉选图、网站构建、浏览器/移动 QA 或正式发布。
- 因仍有公司产品 Claim 审核与负责人终审，当前状态是 **候选中文正文**，不是 Approved ZH。
- 如来源数字、收购进度或公司公开口径在 2026-11-16 之后发生变化，发布前需再次检查。

## 五、下一 Gate

负责人审阅并明确批准 **V1.1 的实际中文正文**以及 YiPex 对外产品段落后，冻结中文源版本，再依据 V0.82 SOP 开始 English Localization 与 Bilingual Content QA。无需重复执行已经有证据的第一轮二审；若新增重大事实则定点重审。

**本文件是二审裁决和验证记录，不构成生产发布授权。**
