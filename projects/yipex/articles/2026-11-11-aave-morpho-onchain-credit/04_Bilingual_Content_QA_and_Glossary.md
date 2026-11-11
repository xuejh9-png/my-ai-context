# Stage 8 — English Localization / Bilingual Content QA

- 日期：2026-11-11
- 中文冻结源：`yipex-website/docs/editorial/2026-11-11-aave-morpho-onchain-credit.zh.md`
- 中文确认提交：`03d03589d43ec697eb944194d94940822f44a04c`，blob `8644cb26de7be2b6f6868ad499721c54811b073c`
- 中文批准依据：负责人当轮明确「同意下一步」，承接此前「正文定了」提示；中文正文不改字，仅审批元数据。
- 英文本地化：`yipex-website/docs/editorial/2026-11-11-aave-morpho-onchain-credit.en.md`
- 英文初稿提交：`c7e31adc72ee06730af51273f9922d5b9f32219a`，双语 QA 完成提交：`b0ae82bd2bb99c0eab051a1ea3bb50aca4d99fd6`，对应 blob `ef8c6f4936c09454012922d9f03623b8afcbd188`
- 内容状态：**APPROVED_ZH_SOURCE / APPROVED_EN_LOCALIZATION / BILINGUAL_CONTENT_QA_PASSED / NOT_DEPLOYED**

## 一、术语表（冻结用于正文/SEO/视觉）

| 中文源 | English localization | 边界 |
| --- | --- | --- |
| 承诺授信额度 | committed credit facility | 与信用额度、链上市场即时报价区分 |
| 流动性覆盖率 | Liquidity Coverage Ratio (LCR) | 标准化30天资金流出假设，不等同逐笔现金冻结 |
| 流动性便利 | liquidity facility | 不擅自把企业营运资金授信归入此类 |
| 内部信用额度（Spoke） | internal protocol credit line | **不是**针对企业借款人的法律授信承诺 |
| 枢纽／辐射模块 | Hub / Spoke | 保留官方架构名称 |
| 坏账分摊 | shared loss absorption / loss allocation | 仅限相应的共享 Hub 资金结构 |
| 固定利率、固定期限 | fixed-rate, fixed-term | 已成交条款可预期 ≠ 未来资金保证 |
| 首损资本 | first-loss capital | 吸收损失排序，不消灭信用风险 |
| 备付金／预先备资 | prefunding / pre-fund | 特定支付场景，不暗示 YiPex 放贷 |
| 循环授信 | revolving credit facility | 需合同/提款条件，不等同即时链上贷款 |
| 适用法域内 USDC 收付款 | USDC pay-in or payout arrangements in applicable jurisdictions | 与审批和通道确认一同出现 |
| 非放贷能力声明 | does not mean that YiPex offers loans, credit facilities, or fixed financing-cost commitments | 中英文完全一致 |

## 二、逐项事实核对

| 检查点 | ZH | EN | 结果 |
| --- | --- | --- | --- |
| NALA 初始金额 / 目标金额 | 2500万 / 5000万美元 | $25M / $50M | PASS |
| Mars Growth Capital 股东 | Liquidity 与 MUFG 合资 | Liquidity–MUFG joint venture | PASS |
| 不推断银行出资一半 | 明确保留 | 明确保留 | PASS |
| BIS LCR | 非金融企业授信10%、流动性便利30%、其他金融机构流动性便利100% | 10% / 30% / 100%，分类一致 | PASS |
| 监管示例 | 3000万未提取 → 假设流出300万，不等于冻结现金 | $30M undrawn → $3M assumed outflow, not ring-fenced cash | PASS |
| 市场数据 | Morpho 600亿美元、链下年发放200万亿美元、Visa累计6940亿美元，口径不可相除 | $60B / $200T yearly / $694B cumulative; no share calculation | PASS |
| Aave 规模与限制 | 330亿美元存款、130亿美元活跃贷款；Hub信用限额不是企业承诺 | $33B deposits / $13B loans; internal credit line only | PASS |
| Aave 坏账 | 限共享 Hub 场景 | same-Hub shared loss, not all markets | PASS |
| Morpho | 7月初始上线 Base、cbBTC/USDC、有限期限；非当前所有功能 | July launch-only scope and future-availability caveat | PASS |
| Visa | 自2023年以来累计融资结算25亿美元、3000借入、9000还款；所披露期0违约 | $2.5B cumulative, 3,000 / 9,000; disclosed period only | PASS |
| Galaxy | 最低100万美元，最高1亿美元自有首损，浮动持续再平衡 | $1M min / up to $100M first-loss / floating continuously rebalanced | PASS |
| YiPex 公开 CTA | 适用法域 USDC 收付款，审核/通道确认，不承诺放贷及普遍准入/成本/到账 | same conditions and exclusions | PASS |
| 来源与链接 | [0]–[11] 12条 | [0]–[11] same 12 exact URLs | PASS |

## 三、结构与英语质量

- ZH/EN 各6个正文 H2 + 1个 Sources H2；事实、机制、案例、局限、CTA 顺序一一对应。
- EN 约2934词，采用英文 B2B payments/institutional credit 的自然表达和段落结构；不因语序重组增删产品事实。
- 未引入 USDT/Tether、不新增 YiPex 牌照/资费/网络/覆盖国/放贷能力。
- 文献中来源 [0] 在两版都仅作为行业观点线索，企业事实依赖官方文献 [1]–[11]。
- **验证方式**：通过 GitHub 文件读取后对章节数、来源编号/URL、关键数字、相对时间、禁用词、CTA 条件执行机械断言；另做人工逐段语义核对。
- **未做的验证**：独立第三方英文复审、真实 Google Query Volume、SEO 技术接入、视觉裁切 QA、构建、真实浏览器和移动端 QA。不能将内容 QA PASS 误写成页面/业务 PASS。

## 四、下一阶段

双语正文现在可进入独立 ZH/EN SEO/GEO 与素材搜索。后续 Codex **不得**自行改写通过 Gate 的中英文正文，若 SEO/工程需要改事实必须退回审批。
