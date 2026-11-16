# Circle CPN｜Bilingual Editorial Terminology Glossary（Stage 8）

**基础**：2026-11-16 负责人批准的 [ZH V1.1](08_Approved_Article_ZH.md)，对应 [EN Localization V1.0](09_Approved_Article_EN.md)。此表只管本篇词语一致性，不新增 YiPex 官方产品命名或业务事实。

| 中文 | 本篇英文统一用词 | 禁止/注意 |
| --- | --- | --- |
| 稳定币跨境支付 | stablecoin cross-border payments | 不推断所有稳定币均可在 YiPex 使用；对外仅 USDC |
| 最后一公里 | the last mile / local delivery | 指实际本地法币交付，不等于单纯区块链确认 |
| 环节/链上结算 | onchain settlement | onchain 不是“资金已经到个人银行账户” |
| 跨境支付网络 | cross-border payments network | 不写成所有资金必须由 CPN 托管 |
| Circle Payments Network | Circle Payments Network (CPN) | 首次全称，之后 CPN |
| 年化支付交易额 | annualized total payment volume (annualized TPV) | 基于最近 30 天的运行速度年化，不是累计额、全年实绩或营收 |
| 参与/加入机构 | enrolled financial institutions | 205 是产品 enrolled，不代表活跃交易机构，也不等于 205 家银行 |
| 发起支付机构 | originating financial institution (OFI) | 客户侧发起/报价与其相应职责 |
| 收款支付机构 | beneficiary financial institution (BFI) | 本地兑换/支付，不保证所有地区完全相同 |
| 本地法币下发/本地付款 | local fiat payout / local payout | 不用 settlement 完全代替 payout |
| 收款人可支配到账 | funds available to the beneficiary / usable receipt | 与 onchain confirmation 区分 |
| 法币出金 | off-ramp / fiat payout | 出金与链上提现按场景精确区分 |
| 换汇价差 | FX spread | 不等同链上 Gas |
| 费用基点 | basis points (bps) | 不自创 CPN 或 YiPex 的数值费率 |
| 交易走廊 | payment corridor | 国家数不证明某走廊已经合规可用 |
| 旅行规则 | Travel Rule | 敏感身份与交易信息经 encrypted offchain messaging，不全上链 |
| 链下加密消息 | encrypted offchain messaging | 不写为 “all compliance data onchain” |
| 流动性/本地资金 | liquidity / local funding | 区分可用资金、市场深度和区块链吞吐量 |
| 托管式支付 | CPN Managed Payments | 与一般 CPN 机构互联模式区别 |
| 首选结算层 | preferred settlement layer | 不翻成 exclusive/sole settlement chain |
| 拟收购 | proposed acquisition / agreement to acquire | 预计 2027 交割，不能写 acquired/has bought |
| 股票对价 | consideration in Circle Class A common stock | 不写成现金收购或已付现金 |
| 分账 | split payments | 不替换成 treasury management 或独立新产品承诺 |
| 支付失败/例外处理 | payment failure / exception handling | 不暗示可撤销已经完成的链上交易 |
| 最终到账金额 | final amount received / amount delivered | 明确含全链路成本的具体比较 |
| 一手客户案例 | company-published customer case study | HIFI 是 Circle 案例，不是独立全网均值 |
| 原有公司对外资料 | existing external-facing YiPex materials | 来源 [7] 需发布前核对；不等于最新所有产品覆盖证明 |

## 本篇术语和事实约束

1. 正式文章候选只有 **USDC** 可用于 YiPex 产品场景；不得自行将旧资料的其他稳定币、国家、时效、费用或合规许可迁移过来。
2. `$58 billion`、`$41.3 billion`、`$23 billion` 均是不同日期的最近 30 天 TPV **annualized**，不可相加。
3. `$25 billion` 是 Tazapay 年化支付额（其网络规模/支付量数据按来源所述截至 2026-07-31），与 CPN 数据不能相加；约 60% 的涉及稳定币交易比例不擅自附上未经对应脚注支持的同一日期断言。
4. `$400 million` 是拟议收购的股票对价基准，不是已支付金额，也不是整个“最后一公里”的市场估值。
5. BIS `$40–$60 for a $10,000 transfer` 来自研究中部分汇款样本，**不是 YiPex 或 B2B 贸易付款报价**；资本管制形成的价格扭曲不是技术天然效率。
6. Arc 的 `preferred settlement layer` 不等于所有 CPN 交易已经转移到 Arc。
7. [7] 对外 Deck 的版权/公开范围：可以为内部正文证据，但网页源代码与公开参考来源不得包含内部审校提示、私有仓库指针或未获对外批准的内部细节。正式发布需另行准备干净的公共来源包。

**状态**：`STAGE8_TERMINOLOGY_FROZEN_FOR_ARTICLE / PUBLISHING_NOT_AUTHORIZED`。
